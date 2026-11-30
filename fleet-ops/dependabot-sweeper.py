#!/usr/bin/env python3
"""Dependabot sweeper: merges Dependabot patch and minor PRs across the fleet.

ADR-0016 (docs/adr/0016-dependabot-patch-minor-routine.md) is the rule; this
file is its implementation. It runs from .github's `main` only, through
.github/workflows/dependabot-sweeper.yml, with the operator's fine-grained PAT
from the main-only `dependabot-merge` environment (GH_TOKEN). It never checks
out or runs a pull request's content: everything it judges comes from the API.

For each open Dependabot PR in every repo in fleet-ops/repos.json, the gate is:
  - author dependabot[bot]; head branch in the same repo; base is the default
    branch; not a draft; every commit authored by dependabot[bot] and verified;
  - every entry of the head commit's `updated-dependencies` block is a
    semver-patch or semver-minor update, and no minor is below 1.0.0;
  - the PR changes none of the sweeper's own files;
  - mergeStateStatus is CLEAN.
A PR that passes everything but is BEHIND gets `@dependabot rebase` (once per
head). A CLEAN one is merged with --match-head-commit, never --admin, after a
comment that names the run, and with a `Merged-by-routine` trailer. At most one
merge per repo per run, so in a strict repo the rest of the batch is rebased
first rather than merged stale.

Every run also audits the last 30 days: a commit on a repo's main that carries
the trailer must belong to a PR authored by dependabot[bot]. A mismatch, or a
repo the token cannot read, fails the run.

A dry run also probes write access in every repo, with two requests GitHub
refuses without changing anything (see "write probe" below). A repo where the
token cannot comment or merge fails the dry run, so a stored or edited token
can be checked without waiting for an eligible PR.

Usage: dependabot-sweeper.py --mode dry-run|merge [--run-url URL]
Requires: gh (authenticated through GH_TOKEN), Python 3 stdlib only.
"""
import argparse
import functools
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone

OWNER = "lentago"
DEPENDABOT = "dependabot[bot]"
TRAILER = "Merged-by-routine: dependabot-sweeper"
ALLOWED_TYPES = {"version-update:semver-patch", "version-update:semver-minor"}
# Files the sweeper runs. A PR that changes one of them stays manual (ADR-0016
# Decision 2): otherwise the sweeper could merge a change to its own code,
# unread, and run it with the token on the next run.
SELF_FILES = {
    ".github": {".github/workflows/dependabot-sweeper.yml", "fleet-ops/dependabot-sweeper.py"},
}
AUDIT_DAYS = 30
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


# ------------------------------------------------------------------ pure gate
# These take plain data and never call the API, so ci/validate.py can test them.

def parse_updated_dependencies(message):
    """The `updated-dependencies` entries of a Dependabot commit message, as a
    list of dicts, or None when the block is missing or doesn't parse.

    Dependabot writes it as a YAML front-matter block after the body:
        ---
        updated-dependencies:
        - dependency-name: x
          dependency-version: 1.2.3
          update-type: version-update:semver-patch
        ...
    Only that flat shape is read. Anything else returns None (fail closed)."""
    lines = message.splitlines()
    try:
        start = lines.index("updated-dependencies:")
    except ValueError:
        return None
    entries, cur = [], None
    for line in lines[start + 1:]:
        if line in ("...", "---"):
            break
        m = re.fullmatch(r"(- |  )([a-z-]+): ?(.*)", line)
        if not m:
            return None
        lead, key, value = m.groups()
        if lead == "- ":
            cur = {}
            entries.append(cur)
        elif cur is None:
            return None
        cur[key] = value.strip().strip("'\"")
    else:
        return None  # no terminator: truncated or not Dependabot's block
    if not entries or any("dependency-name" not in e for e in entries):
        return None
    return entries


def _major(version):
    m = re.match(r"v?(\d+)(\.|$)", version or "")
    return int(m.group(1)) if m else None


def update_problem(entries):
    """None when every update is in scope; otherwise the reason it isn't."""
    if entries is None:
        return "no readable updated-dependencies block"
    for e in entries:
        name, kind = e["dependency-name"], e.get("update-type")
        if kind not in ALLOWED_TYPES:
            return f"{name}: update-type {kind or 'missing'}"
        if kind.endswith("semver-minor"):
            major = _major(e.get("dependency-version"))
            if major is None:
                return f"{name}: minor update with no readable dependency-version"
            if major == 0:
                return f"{name}: minor update below 1.0.0 ({e['dependency-version']})"
    return None


def pr_problem(pr, commits, files, repo):
    """None when the PR's shape passes the gate (merge state aside)."""
    if pr["user"]["login"] != DEPENDABOT:
        return "not authored by Dependabot"
    if pr.get("draft"):
        return "draft"
    if (pr["head"]["repo"] or {}).get("full_name") != pr["base"]["repo"]["full_name"]:
        return "head branch is not in this repository"
    if pr["base"]["ref"] != pr["base"]["repo"]["default_branch"]:
        return f"base is {pr['base']['ref']}, not the default branch"
    if not commits:
        return "no commits"
    for c in commits:
        if (c.get("author") or {}).get("login") != DEPENDABOT:
            return f"commit {c['sha'][:7]} not authored by Dependabot"
        if not c["commit"]["verification"]["verified"]:
            return f"commit {c['sha'][:7]} not verified"
    if commits[-1]["sha"] != pr["head"]["sha"]:
        return "head moved while reading"
    touched = SELF_FILES.get(repo, set()) & {f["filename"] for f in files}
    touched |= SELF_FILES.get(repo, set()) & {f.get("previous_filename") for f in files}
    if touched:
        return f"changes the sweeper's own file {sorted(touched)[0]}"
    return update_problem(parse_updated_dependencies(commits[-1]["commit"]["message"]))


def has_trailer(message):
    """True when TRAILER is a line of the message's last paragraph, which is
    where git trailers live. A PR body that merely quotes the string in prose
    does not count."""
    paras = [p for p in re.split(r"\n[ \t]*\n", message.strip()) if p.strip()]
    return bool(paras) and TRAILER in (line.strip() for line in paras[-1].splitlines())


def audit_findings(repo, marked):
    """`marked` is [(commit, pulls)] for commits that carry the trailer. Returns
    one line per commit whose PR Dependabot did not author (or that has none)."""
    bad = []
    for c, pulls in marked:
        if not pulls or any(p["user"]["login"] != DEPENDABOT for p in pulls):
            who = ", ".join(f"#{p['number']} by {p['user']['login']}" for p in pulls) or "no PR"
            bad.append(f"{repo}@{c['sha'][:7]} ({who})")
    return bad


def subject_pr_number(message):
    """The pull request number GitHub appends to a squash commit's subject,
    `... (#N)`, or None. Only the end of the first line counts."""
    found = re.search(r"\(#(\d+)\)\s*$", message.split("\n", 1)[0])
    return int(found.group(1)) if found else None


def is_merge_commit_of(pr, sha):
    """Is `sha` the commit that merging `pr` put on its base branch?"""
    return bool(pr) and pr.get("merged_at") is not None and pr.get("merge_commit_sha") == sha


def commented_since(comments, login, since, match):
    """Has `login` posted a comment matching `match` at or after `since`?"""
    return any(c["user"]["login"] == login and c["created_at"] >= since and match(c["body"])
               for c in comments)


def merge_body(message, run_url):
    """The squash commit body: Dependabot's own message (minus its subject) with
    the routine's trailers added to its trailer block, or as a new one."""
    body = message.split("\n", 1)[1].strip() if "\n" in message else ""
    last = body.splitlines()[-1] if body else ""
    sep = "\n" if re.match(r"[A-Za-z][A-Za-z-]*: ", last) else "\n\n"
    return f"{body}{sep}{TRAILER}\nMerged-by-run: {run_url}\n".lstrip("\n")


def merge_comment(head, run_url):
    return (f"Merging under [ADR-0016](https://github.com/{OWNER}/.github/blob/main/docs/adr/"
            f"0016-dependabot-patch-minor-routine.md), the Dependabot patch and minor routine. "
            f"Evaluated head `{head}`. Run: {run_url}")


# ------------------------------------------------------------------ write probe
# The probe sends two writes that GitHub cannot perform: a comment with an empty
# body (the sweeper's comments need Pull requests write), and a branch created
# at a commit that does not exist (its merges need Contents write). A token that
# may write passes the permission check and is refused on the request itself
# (422; 409 in an empty repository). A token that may not is refused at the
# permission check (403, or 404 where it cannot see the repo). The control is
# the same pair of requests from a token known to have no write access: if
# GitHub ever validates before it checks permission, the control stops being
# refused and the probe says it cannot tell, instead of passing.
# Two limits. The control is an Actions installation token, not a read-only
# fine-grained PAT, so it shows the order of GitHub's checks for that kind of
# token only; a PAT's own refusal was last seen on 2026-11-29 (issue #346), on
# a real comment, not on this probe. And the probe cannot see Workflows write,
# which only a real merge of a workflow change shows (ADR-0016 Decision 3).
PROBE_PERMITTED = {409, 422}
PROBE_REFUSED = {401, 403, 404}
RATE_LIMITED = 429          # also what http_status() reports for a rate-limit 403
PROBE_REF = "refs/heads/dependabot-sweeper-write-probe"
PROBES = {
    "comment": ("comment on pull requests", "Pull requests"),
    "contents": ("merge pull requests", "Contents"),
}


def control_problem(control):
    """`control` is {kind: status} from a token with no write access. Each must
    have been refused, or the probe cannot tell a permitted write from a refused
    one. Returns None when the control behaved, else the reason."""
    for kind, status in sorted(control.items()):
        if status not in PROBE_REFUSED:
            return (f"the control token, which has no write access, got HTTP {status} for the {kind} "
                    f"probe and should have been refused, so the probe cannot tell a permitted "
                    f"write from a refused one")
    return None


def probe_problem(kind, status):
    """`status` is what the token got for one probe. Returns None when the write
    is permitted, else the reason."""
    action, permission = PROBES[kind]
    if status in PROBE_PERMITTED:
        return None
    if status in PROBE_REFUSED:
        return (f"the token cannot {action} (HTTP {status}). Check that this repository is on the "
                f"token's list and that it has {permission} read and write (ADR-0016 Decision 3)")
    if 200 <= status < 300:
        return (f"the {kind} probe was accepted (HTTP {status}); it is built to be refused, so check "
                f"the repository for an empty comment or the branch {PROBE_REF} and fix the probe")
    if status == RATE_LIMITED:
        return f"cannot tell whether the token may {action}: GitHub rate-limited the probe; run it again later"
    got = f"HTTP {status}" if status else "no HTTP status"
    return f"cannot tell whether the token may {action}: the probe got {got}"


# ------------------------------------------------------------------ GitHub I/O

class ApiError(Exception):
    pass


def gh(*args, input_text=None):
    out = subprocess.run(["gh", *args], capture_output=True, text=True, input=input_text)
    if out.returncode != 0:
        raise ApiError(out.stderr.strip().splitlines()[-1] if out.stderr.strip() else f"gh exited {out.returncode}")
    return out.stdout


def api(path, paginate=False):
    args = ["api", "-H", "Accept: application/vnd.github+json", path]
    if paginate:
        args[1:1] = ["--paginate", "--slurp"]
        pages = json.loads(gh(*args))
        return [item for page in pages for item in page]
    return json.loads(gh(*args))


def merge_state(repo, number, tries=3, wait=5):
    """GitHub computes mergeStateStatus lazily: the first read of a PR nobody
    has looked at lately is often UNKNOWN. Ask again a few times before giving up
    on this run (the next run asks again)."""
    for attempt in range(tries):
        data = json.loads(gh("pr", "view", str(number), "-R", f"{OWNER}/{repo}",
                             "--json", "mergeStateStatus,headRefOid"))
        if data["mergeStateStatus"] != "UNKNOWN" or attempt == tries - 1:
            return data["mergeStateStatus"], data["headRefOid"]
        time.sleep(wait)


@functools.lru_cache(maxsize=None)
def token_login():
    return api("user")["login"]


def pr_comments(repo, number):
    return api(f"repos/{OWNER}/{repo}/issues/{number}/comments?per_page=100", paginate=True)


def http_status(method, path, payload, token=None):
    """The HTTP status of one API request; 0 when gh reported none. `token`
    replaces GH_TOKEN for this request only. GitHub answers a rate limit with
    403 as well as 429; both come back as 429, so a rate limit is never read as
    a missing permission."""
    env = dict(os.environ)
    if token:
        env["GH_TOKEN"] = token
    out = subprocess.run(["gh", "api", "-X", method, "-H", "Accept: application/vnd.github+json",
                          path, "--input", "-"],
                         capture_output=True, text=True, input=json.dumps(payload), env=env)
    if out.returncode == 0:
        return 200
    found = re.search(r"\(HTTP (\d{3})\)", out.stderr)
    status = int(found.group(1)) if found else 0
    if status == 403 and "rate limit" in (out.stderr + out.stdout).lower():
        return RATE_LIMITED
    return status


def any_pr(repo):
    """The number of the repo's newest pull request, or None when it has none.
    The comment probe needs somewhere to aim; nothing is posted there."""
    prs = api(f"repos/{OWNER}/{repo}/pulls?state=all&per_page=1")
    return prs[0]["number"] if prs else None


def probe_statuses(repo, number, token=None):
    """Send the probes. Neither changes anything: an empty comment is invalid,
    and no branch can be created at a commit that does not exist. The comment
    probe needs a pull request to aim at; with `number` None only the contents
    probe is sent."""
    got = {}
    if number is not None:
        got["comment"] = http_status("POST", f"repos/{OWNER}/{repo}/issues/{number}/comments",
                                     {"body": ""}, token)
    got["contents"] = http_status("POST", f"repos/{OWNER}/{repo}/git/refs",
                                  {"ref": PROBE_REF, "sha": "0" * 40}, token)
    return got


def probe_control():
    """What a token with no write access gets for the probes: {} when no control
    token was given (a local run). SWEEPER_CONTROL_TOKEN is the job's own
    read-only GITHUB_TOKEN, which reaches only the repository the workflow runs in."""
    token = os.environ.get("SWEEPER_CONTROL_TOKEN")
    if not token:
        return {}
    home = os.environ.get("GITHUB_REPOSITORY", "")
    if not home.startswith(f"{OWNER}/"):
        raise ApiError(f"SWEEPER_CONTROL_TOKEN is set but GITHUB_REPOSITORY is {home or 'empty'}, "
                       f"so there is no repository to run the control in")
    repo = home.split("/", 1)[1]
    return probe_statuses(repo, any_pr(repo), token)


def probe_repo(repo):
    """One line for the log, the problems found (empty when the writes probed
    are permitted), and whether the comment probe could not be sent."""
    got = probe_statuses(repo, any_pr(repo))
    problems = [p for p in (probe_problem(kind, got[kind]) for kind in PROBES if kind in got) if p]
    parts = ", ".join(f"{kind} HTTP {got[kind]}" if kind in got else f"{kind} not probed (no pull request yet)"
                      for kind in PROBES)
    return (f"{repo}: write probe: {parts}: {'refused' if problems else 'permitted'}",
            problems, "comment" not in got)


def commit_pulls(repo, commit):
    """The pull requests a commit on main belongs to. GitHub links a merge
    commit to its pull request a few seconds after the merge, so a commit this
    very run made can come back with none (issue #382). Then fall back to the
    pull request the squash subject names, and accept it only if that pull
    request's merge commit is this commit. A marked commit that names no pull
    request, or names someone else's, is still returned with none."""
    pulls = api(f"repos/{OWNER}/{repo}/commits/{commit['sha']}/pulls")
    if pulls:
        return pulls
    number = subject_pr_number(commit["commit"]["message"])
    if number is None:
        return []
    try:
        pr = api(f"repos/{OWNER}/{repo}/pulls/{number}")
    except ApiError:
        return []
    return [pr] if is_merge_commit_of(pr, commit["sha"]) else []


def audit(repo, since):
    """Trailer-marked merges on main whose PR Dependabot did not author."""
    commits = api(f"repos/{OWNER}/{repo}/commits?sha=main&since={since}&per_page=100", paginate=True)
    marked = [(c, commit_pulls(repo, c)) for c in commits if has_trailer(c["commit"]["message"])]
    return audit_findings(repo, marked)


# ------------------------------------------------------------------ the sweep

def sweep_repo(repo, mode, run_url, log):
    prs = [p for p in api(f"repos/{OWNER}/{repo}/pulls?state=open&per_page=100", paginate=True)
           if p["user"]["login"] == DEPENDABOT]
    merged = False
    for pr in sorted(prs, key=lambda p: p["number"]):
        n = pr["number"]
        commits = api(f"repos/{OWNER}/{repo}/pulls/{n}/commits?per_page=100", paginate=True)
        files = api(f"repos/{OWNER}/{repo}/pulls/{n}/files?per_page=100", paginate=True)
        problem = pr_problem(pr, commits, files, repo)
        if problem:
            log(repo, n, "skip", problem)
            continue
        head = pr["head"]["sha"]
        state, live_head = merge_state(repo, n)
        if live_head != head:
            log(repo, n, "skip", "head moved while evaluating")
            continue
        head_date = commits[-1]["commit"]["committer"]["date"]
        if state == "BEHIND":
            if commented_since(pr_comments(repo, n), token_login(), head_date,
                               lambda b: b.strip() == "@dependabot rebase"):
                log(repo, n, "wait", "behind main; rebase already requested")
            elif mode == "merge":
                gh("pr", "comment", str(n), "-R", f"{OWNER}/{repo}", "--body", "@dependabot rebase")
                log(repo, n, "rebase", "behind main; asked Dependabot to rebase")
            else:
                log(repo, n, "rebase", "behind main; would ask Dependabot to rebase")
            continue
        if state != "CLEAN":
            log(repo, n, "skip", f"mergeStateStatus {state}")
            continue
        if merged:
            log(repo, n, "wait", "eligible; one merge per repo per run")
            continue
        if mode != "merge":
            log(repo, n, "merge", f"eligible at {head[:7]}; dry run, not merged")
            merged = True
            continue
        # Once per head: a merge GitHub refuses is retried next run without
        # posting the comment again.
        if not commented_since(pr_comments(repo, n), token_login(), head_date,
                               lambda b: f"Evaluated head `{head}`" in b):
            gh("pr", "comment", str(n), "-R", f"{OWNER}/{repo}", "--body", merge_comment(head, run_url))
        body = merge_body(commits[-1]["commit"]["message"], run_url)
        try:
            gh("pr", "merge", str(n), "-R", f"{OWNER}/{repo}", "--squash",
               "--match-head-commit", head, "--body", body)
        except ApiError as exc:
            log(repo, n, "failed", f"merge refused: {exc}")
            continue
        log(repo, n, "merge", f"merged at {head[:7]}")
        merged = True


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    ap.add_argument("--mode", choices=["dry-run", "merge"], default="dry-run")
    ap.add_argument("--run-url", default="(local run)")
    args = ap.parse_args()

    with open(os.path.join(ROOT, "fleet-ops", "repos.json")) as fh:
        repos = sorted(json.load(fh)["repos"])

    rows, errors = [], []

    def log(repo, n, action, reason):
        rows.append((repo, n, action, reason))
        print(f"{repo}#{n}: {action}: {reason}")

    # A dry run probes write access; merge mode does not, because its real
    # comments and merges are the test.
    probing, probed = args.mode == "dry-run", []
    if probing:
        try:
            control = probe_control()
        except ApiError as exc:
            control = None
            errors.append(f"write probe: control: {exc}")
        if control:
            print("write probe: control (no write access): "
                  + ", ".join(f"{kind} HTTP {status}" for kind, status in sorted(control.items())))
            bad = control_problem(control)
            if bad:
                errors.append(f"write probe: {bad}")
                probing = False
            elif set(control) != set(PROBES):
                # In Actions the control must cover every probe, or a probe runs unchecked.
                errors.append("write probe: the control covered " + ", ".join(sorted(control))
                              + " only; the control repository has no pull request to aim the comment probe at")
        elif control is not None:
            print("write probe: no control (SWEEPER_CONTROL_TOKEN not set; a local run)")

    since = (datetime.now(timezone.utc) - timedelta(days=AUDIT_DAYS)).strftime("%Y-%m-%dT%H:%M:%SZ")
    for repo in repos:
        try:
            if probing:
                line, problems, partial = probe_repo(repo)
                print(line)
                probed.append((repo, not problems, partial))
                errors.extend(f"{repo}: write probe: {p}" for p in problems)
            sweep_repo(repo, args.mode, args.run_url, log)
            for bad in audit(repo, since):
                errors.append(f"audit: trailer-marked merge not authored by Dependabot: {bad}")
        except ApiError as exc:
            errors.append(f"{repo}: {exc}")
        except Exception as exc:                              # noqa: BLE001
            # An API shape this script doesn't expect is a failure for this repo,
            # not a reason to skip the other repos, the audit and the summary.
            errors.append(f"{repo}: unexpected {type(exc).__name__}: {exc}")

    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a") as fh:
            fh.write(f"## Dependabot sweep ({args.mode})\n\n")
            if rows:
                fh.write("| PR | Action | Reason |\n|---|---|---|\n")
                for repo, n, action, reason in rows:
                    fh.write(f"| [{repo}#{n}](https://github.com/{OWNER}/{repo}/pull/{n}) | {action} | {reason} |\n")
            else:
                fh.write("No open Dependabot PRs.\n")
            if probed:
                ok = sum(1 for _, fine, partial in probed if fine and not partial)
                fh.write(f"\nWrite probe: the token may comment and merge in {ok} of {len(probed)} repositories.\n")
                half = [repo for repo, fine, partial in probed if fine and partial]
                if half:
                    fh.write(f"Contents write only was probed in {', '.join(half)}: no pull request there "
                             f"yet to aim the comment probe at.\n")
            for e in errors:
                fh.write(f"\n**Error:** {e}\n")
    for e in errors:
        print(f"::error::{e}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

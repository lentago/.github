#!/usr/bin/env python3
"""Repo validator for lentago/.github — the check that gates PRs here.

This repo carries no application code, so "does it build" is meaningless. What it
*does* carry is operator tooling the rest of the fleet depends on, plus the public
org landing page. Those have real failure modes, and this asserts against them:

  configs   fleet-ops/*.json parse and hold the shape the terraform module and
            fleet-apply.sh's read-only check expect. A malformed
            required-checks.json fails the terraform plan for every repo at
            once; a malformed repos.json is a repository.
  fleet     the three fleet-ops manifests and brand/fleet.json agree on which
            repos exist. Each is edited separately, and a repo present in one
            but missing from another fails quietly somewhere else later.
  brand     brand/generated/ is reproducible from brand/fleet.json — the banners
            get copied verbatim into 15 repos, so a hand-edit forks the identity.
  census    metrics/generate-fleet-reports.py imports, and its data/code classifier
            still routes known paths correctly (regression cover for #59, where a
            JSON-only carve-out counted 15,595 lines of CSV exports as source).
  budget    the site error-budget section counts burn stretches correctly, sends
            the PromQL pinned below (a copy of drosera's SLO board and burn rules:
            CI does not read drosera, so this catches a change to the generator,
            not a change upstream), and degrades to one "Unavailable" line, never
            an exception, on a missing token, a failed query or a response in any
            shape it doesn't read.
  sweeper   fleet-ops/dependabot-sweeper.py's gate (ADR-0016) still decides known
            cases right: it reads Dependabot's updated-dependencies block, refuses
            majors, 0.x minors, missing or unreadable metadata, foreign authors,
            unverified commits, other-repo heads and the sweeper's own files, and
            passes a green patch/minor group. A wrong "pass" here is a merge. Its
            audit matches the trailer only where the sweeper writes it, never a
            quoted copy, and flags a marked merge that Dependabot didn't author.
            Its dry-run write probe reads a refused request as permission and a
            permission refusal as a failure, and never passes on a status it
            does not know or on a control that was not refused.
  reports   the weekly reports render issues and epics as documented, on fixed data:
            every open issue carries its type and opened date, an issue with no
            type is counted as untyped, each epic's work items (dated
            sub-issues, and in the epics report its checklist) sit in a collapsible
            list that is closed again, checklist text is made safe to print, the
            fleet report prints no checklist text, an epic's last activity comes from
            merged work and sub-issue movement and never from an edit to the issue,
            and a search that fills its cap stops the run instead of publishing a
            short listing.
  renewals  the renewal calendar's filing step (.github/workflows/renewal-calendar.yml)
            files nothing when its open-issue listing fails or fills its limit,
            and otherwise files only the reminders whose marker is not already in
            an open issue (#399). The step's own script runs against a stub gh.
  register  fleet-reports/incidents.md is reproducible from fleet-reports/incidents/.
            It is generated, not hand-authored; a hand-edit here is a change that the
            next weekly refresh silently reverts.

Relative markdown links are NOT checked here. That check lived in this file as
`check_relative_links` until #66; it was promoted into the shared reusable
lentago/shared-workflows/.github/workflows/docs-check.yml (shared-workflows#28) and
this repo now calls it like the rest of the fleet, via .github/workflows/docs-check.yml.
Keeping a second copy here would have meant two implementations of one check drifting
apart, with this repo gated by the staler one. What remains above is the set that is
genuinely specific to this repo and does not generalise.

Run it locally exactly as CI does:  python3 ci/validate.py
Exit status is 0 only when every check passes; failures are listed, not raised, so
one run reports everything wrong rather than the first thing wrong.
"""
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAILURES = []
CHECKS_RUN = []


def fail(check, msg):
    FAILURES.append(f"{check}: {msg}")


def tracked(*patterns):
    """git-tracked files matching pathspecs — untracked scratch never enters CI."""
    out = subprocess.run(["git", "-C", ROOT, "ls-files", *patterns],
                         capture_output=True, text=True, check=True)
    return [p for p in out.stdout.splitlines() if p.strip()]


# ------------------------------------------------------------------ configs
def check_fleet_ops_configs():
    """fleet-ops JSON must parse and match what terraform/ and fleet-apply.sh consume."""
    for rel in tracked("fleet-ops/*.json"):
        path = os.path.join(ROOT, rel)
        try:
            with open(path, encoding="utf-8") as fh:
                doc = json.load(fh)
        except json.JSONDecodeError as exc:
            fail("configs", f"{rel} is not valid JSON — {exc}")
            continue

        base = os.path.basename(rel)

        if base == "labels.json":
            check_label_palette(rel, doc)
            continue

        if base == "repos.json":
            check_repos_manifest(rel, doc)
            continue

        if base != "required-checks.json":
            continue

        checks = doc.get("checks")
        if not isinstance(checks, dict):
            fail("configs", f"{rel} has no top-level 'checks' object")
            continue
        if not checks:
            fail("configs", f"{rel} maps no repos — terraform/ "
                            "would silently enforce nothing")
        for repo, contexts in sorted(checks.items()):
            if not isinstance(contexts, list) or not contexts:
                fail("configs", f"{rel}: '{repo}' must map to a non-empty array")
                continue
            for ctx in contexts:
                if not isinstance(ctx, str) or not ctx.strip():
                    fail("configs", f"{rel}: '{repo}' has a non-string/empty context")
            if len(set(contexts)) != len(contexts):
                fail("configs", f"{rel}: '{repo}' lists a duplicate context")

        # `sources`: context -> the GitHub App integration ID it must come from
        # (terraform/rulesets.tf, fleet-apply.sh). A source for a context no repo
        # requires is a typo or a leftover, and would silently do nothing.
        sources = doc.get("sources", {})
        if not isinstance(sources, dict):
            fail("configs", f"{rel}: 'sources' must be an object")
            continue
        required = {c for cs in checks.values() if isinstance(cs, list) for c in cs}
        for ctx, app_id in sorted(sources.items()):
            if not isinstance(app_id, int) or isinstance(app_id, bool) or app_id <= 0:
                fail("configs", f"{rel}: source for '{ctx}' must be a positive integer "
                                "integration ID")
            if ctx not in required:
                fail("configs", f"{rel}: 'sources' names '{ctx}', which no repo requires")


HEX6 = re.compile(r"^[0-9a-fA-F]{6}$")
LABEL_KEYS = {"name", "color", "description", "repos"}


def check_label_palette(rel, doc):
    """labels.json drives terraform/labels.tf across every repo in one apply.

    The GitHub API rejects a bad hex partway through the apply, leaving the fleet
    half-recolored — cheaper to catch here than to unpick afterwards.
    """
    labels = doc.get("labels")
    if not isinstance(labels, list) or not labels:
        fail("configs", f"{rel} has no non-empty top-level 'labels' array")
        return

    seen = set()
    for i, label in enumerate(labels):
        where = f"{rel}[{i}]"
        if not isinstance(label, dict):
            fail("configs", f"{where} is not an object")
            continue

        name = label.get("name")
        if not isinstance(name, str) or not name.strip():
            fail("configs", f"{where} has no usable 'name'")
        elif name in seen:
            fail("configs", f"{where}: duplicate label '{name}' — the second edit wins silently")
        else:
            seen.add(name)

        color = label.get("color")
        if not isinstance(color, str) or not HEX6.match(color):
            fail("configs", f"{where} ('{name}'): color must be 6 hex digits without '#', got {color!r}")

        if not isinstance(label.get("description"), str):
            fail("configs", f"{where} ('{name}') has no string 'description'")

        # An unknown key is most likely a misspelt 'repos', and terraform reads a
        # label without 'repos' as fleet-wide: a typo would put a scoped override
        # label on every repo in one apply.
        for key in sorted(set(label) - LABEL_KEYS):
            fail("configs", f"{where} ('{name}'): unknown key '{key}' — "
                            f"allowed: {', '.join(sorted(LABEL_KEYS))}")

        if "repos" in label:
            scope = label["repos"]
            if (not isinstance(scope, list) or not scope
                    or not all(isinstance(r, str) and r for r in scope)):
                fail("configs", f"{where} ('{name}'): 'repos' must be a non-empty array of "
                                "repo names — omit it for a fleet-wide label")
            elif len(set(scope)) != len(scope):
                fail("configs", f"{where} ('{name}'): 'repos' lists a repo twice")


SPINE_TOPICS = {"lentago", "claude"}
VISIBILITIES = {"public", "private"}
REPO_KEYS = {"description", "homepage", "visibility", "template", "template_source",
             "features", "suggest_branch_update", "topics", "model_labels"}
FEATURE_KEYS = {"issues", "projects", "wiki", "discussions"}


def check_repos_manifest(rel, doc):
    """repos.json is the input to `github_repository` — a typo here is a repo.

    Terraform will happily act on a malformed-but-parseable manifest: a repo
    silently renamed by an edited key plans as a create (the old one is held by
    prevent_destroy), and a mistyped visibility flips a repo public. Shape is
    asserted here rather than discovered in a plan.
    """
    repos = doc.get("repos")
    if not isinstance(repos, dict) or not repos:
        fail("configs", f"{rel} has no non-empty top-level 'repos' object")
        return

    for name, repo in sorted(repos.items()):
        where = f"{rel}['{name}']"
        if not isinstance(repo, dict):
            fail("configs", f"{where} is not an object")
            continue

        extra = set(repo) - REPO_KEYS
        missing = REPO_KEYS - set(repo)
        if extra:
            fail("configs", f"{where} has unknown key(s): {sorted(extra)}")
        if missing:
            fail("configs", f"{where} is missing key(s): {sorted(missing)}")
            continue

        if not isinstance(repo["description"], str) or not repo["description"].strip():
            fail("configs", f"{where} needs a non-empty 'description'")
        if repo["homepage"] is not None and not isinstance(repo["homepage"], str):
            fail("configs", f"{where}: 'homepage' must be a string or null")
        if repo["visibility"] not in VISIBILITIES:
            fail("configs", f"{where}: 'visibility' must be one of {sorted(VISIBILITIES)}, "
                            f"got {repo['visibility']!r}")
        for key in ("template", "suggest_branch_update"):
            if not isinstance(repo[key], bool):
                fail("configs", f"{where}: '{key}' must be a boolean")

        src = repo["template_source"]
        if src is not None:
            if not isinstance(src, dict) or set(src) != {"owner", "repository"} \
                    or not all(isinstance(v, str) and v.strip() for v in src.values()):
                fail("configs", f"{where}: 'template_source' must be null or "
                                "{owner, repository} of non-empty strings")

        features = repo["features"]
        if not isinstance(features, dict) or set(features) != FEATURE_KEYS \
                or not all(isinstance(v, bool) for v in features.values()):
            fail("configs", f"{where}: 'features' must be exactly "
                            f"{sorted(FEATURE_KEYS)} of booleans")

        topics = repo["topics"]
        if not isinstance(topics, list) or not all(isinstance(t, str) and t.strip() for t in topics):
            fail("configs", f"{where}: 'topics' must be an array of non-empty strings")
        else:
            if len(set(topics)) != len(topics):
                fail("configs", f"{where}: 'topics' lists a duplicate")
            # The spine is added by terraform/locals.tf. Listing it here reads as
            # if a repo could opt out of it, which it cannot.
            if SPINE_TOPICS & set(topics):
                fail("configs", f"{where}: 'topics' must not repeat the "
                                f"{sorted(SPINE_TOPICS)} spine — terraform adds it")

        if not isinstance(repo["model_labels"], list):
            fail("configs", f"{where}: 'model_labels' must be an array")


# ------------------------------------------------------------------- fleet
def check_fleet_coverage():
    """The three fleet-ops manifests plus brand/fleet.json must agree on membership.

    Each is edited on its own, and a repo present in one but absent from another
    fails quietly in a different place every time: no required checks means
    `gh pr merge --auto` cannot arm (lentago/.github#27), a stale required-checks
    key means terraform renders a ruleset for a repo that no longer exists, and a
    missing brand entry means a repo with no banner. Cheaper to assert once.
    """
    def load(path, key):
        try:
            with open(os.path.join(ROOT, path), encoding="utf-8") as fh:
                return json.load(fh).get(key) or {}
        except (OSError, json.JSONDecodeError):
            fail("fleet", f"{path} is unreadable — cannot cross-check fleet membership")
            return None

    repos = load("fleet-ops/repos.json", "repos")
    checks = load("fleet-ops/required-checks.json", "checks")
    labels = load("fleet-ops/labels.json", "labels")
    if repos is None or checks is None or labels is None:
        return

    try:
        with open(os.path.join(ROOT, "brand/fleet.json"), encoding="utf-8") as fh:
            brand = {k for k in json.load(fh) if not k.startswith("_")}
    except (OSError, json.JSONDecodeError):
        fail("fleet", "brand/fleet.json is unreadable — cannot cross-check fleet membership")
        return

    public = {n for n, r in repos.items() if isinstance(r, dict) and r.get("visibility") == "public"}
    private = set(repos) - public

    for name in sorted(public - set(checks)):
        fail("fleet", f"'{name}' is public in repos.json but has no required-checks.json "
                      "entry — its ruleset would require nothing and auto-merge could not arm")
    for name in sorted(set(checks) - set(repos)):
        fail("fleet", f"required-checks.json maps '{name}', which is not in repos.json")
    for name in sorted(private & set(checks)):
        fail("fleet", f"'{name}' is private, so it gets no ruleset (rulesets need GitHub Pro), "
                      "but required-checks.json maps it — the contexts would never be applied")
    for name in sorted(brand - set(repos)):
        fail("fleet", f"brand/fleet.json carries '{name}', which is not in repos.json")
    for name in sorted(public - brand):
        fail("fleet", f"'{name}' is public in repos.json but has no brand/fleet.json entry "
                      "— it would ship without a README banner")

    # model_labels names a model:* label that labels.json must actually define.
    tiers = {lb["name"].split(":", 1)[1] for lb in labels
             if isinstance(lb, dict) and isinstance(lb.get("name"), str)
             and lb["name"].startswith("model:")}
    for name, repo in sorted(repos.items()):
        if not isinstance(repo, dict):
            continue
        for tier in repo.get("model_labels") or []:
            if tier not in tiers:
                fail("fleet", f"repos.json['{name}'] routes model tier '{tier}', but "
                              f"labels.json defines no 'model:{tier}' label")

    # A scoped label's 'repos' must name repos that exist: terraform would
    # otherwise drop the stray name without a word and the label would be
    # missing exactly where its guard expects it.
    for lb in labels:
        if not isinstance(lb, dict) or not isinstance(lb.get("repos"), list):
            continue
        for name in sorted({r for r in lb["repos"] if isinstance(r, str)} - set(repos)):
            fail("fleet", f"labels.json scopes '{lb.get('name')}' to '{name}', "
                          "which is not in repos.json")


# ------------------------------------------------------------------- brand
def check_brand_assets():
    """brand/generated/ must be reproducible from brand/fleet.json.

    The banners carry a 'generated — do not hand-edit' header and get copied
    verbatim into 15 repos, so a hand-tweak here silently forks the fleet's
    identity from its source. Regenerate into a temp tree and diff. og.png and
    the Roku poster PNGs are skipped: rasterizing needs Chrome, which CI has no
    reason to carry. The poster's source page is checked, since its PNGs are
    copied verbatim into the channel repo the same way the banners are.
    """
    brand = os.path.join(ROOT, "brand")
    fleet_path = os.path.join(brand, "fleet.json")
    if not os.path.exists(fleet_path):
        fail("brand", "brand/fleet.json is missing")
        return

    try:
        with open(fleet_path, encoding="utf-8") as fh:
            fleet = {k: v for k, v in json.load(fh).items() if not k.startswith("_")}
    except json.JSONDecodeError as exc:
        fail("brand", f"brand/fleet.json is not valid JSON — {exc}")
        return

    if not fleet:
        fail("brand", "brand/fleet.json describes no repos")
        return

    before = len(FAILURES)
    for repo, cfg in sorted(fleet.items()):
        for key in ("mark", "kind", "tagline", "prompt", "badges"):
            if key not in cfg:
                fail("brand", f"brand/fleet.json: '{repo}' is missing '{key}'")
        mark = cfg.get("mark")
        if mark and not os.path.exists(os.path.join(brand, "marks", f"{mark}-mark-square.svg")):
            fail("brand", f"brand/fleet.json: '{repo}' points at unknown mark '{mark}'")

    # generate.py exits the process on a bad mark and raises on a missing key,
    # either of which would kill this run before the failures above are printed.
    # Report the config problems instead of regenerating on top of them.
    if len(FAILURES) > before:
        return

    sys.path.insert(0, brand)
    try:
        import generate  # noqa: PLC0415 — deliberately late, brand/ isn't a package
    except Exception as exc:  # pragma: no cover - import shape varies by breakage
        fail("brand", f"brand/generate.py does not import — {exc}")
        return
    finally:
        sys.path.pop(0)

    stale, orphaned = [], []
    for repo, cfg in sorted(fleet.items()):
        outputs = [("banner.svg", generate.banner),
                   ("readme.md", generate.readme_block)]
        if cfg.get("roku"):
            outputs.append(("roku-poster.html", generate.roku_poster_html))
        else:
            # generate.py never deletes, so a poster left after the key is
            # dropped would still read as current output.
            for leftover in ("roku-poster.html", "roku-poster-fhd.png", "roku-poster-hd.png"):
                if os.path.exists(os.path.join(brand, "generated", repo, leftover)):
                    orphaned.append(f"{repo}/{leftover}")
        for filename, produce in outputs:
            path = os.path.join(brand, "generated", repo, filename)
            if not os.path.exists(path):
                stale.append(f"{repo}/{filename} (missing)")
                continue
            with open(path, encoding="utf-8") as fh:
                if fh.read() != produce(repo, cfg):
                    stale.append(f"{repo}/{filename}")

    if stale:
        fail("brand", "brand/generated is stale or hand-edited: "
                      + ", ".join(stale) + " — run `python3 brand/generate.py`")
    if orphaned:
        fail("brand", "brand/generated has Roku posters for repos without \"roku\": true: "
                      + ", ".join(orphaned) + " — delete them")


# ------------------------------------------------------------------ census
# Each case is (repo, path, expected_is_data). The negatives matter more than the
# positives: they pin the carve-outs that must NOT widen — drosera's dashboards are
# Terraform-enforced dashboards-as-code, and homeassistant-config's root
# automations.yaml is real config, not the context/ snapshot dir.
CLASSIFIER_CASES = [
    ("homeassistant-config", "./context/devices.json", True),
    ("homeassistant-config", "context/README.md", False),
    ("homeassistant-config", "scripts/foo.py", False),
    ("homeassistant-config", "packages/foo.csv", False),
    ("homeassistant-config", "context/entities.json", True),
    ("homeassistant-config", "context/automations-ui.yaml", True),
    ("homeassistant-config", "automations.yaml", False),
    ("drosera", "dashboards/fleet.json", False),
    ("reference-checker", "reports/run.html", True),
    ("solidago", "terraform/main.tf", False),
]

# is_generated() is path- and repo-aware, not basename-only: brand/generated/ holds
# committed machine output that CI asserts is reproducible from brand/fleet.json, so
# counting it as authored source would inflate the census. Negatives guard the blast
# radius — the rule must not swallow the generator itself or same-format source elsewhere.
GENERATED_CASES = [
    (".github", "brand/generated/betula/og.html", True),
    (".github", "./brand/generated/.github/og.html", True),
    (".github", "brand/generate.py", False),
    (".github", "brand/fleet.json", False),
    ("site-lentago-dev", "public/index.html", False),
    ("drosera", "package-lock.json", True),
    ("brasenia", "docs/diagram.svg", True),
]

MD_CASES = [
    ("kalmia", "CLAUDE.md", "instructions"),
    ("drosera", "docs/adr/0001-metrics-only.md", "documentation"),
    ("site-icecreamtofightwith-com", "recipes/foo.md", "content"),
    ("kalmia", "CONTRIBUTING.md", "community"),
    (".github", "fleet-reports/fleet-report.md", "content"),
]


def load_generator():
    path = os.path.join(ROOT, "metrics", "generate-fleet-reports.py")
    spec = importlib.util.spec_from_file_location("fleet_report_gen", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def check_census_classifier():
    try:
        gen = load_generator()
    except Exception as exc:                                  # noqa: BLE001
        fail("census", f"metrics/generate-fleet-reports.py failed to import — {exc}")
        return

    for repo, path, want in CLASSIFIER_CASES:
        got = gen.is_data(repo, path)
        if got != want:
            fail("census", f"is_data({repo!r}, {path!r}) returned {got}, expected {want}")

    for repo, path, want in GENERATED_CASES:
        got = gen.is_generated(repo, path)
        if got != want:
            fail("census", f"is_generated({repo!r}, {path!r}) returned {got}, expected {want}")

    for repo, path, want in MD_CASES:
        got = gen.classify_md(repo, path)
        if got != want:
            fail("census", f"classify_md({repo!r}, {path!r}) returned {got!r}, expected {want!r}")


# ------------------------------------------------------------------ budget
# A copy of lentago/drosera dashboards/sites-slo-error-budget.json (stat panels) and
# terraform/alerts.tf (burn rules), for lentago.dev. CI does not read drosera, so this
# pins the generator to the copy and cannot see drosera drift. If drosera changes them,
# update the generator and these together — the report must show the board's numbers.
BUDGET_EXPRS = {
    "attainment": 'avg_over_time(probe_success{job="integrations/blackbox/lentago.dev"}[30d])',
    "remaining": '1 - (1 - avg_over_time(probe_success{job="integrations/blackbox/lentago.dev"}[30d])) / 0.001',
    "minutes": '(0.001 - (1 - avg_over_time(probe_success{job="integrations/blackbox/lentago.dev"}[30d]))) * 43200',
}
BURN_1H = '(1 - avg_over_time(probe_success{job="integrations/blackbox/lentago.dev"}[1h])) / 0.001'

# (long points, short points, threshold, step, expected (episodes, last ts)).
# The second case is the one that matters: the long window alone is hot for a
# stretch, but only steps where the short window agrees count, and a gap splits
# them into two episodes.
BURN_CASES = [
    ([(0, 0.0), (300, 0.0)], [(0, 0.0), (300, 0.0)], 14.4, 300, (0, None)),
    ([(0, 20), (300, 20), (600, 20), (900, 20), (1200, 20)],
     [(0, 20), (300, 1), (600, 20), (900, 20), (1200, 1)], 14.4, 300, (2, 900)),
    ([(0, 14.4)], [(0, 99)], 14.4, 300, (0, None)),       # gt, not ge — as the rules
]


def check_error_budget_section():
    try:
        gen = load_generator()
    except Exception as exc:                                  # noqa: BLE001
        fail("budget", f"metrics/generate-fleet-reports.py failed to import — {exc}")
        return

    if gen.slo_exprs("lentago.dev") != BUDGET_EXPRS:
        fail("budget", "slo_exprs() no longer matches the pinned copy of drosera's SLO-board PromQL")
    if gen.burn_expr("lentago.dev", "1h") != BURN_1H:
        fail("budget", "burn_expr() no longer matches the pinned copy of drosera's burn-rule PromQL")

    for long_pts, short_pts, thr, step, want in BURN_CASES:
        got = gen.burn_episodes(long_pts, short_pts, thr, step)
        if got != want:
            fail("budget", f"burn_episodes(…, {thr}, {step}) returned {got}, expected {want}")

    check_error_budget_degrades(gen)


# Fake Grafana responses for the degrade cases. Each entry is (label, token, responder);
# the responder takes (endpoint, call number) and returns a JSON-able body, raw bytes,
# or an exception instance to raise from urlopen. Every case must come back as
# (None, reason) and render one "Unavailable" line: a missing secret, a failed query or
# an unexpected shape must never fail the weekly run.
def _ok_instant(endpoint, n):
    if endpoint == "query":
        return {"status": "success", "data": {"result": [{"metric": {}, "value": [0, "0.9995"]}]}}
    return {"status": "success", "data": {"result": [{"metric": {}, "values": [[0, "0"], [300, "0"]]}]}}


def _http_error(code):
    import urllib.error
    return urllib.error.HTTPError("https://example.invalid", code, "error", {}, None)


def _url_error():
    import urllib.error
    return urllib.error.URLError("unreachable")


def _instant(result):
    return lambda endpoint, n: ({"status": "success", "data": {"result": result}}
                                if endpoint == "query" else _ok_instant(endpoint, n))


def _range(values):
    return lambda endpoint, n: (_ok_instant(endpoint, n) if endpoint == "query" else
                                {"status": "success", "data": {"result": [{"metric": {}, "values": values}]}})


def _incomplete(endpoint, n):
    # attainment answers, remaining and minutes come back empty for the first site
    if endpoint == "query" and n in (1, 2):
        return {"status": "success", "data": {"result": []}}
    return _ok_instant(endpoint, n)


DEGRADE_CASES = [
    ("token unset", None, None),
    ("token empty (secret unset in Actions)", "", None),
    ("token whitespace", "  \n", None),
    ("HTTP 401", "t", lambda e, n: _http_error(401)),
    ("host unreachable", "t", lambda e, n: _url_error()),
    ("body not JSON", "t", lambda e, n: b"<html>gateway</html>"),
    ("status error", "t", lambda e, n: {"status": "error", "errorType": "bad_data"}),
    ("body a JSON list", "t", lambda e, n: []),
    ("no data field", "t", lambda e, n: {"status": "success"}),
    ("result not a list", "t", lambda e, n: {"status": "success", "data": {"result": "x"}}),
    ("result null", "t", lambda e, n: {"status": "success", "data": {"result": None}}),
    ("sample without value", "t", _instant([{"metric": {}}])),
    ("sample value not numeric", "t", _instant([{"metric": {}, "value": [0, "abc"]}])),
    ("sample value NaN", "t", _instant([{"metric": {}, "value": [0, "NaN"]}])),
    ("sample value +Inf", "t", _instant([{"metric": {}, "value": [0, "+Inf"]}])),
    ("stat results incomplete", "t", _incomplete),
    ("range series without values", "t", lambda e, n: (_ok_instant(e, n) if e == "query" else
                                                       {"status": "success", "data": {"result": [{"metric": {}}]}})),
    ("range point malformed", "t", _range([[0]])),
    ("range timestamp out of range", "t", _range([["1e20", "99"]])),
]


def _run_budgets(gen, token, responder):
    import io
    import urllib.request
    calls = {"n": 0}

    def fake_urlopen(req, timeout=None):
        endpoint = req.full_url.split("/api/v1/", 1)[1].split("?", 1)[0]
        out = responder(endpoint, calls["n"])
        calls["n"] += 1
        if isinstance(out, BaseException):
            raise out
        return io.BytesIO(out if isinstance(out, bytes) else json.dumps(out).encode())

    saved_env = os.environ.pop(gen.GRAFANA_TOKEN_ENV, None)
    saved_urlopen = urllib.request.urlopen
    if token is not None:
        os.environ[gen.GRAFANA_TOKEN_ENV] = token
    urllib.request.urlopen = fake_urlopen if responder else saved_urlopen
    try:
        return gen.collect_error_budgets(datetime.now(timezone.utc))
    finally:
        urllib.request.urlopen = saved_urlopen
        os.environ.pop(gen.GRAFANA_TOKEN_ENV, None)
        if saved_env is not None:
            os.environ[gen.GRAFANA_TOKEN_ENV] = saved_env


def check_error_budget_degrades(gen):
    # The fake must be able to produce a table, or every degrade below proves nothing.
    try:
        rows, reason = _run_budgets(gen, "t", _ok_instant)
    except Exception as exc:                                  # noqa: BLE001
        fail("budget", f"well-formed fake responses raised {type(exc).__name__}: {exc}")
        return
    if rows is None or len(rows) != len(gen.SLO_SITES):
        fail("budget", f"well-formed fake responses did not produce a table: {(rows, reason)!r}")
        return
    if not any(ln.startswith("| lentago.dev |") for ln in gen.error_budget_section(rows, reason)):
        fail("budget", "well-formed fake responses rendered no lentago.dev row")

    for label, token, responder in DEGRADE_CASES:
        try:
            rows, reason = _run_budgets(gen, token, responder)
            body = [ln for ln in gen.error_budget_section(rows, reason)
                    if ln and not ln.startswith("## ")]
        except Exception as exc:                              # noqa: BLE001
            fail("budget", f"{label}: raised {type(exc).__name__} instead of degrading")
            continue
        if rows is not None or not reason:
            fail("budget", f"{label}: expected (None, reason), got {(rows, reason)!r}")
        elif len(body) != 1 or not body[0].startswith("_Unavailable this run:"):
            fail("budget", f"{label}: expected one 'Unavailable this run' line, got {body!r}")
        elif token is not None and token.strip() and "not configured" in reason:
            fail("budget", f"{label}: a set token was reported as not configured")


# ------------------------------------------------------------------ sweeper
def _dep_msg(*entries, terminator="..."):
    body = ["build(deps): bump things", "", "Bumps things.", "", "---", "updated-dependencies:"]
    for e in entries:
        first = True
        for k, v in e.items():
            body.append(("- " if first else "  ") + f"{k}: {v}")
            first = False
    if terminator:
        body.append(terminator)
    body += ["", "Signed-off-by: dependabot[bot] <support@github.com>"]
    return "\n".join(body)


def _dep(name, kind, version="1.2.3"):
    e = {"dependency-name": name}
    if version is not None:
        e["dependency-version"] = version
    e["dependency-type"] = "direct:production"
    if kind is not None:
        e["update-type"] = f"version-update:semver-{kind}"
    return e


def _pr(author="dependabot[bot]", head_repo="lentago/x", base="main", draft=False, sha="a" * 40):
    return {"user": {"login": author}, "draft": draft, "number": 1,
            "head": {"repo": {"full_name": head_repo}, "sha": sha},
            "base": {"ref": base, "repo": {"full_name": "lentago/x", "default_branch": "main"}}}


def _commit(msg, author="dependabot[bot]", verified=True, sha="a" * 40):
    return {"sha": sha, "author": {"login": author},
            "commit": {"message": msg, "verification": {"verified": verified}}}


_GREEN = _dep_msg(_dep("actions/checkout", "patch", "7.0.2"), _dep("lentago/sw/x.yml", "minor", "1.6.0"))

# (label, pr, commits, files, repo, passes?)
SWEEPER_CASES = [
    ("green patch+minor group", _pr(), [_commit(_GREEN)], [{"filename": ".github/workflows/ci.yml"}], "x", True),
    ("a major in the group", _pr(), [_commit(_dep_msg(_dep("a", "patch"), _dep("b", "major", "2.0.0")))], [], "x", False),
    ("0.x minor", _pr(), [_commit(_dep_msg(_dep("a", "minor", "0.4.0")))], [], "x", False),
    ("0.x patch", _pr(), [_commit(_dep_msg(_dep("a", "patch", "0.4.1")))], [], "x", True),
    ("v-prefixed 1.x minor", _pr(), [_commit(_dep_msg(_dep("a", "minor", "v1.4.0")))], [], "x", True),
    ("minor without version", _pr(), [_commit(_dep_msg(_dep("a", "minor", None)))], [], "x", False),
    ("missing update-type", _pr(), [_commit(_dep_msg(_dep("a", None)))], [], "x", False),
    ("no metadata block", _pr(), [_commit("build(deps): bump a\n\nno block here")], [], "x", False),
    ("unterminated block", _pr(), [_commit(_dep_msg(_dep("a", "patch"), terminator=None))], [], "x", False),
    ("not Dependabot's PR", _pr(author="cpitzi"), [_commit(_GREEN)], [], "x", False),
    ("foreign commit on the PR", _pr(), [_commit(_GREEN), _commit(_GREEN, author="lentago-claude-runner[bot]")], [], "x", False),
    ("unverified commit", _pr(), [_commit(_GREEN, verified=False)], [], "x", False),
    ("head in another repo", _pr(head_repo="someone/x"), [_commit(_GREEN)], [], "x", False),
    ("base not default branch", _pr(base="release"), [_commit(_GREEN)], [], "x", False),
    ("draft", _pr(draft=True), [_commit(_GREEN)], [], "x", False),
    ("touches the sweeper workflow", _pr(), [_commit(_GREEN)],
     [{"filename": ".github/workflows/dependabot-sweeper.yml"}], ".github", False),
    ("touches the sweeper script", _pr(), [_commit(_GREEN)],
     [{"filename": "fleet-ops/dependabot-sweeper.py"}], ".github", False),
    ("same path in another repo is fine", _pr(), [_commit(_GREEN)],
     [{"filename": "fleet-ops/dependabot-sweeper.py"}], "x", True),
    ("head moved while reading", _pr(sha="b" * 40), [_commit(_GREEN)], [], "x", False),
]


def check_sweeper_gate():
    path = os.path.join(ROOT, "fleet-ops", "dependabot-sweeper.py")
    try:
        spec = importlib.util.spec_from_file_location("dependabot_sweeper", path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
    except Exception as exc:                                  # noqa: BLE001
        fail("sweeper", f"fleet-ops/dependabot-sweeper.py failed to import — {exc}")
        return
    entries = mod.parse_updated_dependencies(_GREEN)
    if not entries or [e["dependency-name"] for e in entries] != ["actions/checkout", "lentago/sw/x.yml"]:
        fail("sweeper", f"parse_updated_dependencies() misread a two-entry block: {entries!r}")
    check_sweeper_audit(mod)
    check_sweeper_probe(mod)
    for label, pr, commits, files, repo, passes in SWEEPER_CASES:
        try:
            problem = mod.pr_problem(pr, commits, files, repo)
        except Exception as exc:                              # noqa: BLE001
            fail("sweeper", f"{label}: pr_problem raised {type(exc).__name__}: {exc}")
            continue
        if passes and problem is not None:
            fail("sweeper", f"{label}: expected to pass, refused with {problem!r}")
        elif not passes and problem is None:
            fail("sweeper", f"{label}: expected a refusal, but it passed (that would be a merge)")


def check_sweeper_probe(mod):
    """The dry run's write probe (issue #376). A wrong "permitted" here tells the
    operator a token works when its first merge run will fail."""
    for kind in mod.PROBES:
        for status, permitted in [(422, True), (409, True),          # refused on the request itself
                                  (403, False), (404, False), (401, False),   # refused on permission
                                  (200, False), (201, False),        # accepted: the probe is broken
                                  (0, False), (500, False), (405, False),     # unknown: never a pass
                                  (429, False)]:                     # rate-limited: never a pass
            problem = mod.probe_problem(kind, status)
            if permitted and problem is not None:
                fail("sweeper", f"probe_problem({kind!r}, {status}): expected permitted, got {problem!r}")
            elif not permitted and problem is None:
                fail("sweeper", f"probe_problem({kind!r}, {status}): expected a problem, but it passed")
        limited = mod.probe_problem(kind, mod.RATE_LIMITED) or ""
        if "read and write" in limited:
            fail("sweeper", f"probe_problem({kind!r}) blames a permission for a rate limit: {limited!r}")
    refused = {"comment": 403, "contents": 403}
    for label, control, fine in [("both refused", refused, True),
                                 ("no control (a local run)", {}, True),
                                 ("comment validated before permission", {**refused, "comment": 422}, False),
                                 ("contents validated before permission", {**refused, "contents": 422}, False),
                                 ("control got no status", {**refused, "contents": 0}, False)]:
        problem = mod.control_problem(control)
        if fine and problem is not None:
            fail("sweeper", f"control_problem() on {label}: expected none, got {problem!r}")
        elif not fine and problem is None:
            fail("sweeper", f"control_problem() on {label}: expected a problem, but it passed")
    sent = []
    real = mod.http_status
    mod.http_status = lambda method, path, payload, token=None: sent.append((method, path, payload)) or 422
    try:
        mod.probe_statuses("x", 7)
    finally:
        mod.http_status = real
    want = [("POST", "repos/lentago/x/issues/7/comments", {"body": ""}),
            ("POST", "repos/lentago/x/git/refs", {"ref": mod.PROBE_REF, "sha": "0" * 40})]
    if sent != want:
        fail("sweeper", f"probe_statuses() sent {sent!r}; the probe must send only an empty comment "
                        f"and a branch at the null commit, which GitHub cannot perform")
    # A repo with no pull request still gets the contents probe (review of #377).
    sent.clear()
    mod.http_status = lambda method, path, payload, token=None: sent.append((method, path, payload)) or 422
    try:
        got = mod.probe_statuses("x", None)
    finally:
        mod.http_status = real
    if sent != want[1:] or set(got) != {"contents"}:
        fail("sweeper", f"probe_statuses() with no pull request sent {sent!r} and returned {got!r}; "
                        f"it must send the contents probe alone")


def check_sweeper_audit(mod):
    """The audit (ADR-0016 Decision 5) must recognise exactly what the sweeper
    writes, and nothing a person merely quotes. A miss here either hides a
    misuse or turns every run red for 30 days."""
    run = "https://github.com/lentago/.github/actions/runs/1"
    for label, msg in [("Dependabot message with Signed-off-by", _GREEN),
                       ("message with no trailer block", "build(deps): bump a\n\nBumps a.\n...")]:
        body = mod.merge_body(msg, run)
        if not mod.has_trailer("bump a (#1)\n\n" + body):
            fail("sweeper", f"merge_body() output is not seen by has_trailer() ({label}): {body[-120:]!r}")
    quoted = ("Adds the sweeper.\n\nEach merge ends with the `Merged-by-routine: dependabot-sweeper` "
              "trailer.\n\nCo-authored-by: Claude <noreply@anthropic.com>")
    middle = "Subject\n\nMerged-by-routine: dependabot-sweeper\n\nCo-authored-by: x <x@example.com>"
    for label, msg in [("trailer quoted in prose", quoted), ("trailer line outside the last paragraph", middle)]:
        if mod.has_trailer(msg):
            fail("sweeper", f"has_trailer() matched a {label}; the audit would flag a non-sweeper merge")

    dep = {"number": 1, "user": {"login": "dependabot[bot]"}}
    person = {"number": 2, "user": {"login": "cpitzi"}}
    commit = {"sha": "c" * 40}
    for label, marked, want in [("Dependabot's PR", [(commit, [dep])], 0),
                                ("someone else's PR", [(commit, [person])], 1),
                                ("no PR at all", [(commit, [])], 1),
                                ("mixed", [(commit, [dep, person])], 1)]:
        got = len(mod.audit_findings("x", marked))
        if got != want:
            fail("sweeper", f"audit_findings() on {label}: {got} findings, expected {want}")

    # The fallback for a merge commit GitHub has not linked to its PR yet (#382).
    for label, msg, want in [("squash subject", "chore(deps): Bump a (#116)", 116),
                             ("subject with trailing space", "bump a (#7) ", 7),
                             ("no number", "chore(deps): Bump a", None),
                             ("number not at the end", "Revert (#116) for now", None),
                             ("number only in the body", "bump a\n\nSee (#116)", None)]:
        got = mod.subject_pr_number(msg)
        if got != want:
            fail("sweeper", f"subject_pr_number() on {label}: got {got!r}, expected {want!r}")
    sha = "c" * 40
    merged = {"number": 1, "merged_at": "2026-11-30T05:43:10Z", "merge_commit_sha": sha}
    for label, pr, want in [("its own merge commit", merged, True),
                            ("another PR's merge commit", {**merged, "merge_commit_sha": "d" * 40}, False),
                            ("a PR that is not merged", {**merged, "merged_at": None}, False),
                            ("no PR", None, False)]:
        if mod.is_merge_commit_of(pr, sha) != want:
            fail("sweeper", f"is_merge_commit_of() on {label}: expected {want}; a wrong True here lets a "
                            f"trailer-marked commit borrow a Dependabot PR's number")

    # commit_pulls() is where the fallback is wired in (review of #383). `api` is
    # replaced for these cases, so nothing here touches the network.
    commit = {"sha": sha, "commit": {"message": "chore(deps): Bump a (#1)\n\nBumps a."}}
    linked = {**merged, "user": {"login": "dependabot[bot]"}}

    def fake_api(link, named):
        def api(path, paginate=False):
            if path.endswith(f"/commits/{sha}/pulls"):
                return link
            if path.endswith("/pulls/1"):
                if named is None:
                    raise mod.ApiError("gh: Not Found (HTTP 404)")
                return named
            raise AssertionError(f"commit_pulls() asked for {path}")
        return api

    real_api = mod.api
    try:
        for label, link, named, want in [
                ("already linked", [linked], None, [1]),
                ("not linked yet; the subject names its own PR", [], linked, [1]),
                ("not linked; the subject names another PR's merge", [], {**linked, "merge_commit_sha": "d" * 40}, []),
                ("not linked; the named PR is not merged", [], {**linked, "merged_at": None}, []),
                ("not linked; the named PR does not exist", [], None, [])]:
            mod.api = fake_api(link, named)
            got = [p["number"] for p in mod.commit_pulls("x", commit)]
            if got != want:
                fail("sweeper", f"commit_pulls() when {label}: returned {got}, expected {want}")
        mod.api = fake_api([], linked)
        if mod.commit_pulls("x", {"sha": sha, "commit": {"message": "Bump a, no number"}}):
            fail("sweeper", "commit_pulls() found a PR for an unlinked commit whose subject names none")
    finally:
        mod.api = real_api

    me, since = "cpitzi", "2026-11-18T00:00:00Z"
    rebase = lambda b: b.strip() == "@dependabot rebase"                    # noqa: E731
    for label, comments, want in [
            ("own comment after the head", [{"user": {"login": me}, "created_at": "2026-11-18T01:00:00Z",
                                             "body": "@dependabot rebase"}], True),
            ("own comment before the head", [{"user": {"login": me}, "created_at": "2026-11-17T23:00:00Z",
                                              "body": "@dependabot rebase"}], False),
            ("someone else's comment", [{"user": {"login": "other"}, "created_at": "2026-11-18T01:00:00Z",
                                         "body": "@dependabot rebase"}], False)]:
        if mod.commented_since(comments, me, since, rebase) != want:
            fail("sweeper", f"commented_since() on {label}: expected {want}")


# ------------------------------------------------------------------ register
GENERATED_LINE = re.compile(r"^\*\*Generated:\*\*")


def _strip_timestamp(text):
    return [ln for ln in text.splitlines() if not GENERATED_LINE.match(ln)]


def check_incident_register_reproducible():
    committed_path = os.path.join(ROOT, "fleet-reports", "incidents.md")
    if not os.path.exists(committed_path):
        fail("register", "fleet-reports/incidents.md is missing")
        return

    with tempfile.TemporaryDirectory() as tmp:
        os.makedirs(os.path.join(tmp, "fleet-reports"), exist_ok=True)
        # The generator reads the incident sources from --out-dir, so mirror them in.
        src = os.path.join(ROOT, "fleet-reports", "incidents")
        dst = os.path.join(tmp, "fleet-reports", "incidents")
        if os.path.isdir(src):
            os.symlink(src, dst)

        proc = subprocess.run(
            [sys.executable, os.path.join(ROOT, "metrics", "generate-fleet-reports.py"),
             "--out-dir", tmp, "--incidents-only"],
            capture_output=True, text=True)
        if proc.returncode != 0:
            fail("register", "generator --incidents-only failed — "
                             f"{proc.stderr.strip() or proc.stdout.strip()}")
            return

        regenerated_path = os.path.join(tmp, "fleet-reports", "incidents.md")
        if not os.path.exists(regenerated_path):
            fail("register", "generator --incidents-only wrote no incidents.md")
            return

        with open(committed_path, encoding="utf-8") as fh:
            committed = _strip_timestamp(fh.read())
        with open(regenerated_path, encoding="utf-8") as fh:
            regenerated = _strip_timestamp(fh.read())

    if committed != regenerated:
        fail("register",
             "fleet-reports/incidents.md does not match a regeneration from "
             "fleet-reports/incidents/ — it is generated, not hand-authored. "
             "Run: python3 metrics/generate-fleet-reports.py --out-dir . --incidents-only")


# ------------------------------------------------------------------ reports
# The two weekly reports' issue and epic rendering, on fixed data: no gh, no cloc.
# What a reader relies on is each row's opened date and each epic's work items in a
# collapsible list. A <details> block that never closes swallows the rest of the page
# on GitHub, so the tags are counted too.
CHECKLIST_BODY = """Intro paragraph with a stray [x] that is not a box.

- [x] **Cards** for the remaining controls (#553, kalmia#12, other/thing#9)
  - [x] Office paddle: `sensor.a_b` and *stars* and <b>tags</b> and [a link](https://example.org)
  - [ ] Meeting button
      - [ ] Third level
          - [ ] Too deep to show
- [ ] """ + "word " * 60 + """
* [X] Star bullet, capital X
"""


def _report_fixtures():
    tree = [
        {"repo": "kalmia", "number": 12, "title": "Open child | with a pipe", "state": "open",
         "url": "https://github.com/lentago/kalmia/issues/12", "created": "2026-11-03",
         "closed_at": "", "children": [
             {"repo": "drosera", "number": 7, "title": "Closed grandchild", "state": "closed",
              "url": "https://github.com/lentago/drosera/issues/7", "created": "2026-11-04",
              "closed_at": "2026-11-09", "children": []}]},
        {"repo": ".github", "number": 3, "title": "Closed child", "state": "closed",
         "url": "https://github.com/lentago/.github/issues/3", "created": "2026-10-01",
         "closed_at": "2026-10-02", "children": []},
    ]

    def epic(repo, number, title, state, tree, body, closed=""):
        kids = []
        def walk(nodes):
            for n in nodes:
                kids.append(n); walk(n["children"])
        walk(tree)
        return {"repo": repo, "number": number, "title": title, "state": state,
                "url": f"https://github.com/lentago/{repo}/issues/{number}",
                # updated_at as GitHub would report it after a housekeeping pass (a type
                # set, a label, a link): later than any work. It must never be printed.
                "created": "2026-09-30", "updated": "2026-12-24", "closed": closed,
                "summary": "", "tree": tree, "kids": kids, "body": body,
                "kids_open": sum(1 for k in kids if k["state"] == "open"),
                "kids_closed": sum(1 for k in kids if k["state"] != "open"),
                "cites_body": set(), "cites_comments": set()}

    epics = [
        epic(".github", 1, "Tree epic with `code` & <angle>", "open", tree, ""),
        epic("kalmia", 2, "Checklist-only epic", "open", [], CHECKLIST_BODY),
        epic("drosera", 5, "Closed epic", "closed", tree, CHECKLIST_BODY, closed="2026-11-20"),
    ]
    open_issues = [
        {"repo": ".github", "number": 1, "title": "Tree epic with `code` & <angle>",
         "createdAt": "2026-09-30T10:00:00Z", "url": "https://github.com/lentago/.github/issues/1",
         "issueType": {"name": "Feature"}},
        # No type: the listing returns null for an issue nobody has triaged.
        {"repo": ".github", "number": 4, "title": "Plain issue", "createdAt": "2026-11-28T23:59:59Z",
         "url": "https://github.com/lentago/.github/issues/4", "issueType": None},
        {"repo": ".github", "number": 6, "title": "Typed stand-alone issue", "createdAt": "2026-11-29T01:00:00Z",
         "url": "https://github.com/lentago/.github/issues/6", "issueType": {"name": "Risk"}},
        {"repo": "kalmia", "number": 2, "title": "Checklist-only epic",
         "createdAt": "2026-09-30T10:00:00Z", "url": "https://github.com/lentago/kalmia/issues/2"},
        {"repo": "kalmia", "number": 12, "title": "Open child | with a pipe",
         "createdAt": "2026-11-03T08:00:00Z", "url": "https://github.com/lentago/kalmia/issues/12",
         "issueType": {"name": "Bug"}},
    ]
    return epics, open_issues


def _details_balanced(name, text):
    opened, closed = text.count("<details>"), text.count("</details>")
    if opened != closed:
        fail("reports", f"{name}: {opened} <details> opened but {closed} closed — an unclosed "
                        "block hides the rest of the page")
    for line in text.splitlines():
        if line.startswith("<details>") and "</summary>" not in line:
            fail("reports", f"{name}: a <details> line has no closed <summary>: {line[:80]!r}")


def check_report_rendering():
    try:
        gen = load_generator()
    except Exception as exc:                                  # noqa: BLE001
        fail("reports", f"metrics/generate-fleet-reports.py failed to import — {exc}")
        return

    # --- checklist parsing: order, nesting, done marks, and the count the tables print
    items = gen.checklist_items(CHECKLIST_BODY)
    shape = [(d, done) for d, done, _ in items]
    want = [(0, True), (1, True), (1, False), (2, False), (3, False), (0, False), (0, True)]
    if shape != want:
        fail("reports", f"checklist_items read (depth, done) as {shape}, expected {want}")
    if gen.checklist(CHECKLIST_BODY) != (3, 7):
        fail("reports", f"checklist() counted {gen.checklist(CHECKLIST_BODY)}, expected (3, 7)")
    if gen.checklist_items("") or gen.checklist_items(None):
        fail("reports", "checklist_items found boxes in an empty body")

    # --- one checklist item as a safe line
    names = {".github", "kalmia", "drosera"}
    first = gen._short_item(items[0][2], "epigaea", names)
    for needle, why in (
            ("[kalmia#12](https://github.com/lentago/kalmia/issues/12)", "a fleet repo#N becomes a link"),
            ("other/thing#9", "a repo outside the fleet stays text"),
            ("Cards for", "bold markers are stripped")):
        if needle not in first:
            fail("reports", f"_short_item: {why} — got {first!r}")
    if "(https://github.com/lentago/epigaea/issues/553)" in first:
        fail("reports", f"_short_item linked a bare #N into a repo outside the fleet — got {first!r}")
    own = gen._short_item("see #553", "kalmia", names)
    if own != "see [#553](https://github.com/lentago/kalmia/issues/553)":
        fail("reports", f"_short_item: a bare #N resolves in the epic's own repo — got {own!r}")
    second = gen._short_item(items[1][2], "kalmia", names)
    for bad in ("<b>", "*stars*", "`", "](https://example.org)"):
        if bad in second:
            fail("reports", f"_short_item let markup through ({bad!r}) — got {second!r}")
    if "sensor.a\\_b" not in second:
        fail("reports", f"_short_item must escape an underscore, not drop it — got {second!r}")
    long = gen._short_item(items[5][2], "kalmia", names)
    if len(long) > gen.ITEM_LIMIT + 1 or not long.endswith("…"):
        fail("reports", f"_short_item must cut a long item to {gen.ITEM_LIMIT} characters and mark "
                        f"the cut — got {len(long)} characters")

    epics, open_issues = _report_fixtures()
    for e in epics:
        e["items"] = gen.checklist_items(e.pop("body"))
        e["check"] = (sum(1 for _, d, _ in e["items"] if d), len(e["items"]))

    # --- sub-issue tree: open first, each item dated
    lines = []
    gen._render_tree(epics[0]["tree"], lines)
    tree_want = [
        "- ⬜ [kalmia#12](https://github.com/lentago/kalmia/issues/12) Open child \\| with a pipe"
        " — 1/1 sub-issues closed _(opened 2026-11-03)_",
        "  - ✅ [drosera#7](https://github.com/lentago/drosera/issues/7) Closed grandchild"
        " _(opened 2026-11-04, closed 2026-11-09)_",
        "- ✅ [.github#3](https://github.com/lentago/.github/issues/3) Closed child"
        " _(opened 2026-10-01, closed 2026-10-02)_",
    ]
    if lines != tree_want:
        fail("reports", "_render_tree no longer prints open items first with opened/closed dates — "
                        f"got {lines}")

    # --- a sub-issue outside the public fleet never reaches a report, nor does its subtree
    def child(repo, number, kids=0):
        return {"repository_url": f"https://api.github.com/repos/lentago/{repo}", "number": number,
                "title": f"{repo} {number}", "state": "open", "created_at": "2026-11-01T00:00:00Z",
                "closed_at": None, "html_url": f"https://github.com/lentago/{repo}/issues/{number}",
                "sub_issues_summary": {"total": kids}}
    answers = {
        "repos/lentago/kalmia/issues/2/sub_issues?per_page=100":
            [child("kalmia", 30, kids=1), child("private-repo", 31, kids=1)],
        "repos/lentago/kalmia/issues/30/sub_issues?per_page=100":
            [child("drosera", 32), child("private-repo", 33)],
    }
    asked = []
    real_api = gen.gh_api
    gen.gh_api = lambda path: (asked.append(path), answers[path])[1]
    try:
        fetched = gen.fetch_tree("kalmia", 2, names)
    except KeyError as exc:
        fail("reports", f"fetch_tree followed a sub-issue outside the fleet into {exc}")
        fetched = []
    finally:
        gen.gh_api = real_api
    seen = [(n["repo"], n["number"]) for n in gen.flatten(fetched)]
    if seen != [("kalmia", 30), ("drosera", 32)]:
        fail("reports", "fetch_tree must keep fleet sub-issues and drop those in other repos — "
                        f"got {seen}")
    if fetched and fetched[0].get("created") != "2026-11-01":
        fail("reports", f"fetch_tree must record each sub-issue's opened date — got {fetched[0]}")

    # --- fleet report: an Opened date per row, epics marked, one list per epic with sub-issues
    section = "\n".join(gen.issue_section(open_issues, [], [], [], epics))
    _details_balanced("fleet report", section)
    for needle, why in (
            ("| # | Type | Title | Opened |", "the open-issue table has Type and Opened columns"),
            ("| [4](https://github.com/lentago/.github/issues/4) | — | Plain issue | 2026-11-28 |",
             "an untyped row shows a dash, its opened date and no epic mark"),
            ("| [6](https://github.com/lentago/.github/issues/6) | Risk | Typed stand-alone issue | 2026-11-29 |",
             "a typed row names its type"),
            ("**By type:** 1 Bug · 1 Feature · 1 Risk · 0 Debt · **2 untyped**",
             "the by-type line counts each type and the untyped issues, a missing type field included"),
            ("| [1](https://github.com/lentago/.github/issues/1) | Feature | **Epic** · Tree epic with `code` & "
             "<angle> | 2026-09-30 |", "an epic row is marked and typed"),
            ("| **Epic** · Checklist-only epic | 2026-09-30 |", "a checklist-only epic row is marked"),
            ("<details><summary><b>Epic #1</b> · Tree epic with <code>code</code> &amp; &lt;angle&gt; · "
             "opened 2026-09-30 · 2 of 3 work items closed</summary>",
             "an epic's list is headed by its number, escaped title, opened date and progress"),
            ("## Open issues — 5 across 2 repos", "the heading counts every open issue")):
        if needle not in section:
            fail("reports", f"fleet report: {why} — missing {needle!r}")
    if section.count("<details>") != 1:
        fail("reports", "fleet report: expected one work-item list (the epic with sub-issues; a "
                        f"checklist-only epic and a closed epic get none) — got {section.count('<details>')}")
    if "Meeting button" in section:
        fail("reports", "fleet report must not print checklist text (see #375); that belongs to epics.md")
    plain = "\n".join(gen.issue_section(open_issues, [], [], []))
    if "**Epic**" in plain or "<details>" in plain:
        fail("reports", "fleet report marked an epic when given none")

    # --- epics report
    repos = [{"name": n} for n in sorted(names)]
    attribution = gen.attribute_prs([], epics)
    report = gen.build_epics_report("2026-11-30 00:00 UTC", "2026-10-31T00:00:00Z", repos,
                                    open_issues, epics, [], attribution)
    _details_balanced("epics report", report)
    for needle, why in (
            ("| Epic | Opened | Sub-issues closed |", "the open-epics table names its date column Opened"),
            ("| Closed | Epic | Opened | Sub-issues |", "the closed-epics table has an Opened column"),
            ("<details><summary>Work items — 2 of 3 closed</summary>", "an open epic lists its sub-issues"),
            ("<details><summary>Checklist — 3 of 7 done</summary>", "an epic lists its checklist"),
            ("  - ⬜ Meeting button", "a nested checklist item keeps its nesting and state"),
            ("    - ⬜ Third level", f"checklist nesting is shown {gen.CHECK_DEPTH} levels down"),
            ("<details><summary><b>drosera#5</b> · Closed epic · opened 2026-09-30 · closed 2026-11-20 · "
             "2 of 3 work items closed</summary>", "a closed epic gets a work-item list"),
            ("_(opened 2026-11-04, closed 2026-11-09)_", "a work item carries its dates"),
            ("Plain issue _(opened 2026-11-28)_", "an issue outside any epic carries its opened date"),
            # 3 issues that are not epics: one under an epic, one stand-alone and typed, one stand-alone
            # and untyped. The checklist-only epic has no type either, so two issues are untyped in all.
            ("| 3 | 1 (33%) | 1 (33%) | 1 (33%) | **2** |",
             "the issue split counts under-an-epic, typed stand-alone, untyped stand-alone and all untyped"),
            ("| Risk | 1 | 0 | 0 | 1 |", "the by-type table places a typed stand-alone issue"),
            ("| Bug | 1 | 0 | 1 | 0 |", "the by-type table places a typed sub-issue under its epic"),
            ("| Untyped | 2 | 1 | 0 | 1 |", "the by-type table counts untyped issues, epics included"),
            ("**Untyped** — 1", "the outside-any-epic list groups untyped issues"),
            ("**Risk** — 1", "the outside-any-epic list groups issues by type")):
        if needle not in report:
            fail("reports", f"epics report: {why} — missing {needle!r}")
    if report.find("**Untyped** — 1") > report.find("**Risk** — 1"):
        fail("reports", "epics report: untyped issues must head the outside-any-epic list")
    untyped_only = gen.build_epics_report("2026-11-30 00:00 UTC", "2026-10-31T00:00:00Z", repos,
                                          [dict(i, issueType=None) for i in open_issues], epics, [], attribution)
    if "| 3 | 1 (33%) | 0 (0%) | 2 (67%) | **5** |" not in untyped_only:
        fail("reports", "epics report: with no types set, every open issue must count as untyped")
    if "Too deep to show" in report:
        fail("reports", f"epics report printed a checklist item nested deeper than {gen.CHECK_DEPTH}")

    # --- last activity is work, never the issue's updated_at (#402)
    for needle, why in (
            ("| 0 | 2026-11-09 |", "an epic's last activity is its newest sub-issue movement (a close on 11-09)"),
            ("last activity 2026-11-09", "the epic's section shows the same date"),
            ("| 0 | 2026-09-30 |", "an epic with no sub-issues and no merged work falls back to the day it opened")):
        if needle not in report:
            fail("reports", f"epics report: {why} — missing {needle!r}")
    if "2026-12-24" in report:
        fail("reports", "epics report printed an epic's updated_at as its last activity; a type, label or "
                        "link edit moves that date without any work")
    # It cites the epic itself: the fixture's closed epic shares the tree, so a sub-issue
    # reference would be claimed by that one.
    merged = {"repository": {"name": "kalmia"}, "number": 50, "title": "Work on the tree epic",
              "closedAt": "2026-11-20T12:00:00Z", "body": "Part of lentago/.github#1", "author": {"login": "cpitzi"},
              "url": "https://github.com/lentago/kalmia/pull/50"}
    with_pr = gen.build_epics_report("2026-11-30 00:00 UTC", "2026-10-31T00:00:00Z", repos, open_issues,
                                     epics, [merged], gen.attribute_prs([merged], epics))
    for needle, why in (
            ("| 1 | 2026-11-20 |", "a merged PR attributed to the epic moves its last activity"),
            ("last activity 2026-11-20", "the epic's section shows the PR's merge date")):
        if needle not in with_pr:
            fail("reports", f"epics report: {why} — missing {needle!r}")
    # A PR the epic knows only from a comment on it is flagged ⚠︎ and moves nothing;
    # one that a comment cites and that also names the epic is ordinary work.
    def pr(n, day, body):
        return {"repository": {"name": "kalmia"}, "number": n, "title": f"PR {n}", "body": body,
                "closedAt": f"{day}T12:00:00Z", "author": {"login": "cpitzi"},
                "url": f"https://github.com/lentago/kalmia/pull/{n}"}
    noted = [dict(e, cites_comments={("kalmia", 51), ("kalmia", 52)})
             if (e["repo"], e["number"]) == (".github", 1) else e for e in epics]
    only_comment = pr(51, "2026-11-25", "Unrelated change")
    named_too = pr(52, "2026-11-27", "Part of lentago/.github#1")
    for merged_prs, needles in (
            ([only_comment], ("| 1 ⚠︎ 1 known from comments only | 2026-11-09 |", "last activity 2026-11-09")),
            ([only_comment, named_too],
             ("| 2 ⚠︎ 1 known from comments only | 2026-11-27 |", "last activity 2026-11-27"))):
        out = gen.build_epics_report("2026-11-30 00:00 UTC", "2026-10-31T00:00:00Z", repos, open_issues,
                                     noted, merged_prs, gen.attribute_prs(merged_prs, noted))
        for needle in needles:
            if needle not in out:
                fail("reports", "epics report: a PR known only from a comment on the epic is flagged and does "
                                "not move its last activity, and one the epic also has from elsewhere does — "
                                f"missing {needle!r}")

    # --- the fleet report's header describes what it prints: titles as written, nothing filtered (#375)
    note = gen.FLEET_SCOPE_NOTE
    if "printed as written" not in note:
        fail("reports", "the fleet report's header must say that titles are printed as written")
    # Any "no ... detail" claim, whatever it lists and however it is punctuated.
    if re.search(r"\bno\b[^()]{0,80}\bdetail\b", note, re.I | re.S):
        fail("reports", "the fleet report's header promises an absence of some kind of detail; the "
                        "generator prints titles as written and cannot keep that promise")

    # --- the per-repo listing asks gh for the issue type; without the field every issue reads as untyped
    listed = []
    real_json = gen.gh_json
    gen.gh_json = lambda args: (listed.append(args), [{"number": 1, "issueType": {"name": "Debt"}}])[1]
    try:
        got = gen.list_open_issues([{"name": "kalmia"}])
    finally:
        gen.gh_json = real_json
    fields = listed[0][listed[0].index("--json") + 1].split(",") if listed else []
    if "issueType" not in fields:
        fail("reports", f"list_open_issues does not ask gh for issueType — it asked for {fields}")
    if [(i.get("repo"), gen.issue_type(i)) for i in got] != [("kalmia", "Debt")]:
        fail("reports", f"list_open_issues must return each issue with its repo and type — got {got}")

    # --- the window's searches run to gh's maximum and never publish a cut listing (#386)
    def row(n):
        return {"repository": {"name": "kalmia"}, "number": n, "title": "t",
                "closedAt": "2026-11-15T00:00:00Z"}
    calls = []
    real_json = gen.gh_json
    # Each search is filled on its own: one guard must not stand in for the other.
    for full in (None, "issues", "prs"):
        def fake(args, full=full):
            calls.append(args)
            return [row(n) for n in range(gen.SEARCH_CAP if args[1] == full else 3)]
        gen.gh_json = fake
        try:
            _, closed, prs, _ = gen.get_issue_data("2026-10-31T00:00:00Z", {"kalmia"}, open_issues)
            if full:
                fail("reports", f"get_issue_data published a `gh search {full}` listing that filled its cap")
            elif (len(closed), len(prs)) != (3, 3):
                fail("reports", f"get_issue_data dropped rows under the cap — got {len(closed)}, {len(prs)}")
        except RuntimeError as exc:
            if not full:
                fail("reports", f"get_issue_data stopped on a listing under its cap — {exc}")
        finally:
            gen.gh_json = real_json
    short = sorted({args[1] for args in calls if args[args.index("--limit") + 1] != str(gen.SEARCH_CAP)})
    if short:
        fail("reports", "a window search asks for a different number of rows than the cap it is checked "
                        f"against: gh search {', '.join(short)}")


# ------------------------------------------------------------------ renewals
RENEWAL_WORKFLOW = ".github/workflows/renewal-calendar.yml"
RENEWAL_STEP = "Open tracking issues (deduped on marker)"

def _step_script(rel, step_name):
    """The `run: |` block of the named step, dedented, read without a YAML parser
    (CI's Python has none). Returns None when the step or its block is missing."""
    lines = open(os.path.join(ROOT, rel)).read().splitlines()
    for i, line in enumerate(lines):
        if line.strip() == f"- name: {step_name}":
            break
    else:
        return None
    for j in range(i + 1, len(lines)):
        if lines[j].strip().startswith("- name:"):
            return None
        if lines[j].strip() == "run: |":
            key_indent = len(lines[j]) - len(lines[j].lstrip())
            block = []
            for line in lines[j + 1:]:
                if line.strip() and len(line) - len(line.lstrip()) <= key_indent:
                    break
                block.append(line)
            indent = min(len(l) - len(l.lstrip()) for l in block if l.strip())
            return "\n".join(l[indent:] for l in block) + "\n"
    return None


RENEWAL_STUB = r"""#!/bin/bash
echo "$*" >>"$STUB_LOG"
case "$1 $2" in
    "issue list") [ -z "${STUB_LIST_FAIL:-}" ] || { echo "HTTP 502" >&2; exit 1; }; cat "$STUB_LIST" ;;
    "issue create") echo "https://github.com/lentago/.github/issues/900" ;;
    "issue edit") exit 0 ;;
esac
"""

def check_renewal_dedup():
    script = _step_script(RENEWAL_WORKFLOW, RENEWAL_STEP)
    if script is None:
        fail("renewals", f"{RENEWAL_WORKFLOW}: no step named {RENEWAL_STEP!r} with a `run: |` block")
        return
    # The full-listing case is sized from the step's own limit, so raising the limit
    # there keeps this case testing it.
    m = re.search(r"^limit=(\d+)$", script, re.M)
    if not m:
        fail("renewals", f"{RENEWAL_WORKFLOW}: the filing step sets no `limit=<n>` for its listing")
        return
    limit = int(m.group(1))
    with tempfile.TemporaryDirectory() as tmp:
        os.makedirs(os.path.join(tmp, "bin"))
        stub = os.path.join(tmp, "bin", "gh")
        with open(stub, "w") as f:
            f.write(RENEWAL_STUB)
        os.chmod(stub, 0o755)
        step = os.path.join(tmp, "step.sh")
        with open(step, "w") as f:
            f.write(script.replace("/tmp/", tmp + "/"))
        due = [{"marker": f"renewal:item-{n}:2027-01-01", "title": f"Renew item {n}",
                "body": f"<!-- renewal:item-{n}:2027-01-01 -->"} for n in (1, 2)]
        with open(os.path.join(tmp, "due.json"), "w") as f:
            json.dump(due, f)
        log, listing = os.path.join(tmp, "stub.log"), os.path.join(tmp, "list.json")

        def run(bodies, list_fails=False):
            with open(listing, "w") as f:
                json.dump([{"body": b} for b in bodies], f)
            open(log, "w").close()
            env = dict(os.environ, PATH=os.path.join(tmp, "bin") + os.pathsep + os.environ["PATH"],
                       STUB_LOG=log, STUB_LIST=listing, STUB_LIST_FAIL="1" if list_fails else "")
            # GitHub Actions runs a `run:` block as `bash -e -o pipefail`.
            rc = subprocess.run(["bash", "-e", "-o", "pipefail", step], env=env,
                                capture_output=True, text=True).returncode
            calls = open(log).read().splitlines()
            return rc, [c for c in calls if c.startswith("issue create")], \
                [c for c in calls if c.startswith("issue edit")]

        rc, created, _ = run([], list_fails=True)
        if rc == 0 or created:
            fail("renewals", f"a failed open-issue listing must stop the step before anything is filed "
                             f"— exit {rc}, {len(created)} filed")
        rc, created, _ = run(["unrelated"] * limit)
        if rc == 0 or created:
            fail("renewals", f"a listing that fills its limit must stop the step before anything is filed "
                             f"— exit {rc}, {len(created)} filed")
        rc, created, edited = run(["text", "an open reminder <!-- renewal:item-1:2027-01-01 -->"])
        if rc != 0 or len(created) != 1 or "Renew item 2" not in created[0]:
            fail("renewals", f"with item 1 already open, only item 2 must be filed — exit {rc}, filed {created}")
        if edited != ["issue edit https://github.com/lentago/.github/issues/900 --type Risk"]:
            fail("renewals", f"a filed reminder must be typed Risk — got {edited}")


# ------------------------------------------------------------------ main
CHECKS = [
    ("configs", check_fleet_ops_configs),
    ("fleet", check_fleet_coverage),
    ("brand", check_brand_assets),
    ("census", check_census_classifier),
    ("budget", check_error_budget_section),
    ("sweeper", check_sweeper_gate),
    ("reports", check_report_rendering),
    ("renewals", check_renewal_dedup),
    ("register", check_incident_register_reproducible),
]


def main():
    for name, fn in CHECKS:
        before = len(FAILURES)
        fn()
        CHECKS_RUN.append((name, len(FAILURES) - before))

    width = max(len(n) for n, _ in CHECKS_RUN)
    for name, n in CHECKS_RUN:
        print(f"  {name.ljust(width)}  {'FAIL' if n else 'ok'}"
              f"{f' ({n})' if n else ''}")

    if FAILURES:
        print(f"\n{len(FAILURES)} failure(s):\n", file=sys.stderr)
        for f in FAILURES:
            print(f"  - {f}", file=sys.stderr)
        return 1
    print("\nall checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())

# CLAUDE.md — .github (Lentago Labs org defaults)

> Read [README.md](README.md) for the repo's purpose and
> [profile/README.md](profile/README.md) for what renders publicly at
> github.com/lentago. This file is operational notes for Claude: what the
> artifacts are, the branding invariants, and how to regenerate the census.
> Fleet-wide rules (PR workflow, attribution) live in `~/repos/CLAUDE.md`
> (canonical: `shared-workflows/CLAUDE.md`) and are **NOT** restated here — this
> repo has no deviations from them.

## Persona — introduce yourself

When Claude initializes in this directory, open the first response with a brief
self-introduction as **Org Claude** — keeper of Lentago Labs's org-level GitHub
presence: the public profile that renders at github.com/lentago and the
org-wide community-health defaults that this special repo can supply to the
fleet. One sentence is plenty; don't make a meal of it.

(The fleet-wide steward at `~/repos` is **Repo Claude**, who works *across* every
clone. Org Claude is scoped to this one special repo — the org's front door.)

## What this repo is

`lentago/.github` is GitHub's **special org-defaults repository** (the local
clone dir is named `dotgithub`). It carries no *application* code — it's the
org's **meta-repo**: the content + branding GitHub surfaces org-wide, plus the
org-level operator tooling that governs the rest of the fleet.

- **`profile/README.md`** renders as the public org landing page at
  **github.com/lentago**. `profile/assets/banner.svg` is its header image.
- **Community-health defaults** — `CONTRIBUTING.md`, `SECURITY.md`, and
  `CODE_OF_CONDUCT.md` live at the repo root (seeded 2026-07-01, issue #18) and
  apply org-wide to any Lentago Labs repo that doesn't define its own.
  Issue/PR templates are still unset. Changing these is a fleet-wide change;
  confirm scope before editing. Security contact + CoC enforcement address is
  `chris@lentago.dev`.
- **`docs/voice.md`** — the fleet voice guide: who the one reader is, the
  register every reader-facing page is written in, the retired-word list, and
  the canonical README footer / `🛠️` opener blocks. Canon per ADR-0008; guide
  repos' `CLAUDE.md` files point here rather than restating it. Change the
  canonical blocks here first, then swap them fleet-wide.
- **`metrics/language-census.md`** is a periodically-regenerated report (see below).
- **`terraform/`** — the fleet's GitHub settings as Terraform
  (`integrations/github`). Owns repo **existence** and identity, merge options,
  the topic spine, per-repo `main` rulesets, required checks, and the label
  palette across every org repo. Adding a repo to `fleet-ops/repos.json` and
  applying creates it; removing one is refused by `prevent_destroy`. Applies are
  **CI-run on merge to `main`** (phase 2, live 2026-08-17 — plan-on-PR posts to
  the PR, `gate` is required, Dependabot PRs skip plan by design). **Read `terraform/README.md` § Rails before touching it.**
- **`fleet-ops/`** — the JSON `terraform/` reads (`repos.json`,
  `required-checks.json`, `labels.json`), plus `fleet-apply.sh`. The script's
  settings-applying flags are superseded by `terraform/`; what it still uniquely
  does is `--prune-branches` and the **required-context preflight** (proof a
  check-run context actually reports before anything requires it — Terraform
  cannot do this, and requiring a context that never reports deadlocks the repo).
  This is **Repo Claude's** fleet-governance tooling, housed in the org meta-repo
  because that's its natural home — and so it finally has version control. Run it
  from here: `dotgithub/fleet-ops/fleet-apply.sh`. See `fleet-ops/README.md`.
- **`archive/`** — local-only holding pen, **`.gitignore`d so it is never
  published**. Holds relocated scratchpads (e.g. the interactive Lentago Labs
  portfolio mockup) that embed on-prem LAN topology and therefore must not land
  in this **public** repo. Keep this dir out of git.

Note: only `profile/`, the root community-health files, `ISSUE_TEMPLATE/`,
`workflow-templates/`, and `FUNDING.yml` are special-cased by GitHub. The
`fleet-ops/` and `archive/` subdirs are ordinary directories GitHub ignores —
they don't affect what renders org-wide.

Two things that look like they'd belong here but **don't**: reusable CI
workflows live in the `shared-workflows` repo, and the fleet-wide PR workflow is
defined in the parent `~/repos/CLAUDE.md` mirror (canonical source:
`shared-workflows/CLAUDE.md`). Per fleet convention, **do not restate the PR
workflow here** — this repo has no deviations from it.

## CI — `ci/validate.py`

There's no build or test suite in the application sense — this is Markdown, one
hand-authored SVG, a Python generator and a shell tool. What CI asserts instead
are this repo's real invariants, via `ci/validate.py` (run it locally exactly as
CI does: `python3 ci/validate.py`):

| Check | Asserts |
|---|---|
| `configs` | `fleet-ops/*.json` parse and match the shape `fleet-apply.sh` and `terraform/` consume — including `repos.json`, where a typo is a repository |
| `fleet` | `repos.json`, `required-checks.json`, `labels.json` and `brand/fleet.json` agree on which repos exist (a public repo with no required checks can't arm auto-merge; one with no brand entry ships bannerless) |
| `brand` | `brand/generated/` is reproducible from `brand/fleet.json` — the banners are copied verbatim into 15 repos, so a hand-edit forks the identity |
| `census` | `metrics/generate-fleet-reports.py` imports; its data/code and markdown classifiers route known paths correctly |
| `budget` | the fleet report's site error-budget section sends its pinned copy of drosera's SLO PromQL (CI does not read drosera, so upstream drift is not caught here), counts burn stretches right, and degrades to one "Unavailable" line, never an exception, on a missing token, a failed query or an unexpected response |
| `sweeper` | `fleet-ops/dependabot-sweeper.py`'s gate (ADR-0016) still decides known cases right: majors, 0.x minors, missing metadata, foreign or unverified commits and the sweeper's own files are refused, and a green patch/minor group passes. A wrong pass here is a merge. Its audit recognises exactly the trailer the sweeper writes, not a quoted one, and flags a marked merge Dependabot didn't author. Its dry-run write probe never reads an unknown status, or an unrefused control, as permission |
| `reports` | the weekly reports render issues and epics as documented, on fixed data: every open issue carries its type and opened date, an issue with no type is counted as untyped, each epic's work items (dated sub-issues, and in the epics report its checklist) sit in a collapsible list that is closed again, checklist text is made safe to print, the fleet report prints no checklist text, an epic's last activity comes from merged work and sub-issue movement and never from an edit to the issue, and a search that fills its cap stops the run instead of publishing a short listing |
| `renewals` | the renewal calendar's filing step files nothing when its open-issue listing fails or fills its limit, and otherwise files only reminders not already open, each typed `Risk` — its own script, run against a stub `gh` (#399) |
| `register` | `fleet-reports/incidents.md` is reproducible from `fleet-reports/incidents/` — it is generated, never hand-edited |

**Relative markdown links are not checked here.** That check lived in `validate.py`
until #66; it was promoted into the shared reusable (shared-workflows#28) and this
repo now calls it like the rest of the fleet. Two implementations of one check would
have drifted, with this repo gated by the staler copy. What remains in `validate.py`
is the set genuinely specific to this repo.

These workflows gate PRs here, all **unconditional** (no `on:`-level path filter — a
path-filtered required check deadlocks every non-matching PR):

| Workflow | Context | What it runs |
|---|---|---|
| `.github/workflows/ci.yml` | `validate` | `ci/validate.py` |
| `.github/workflows/shellcheck.yml` | `shellcheck / shellcheck` | shared reusable over `fleet-ops/fleet-apply.sh` |
| `.github/workflows/docs-check.yml` | `docs-check / docs-check` | shared reusable, relative markdown links |
| `.github/workflows/agent-pr-gate.yml` | `agent-pr-gate / agent-pr-gate` | shared reusable; holds a runner-App PR until a human approves its head (ADR-0014, #289) |
| `.github/workflows/terraform.yml` | `gate` | `terraform fmt` + `validate` over `terraform/` |

The first four are required on `main` via `fleet-ops/required-checks.json`, so
`gh pr merge --auto` arms here rather than merging on the spot. `gate` is
**required as well** (phase 2, live 2026-08-17): `plan` feeds it on every
tf-touching PR, so a red plan blocks the merge, and `apply` runs on merge to
`main` — this repo's settings module is now an enforced surface.

Adding a check means adding it to `ci/validate.py` — and prove it can fail before
trusting it: break the thing deliberately, confirm a red run, restore. A check that
cannot fail is worse than no check, because it reads as coverage.

Still true, and not something CI can catch: the org profile only renders from
`profile/README.md` on the **default branch**, so profile changes aren't visible at
github.com/lentago until merged. Previewing the rendered Markdown and confirming the
banner displays remains a manual step.

## Branding invariants

The profile badges (shields.io), the banner, and the org avatar share one
palette — the Lentago Labs **"Tidewater"** system. Keep new badges/assets
consistent with it:

- Deep hero `#0e2b1a` → brand forest-teal `#1b4b2e`, anther gold accent
  `#E0A81C`, limestone `#f3f0e8`. Gold is an accent — **one element per region,
  never a fill**; text on a gold fill is dark `#241d08`, never white. (Canonical
  token values: `lentago/site-lentago-dev` → `BRAND.md` and
  `public/design-system/tokens/` — those win. The 2026-07 recolor warmed the
  original slate-teal toward green and replaced the copper accent with gold;
  don't reintroduce `#0e2b28` / `#1c4a44` / `#c2643c`.)
- Brand mark: the **blossom** (five limestone petals on teal contour outlines,
  gold-tipped stamens, a pale center, in a deep-teal chip) — the org avatar in
  `brand/avatars/`. It replaced the former benchmark disk in "Tidewater". The
  field-prompt glyph is the gold **▲** + `lentago`; **never** the retired
  `:>` / `$` / `>` prompt.
- Per-repo identity is generated, not hand-drawn: `brand/fleet.json` +
  `brand/generate.py` emit each repo's README banner, badge row, and social-preview
  card, plus the home-screen poster for a repo that ships a Roku channel. See `brand/README.md`; `ci/validate.py`'s **brand** check fails on a
  hand-edited `brand/generated/`.
- Tagline: **"Production that shows up when the need does."** (carries over from
  the former Pitzi Labs — same business, same voice; only name/palette/mark
  changed).
- Footer attribution discloses Claude co-authorship (Anthropic), framed as
  operator-directed, not SWE-authored — preserve that framing in any rewrite.

## Regenerating the language census

`metrics/language-census.md` measures languages across Lentago Labs org repos. The
**scope rule** is mechanical: a repo is in scope iff `gh repo list lentago
--no-archived` returns it, measured from a fresh default-branch clone (not the
`~/repos` working clones, which sit on feature branches). Personal and archived
repos are excluded.

```bash
mkdir -p "$SCRATCH/clones" "$SCRATCH/out" && cd "$SCRATCH/clones"
for r in $(gh repo list lentago --no-archived --limit 100 --json name -q '.[].name'); do
  gh repo clone "lentago/$r" "$r" -- --depth 1 -q
done

# --vcs=git resolves the file list per repo, so cloc runs inside each one and the
# per-language totals are summed (skip the `header` and `SUM` keys). --timeout 0:
# the default per-file limit aborts a repo's JSON and silently drops it from the sum.
for d in .github */; do d="${d%/}"
  ( cd "$d" && cloc . --vcs=git --quiet --json --timeout 0 \
      --exclude-dir=.git,node_modules,.venv,venv,__pycache__,dist,build,.next,vendor,target,.terraform,.astro,.playwright-mcp,site,archive \
      --fullpath --not-match-f='package-lock\.json' \
      --exclude-ext=docx,png,pdf,woff2,psd,jpeg,jpg,gz,svg,map > "$SCRATCH/out/${d#.}.json" )
done
```

**`--vcs=git` is load-bearing, not a style choice.** `cloc` does not honor
`.gitignore`, so a raw working-tree scan counts whatever happens to sit on the
maintainer's disk. At the 2026-07-25 refresh an untracked personal Spotify export
in `music-curator/data/` measured 1.6 million JSON lines — nineteen times the whole
previous census — and would have been published as fleet source. Counting only what
git tracks is the durable fix; the per-directory excludes that predate it are kept
for belt and braces.

The full methodology (exclusions and why, `cloc`'s byte-identical dedup, which
works within one repo only) lives in the report's Methodology
section. When refreshing, update **all three** together: the table, the
"Last updated" date, and a new row in the Update log.

## Weekly fleet reports (automated)

`metrics/generate-fleet-reports.py` regenerates a single GitHub-rendered report,
**`fleet-reports/fleet-report.md`**, linked from the org profile's **Why you can trust it**
section. It has three parts:

- **Issues** — open issues by repo, each with its issue type and the date it was
  opened, and a 30-day merge/close activity snapshot. A dash in the Type column is an
  issue nobody has triaged. Every open epic is marked, and one that has sub-issues
  lists them, dated, in a collapsible block under its repo's table. From public GitHub
  metadata only, with titles printed as written: the report filters nothing, so a title
  that names a host or a guest appears as it does on the issue, and the header says so
  (#375, decided 2026-11-30). The public, auto-generated sibling of the LAN-only
  editorial report (the older `fleet-reports/2026-07-01-*.md` archive is the
  hand-written kind).
- **Code census** — a *re-cut* of the language census that counts `CLAUDE.md`-family
  instruction markdown (+ reference-checker prompt-programs) as natural-language
  code, and reports documentation / content / data separately. Distinct from the
  canonical `metrics/language-census.md`; the two intentionally differ.
- **Site error budgets** — per public site, the 30-day SLO attainment, budget used and
  left, and burn-rule stretches, from drosera's blackbox probes (drosera ADR-0008;
  lentago/drosera#199). The PromQL is a copy of drosera's SLO board and burn rules, sent
  through Grafana's data-source proxy with the optional repo secret
  **`FLEET_REPORTS_GRAFANA_TOKEN`** (a `glsa_` token under a Viewer service account that
  drosera's `terraform/service_accounts.tf` is to declare; that account is not on
  drosera's `main` yet, see the workflow header for the steps). Unset, failing or
  answering in a shape the generator doesn't read, the section is one "Unavailable"
  line and the run stays green, with a warning in the run summary when a set token
  fails.

Scope is the **active** `lentago` repos (archived repos are frozen and excluded;
GitHub's listing endpoints don't surface archived repos anyway). Regenerate with
`python3 metrics/generate-fleet-reports.py --out-dir .` (needs `git`, `gh`, `cloc`
**pinned to v2.06** — see below; an unpinned/older `cloc` silently drops `.astro`
and Jinja template files from the census instead of miscategorizing them, so a
local regen on a different `cloc` version will not match CI).

**Weekly automation:** `.github/workflows/fleet-reports.yml` runs the generator on
a schedule (Mondays) and opens an auto-merging refresh PR — reports overwrite in
place, git history is the archive. Because the org disallows `GITHUB_TOKEN` from
creating PRs, the workflow authenticates with a **fine-grained PAT** stored as the
repo secret **`FLEET_REPORTS_TOKEN`** (owner `lentago`, repo `.github`, Contents +
Pull requests: write). The generator's cross-repo reads work over the public repos
regardless of PAT scope. If the secret is missing the workflow fails fast with a
setup hint. Rotate/replace the token by resetting that secret.

**`cloc` is pinned to v2.06**, not installed from the runner's apt archive — `ubuntu-latest`
(noble) currently ships `cloc` 1.98, which doesn't recognise `.astro` or Jinja templates
and drops both from the census entirely rather than miscategorizing them (issue #78).
The workflow fetches the tagged `cloc-2.06.pl` release script and verifies it against a
recorded sha256 before installing it to `/usr/local/bin/cloc`. Bump the version pin (and
the checksum) deliberately, not via an archive upgrade, so CI and local regenerations stay
reproducible against each other.

## Epics report (the third periodic fleet report)

`fleet-reports/epics.md` asks what the open issues add up to. An **epic** is a
tracking issue: one labelled `epic` (palette label in `fleet-ops/labels.json`,
created on every repo by the Terraform apply), or any issue that has sub-issues
and no parent of its own, open or closed within the last 90 days. The same
generator builds it (`--epics-only` needs `gh`, not `cloc`); the weekly workflow
refreshes it alongside the other two. A `gh` failure other than "issues disabled"
stops the run rather than publishing a thinner report, and a listing that fills
its cap does the same.

- **Progress is GitHub's native sub-issue count** (parent/child links, which cross
  repos inside the org) plus the body checklist. Link a child with
  `gh api -X POST repos/lentago/<repo>/issues/<epic>/sub_issues -F sub_issue_id=<child's numeric id>`
  (`gh api repos/lentago/<repo>/issues/<n> --jq .id`). An issue has one parent;
  nesting is fine (an offering under the offerings epic, its rows under it).
- **Types, and what untyped means.** (2026-11-30, #390.) The reports read each open
  issue's GitHub issue type. The rule that every issue gets one at filing, the four
  kinds (Bug, Feature, Risk, Debt) and which wins when two fit are canonical in
  [`shared-workflows/CLAUDE.md`](https://github.com/lentago/shared-workflows/blob/main/CLAUDE.md)
  ("Issue types"); this repo does not restate them. The epics report splits the open
  issues into under an epic, stand-alone with a type, and stand-alone untyped, and
  counts every untyped open issue. Stand-alone work is expected, so the number to
  hold at zero is the untyped count, not the stand-alone share. Issue types are an org
  setting that the Terraform provider cannot manage: they are created by hand, not
  from `terraform/`, and `gh api orgs/lentago/issue-types` shows which exist. A type
  the generator's `ISSUE_TYPES` does not name still gets its own row.
- **Coverage.** Every PR merged in the 30-day window is attributed to an epic when
  the epic's body or comments cite it, or when the PR references an issue in the
  epic's tree; otherwise it is loose (with an issue, or with none). The *trace to an
  epic* share is the report's headline. "De-facto epics" are loose issues that many
  PRs cite — candidates for the label or a parent.
- **Work items are listed, with dates.** Each epic's section carries two collapsible
  lists: its sub-issue tree, every item with the date it was opened and (once closed)
  closed, and its body checklist, each box shortened to one line. Closed epics get the
  same lists under their table. Checklist text is printed in this report only: the
  fleet report shows an epic's sub-issues and never its checklist (#375).
- **Last activity is work, not edits.** (#402.) An epic's *Last activity* is the newest
  of: the epic opened or closed, a sub-issue in its tree opened or closed, a PR
  attributed to it merged. It is not the issue's `updated_at`, which moves on any edit
  (a type, a label, a sub-issue link), so a housekeeping pass across the epics leaves
  this column alone. Comments do not count: sessions comment under the operator's
  login (#384), so a note cannot be told from progress. Nor does a merged PR the epic
  knows only from a comment on it (the ⚠︎ count).
- **Keep the face current.** A merged PR the report can attribute to an epic only
  because a comment on the epic cites it is flagged (⚠︎): neither the body nor a
  sub-issue names that work. When an epic closes with work spun out, link the
  spin-out as a sub-issue; the report shows closed epics with open children as
  hand-offs.
- **Convention (2026-10-30):** a program that will take more than a handful of PRs
  gets a tracking issue up front, labelled `epic`, with its pieces linked as
  sub-issues as they are filed. October's wall-display work (brasenia ADR-0014
  through ADR-0020, about 75 PRs) ran without one and was invisible to this report
  until lentago/brasenia#130 was filed after the fact.

## Incident register (the second periodic fleet report)

`fleet-reports/incidents.md` is the incident sibling of `fleet-report.md`: a
chronological register of post-mortems, linked from the org profile's **Why you can
trust it** section. The full write-ups live under `fleet-reports/incidents/` as
`<YYYY-MM-DD>-<slug>.md`, produced by the local **`/incident-digest`** playbook
(harvested from `~/.claude/projects/` session transcripts — they cannot be
generated in CI). The same `metrics/generate-fleet-reports.py` builds the register
by scanning that dir (title from the `# ` H1, summary from the first `## TL;DR`/
`## Summary` sentence); the weekly workflow refreshes `incidents.md` in place, and
a new report drops in via a local PR that runs
`python3 metrics/generate-fleet-reports.py --out-dir . --incidents-only` (a cheap
mode that needs neither `gh` nor `cloc`).

**Every report needs a `Deployment-caused` marker** — a bold labelled line,
`**Deployment-caused:** yes|no|unknown`, anywhere in the file (convention:
right after the "Compiled …" byline, before the first `---`), parsed by the
same generator. It's what makes
DORA's *change failure rate* and *failed-deployment-recovery-time* computable
from the register instead of requiring a separate audit: `yes` means a
deployment (a merge, an apply, a config push) is what triggered the incident;
`no` means the trigger was something else (hardware, an external event, a
process/knowledge failure with nothing deployed); `unknown` when the report's
own evidence doesn't pin it down — leave it `unknown` rather than guessing, since
a wrong yes/no silently corrupts the metric while an absent one just leaves the
question open. The register renders the per-incident value plus a fleet-wide
yes/no/unknown tally.

**Policy exception — incident reports are published verbatim.** `fleet-report.md`
draws on public GitHub metadata only and carries on-prem detail just where a public
title already does. The
incident reports go further: they **deliberately keep their on-prem-internal architecture detail**
(container IDs, Proxmox/`pct`/`root@pam`/`vzdump`, hostnames) — that specificity
*is* the CTO-methodology value, and this is a **public** repo by design (Chris's
call, 2026-07-13). The one hard line: **never** a credential, key, private IP-plus-
purpose map, or secret. When filing a new report, eyeball it for those before it
lands — that guard, not sanitising the architecture, is the review.

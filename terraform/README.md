# Fleet repo settings — Terraform

This layer owns **what the Lentago Labs GitHub org contains and how each repo is
configured**, via the [`integrations/github`](https://registry.terraform.io/providers/integrations/github/latest/docs)
provider. It is the declarative successor to `fleet-ops/fleet-apply.sh`: the same
settings the script swept imperatively, expressed as resources so drift shows up
as a plan rather than as a sweep's console output.

Suite boundary: **kalmia = local infra, solidago = cloud infra, `.github` = the
org itself.** This module manages GitHub, nothing else.

## What it owns

| Surface | Resource | Source of truth |
|---|---|---|
| Repo existence, description, homepage, visibility, template flag | `github_repository` | `../fleet-ops/repos.json` |
| Features (issues/projects/wiki/discussions), branch-update suggestion | `github_repository` | `../fleet-ops/repos.json` |
| Merge-button options — squash-only, auto-merge, delete-branch | `github_repository` | policy in `locals.tf` |
| Dependabot alerts, secret scanning, push protection — on for every repo | `github_repository` | `repos.tf` |
| Dependabot security updates (fix PRs for alerts) — on for every repo | `github_repository_dependabot_security_updates` | `repos.tf` |
| Topic spine + signature topics | `github_repository` | spine in `locals.tf`, signature in `repos.json` |
| `main` branch ruleset — PR-required, squash-only, no force-push/deletion | `github_repository_ruleset` | `rulesets.tf` |
| Required status checks, each from its source App (GitHub Actions unless `sources` names another) | `github_repository_ruleset` | `../fleet-ops/required-checks.json` |
| Release-tag ruleset — no deleting or moving a `v*` tag, no bypass actors, the org owner included (shared-workflows) | `github_repository_ruleset` | `release_tag_repos` in `locals.tf`, rules in `rulesets.tf` |
| Deployment environments and their branch policies — which refs may enter an environment a cloud role trusts (solidago `terraform`: `main` only) or that holds a key (`agent-pr-gate`: `main` only, no admin bypass, per gated repo) | `github_repository_environment`, `github_repository_environment_deployment_policy` | `environments` and `agent_pr_gate_repos` in `locals.tf`; import ids in `imports.tf` |
| Merge gate — who can update `main` | `github_branch_protection` | allowlist in `locals.tf` |
| Tidewater issue-label palette — fleet-wide, except the `model:*` labels (opt-in via `model_labels`) and a label with a `repos` list (only those repos, e.g. betula's `token-rotation` guard override) | `github_issue_label` | `../fleet-ops/labels.json` |

Terraform reads the **same** `fleet-ops/*.json` the script reads rather than
forking a second copy — one file per concern. `ci/validate.py` shape-checks all
of them and cross-checks that they agree on which repos exist.

### What stays in `fleet-apply.sh`

Two things the script does are not settings and have no resource to hold them:

- **`--prune-branches`** — deleting merged-residue branches is an imperative
  sweep over live branch/PR state, not a declared end state.
- **The boilerplate review-prompt warning** — a content scan of each repo's
  workflow file.

A third is worth keeping deliberately: the script's **read-only check** still
preflights required-check contexts against live check runs. Terraform cannot do
this, and the constraint it guards is the one that deadlocks repos — see
[Required checks](#required-checks--the-one-rule-terraform-cannot-enforce).

## Auth

Two identities, neither of them stored in this tree.

**GitHub** — the provider reads `$GITHUB_TOKEN`. It needs repo administration on
every fleet repo (settings, topics, rulesets, labels), permission to create
repositories in the org, and the ability to resolve a GitHub App's node id for
the merge gate's App allowances. It is a **classic** PAT minted by `cjpitzi`,
the org's existing second owner, not by the operator's main account. Mint it
with exactly these scopes:

| Scope | Why |
|---|---|
| `repo` | Repository settings, rulesets, branch protection, labels. |
| `admin:org` | Creating repositories in the org, and resolving App nodes for `gate_extra_allowances`. The scope also admits org-settings writes. This tree deliberately never exercises them, so org settings stay human-applied (decided in lentago/.github#176). |

Set an expiry and record it in
[`fleet-reports/lock-in/renewals.yml`](../fleet-reports/lock-in/renewals.yml).

Deliberately **not** `delete_repo`. Without it the token physically cannot
delete a repository, which is the outermost rail below.

**Why classic, against ADR-0011 rules 1 and 2.** A fine-grained PAT cannot
resolve a GitHub App's node id. #224's App allowance failed on apply for that
reason, and the provider could not read the allowance back either (#225). On
2026-11-17 the maintainer chose a classic PAT (#225, option B), minted from
`cjpitzi`. A classic token reaches everything its account can reach:

- every `lentago` repository, with `repo` as full control rather than the four
  permissions listed before;
- `cjpitzi`'s own repositories. A token from the operator's main account would
  have reached that account's personal private repositories instead.

The token is a repository secret, so a workflow on any branch of this repository
can read it. #352 closes the plan-on-PR path to it.

`cjpitzi`'s org membership and owner role are live org settings, like
`default_repository_permission`. This tree doesn't manage them (#176).

The exception is recorded in
[ADR-0003's amendment of 2026-11-17](../docs/adr/0003-merge-gate-push-allowlist.md#amendment-2026-11-17).

```bash
export GITHUB_TOKEN='ghp_…'
```

**AWS** — state lives in solidago's S3 backend. Local runs authenticate as the
`cpitzi-iac` IAM user; the usual `aws sts get-caller-identity` should report
account `365184644049`.

## Phases

Adoption follows kalmia's precedent: prove the model against live state before
handing it a trigger.

**Phase 2 — apply-on-merge (current, live 2026-08-17, issue #81).** A merge to
`main` IS an apply: `plan` runs on every tf-touching PR and posts to it, `apply`
runs on merge, and `gate` (required via `required-checks.json`) blocks the merge
on a red plan. Credentials: the `dotgithub-github-actions-terraform` OIDC role
in solidago (S3 r/w on this repo's state key + the lock table, nothing else) and
the fleet admin PAT as the repo secret `FLEET_ADMIN_TOKEN` (a classic PAT with
`repo` and `admin:org`, deliberately no `delete_repo`; see § Auth). Dependabot
PRs skip `plan` (separate secrets store — the skip counts as pass for `gate`).

`plan` runs the PR head's config with that admin token, so it runs only behind
the `plan-trust` job (#352). A PR run triggered by anyone but a trusted login
(`TRUSTED_ACTORS`, today `cpitzi`) is **held**: `plan-trust` fails, `plan`
skips, and `gate` stays red. To release it, read the diff (provider blocks and
`base_url`, `required_providers`, the lock file, module sources, the backend,
any data source), then **Re-run failed jobs** signed in as a trusted login. A
re-run plans the commit of the run you re-run, not the branch's latest head, so
read the diff at the commit that run names; a later push starts its own run,
held again. No job that runs an untrusted PR's content holds a secret or can
mint the state role's OIDC token: permissions are read-only by default and
widened per job, only for `plan` and `apply`.

The hold has one known limit. It releases on the login that triggered the run,
not on a reviewed diff. `cpitzi` is also the login local agent sessions push as,
so a session's push plans with no hold and no person reading the diff first. And
a push by a trusted login onto someone else's held branch releases the whole
head, earlier commits included, so read the branch before pushing to it. The hold stops every other identity,
above all the runner App, whose pull requests nobody has read. Telling a
session from the operator needs more than a login.

**Decided 2026-11-30 (#384): accept the limit and leave it to session
discipline,** as ADR-0014 does for the merge gate. The alternatives were a
separate identity for sessions (every session's git and `gh` credentials change,
and the merge gate's allowlist with them) and a human-only environment approval
on `plan` (a second sign-in for every held plan). Neither is built. Anything a
login can release through the API, a session holding that login's token can
release, so the only identity a session cannot act as is a human-only account
it holds no token for. Revisit if sessions gain their own identity for another
reason; the hold and the gate could then name the operator alone.

Operator applies remain possible for surgery (targeted applies, state moves) —
but this repo is now an **enforced surface**: whatever is on `main` is the live
fleet settings, and an unrelated merge will reapply it. Phase 1
(operator-applied, fmt+validate-only CI) ended 2026-08-17.

## Signed commits — deliberately not required

Decided 2026-08-17 (#153, raised by tf-lint's trivy gate as GIT-0004): the
`main` merge gate does **not** require signed commits, and that is a decision,
not an omission. Requiring signatures would break every unsigned merge path at
once — the runner App's squash merges, Dependabot's merges, and operator
commits from machines without signing keys — for a control whose job this
fleet's provenance story already covers by other means:

- **`main` is unreachable except through a PR** (ruleset + push allowlist), so
  every commit on it has a reviewed, attributed PR behind it — the squash
  commit's authorship and its PR are the provenance record.
- **The supply-chain trust boundary that matters is attested elsewhere:** site
  images carry SLSA build provenance verified against the reusable's repo, and
  third-party actions are SHA-pinned. A commit signature on `main` would add
  little on top of either.

If the calculus changes (e.g. an org member base wide enough that PR authorship
stops being strong attribution), adopting means: signing keys provisioned for
every committer identity including the Apps, verified coverage confirmed, THEN
the flag — in that order. Until then, `terraform/protection.tf` carries an
inline `trivy:ignore:AVD-GIT-0004` pointing here.

## Rails

This module can create and configure repositories, so it is the highest
blast-radius code in the fleet. Four independent guards, outermost first:

1. **The token has no `delete_repo`.** A destroy that somehow reached the API
   would fail at GitHub.
2. **`archive_on_destroy = true`.** If the resource is destroyed, the repository
   is archived, not deleted.
3. **`prevent_destroy = true` on every repository.** Terraform refuses to *plan*
   a destroy. Deleting an entry from `repos.json` therefore errors — loudly,
   before anything happens — instead of proposing to remove a live repo.
4. **Required checks gate the merge (phase 2).** A plan that fails blocks the
   PR rather than landing and applying.

Rail 3 is the one you will actually meet, and it is deliberate friction: see
[Retiring a repo](#retiring-a-repo).

## Runbook

### Adding a repo to the fleet

Add an entry to `../fleet-ops/repos.json`, then the two files `ci/validate.py`
will insist on:

```jsonc
"new-repo": {
  "description": "…",            // the GitHub About blurb
  "homepage": null,
  "visibility": "public",
  "template": false,
  "template_source": { "owner": "lentago", "repository": "repo-template" },
  "features": { "issues": true, "projects": true, "wiki": false, "discussions": false },
  "suggest_branch_update": false,
  "topics": ["…"],               // signature topics only — the spine is added for you
  "model_labels": []
}
```

- `../fleet-ops/required-checks.json` — required contexts. Mandatory for a
  public repo, and **respect the rollout order below**.
- `../brand/fleet.json` — banner identity, then regenerate `brand/generated/`.

`template_source` is what makes this a scaffold rather than an empty repo:
GitHub applies it at creation, so a new entry pointing at `lentago/repo-template`
lands with the fleet's README/CLAUDE/LICENSE/CI skeleton already in place.

**Known race — the birth apply can fail on labels.** GitHub seeds a newborn
repo's nine default labels (`bug`, `documentation`, …, `wontfix`)
*asynchronously* after creation, and the Tidewater label creates race that
seeding: the osmunda/monarda birth (2026-08-17) won and applied cleanly; the
lupinus birth (2026-08-19, #164) lost, and every same-named label POST failed
with `422 already_exists`. The repo, ruleset, and settings are unaffected —
only the labels. **Remedy: nothing.** Once the repo exists live, the label
import guard in `imports.tf` activates on the next plan, adopts the seeded
defaults into state, and the apply recolors them to Tidewater in place.
**Do not delete the defaults** — a label import against a deleted label is a
hard plan error (`404 Not Found`), which converts a self-healing condition
into a broken plan; that mistake is on the record in #164. If the defaults
were already deleted, recreate the nine names (values from
`fleet-ops/labels.json`) so the imports resolve, then let the next apply
converge.

Then `plan`, review, `apply`. The repo is created wired to fleet policy — squash
-only, auto-merge, spine topics, branch ruleset, Tidewater labels — rather than
drifting until someone remembers to sweep it.

### Changing fleet-wide policy

Edit `locals.tf`. `merge_policy`, `spine_topics`, and the squash commit-message
mode are single values that move all fifteen repos in one reviewable diff. That
is the point of keeping them out of `repos.json`.

### Retiring a repo

`prevent_destroy` means you cannot do this by deleting the entry. Archiving is
the fleet's actual retirement path anyway (`office-presence`,
`workstation-bootstrap`, `site-pitzilabs-dev` all went that way), and an
archived repo is read-only — Terraform can no longer manage its settings.

So: archive the repo, then remove it from `repos.json`, `required-checks.json`
and `brand/fleet.json`, and `terraform state rm` its resources in the same PR.
The state removal is the deliberate step that says "this is intentional."

> **Transfers, not retirements** (`reference-checker` 2026-08-17, `music-curator`
> 2026-10-13): a repo leaving for another owner follows the same path without the
> archive step. Remove its rows in a PR; run `terraform state rm` for its
> resources (fourteen per repo since ADR-0013's two review labels: the
> repository, the merge gate, the ruleset, eleven labels) right before that PR merges, so no plan runs in between, since a plan
> that sees a configured repo missing from state proposes creating it again;
> transfer only after the merge. Transferring first leaves config declaring a
> repo the org no longer has, with the same result (#146).

### The merge gate — every merge to `main` lands through an owner/admin

`protection.tf` puts a classic branch-protection **push allowlist** on `main`
in every public repo: only `cpitzi` (org owner) can update the ref — direct
push or PR merge. Contributors work from forks and open PRs; an owner reviews
and arms auto-merge. No permission level reaches `main` — the allowlist, not
the permission level, decides who updates the ref. The three uvularia
template repos also admit the `lentago-template-sync` App, so its sync PRs can
arm auto-merge (#224, #225). `gate_extra_allowances` in `locals.tf` is the
extension point, and its comment records what GitHub will and will not accept
there.

Two things about the shape that look odd and are load-bearing:

- **It is classic branch protection, not a ruleset `update` rule.** Rulesets
  gate by *bypass*, and GitHub's async auto-merge path does not honor
  `bypass_actors` — a PR whose merge depends on a bypass sits `BLOCKED`
  forever (community discussions #162623, #113172). That would kill the
  fleet's arm-auto-merge convention. A push *allowlist* is evaluated
  transparently for allowed users, so `gh pr merge --auto` keeps working.
- **It declares nothing but the allowlist.** PR-required, squash-only,
  required checks, and force-push/deletion protection all stay in the `main`
  ruleset (`rulesets.tf`) — the two layers compose, and duplicating a rule in
  both would mean two places to drift.

**The built-in GitHub Actions app cannot be on the allowlist.** Classic
protection accepts only users, teams, and GitHub Apps *installed* on the repo
as push actors. The identity behind `GITHUB_TOKEN` is not an installation, and
GitHub refuses it on purpose (community discussion #25305 — otherwise any
collaborator could reach `main` by authoring a workflow). The mutation drops an
ineligible actor *silently*: the apply reports success, the read-back lacks the
actor, and the next plan proposes it again. That is how an allowance meant to
keep music-curator's follow-fold bot merge working sat in this module as a
perpetual diff from 2026-08-12 to 2026-08-22, re-"applied" on every merge
(#148; the earlier diagnosis in #98, a node-id format problem, was wrong). A
workflow that must update `main` needs a real identity — a dedicated GitHub App
installed on that repo, allowlisted here by its `A_…` node id, or a PAT of an
allowed user; music-curator#87 owns that decision for follow-fold.

After changing the gate, verify auto-merge still arms and fires on the next
routine PR before trusting it fleet-wide — the failure mode is silent
(a PR that just never merges). The apply job's post-apply **convergence
check** (`terraform plan -detailed-exitcode` immediately after `apply`) covers
the other silent failure: a change GitHub accepted and did not keep is now a
red run, not a green one.

### Required checks — the one rule Terraform cannot enforce

**Never require a context whose workflow is path-filtered at the `on:` level.**
A required check whose workflow never triggers is held "Expected" forever and
deadlocks every non-matching PR. Contexts must be the exact check-run names, and
the producing workflow must be **merged to `main` and observed green on a real
PR before** it is required here.

`fleet-apply.sh --require-checks` preflighted every context against live check
runs and refused to require an unproven one. Terraform has no equivalent — it
will happily apply a context that never reports. Keep using the script's
read-only check as the preflight:

```bash
../fleet-ops/fleet-apply.sh --repo NAME     # reports req-checks drift both ways
```

What Terraform *does* fix is the other half of that history
(lentago/.github#71): the script PUT a wholesale replacement, so a live context
missing from the file vanished silently. Here a dropped context is a line
disappearing from `required-checks.json` in a reviewable diff, and the plan
names the removal before anyone merges it.

## Adoption record

Adopted 2026-08-11 against the live fleet. `import` blocks in `imports.tf` cover
every existing resource; the acceptance test was a plan that changed nothing it
was not meant to:

```
Plan: 189 to import, 0 to add, 25 to change, 0 to destroy.
```

189 imports = 16 repositories + 15 rulesets + 158 labels, all resolved. Of the
25 changes, 16 were the provider-only flags `archive_on_destroy` and
`ignore_vulnerability_alerts_during_read` materialising in state (no API call).
The remaining 9 labels and 1 repository were all **`myosotis`** — the one repo
`fleet-apply.sh` had never successfully swept, because it is private:

- stock GitHub label colors, never recolored to Tidewater
- merge commits and rebase merges still enabled; no delete-branch-on-merge
- no `lentago`/`claude` spine topics

Every public repo planned clean. That delta is the module's first apply, and it
is a drift correction rather than a policy change.

> **Update 2026-08-12:** `myosotis` was transferred out of the org to a personal
> account before the module's first apply, and its rows were removed from
> `repos.json` — the first-apply plan is now 15 repositories, and the myosotis
> drift-correction delta described above no longer applies.

> **First apply executed 2026-08-12:**
> `Plan: 190 to import, 16 to add, 26 to change, 0 to destroy.` — 16 repos +
> 16 rulesets + 158 labels imported (asclepias included, its ruleset id added
> in #97), the 16 merge-gate branch protections created (#96), and the changes
> were provider-flag materialisations plus asclepias's stock labels recoloring
> to Tidewater. One defect surfaced in verification: the GitHub Actions app
> allowance on music-curator was **silently dropped**. It was diagnosed at the
> time as a node-id format problem and "fixed" in #98 by re-declaring the app
> with its next-format (`A_…`) id. That diagnosis was wrong — the built-in
> Actions app is not an eligible push actor in any id format (see *The merge
> gate* above) — and #98 left a perpetual diff that every apply re-attempted
> until the allowance was removed on 2026-08-22 (#148). The verification step
> stands: after adding any actor to an allowlist, confirm it landed —
> `gh api repos/lentago/<repo>/branches/main/protection --jq '.restrictions.apps[].slug'`.

## Known asymmetries

Three things are seeded live-faithful rather than normalised, so that adoption
plans clean. Each is a one-line follow-up, not a migration:

- **`model_labels`** — four repos (betula, drosera, homeassistant-config,
  reference-checker) carry `model:haiku` + `model:opus` but not `model:sonnet`,
  which routes most work. Looks like an artefact of when each was set up.
- **`suggest_branch_update`** — true on 7 of 16 repos with no visible pattern.
- **`squash_commit_message = COMMIT_MESSAGES`** — the squash commit body is the
  concatenated branch commits, not the PR body. The fleet PR convention says the
  PR body "becomes the squash-merge commit message," which this setting does not
  actually deliver; `PR_BODY` would.

Making any of them uniform is an edit to `repos.json` or `locals.tf` and a plan
that says exactly which repos move.

# Lentago Labs Fleet Report

> [!NOTE]
> **Co-authored with [Claude](https://claude.ai)** (Repo Claude, the Lentago Labs fleet steward). Auto-generated weekly from the fleet's public GitHub state (issues, pull requests and `cloc` over public repo contents) and from availability probes of the public sites. Issue and pull-request titles are printed as written, so they can name hosts, guests and other on-prem detail (on-prem: the machines in our own building) that is already public on the issue itself. A prettier, editorialised copy renders on the on-prem LAN.

**Generated:** 2026-12-28 21:48 UTC · Scope: the **26 active** `lentago` repos (archived repos frozen &amp; excluded) · Activity window: last 30 days (since 2026-11-28).

## Snapshot

| Open issues | PRs merged (30d) | Issues closed (30d) | Code (incl. instructions) | Instruction-markdown |
|---:|---:|---:|---:|---:|
| **249** | 375 | 175 | **189,388** | 2,754 (20 files) |

The fleet's hand-maintained natural-language instruction surface (**2,754 lines** across 20 files) is among the largest "languages" in the code base — `reference-checker` alone is almost entirely prompt-program source.

---

## Open issues — 249 across 18 repos

**By type:** 32 Bug · 106 Feature · 39 Risk · 66 Debt · **6 untyped**

*Type* is the kind of work. A **Bug** behaves differently from what was intended, a **Feature** adds something that does not exist yet, a **Risk** reduces an exposure, and **Debt** is upkeep owed on something that works. A dash means the issue has no type yet, which is to say nobody has triaged it. *Opened* is the day the issue was filed. The **21** rows marked **Epic** are tracking issues. An epic's work items (its sub-issues, which can sit in other repos) are in a collapsible list under its repo's table, with the date each was opened and closed. An epic with no list tracks its work in a checklist; the [epics report](epics.md) shows that, along with progress and the merged work.

### .github — 43 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [420](https://github.com/lentago/.github/issues/420) | Risk | [renewal] Fastmail — annual subscription — due 2027-01-20 | 2026-12-21 |
| [416](https://github.com/lentago/.github/issues/416) | Debt | Codify the agent-pr-verdict Actions event policy (pull_request_target) once the GitHub provider supports Actions policies | 2026-12-09 |
| [414](https://github.com/lentago/.github/issues/414) | Feature | ADR-0013 revisit: a required, model-free review-gate on the six apply-on-merge repos | 2026-12-01 |
| [384](https://github.com/lentago/.github/issues/384) | Risk | Local agent sessions act under the operator's login, so login-based holds cannot tell them apart | 2026-11-30 |
| [368](https://github.com/lentago/.github/issues/368) | Debt | voice.md: name the org profile's reader, and drop em-dashes from canonical blocks | 2026-11-23 |
| [359](https://github.com/lentago/.github/issues/359) | Risk | Merge gate: enforce_admins so org owners can't pass the push allowlist unnamed | 2026-11-18 |
| [343](https://github.com/lentago/.github/issues/343) | Debt | Disclosure surfaces that name only Claude, after ADR-0015 (peer worker runtimes) | 2026-11-13 |
| [331](https://github.com/lentago/.github/issues/331) | Feature | Adoption receipt: one recorded run of the lock-in ledger from a clean clone | 2026-11-04 |
| [329](https://github.com/lentago/.github/issues/329) | Bug | Census: surface a failed cloc run instead of skipping the repo; add --timeout 0 to the hand-run language-census recipe | 2026-11-04 |
| [319](https://github.com/lentago/.github/issues/319) | Risk | agent-pr-gate verdict: a per-check source in rulesets.tf and a main-only agent-pr-gate environment per gated repo (shared-workflows#97) | 2026-11-02 |
| [318](https://github.com/lentago/.github/issues/318) | Risk | **Epic** · Security review 2026-11-02: fleet follow-through | 2026-11-02 |
| [313](https://github.com/lentago/.github/issues/313) | Debt | Voice guide: the pull-request definition says "someone else reviews", which the solo-operator merge promise doesn't keep | 2026-11-02 |
| [307](https://github.com/lentago/.github/issues/307) | Risk | Immutable releases for shared-workflows once the provider supports it | 2026-11-01 |
| [304](https://github.com/lentago/.github/issues/304) | Debt | **Epic** · External review 2026-11-01: fleet follow-through | 2026-11-01 |
| [286](https://github.com/lentago/.github/issues/286) | Risk | **Epic** · Fleet secrets handling (ADR-0011): the follow-through | 2026-10-30 |
| [285](https://github.com/lentago/.github/issues/285) | Debt | **Epic** · Rename debt: the tier 3–4 renames still open across the fleet | 2026-10-30 |
| [282](https://github.com/lentago/.github/issues/282) | Bug | brand: genus marks render with black-filled leaves in banners and social cards | 2026-10-29 |
| [253](https://github.com/lentago/.github/issues/253) | Feature | Offering: Offboarding drill — the access register made real | 2026-10-12 |
| [252](https://github.com/lentago/.github/issues/252) | Feature | Offering: Backup with a receipt — object-locked copies and a drilled restore | 2026-10-12 |
| [251](https://github.com/lentago/.github/issues/251) | Feature | Offering: Email trust receipt — SPF, DKIM and DMARC as code, an MFA audit, the phishing habit | 2026-10-12 |
| [249](https://github.com/lentago/.github/issues/249) | Feature | Offering: Board pack — a one-page monthly operations report the board actually reads | 2026-10-09 |
| [248](https://github.com/lentago/.github/issues/248) | Feature | Offering: EOL radar — support end dates open Issues before they bite | 2026-10-09 |
| [247](https://github.com/lentago/.github/issues/247) | Feature | Offering: Accessible by default — every page checked, a receipt per build | 2026-10-09 |
| [243](https://github.com/lentago/.github/issues/243) | Risk | Credential register: every fleet credential's store, scope, issuer and expiry (names only) | 2026-10-07 |
| [242](https://github.com/lentago/.github/issues/242) | Risk | Re-mint two over-broad GitHub tokens: FLEET_REPORTS_TOKEN and the workstation PAT | 2026-10-07 |
| [239](https://github.com/lentago/.github/issues/239) | Bug | brand: shared-workflows' OpenSSF Scorecard badge sits inside the generated README header block | 2026-10-07 |
| [235](https://github.com/lentago/.github/issues/235) | Feature | **Epic** · Genus marks for the eight unmarked species | 2026-10-07 |
| [201](https://github.com/lentago/.github/issues/201) | Bug | terraform: adding a repo from repos.json — default labels (422), no first commit without a template, labels on first apply | 2026-10-03 |
| [200](https://github.com/lentago/.github/issues/200) | Feature | Offering: uvularia — client-owned records vault, source-linked Ask, live compliance board (supersedes #128) | 2026-10-03 |
| [196](https://github.com/lentago/.github/issues/196) | Feature | Offering: help-desk starter for a private repo — issue forms, labels, a board | 2026-10-01 |
| [195](https://github.com/lentago/.github/issues/195) | Feature | Offering: sensor trip opens a work order — epigaea alert to GitHub Issue | 2026-10-01 |
| [134](https://github.com/lentago/.github/issues/134) | Feature | **Epic** · Offerings roadmap — tracking epic (refreshed 2026-10-06) | 2026-08-16 |
| [133](https://github.com/lentago/.github/issues/133) | Feature | Offering: Ops-in-a-Box — the miniature estate starter kit | 2026-08-16 |
| [132](https://github.com/lentago/.github/issues/132) | Feature | Spike: volunteer-ops scheduling — evaluate, don't build (decision memo) | 2026-08-16 |
| [131](https://github.com/lentago/.github/issues/131) | Feature | Offering: privacy posture kit for newly covered orgs | 2026-08-16 |
| [130](https://github.com/lentago/.github/issues/130) | Feature | Offering: funder-report fact pipeline | 2026-08-16 |
| [129](https://github.com/lentago/.github/issues/129) | Feature | Offering: cold-chain & facilities telemetry kit | 2026-08-16 |
| [127](https://github.com/lentago/.github/issues/127) | Feature | Guide page: AI-with-receipts — the reviewed-merge operating model, written for the one reader (ships in lupinus) | 2026-08-16 |
| [126](https://github.com/lentago/.github/issues/126) | Feature | Offering: Institutional Memory kit — the uvularia Ask box on a private lupinus vault | 2026-08-16 |
| [125](https://github.com/lentago/.github/issues/125) | Feature | Offering: Insurance-Receipts Pack — controls with evidence exhaust | 2026-08-16 |
| [124](https://github.com/lentago/.github/issues/124) | Feature | Offering: Digital Custody audit — ownership insurance for the org's presence | 2026-08-16 |
| [123](https://github.com/lentago/.github/issues/123) | Feature | Offering: Liberation Pipeline — SaaS-export collectors + restore drills | 2026-08-16 |
| [122](https://github.com/lentago/.github/issues/122) | Feature | Offering: Good-Standing Kit — registry reconciliation on the uvularia vault (MA pack first) | 2026-08-16 |

<details><summary><b>Epic #134</b> · Offerings roadmap — tracking epic (refreshed 2026-10-06) · opened 2026-08-16 · 18 of 51 work items closed</summary>

- ⬜ [.github#122](https://github.com/lentago/.github/issues/122) Offering: Good-Standing Kit — registry reconciliation on the uvularia vault (MA pack first) _(opened 2026-08-16)_
- ⬜ [.github#123](https://github.com/lentago/.github/issues/123) Offering: Liberation Pipeline — SaaS-export collectors + restore drills — 0/1 sub-issues closed _(opened 2026-08-16)_
  - ⬜ [betula#126](https://github.com/lentago/betula/issues/126) Liberation Pipeline: SaaS-export collectors + restore drills, as betula clients (lentago/.github#123) _(opened 2026-10-07)_
- ⬜ [.github#124](https://github.com/lentago/.github/issues/124) Offering: Digital Custody audit — ownership insurance for the org's presence _(opened 2026-08-16)_
- ⬜ [.github#125](https://github.com/lentago/.github/issues/125) Offering: Insurance-Receipts Pack — controls with evidence exhaust — 0/5 sub-issues closed _(opened 2026-08-16)_
  - ⬜ [.github#251](https://github.com/lentago/.github/issues/251) Offering: Email trust receipt — SPF, DKIM and DMARC as code, an MFA audit, the phishing habit — 0/1 sub-issues closed _(opened 2026-10-12)_
    - ⬜ [solidago#167](https://github.com/lentago/solidago/issues/167) DMARC posture on our own domains first (precondition for the Email Trust kit) _(opened 2026-08-16)_
  - ⬜ [.github#252](https://github.com/lentago/.github/issues/252) Offering: Backup with a receipt — object-locked copies and a drilled restore _(opened 2026-10-12)_
  - ⬜ [.github#253](https://github.com/lentago/.github/issues/253) Offering: Offboarding drill — the access register made real _(opened 2026-10-12)_
  - ⬜ [uvularia#95](https://github.com/lentago/uvularia/issues/95) Retention ledger as an obligation pack: the org's own retention policy evaluated against live retention _(opened 2026-10-12)_
- ⬜ [.github#126](https://github.com/lentago/.github/issues/126) Offering: Institutional Memory kit — the uvularia Ask box on a private lupinus vault _(opened 2026-08-16)_
- ⬜ [.github#127](https://github.com/lentago/.github/issues/127) Guide page: AI-with-receipts — the reviewed-merge operating model, written for the one reader (ships in lupinus) _(opened 2026-08-16)_
- ⬜ [.github#129](https://github.com/lentago/.github/issues/129) Offering: cold-chain & facilities telemetry kit _(opened 2026-08-16)_
- ⬜ [.github#130](https://github.com/lentago/.github/issues/130) Offering: funder-report fact pipeline _(opened 2026-08-16)_
- ⬜ [.github#131](https://github.com/lentago/.github/issues/131) Offering: privacy posture kit for newly covered orgs _(opened 2026-08-16)_
- ⬜ [.github#132](https://github.com/lentago/.github/issues/132) Spike: volunteer-ops scheduling — evaluate, don't build (decision memo) _(opened 2026-08-16)_
- ⬜ [.github#133](https://github.com/lentago/.github/issues/133) Offering: Ops-in-a-Box — the miniature estate starter kit _(opened 2026-08-16)_
- ⬜ [.github#195](https://github.com/lentago/.github/issues/195) Offering: sensor trip opens a work order — epigaea alert to GitHub Issue _(opened 2026-10-01)_
- ⬜ [.github#196](https://github.com/lentago/.github/issues/196) Offering: help-desk starter for a private repo — issue forms, labels, a board _(opened 2026-10-01)_
- ⬜ [.github#200](https://github.com/lentago/.github/issues/200) Offering: uvularia — client-owned records vault, source-linked Ask, live compliance board (supersedes #128) — 18/20 sub-issues closed _(opened 2026-10-03)_
  - ⬜ [uvularia#57](https://github.com/lentago/uvularia/issues/57) Records need an event time, and deadlines a local timezone, for lead rules to match the statute for evening meetings _(opened 2026-10-04)_
  - ⬜ [uvularia#92](https://github.com/lentago/uvularia/issues/92) Phase 3 — consumers: the vault-side contract for the funder-report pipeline and Good-Standing reconciliation _(opened 2026-10-09)_
  - ✅ [drosera#218](https://github.com/lentago/drosera/issues/218) uvularia pipeline pane: the left-to-right dashboard and its alert rules, provisioned for a client's own Grafana Cloud stack _(opened 2026-10-04, closed 2026-10-04)_
  - ✅ [solidago#195](https://github.com/lentago/solidago/issues/195) uvularia demo sandbox: an isolated OIDC role, permissions boundary, and state key for the demonstration Ask function _(opened 2026-10-03, closed 2026-10-03)_
  - ✅ [uvularia#2](https://github.com/lentago/uvularia/issues/2) Phase 0 · core: record and obligation schemas _(opened 2026-10-03, closed 2026-10-03)_
  - ✅ [uvularia#3](https://github.com/lentago/uvularia/issues/3) Phase 0 · core: validate.py (schema, links, privacy tripwires, no-delete, visibility) _(opened 2026-10-03, closed 2026-10-03)_
  - ✅ [uvularia#4](https://github.com/lentago/uvularia/issues/4) Phase 0 · core: evaluate.py — obligations → standing.json _(opened 2026-10-03, closed 2026-10-03)_
  - ✅ [uvularia#5](https://github.com/lentago/uvularia/issues/5) Phase 0 · obligations pack: Massachusetts (Open Meeting Law, charities filing, condo statute) _(opened 2026-10-03, closed 2026-10-03)_
  - ✅ [uvularia#6](https://github.com/lentago/uvularia/issues/6) Phase 0 · templates/records: the vault template _(opened 2026-10-03, closed 2026-10-03)_
  - ✅ [uvularia#7](https://github.com/lentago/uvularia/issues/7) Phase 0 · intake door: GitHub Issue form → scaffolded PR _(opened 2026-10-03, closed 2026-10-03)_
  - ✅ [uvularia#8](https://github.com/lentago/uvularia/issues/8) Phase 0 · templates/site: the public "Is it posted?" board _(opened 2026-10-03, closed 2026-10-03)_
  - ✅ [uvularia#9](https://github.com/lentago/uvularia/issues/9) Phase 0 · demo: org.yaml + seed.py + Stillwater Brook records (ADR-0001) _(opened 2026-10-03, closed 2026-10-03)_
  - ✅ [uvularia#10](https://github.com/lentago/uvularia/issues/10) Phase 0 · ADOPTION.md, timed dry-run, and the first receipt _(opened 2026-10-03, closed 2026-10-03)_
  - ✅ [uvularia#11](https://github.com/lentago/uvularia/issues/11) Phase 0 · lupinus picker row and lentago.dev receipt _(opened 2026-10-03, closed 2026-10-03)_
  - ✅ [uvularia#33](https://github.com/lentago/uvularia/issues/33) Phase 1 · templates/ask-rules: the governance template and its eval gate _(opened 2026-10-03, closed 2026-10-03)_
  - ✅ [uvularia#34](https://github.com/lentago/uvularia/issues/34) Phase 1 · Ask function: mitchella as a serverless runtime in the client's account _(opened 2026-10-03, closed 2026-10-03)_
  - ✅ [uvularia#35](https://github.com/lentago/uvularia/issues/35) Phase 1 · templates/site: the Ask widget with verified citations _(opened 2026-10-03, closed 2026-10-04)_
  - ✅ [uvularia#36](https://github.com/lentago/uvularia/issues/36) Phase 1 · board history: show lateness over time, not only the current standing _(opened 2026-10-03, closed 2026-10-03)_
  - ✅ [uvularia#52](https://github.com/lentago/uvularia/issues/52) Phase 2 · emit one event per pipeline stage to the client's Grafana Cloud Loki _(opened 2026-10-04, closed 2026-10-04)_
  - ✅ [uvularia#53](https://github.com/lentago/uvularia/issues/53) Phase 2 · alerts open GitHub Issues: stale served digest, obligation gone amber, cap at 80 % _(opened 2026-10-04, closed 2026-10-04)_
- ⬜ [.github#247](https://github.com/lentago/.github/issues/247) Offering: Accessible by default — every page checked, a receipt per build — 0/2 sub-issues closed _(opened 2026-10-09)_
  - ⬜ [site-icecreamtofightwith-com#158](https://github.com/lentago/site-icecreamtofightwith-com/issues/158) Tier accent swatches fail WCAG AA contrast as chip/step backgrounds (design decision needed) _(opened 2026-08-16)_
  - ⬜ [site-lentago-dev#67](https://github.com/lentago/site-lentago-dev/issues/67) a11y gate ignores `color-contrast`: the Tidewater palette fails 4.5:1 at the design-token level _(opened 2026-08-26)_
- ⬜ [.github#248](https://github.com/lentago/.github/issues/248) Offering: EOL radar — support end dates open Issues before they bite _(opened 2026-10-09)_
- ⬜ [.github#249](https://github.com/lentago/.github/issues/249) Offering: Board pack — a one-page monthly operations report the board actually reads _(opened 2026-10-09)_
- ⬜ [brasenia#41](https://github.com/lentago/brasenia/issues/41) Lobby-pane variant: a visitor-facing screen in a client's own front room _(opened 2026-10-09)_
- ⬜ [drosera#197](https://github.com/lentago/drosera/issues/197) "Are we open" single source of truth _(opened 2026-08-16)_
- ⬜ [drosera#272](https://github.com/lentago/drosera/issues/272) Notification-sink contract: one event shape, four sinks, "who gets the call" as a file _(opened 2026-10-12)_
- ⬜ [kalmia#107](https://github.com/lentago/kalmia/issues/107) Donated-hardware refresh profiles (new client class) — 0/1 sub-issues closed _(opened 2026-08-16)_
  - ⬜ [kalmia#151](https://github.com/lentago/kalmia/issues/151) OS stance for a nonprofit fleet; ChromeOS Flex as the first donated-hardware profile _(opened 2026-10-12)_
- ⬜ [monarda#17](https://github.com/lentago/monarda/issues/17) Processor presets in the donate block, each with a sandbox walkthrough; one of them is the #5 receipt _(opened 2026-10-12)_

</details>

<details><summary><b>Epic #235</b> · Genus marks for the eight unmarked species · opened 2026-10-07 · 0 of 2 work items closed</summary>

- ⬜ [.github#239](https://github.com/lentago/.github/issues/239) brand: shared-workflows' OpenSSF Scorecard badge sits inside the generated README header block _(opened 2026-10-07)_
- ⬜ [.github#282](https://github.com/lentago/.github/issues/282) brand: genus marks render with black-filled leaves in banners and social cards _(opened 2026-10-29)_

</details>

<details><summary><b>Epic #285</b> · Rename debt: the tier 3–4 renames still open across the fleet · opened 2026-10-30 · 5 of 13 work items closed</summary>

- ⬜ [betula#89](https://github.com/lentago/betula/issues/89) Complete the firewalla-axiom-pipeline → betula rename on-device _(opened 2026-07-21)_
- ⬜ [drosera#169](https://github.com/lentago/drosera/issues/169) Complete the homelab-observability → drosera rename through CI and hosts — 2/3 sub-issues closed _(opened 2026-07-21)_
  - ⬜ [solidago#223](https://github.com/lentago/solidago/issues/223) docs: list the betula and drosera cross-repo roles in ADOPTION.md, and scope BOOTSTRAP's locking note to solidago's own backend _(opened 2026-10-30)_
  - ✅ [drosera#299](https://github.com/lentago/drosera/issues/299) On or after 2026-11-06: remove LXC 105's pre-move Alloy volume and unit copies (#169) _(opened 2026-10-30, closed 2026-11-12)_
  - ✅ [solidago#221](https://github.com/lentago/solidago/issues/221) On or after 2026-11-06: retire the pre-rename drosera Terraform role and state key (drosera#169 Phase 3) _(opened 2026-10-30, closed 2026-11-12)_
- ⬜ [drosera#282](https://github.com/lentago/drosera/issues/282) Migrate the cluster="lentago-lab" label value to "onprem" across emitters _(opened 2026-10-14)_
- ⬜ [epigaea#518](https://github.com/lentago/epigaea/issues/518) Complete the epigaea rename through runtime (tiers 3–4) _(opened 2026-08-17)_
- ⬜ [kalmia#158](https://github.com/lentago/kalmia/issues/158) Rename the Proxmox cluster "homelab-cluster" to "onprem" (tier 4) _(opened 2026-10-14)_
- ⬜ [osmunda#16](https://github.com/lentago/osmunda/issues/16) Move n8n from n8n.lab.lentago.dev to n8n.onprem.lentago.dev _(opened 2026-10-14)_
- ✅ [claytonia#65](https://github.com/lentago/claytonia/issues/65) Complete the bullpen → claytonia rename on-host — 1/2 sub-issues closed _(opened 2026-07-21, closed 2026-11-04)_
  - ⬜ [claytonia#157](https://github.com/lentago/claytonia/issues/157) gitops: the loop never notices its own installed copy drifting from the checkout _(opened 2026-10-30)_
  - ✅ [kalmia#228](https://github.com/lentago/kalmia/issues/228) forge: the egress check passes on DNS alone _(opened 2026-10-30, closed 2026-11-04)_
- ✅ [epigaea#533](https://github.com/lentago/epigaea/issues/533) Rename the lentago-lab-status dashboard and the pitzilabs_homelab_observability sensor _(opened 2026-10-14, closed 2026-12-09)_

</details>

<details><summary><b>Epic #286</b> · Fleet secrets handling (ADR-0011): the follow-through · opened 2026-10-30 · 4 of 16 work items closed</summary>

- ⬜ [.github#242](https://github.com/lentago/.github/issues/242) Re-mint two over-broad GitHub tokens: FLEET_REPORTS_TOKEN and the workstation PAT _(opened 2026-10-07)_
- ⬜ [.github#243](https://github.com/lentago/.github/issues/243) Credential register: every fleet credential's store, scope, issuer and expiry (names only) _(opened 2026-10-07)_
- ⬜ [.github#359](https://github.com/lentago/.github/issues/359) Merge gate: enforce_admins so org owners can't pass the push allowlist unnamed _(opened 2026-11-18)_
- ⬜ [betula#159](https://github.com/lentago/betula/issues/159) terraform plan: run only when the triggering actor is the maintainer (.github#352 guard) _(opened 2026-11-18)_
- ⬜ [claytonia#251](https://github.com/lentago/claytonia/issues/251) terraform plan: run only when the triggering actor is the maintainer (.github#352 guard) _(opened 2026-11-18)_
- ⬜ [drosera#334](https://github.com/lentago/drosera/issues/334) terraform plan: run only when the triggering actor is the maintainer (.github#352 guard) _(opened 2026-11-18)_
- ⬜ [kalmia#329](https://github.com/lentago/kalmia/issues/329) terraform plan: run only when the triggering actor is the maintainer (.github#352 guard) _(opened 2026-11-18)_
- ⬜ [osmunda#12](https://github.com/lentago/osmunda/issues/12) Decide how Flux-managed workloads receive secrets, before the n8n cutover _(opened 2026-10-07)_
- ⬜ [solidago#149](https://github.com/lentago/solidago/issues/149) Rotating a Lambda's Axiom token requires an unrelated apply to take effect _(opened 2026-07-25)_
- ⬜ [solidago#220](https://github.com/lentago/solidago/issues/220) iam: give the cross-repo Terraform pipeline roles a read-only plan path _(opened 2026-10-30)_
- ⬜ [solidago#222](https://github.com/lentago/solidago/issues/222) monitoring: pass the alert recipient as a sensitive variable, out of committed config and public plan output _(opened 2026-10-30)_
- ⬜ [solidago#285](https://github.com/lentago/solidago/issues/285) terraform plan: run only when the triggering actor is the maintainer (.github#352 guard) _(opened 2026-11-18)_
- ✅ [.github#225](https://github.com/lentago/.github/issues/225) FLEET_ADMIN_TOKEN cannot resolve GitHub App node ids: merge-gate App allowances are unmanageable by Terraform _(opened 2026-10-04, closed 2026-11-30)_
- ✅ [.github#271](https://github.com/lentago/.github/issues/271) [renewal] FLEET_REPORTS_TOKEN — fine-grained PAT expiry — due 2026-10-30 _(opened 2026-10-16, closed 2026-11-12)_
- ✅ [solidago#156](https://github.com/lentago/solidago/issues/156) Split plan/apply OIDC environments so the terraform environment can carry a branch policy _(opened 2026-07-25, closed 2026-11-02)_
- ✅ [solidago#213](https://github.com/lentago/solidago/issues/213) Fail the apply when an out-of-band secret still holds its placeholder _(opened 2026-10-07, closed 2026-11-29)_

</details>

<details><summary><b>Epic #304</b> · External review 2026-11-01: fleet follow-through · opened 2026-11-01 · 23 of 31 work items closed</summary>

- ⬜ [.github#307](https://github.com/lentago/.github/issues/307) Immutable releases for shared-workflows once the provider supports it _(opened 2026-11-01)_
- ⬜ [.github#313](https://github.com/lentago/.github/issues/313) Voice guide: the pull-request definition says "someone else reviews", which the solo-operator merge promise doesn't keep _(opened 2026-11-02)_
- ⬜ [solidago#233](https://github.com/lentago/solidago/issues/233) Adoption receipt: one supervised cold run in a fresh AWS account _(opened 2026-11-01)_
- ⬜ [solidago#237](https://github.com/lentago/solidago/issues/237) iam: one shared deploy role and task role span every site, so a trusted site repo can roll any service _(opened 2026-11-01)_
- ⬜ [solidago#239](https://github.com/lentago/solidago/issues/239) uvularia-demo SSM slots use the aws/ssm key, which any ReadOnlyAccess principal can decrypt _(opened 2026-11-01)_
- ⬜ [solidago#240](https://github.com/lentago/solidago/issues/240) Terraform CI roles can read every stack's state in the shared tfstate bucket (Bucket Key blocks per-object KMS scoping) _(opened 2026-11-02)_
- ⬜ [uvularia#123](https://github.com/lentago/uvularia/issues/123) Ask: make the unsourced-answer fallback reply a rules-side setting _(opened 2026-11-02)_
- ⬜ [uvularia#126](https://github.com/lentago/uvularia/issues/126) demo: carry the public-at-once wording (#114) into the demo's own templates _(opened 2026-11-02)_
- ✅ [.github#305](https://github.com/lentago/.github/issues/305) Tag ruleset for shared-workflows: forbid deleting or moving v* tags _(opened 2026-11-01, closed 2026-11-01)_
- ✅ [.github#306](https://github.com/lentago/.github/issues/306) ADR: the merge promise, humans approve agent PRs, policy-owned merges for routines and session-armed PRs _(opened 2026-11-01, closed 2026-11-02)_
- ✅ [.github#310](https://github.com/lentago/.github/issues/310) uvularia repo description and banner alt still say "grounded Ask"; align with the source-linked wording _(opened 2026-11-02, closed 2026-11-02)_
- ✅ [.github#311](https://github.com/lentago/.github/issues/311) Codify solidago's GitHub environments: terraform with a main-only branch policy, terraform-plan with no rules _(opened 2026-11-02, closed 2026-11-02)_
- ✅ [.github#312](https://github.com/lentago/.github/issues/312) fleet-reports.yml: arm the refresh PR on its pushed head and drop the immediate-merge fallback _(opened 2026-11-02, closed 2026-11-29)_
- ✅ [.github#316](https://github.com/lentago/.github/issues/316) ADR-0009: add an amendment note that the Ask box is now called source-linked, not grounded _(opened 2026-11-02, closed 2026-11-29)_
- ✅ [asclepias#26](https://github.com/lentago/asclepias/issues/26) estate-atlas: replace "humans own every merge" with the ADR-0014 wording _(opened 2026-11-01, closed 2026-11-02)_
- ✅ [drosera#300](https://github.com/lentago/drosera/issues/300) README: replace "humans own every merge" with the ADR-0014 wording _(opened 2026-11-01, closed 2026-11-02)_
- ✅ [shared-workflows#88](https://github.com/lentago/shared-workflows/issues/88) ADR-0005: 'immutable' is a convention until the tag ruleset lands; say so and reference it _(opened 2026-11-01, closed 2026-11-02)_
- ✅ [shared-workflows#90](https://github.com/lentago/shared-workflows/issues/90) PR-workflow text: arm the checked head; a runner-App PR needs a human approval (.github ADR-0014) _(opened 2026-11-01, closed 2026-11-04)_
- ✅ [site-lentago-dev#111](https://github.com/lentago/site-lentago-dev/issues/111) Copy: response-time and migration promises match the support page; form labels lead with the task _(opened 2026-11-01, closed 2026-11-01)_
- ✅ [site-lentago-dev#112](https://github.com/lentago/site-lentago-dev/issues/112) Front page: three need-based doors above the suite map (draft PR for review) _(opened 2026-11-01, closed 2026-11-30)_
- ✅ [site-pondviewlane-com#99](https://github.com/lentago/site-pondviewlane-com/issues/99) Sync the Ask handler reference copy: key read from SSM (solidago#230) _(opened 2026-11-01, closed 2026-11-29)_
- ✅ [solidago#229](https://github.com/lentago/solidago/issues/229) iam: drop Terraform state and KMS access from the app deploy role _(opened 2026-11-01, closed 2026-11-01)_
- ✅ [solidago#230](https://github.com/lentago/solidago/issues/230) ask-lambda: read the Anthropic key from SSM at runtime instead of a Terraform variable, then rotate it _(opened 2026-11-01, closed 2026-11-02)_
- ✅ [solidago#231](https://github.com/lentago/solidago/issues/231) rds: module header says deletion protection is enabled; the code sets it off _(opened 2026-11-01, closed 2026-11-01)_
- ✅ [solidago#232](https://github.com/lentago/solidago/issues/232) docs: BOOTSTRAP and ADOPTION drift from the code (backend file, state key, required check, role bootstrap order) _(opened 2026-11-01, closed 2026-11-01)_
- ✅ [uvularia#114](https://github.com/lentago/uvularia/issues/114) Records template: say that issues, branches and attachments in the public repository are visible at once _(opened 2026-11-01, closed 2026-11-02)_
- ✅ [uvularia#115](https://github.com/lentago/uvularia/issues/115) Board standing goes stale between publishes: re-evaluate on a schedule and show when it was evaluated _(opened 2026-11-01, closed 2026-11-02)_
- ✅ [uvularia#116](https://github.com/lentago/uvularia/issues/116) Massachusetts pack: label proxy rules as operational reminders, add 2027 holidays, fail unknown on a missing holiday year _(opened 2026-11-01, closed 2026-11-02)_
- ✅ [uvularia#117](https://github.com/lentago/uvularia/issues/117) Ask function: require a valid source for an answered reply, call it source-linked, disclose question logging _(opened 2026-11-01, closed 2026-11-02)_
- ✅ [uvularia#118](https://github.com/lentago/uvularia/issues/118) Templates carry no license: add LICENSE to templates/records, templates/site and templates/ask-rules _(opened 2026-11-01, closed 2026-11-02)_
- ✅ [uvularia#132](https://github.com/lentago/uvularia/issues/132) README banner alt text still says "grounded Ask" _(opened 2026-11-02, closed 2026-11-02)_

</details>

<details><summary><b>Epic #318</b> · Security review 2026-11-02: fleet follow-through · opened 2026-11-02 · 20 of 25 work items closed</summary>

- ⬜ [.github#319](https://github.com/lentago/.github/issues/319) agent-pr-gate verdict: a per-check source in rulesets.tf and a main-only agent-pr-gate environment per gated repo (shared-workflows#97) _(opened 2026-11-02)_
- ⬜ [kalmia#262](https://github.com/lentago/kalmia/issues/262) Downloads, part 2: rpm_key fingerprints, the forge substrate's installers, and fzf _(opened 2026-11-02)_
- ⬜ [osmunda#22](https://github.com/lentago/osmunda/issues/22) ci: run kube-linter on apps/ and clusters/, with the n8n securityContext as its baseline _(opened 2026-11-02)_
- ⬜ [site-pondviewlane-com#100](https://github.com/lentago/site-pondviewlane-com/issues/100) Ask widget: send a Cloudflare Turnstile token (enables solidago#241's bot check) _(opened 2026-11-02)_
- ⬜ [solidago#261](https://github.com/lentago/solidago/issues/261) terraform: bump the AWS provider past 5.100.0 so GuardDuty's newer plans and sub-settings can be declared _(opened 2026-11-02)_
- ✅ [claytonia#176](https://github.com/lentago/claytonia/issues/176) gh-token: scope installation tokens to the job's repository and minimum permissions _(opened 2026-11-02, closed 2026-11-02)_
- ✅ [claytonia#177](https://github.com/lentago/claytonia/issues/177) Keep the App private key out of the agent's reach: root-owned token broker _(opened 2026-11-02, closed 2026-11-02)_
- ✅ [claytonia#178](https://github.com/lentago/claytonia/issues/178) cr-automerge: pin the reviewed head commit and re-check after later pushes (ADR-0014) _(opened 2026-11-02, closed 2026-11-02)_
- ✅ [kalmia#259](https://github.com/lentago/kalmia/issues/259) Downloads: checksums on every get_url and pinned releases instead of curl\|sh installers _(opened 2026-11-02, closed 2026-11-02)_
- ✅ [kalmia#264](https://github.com/lentago/kalmia/issues/264) forge: replace the runner image's blanket sudoers rule with claytonia#177's narrow entries _(opened 2026-11-02, closed 2026-11-02)_
- ✅ [osmunda#20](https://github.com/lentago/osmunda/issues/20) n8n: complete the pod securityContext (privilege escalation, capabilities, seccomp) _(opened 2026-11-02, closed 2026-11-02)_
- ✅ [shared-workflows#92](https://github.com/lentago/shared-workflows/issues/92) site-deploy: fail the job when ECS rolls the deployment back (circuit breaker makes services-stable report green) _(opened 2026-11-02, closed 2026-11-02)_
- ✅ [shared-workflows#95](https://github.com/lentago/shared-workflows/issues/95) docs-check: github.job_workflow_ref is empty, so callers run main's link resolver instead of the pinned tag's _(opened 2026-11-02, closed 2026-11-02)_
- ✅ [shared-workflows#97](https://github.com/lentago/shared-workflows/issues/97) agent-pr-gate, part 2: a verdict check posted by a dedicated GitHub App and required by its integration ID _(opened 2026-11-02, closed 2026-11-02)_
- ✅ [site-icecreamtofightwith-com#214](https://github.com/lentago/site-icecreamtofightwith-com/issues/214) Bump site-deploy caller to shared-workflows@v1.5.1 _(opened 2026-11-02, closed 2026-11-02)_
- ✅ [site-lentago-dev#115](https://github.com/lentago/site-lentago-dev/issues/115) CSP: enforce the policy; report-only with no report endpoint does nothing _(opened 2026-11-02, closed 2026-11-02)_
- ✅ [site-lentago-dev#117](https://github.com/lentago/site-lentago-dev/issues/117) Bump site-deploy caller to shared-workflows@v1.5.1 _(opened 2026-11-02, closed 2026-11-02)_
- ✅ [site-pondviewlane-com#101](https://github.com/lentago/site-pondviewlane-com/issues/101) Bump site-deploy caller to shared-workflows@v1.5.1 _(opened 2026-11-02, closed 2026-11-02)_
- ✅ [solidago#241](https://github.com/lentago/solidago/issues/241) ask-lambda: harden the public Ask endpoint (shared cap, Turnstile, reserved concurrency, timeout, alarm) _(opened 2026-11-02, closed 2026-11-02)_
- ✅ [solidago#242](https://github.com/lentago/solidago/issues/242) iam: scope the ECS task and execution roles' secret read to the one RDS secret in use _(opened 2026-11-02, closed 2026-11-02)_
- ✅ [solidago#243](https://github.com/lentago/solidago/issues/243) guardduty: enable the detector in Terraform (decision 2 on the epic) _(opened 2026-11-02, closed 2026-11-02)_
- ✅ [solidago#244](https://github.com/lentago/solidago/issues/244) cloudtrail: metric filters and alarms for root use, no-MFA sign-in, IAM and trail changes, unauthorized calls _(opened 2026-11-02, closed 2026-11-02)_
- ✅ [solidago#245](https://github.com/lentago/solidago/issues/245) waf logging and ECS deployment circuit breaker _(opened 2026-11-02, closed 2026-11-02)_
- ✅ [solidago#246](https://github.com/lentago/solidago/issues/246) logs: decide on a CMK for the CloudWatch log groups (default key today) _(opened 2026-11-02, closed 2026-11-02)_
- ✅ [solidago#250](https://github.com/lentago/solidago/issues/250) monitoring: alert topics' policies block CloudWatch alarms from publishing, so no alarm notifies _(opened 2026-11-02, closed 2026-11-02)_

</details>

### kalmia — 41 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [476](https://github.com/lentago/kalmia/issues/476) | Feature | Forge: an SD-card flasher and a generic Raspberry Pi kiosk base | 2026-12-26 |
| [475](https://github.com/lentago/kalmia/issues/475) | Debt | docs/pub.md: the photo inbox seed recipe fails under pct exec | 2026-12-19 |
| [466](https://github.com/lentago/kalmia/issues/466) | Debt | Runner image: write the two-command sudoers rule (claytonia ADR-0011) | 2026-12-17 |
| [463](https://github.com/lentago/kalmia/issues/463) | — | claude_transcripts: write /etc/betula/claude-code.env from Bitwarden Secrets Manager | 2026-12-14 |
| [451](https://github.com/lentago/kalmia/issues/451) | Risk | neptune: server-side read-only NFS export of the backups for the restore bench | 2026-12-10 |
| [450](https://github.com/lentago/kalmia/issues/450) | Feature | Desk bench: rebuild pve2 as the bare-metal drill target on the desk KVM | 2026-12-10 |
| [449](https://github.com/lentago/kalmia/issues/449) | Risk | Restore bench: rebuild pve as an isolated host that restores, boots and times one backup a night | 2026-12-10 |
| [445](https://github.com/lentago/kalmia/issues/445) | Debt | Retire pve and pve2 from homelab-cluster (QDevice on neptune, pve4 endpoint) | 2026-12-09 |
| [434](https://github.com/lentago/kalmia/issues/434) | Feature | backups.json: per-guest excluded flag and SMART counts | 2026-12-09 |
| [433](https://github.com/lentago/kalmia/issues/433) | Debt | Install drosera's wifi-mesh-status on pve4 from the pve_host play | 2026-12-09 |
| [431](https://github.com/lentago/kalmia/issues/431) | Risk | No off-site copy of the backups: every archive lives only on neptune | 2026-12-09 |
| [416](https://github.com/lentago/kalmia/issues/416) | Debt | dev_host: codify the boot-started Home Claude remote-control session (home-standing) | 2026-12-05 |
| [406](https://github.com/lentago/kalmia/issues/406) | Feature | **Epic** · Session launchers and the session host: finish the move to xubuntu-ws and close the standing gaps | 2026-11-30 |
| [393](https://github.com/lentago/kalmia/issues/393) | Debt | android-bench (CT 129) retired: two optional operator leftovers | 2026-11-29 |
| [367](https://github.com/lentago/kalmia/issues/367) | Feature | **Epic** · Guest target profiles: a target configuration per guest class, derived from its purpose, with every guest codified against it | 2026-11-28 |
| [366](https://github.com/lentago/kalmia/issues/366) | Bug | pve5: NVMe sustained writes down to ~160–190 MB/s with the thin pool 81% full (pve4's identical drive: 230–290) | 2026-11-28 |
| [358](https://github.com/lentago/kalmia/issues/358) | Debt | Testbeds (VMs 120, 121): CPU model hides AVX2 from provisioning tests; a config change needs a re-taken pristine | 2026-11-28 |
| [350](https://github.com/lentago/kalmia/issues/350) | Debt | In-pool static guest IPs have no Firewalla reservation (brasenia .19) | 2026-11-22 |
| [332](https://github.com/lentago/kalmia/issues/332) | Feature | Host-qualify names of ad-hoc claude sessions | 2026-11-19 |
| [329](https://github.com/lentago/kalmia/issues/329) | Risk | terraform plan: run only when the triggering actor is the maintainer (.github#352 guard) | 2026-11-18 |
| [325](https://github.com/lentago/kalmia/issues/325) | Bug | pve3: the NVMe stops answering writes for seconds during a Home Assistant write burst, and the whole host stalls | 2026-11-17 |
| [309](https://github.com/lentago/kalmia/issues/309) | Feature | minecraft-lan (LXC 125): three Bedrock instances, one per world slot | 2026-11-12 |
| [290](https://github.com/lentago/kalmia/issues/290) | Debt | standing: repeatable test for the model-selection helpers (effective_model / claude_argv) | 2026-11-05 |
| [286](https://github.com/lentago/kalmia/issues/286) | Feature | Host the Director and standing EMs on xubuntu-ws: resize VM 102 and provision it as the session host | 2026-11-04 |
| [281](https://github.com/lentago/kalmia/issues/281) | Feature | Adoption receipt: a runbook of record and one recorded drill for the Ansible workstation layer | 2026-11-04 |
| [277](https://github.com/lentago/kalmia/issues/277) | Debt | docs: record that standing and director start sessions with Remote Control by default, and the opt-out | 2026-11-02 |
| [262](https://github.com/lentago/kalmia/issues/262) | Risk | Downloads, part 2: rpm_key fingerprints, the forge substrate's installers, and fzf | 2026-11-02 |
| [258](https://github.com/lentago/kalmia/issues/258) | Feature | standing: a running EM can't find a replacement Director; add a fallback order and `standing redirect` | 2026-11-02 |
| [256](https://github.com/lentago/kalmia/issues/256) | Feature | standing: `standing up <repo> --runtime gemini\|codex` — an Engineering Manager on another CLI | 2026-11-02 |
| [247](https://github.com/lentago/kalmia/issues/247) | Bug | standing: concurrent first launches race on new-session; one EM silently not started | 2026-10-31 |
| [231](https://github.com/lentago/kalmia/issues/231) | Feature | k3s install as a kalmia role: take the k3s guests (119, 122) to a joined cluster, with the unprivileged-LXC accommodations | 2026-10-30 |
| [230](https://github.com/lentago/kalmia/issues/230) | Bug | containers: remove or refuse the docker snap, which takes over apt docker-ce's socket | 2026-10-30 |
| [198](https://github.com/lentago/kalmia/issues/198) | Risk | pe-publish: close the job guard's cancellation window with a publish the runner can't trigger alone | 2026-10-29 |
| [158](https://github.com/lentago/kalmia/issues/158) | Debt | Rename the Proxmox cluster "homelab-cluster" to "onprem" (tier 4) | 2026-10-14 |
| [151](https://github.com/lentago/kalmia/issues/151) | Feature | OS stance for a nonprofit fleet; ChromeOS Flex as the first donated-hardware profile | 2026-10-12 |
| [124](https://github.com/lentago/kalmia/issues/124) | Debt | Retire CT 113 (n8n LXC) after the osmunda burn-in window | 2026-08-18 |
| [108](https://github.com/lentago/kalmia/issues/108) | Feature | Forge: golden images with receipts (checksums, SBOM, provenance) | 2026-08-16 |
| [107](https://github.com/lentago/kalmia/issues/107) | Feature | Donated-hardware refresh profiles (new client class) | 2026-08-16 |
| [51](https://github.com/lentago/kalmia/issues/51) | Risk | Guarantee vzdump coverage for every Terraform-enforced guest (CT 113 had none) | 2026-07-13 |
| [20](https://github.com/lentago/kalmia/issues/20) | Feature | **Epic** · Roadmap: provisioning clients beyond Ansible-on-workstations — VMs and containers as peer targets | 2026-07-04 |
| [14](https://github.com/lentago/kalmia/issues/14) | Debt | Live-test the ubuntu_laptop profile on real ThinkPad hardware | 2026-07-01 |

<details><summary><b>Epic #20</b> · Roadmap: provisioning clients beyond Ansible-on-workstations — VMs and containers as peer targets · opened 2026-07-04 · 0 of 8 work items closed</summary>

- ⬜ [drosera#194](https://github.com/lentago/drosera/issues/194) Adopt grafana-stack (LXC 105) guest capacity from kalmia _(opened 2026-08-14)_
- ⬜ [kalmia#51](https://github.com/lentago/kalmia/issues/51) Guarantee vzdump coverage for every Terraform-enforced guest (CT 113 had none) _(opened 2026-07-13)_
- ⬜ [kalmia#108](https://github.com/lentago/kalmia/issues/108) Forge: golden images with receipts (checksums, SBOM, provenance) _(opened 2026-08-16)_
- ⬜ [kalmia#124](https://github.com/lentago/kalmia/issues/124) Retire CT 113 (n8n LXC) after the osmunda burn-in window _(opened 2026-08-18)_
- ⬜ [kalmia#230](https://github.com/lentago/kalmia/issues/230) containers: remove or refuse the docker snap, which takes over apt docker-ce's socket _(opened 2026-10-30)_
- ⬜ [kalmia#231](https://github.com/lentago/kalmia/issues/231) k3s install as a kalmia role: take the k3s guests (119, 122) to a joined cluster, with the unprivileged-LXC accommodations — 0/1 sub-issues closed _(opened 2026-10-30)_
  - ⬜ [osmunda#4](https://github.com/lentago/osmunda/issues/4) osmunda's node-provisioning disclaimer points at kalmia's k3s role by name (the install lives in kalmia#231) _(opened 2026-08-21)_
- ⬜ [kalmia#476](https://github.com/lentago/kalmia/issues/476) Forge: an SD-card flasher and a generic Raspberry Pi kiosk base _(opened 2026-12-26)_

</details>

<details><summary><b>Epic #367</b> · Guest target profiles: a target configuration per guest class, derived from its purpose, with every guest codified against it · opened 2026-11-28 · 3 of 6 work items closed</summary>

- ⬜ [kalmia#350](https://github.com/lentago/kalmia/issues/350) In-pool static guest IPs have no Firewalla reservation (brasenia .19) _(opened 2026-11-22)_
- ⬜ [kalmia#358](https://github.com/lentago/kalmia/issues/358) Testbeds (VMs 120, 121): CPU model hides AVX2 from provisioning tests; a config change needs a re-taken pristine _(opened 2026-11-28)_
- ⬜ [kalmia#366](https://github.com/lentago/kalmia/issues/366) pve5: NVMe sustained writes down to ~160–190 MB/s with the thin pool 81% full (pve4's identical drive: 230–290) _(opened 2026-11-28)_
- ✅ [kalmia#374](https://github.com/lentago/kalmia/issues/374) terraform: service LXCs (105, 113, 114, 118, 125, 128) to the service profile: class tags, cpuunits codified _(opened 2026-11-28, closed 2026-11-29)_
- ✅ [kalmia#375](https://github.com/lentago/kalmia/issues/375) terraform: k3s nodes (119, 122) to the cluster-node profile: class tags, cpuunits codified, MACs pinned _(opened 2026-11-28, closed 2026-11-29)_
- ✅ [kalmia#376](https://github.com/lentago/kalmia/issues/376) k3s nodes (119, 122): stable addressing instead of plain DHCP (decision: Firewalla reservation or static IP) _(opened 2026-11-28, closed 2026-11-29)_

</details>

<details><summary><b>Epic #406</b> · Session launchers and the session host: finish the move to xubuntu-ws and close the standing gaps · opened 2026-11-30 · 0 of 6 work items closed</summary>

- ⬜ [kalmia#247](https://github.com/lentago/kalmia/issues/247) standing: concurrent first launches race on new-session; one EM silently not started _(opened 2026-10-31)_
- ⬜ [kalmia#258](https://github.com/lentago/kalmia/issues/258) standing: a running EM can't find a replacement Director; add a fallback order and `standing redirect` _(opened 2026-11-02)_
- ⬜ [kalmia#277](https://github.com/lentago/kalmia/issues/277) docs: record that standing and director start sessions with Remote Control by default, and the opt-out _(opened 2026-11-02)_
- ⬜ [kalmia#286](https://github.com/lentago/kalmia/issues/286) Host the Director and standing EMs on xubuntu-ws: resize VM 102 and provision it as the session host _(opened 2026-11-04)_
- ⬜ [kalmia#290](https://github.com/lentago/kalmia/issues/290) standing: repeatable test for the model-selection helpers (effective_model / claude_argv) _(opened 2026-11-05)_
- ⬜ [kalmia#332](https://github.com/lentago/kalmia/issues/332) Host-qualify names of ad-hoc claude sessions _(opened 2026-11-19)_

</details>

### epigaea — 30 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [760](https://github.com/lentago/epigaea/issues/760) | — | sensor.lights_on_office_count omits light.table_lamp and counts light.meeting_light | 2026-12-21 |
| [757](https://github.com/lentago/epigaea/issues/757) | Debt | Move the Main dashboard's URL from /dashboard-portrait/ to /dashboard-main/ | 2026-12-18 |
| [753](https://github.com/lentago/epigaea/issues/753) | Bug | force-sync.sh: Core API calls via the Supervisor proxy get 401 | 2026-12-18 |
| [740](https://github.com/lentago/epigaea/issues/740) | — | Route spoken Alexa commands to the Claude conversation agent via a private custom skill | 2026-12-17 |
| [739](https://github.com/lentago/epigaea/issues/739) | — | Alexa Devices: both Echo Pops unavailable in HA since at least 2026-12-10 | 2026-12-17 |
| [732](https://github.com/lentago/epigaea/issues/732) | Debt | gitops-sync and force-sync call the Supervisor API with SUPERVISOR_TOKEN, which stops working in HA 2027.6 | 2026-12-16 |
| [725](https://github.com/lentago/epigaea/issues/725) | Feature | Backups lens: show the restore bench's nightly drill (restore_drill in backups.json) | 2026-12-10 |
| [721](https://github.com/lentago/epigaea/issues/721) | Debt | Proxmox VE: 42 restored storage entities left by retired pve and pve2 | 2026-12-09 |
| [716](https://github.com/lentago/epigaea/issues/716) | Bug | Lens 2: one dropped GitHub connection blanks the failed-checks number for a poll | 2026-12-09 |
| [698](https://github.com/lentago/epigaea/issues/698) | Debt | 19 devices fully unavailable; decide expected vs. broken before Lens 4 lists them | 2026-12-09 |
| [668](https://github.com/lentago/epigaea/issues/668) | Risk | Keep the Kids-TVs rule switch hidden from voice across entity recreation | 2026-12-07 |
| [661](https://github.com/lentago/epigaea/issues/661) | Debt | Alexa exposure list: 59 of 156 cloud.alexa entries name entities that no longer exist | 2026-12-07 |
| [645](https://github.com/lentago/epigaea/issues/645) | Bug | SMS flags: todo.texts_to_answer is missing from the live instance | 2026-12-05 |
| [636](https://github.com/lentago/epigaea/issues/636) | Risk | context snapshot: account email leaks into the repo via device names and entity ids | 2026-12-05 |
| [634](https://github.com/lentago/epigaea/issues/634) | Bug | gitops-sync: automation.reload after a deploy did not load a new automation | 2026-12-05 |
| [625](https://github.com/lentago/epigaea/issues/625) | Feature | **Epic** · SMS awareness: a near-real-time two-way copy of the phone's messages | 2026-11-30 |
| [622](https://github.com/lentago/epigaea/issues/622) | Debt | CLAUDE.md and README describe a review and merge process the repo no longer has | 2026-11-29 |
| [621](https://github.com/lentago/epigaea/issues/621) | Bug | gitops-sync: the pre-reload config check passes config Home Assistant refuses to load | 2026-11-29 |
| [619](https://github.com/lentago/epigaea/issues/619) | Feature | gitops-sync saved copies: notify, prune, and decide whether the context dump should capture UI-made scripts | 2026-11-29 |
| [608](https://github.com/lentago/epigaea/issues/608) | Feature | SMS awareness: spike a two-way SMS/MMS copy with RCS turned off | 2026-11-28 |
| [607](https://github.com/lentago/epigaea/issues/607) | Feature | SMS awareness: spike Android's official RCS archival interface with a non-partner app | 2026-11-28 |
| [601](https://github.com/lentago/epigaea/issues/601) | Feature | SMS awareness: spike a Google Messages linked-device bridge for a near-real-time two-way copy | 2026-11-24 |
| [598](https://github.com/lentago/epigaea/issues/598) | Bug | sms_answered is stale: replies are not being recorded | 2026-11-23 |
| [596](https://github.com/lentago/epigaea/issues/596) | Feature | Signage: a 3 by 5 card form, or keep 3 by 5 prints off the books | 2026-11-20 |
| [552](https://github.com/lentago/epigaea/issues/552) | Debt | Retired RDM001 office remote still registered in ZHA | 2026-10-31 |
| [551](https://github.com/lentago/epigaea/issues/551) | Debt | Meeting button ESPHome config is not in git | 2026-10-31 |
| [548](https://github.com/lentago/epigaea/issues/548) | Feature | **Epic** · Signage: cards, labels and sheets posted at the point of use | 2026-10-31 |
| [544](https://github.com/lentago/epigaea/issues/544) | Bug | Sonos entity ids inverted: media_player.office is the Basement Arc, media_player.office_office is the Office Playbar | 2026-10-31 |
| [542](https://github.com/lentago/epigaea/issues/542) | Bug | Proxmox VE integration no longer creates button entities (113 restored orphans; #376 regressed) | 2026-10-31 |
| [518](https://github.com/lentago/epigaea/issues/518) | Debt | Complete the epigaea rename through runtime (tiers 3–4) | 2026-08-17 |

<details><summary><b>Epic #548</b> · Signage: cards, labels and sheets posted at the point of use · opened 2026-10-31 · 0 of 1 work items closed</summary>

- ⬜ [epigaea#596](https://github.com/lentago/epigaea/issues/596) Signage: a 3 by 5 card form, or keep 3 by 5 prints off the books _(opened 2026-11-20)_

</details>

<details><summary><b>Epic #625</b> · SMS awareness: a near-real-time two-way copy of the phone's messages · opened 2026-11-30 · 0 of 4 work items closed</summary>

- ⬜ [epigaea#598](https://github.com/lentago/epigaea/issues/598) sms_answered is stale: replies are not being recorded _(opened 2026-11-23)_
- ⬜ [epigaea#601](https://github.com/lentago/epigaea/issues/601) SMS awareness: spike a Google Messages linked-device bridge for a near-real-time two-way copy _(opened 2026-11-24)_
- ⬜ [epigaea#607](https://github.com/lentago/epigaea/issues/607) SMS awareness: spike Android's official RCS archival interface with a non-partner app _(opened 2026-11-28)_
- ⬜ [epigaea#608](https://github.com/lentago/epigaea/issues/608) SMS awareness: spike a two-way SMS/MMS copy with RCS turned off _(opened 2026-11-28)_

</details>

### drosera — 27 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [361](https://github.com/lentago/drosera/issues/361) | Feature | Alert when a NUT client stops monitoring the UPS (kalmia#459) | 2026-12-10 |
| [360](https://github.com/lentago/drosera/issues/360) | Feature | Alert when the restore bench logs no drill for 26 hours | 2026-12-10 |
| [355](https://github.com/lentago/drosera/issues/355) | — | office-display Network Health: absent hosts drop out of the denominator and render healthy | 2026-12-09 |
| [345](https://github.com/lentago/drosera/issues/345) | Feature | Alert on Wi-Fi mesh node offline and srm-exporter failure | 2026-12-08 |
| [338](https://github.com/lentago/drosera/issues/338) | Feature | Two alerts the 2026-11-29 backup failure showed are missing: thin pool past its refusal threshold, and a failed vzdump job | 2026-11-29 |
| [334](https://github.com/lentago/drosera/issues/334) | Risk | terraform plan: run only when the triggering actor is the maintainer (.github#352 guard) | 2026-11-18 |
| [330](https://github.com/lentago/drosera/issues/330) | Debt | **Epic** · Get Grafana Cloud billable series back under the 90% cap alert | 2026-11-13 |
| [329](https://github.com/lentago/drosera/issues/329) | Feature | Alert when a worker's google-read check line is missing or non-zero for 24 hours | 2026-11-13 |
| [319](https://github.com/lentago/drosera/issues/319) | Debt | Pick up a betula token rotation without depending on a Terraform-touching merge | 2026-11-04 |
| [309](https://github.com/lentago/drosera/issues/309) | Feature | Adoption receipt: one timed drill of the status page to a Pages target | 2026-11-04 |
| [305](https://github.com/lentago/drosera/issues/305) | Feature | Live transcript for Gemini and Codex runner jobs (runner-transcript.alloy) | 2026-11-02 |
| [295](https://github.com/lentago/drosera/issues/295) | Bug | Map-keyed dynamic rule blocks rewrite every later rule when a new key sorts mid-list | 2026-10-30 |
| [282](https://github.com/lentago/drosera/issues/282) | Debt | Migrate the cluster="lentago-lab" label value to "onprem" across emitters | 2026-10-14 |
| [276](https://github.com/lentago/drosera/issues/276) | Feature | Change pipeline producer on LXC 105: logs:read token and deploy | 2026-10-13 |
| [272](https://github.com/lentago/drosera/issues/272) | Feature | Notification-sink contract: one event shape, four sinks, "who gets the call" as a file | 2026-10-12 |
| [204](https://github.com/lentago/drosera/issues/204) | Feature | Main-branch workflow failures notify nobody — alert on red deploys/applies | 2026-08-17 |
| [200](https://github.com/lentago/drosera/issues/200) | Feature | Queue SLO for the agent fleet (pickup latency) + burn alert | 2026-08-16 |
| [199](https://github.com/lentago/drosera/issues/199) | Feature | Error-budget monthly section in the fleet report | 2026-08-16 |
| [198](https://github.com/lentago/drosera/issues/198) | Feature | Threat Weather: anonymized daily network weather report | 2026-08-16 |
| [197](https://github.com/lentago/drosera/issues/197) | Feature | "Are we open" single source of truth | 2026-08-16 |
| [194](https://github.com/lentago/drosera/issues/194) | Debt | Adopt grafana-stack (LXC 105) guest capacity from kalmia | 2026-08-14 |
| [169](https://github.com/lentago/drosera/issues/169) | Debt | Complete the homelab-observability → drosera rename through CI and hosts | 2026-07-21 |
| [165](https://github.com/lentago/drosera/issues/165) | Feature | New-domain radar: alert when an IoT/smart-home device queries a never-before-seen domain (migrated from betula#11) | 2026-07-20 |
| [131](https://github.com/lentago/drosera/issues/131) | Feature | **Epic** · Roadmap: multi-client telemetry pane — on-prem and solidago (AWS) as peer sources | 2026-07-04 |
| [103](https://github.com/lentago/drosera/issues/103) | Feature | Scrape node_exporter on the Firewalla via Alloy (bring the gateway into node dashboards) | 2026-07-02 |
| [101](https://github.com/lentago/drosera/issues/101) | Bug | Heartbeat blind spot: tool-less reasoning turns show no activity while tokens burn | 2026-07-01 |
| [93](https://github.com/lentago/drosera/issues/93) | Feature | feat(alloy): attach runid label to the transcript stream from the <sid>.runid sidecar | 2026-06-19 |

<details><summary><b>Epic #131</b> · Roadmap: multi-client telemetry pane — on-prem and solidago (AWS) as peer sources · opened 2026-07-04 · 0 of 7 work items closed</summary>

- ⬜ [drosera#93](https://github.com/lentago/drosera/issues/93) feat(alloy): attach runid label to the transcript stream from the <sid>.runid sidecar _(opened 2026-06-19)_
- ⬜ [drosera#101](https://github.com/lentago/drosera/issues/101) Heartbeat blind spot: tool-less reasoning turns show no activity while tokens burn _(opened 2026-07-01)_
- ⬜ [drosera#103](https://github.com/lentago/drosera/issues/103) Scrape node_exporter on the Firewalla via Alloy (bring the gateway into node dashboards) _(opened 2026-07-02)_
- ⬜ [drosera#165](https://github.com/lentago/drosera/issues/165) New-domain radar: alert when an IoT/smart-home device queries a never-before-seen domain (migrated from betula#11) _(opened 2026-07-20)_
- ⬜ [drosera#198](https://github.com/lentago/drosera/issues/198) Threat Weather: anonymized daily network weather report _(opened 2026-08-16)_
- ⬜ [drosera#200](https://github.com/lentago/drosera/issues/200) Queue SLO for the agent fleet (pickup latency) + burn alert _(opened 2026-08-16)_
- ⬜ [drosera#204](https://github.com/lentago/drosera/issues/204) Main-branch workflow failures notify nobody — alert on red deploys/applies _(opened 2026-08-17)_

</details>

<details><summary><b>Epic #330</b> · Get Grafana Cloud billable series back under the 90% cap alert · opened 2026-11-13 · 1 of 1 work items closed</summary>

- ✅ [drosera#332](https://github.com/lentago/drosera/issues/332) ha_trim: drop the UGREEN NAS sensors, keeping the three the Neptune NAS dashboard reads _(opened 2026-11-13, closed 2026-11-13)_

</details>

### solidago — 18 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [290](https://github.com/lentago/solidago/issues/290) | Debt | CI: nothing runs tests/ci/*.test.sh | 2026-11-29 |
| [285](https://github.com/lentago/solidago/issues/285) | Risk | terraform plan: run only when the triggering actor is the maintainer (.github#352 guard) | 2026-11-18 |
| [278](https://github.com/lentago/solidago/issues/278) | Debt | docs/reference-notes.md: the resource-ID table predates the rebuild | 2026-11-05 |
| [276](https://github.com/lentago/solidago/issues/276) | Bug | teardown: targets still use pre-#82 resource addresses and miss site_pondview | 2026-11-05 |
| [269](https://github.com/lentago/solidago/issues/269) | Debt | Source the two Axiom ingest secrets from betula's state at their next planned rotation (betula#119) | 2026-11-04 |
| [261](https://github.com/lentago/solidago/issues/261) | Debt | terraform: bump the AWS provider past 5.100.0 so GuardDuty's newer plans and sub-settings can be declared | 2026-11-02 |
| [255](https://github.com/lentago/solidago/issues/255) | Debt | docs: ADOPTION.md line references into environments/dev/main.tf have drifted again | 2026-11-02 |
| [240](https://github.com/lentago/solidago/issues/240) | Risk | Terraform CI roles can read every stack's state in the shared tfstate bucket (Bucket Key blocks per-object KMS scoping) | 2026-11-02 |
| [239](https://github.com/lentago/solidago/issues/239) | Risk | uvularia-demo SSM slots use the aws/ssm key, which any ReadOnlyAccess principal can decrypt | 2026-11-01 |
| [237](https://github.com/lentago/solidago/issues/237) | Risk | iam: one shared deploy role and task role span every site, so a trusted site repo can roll any service | 2026-11-01 |
| [233](https://github.com/lentago/solidago/issues/233) | Feature | Adoption receipt: one supervised cold run in a fresh AWS account | 2026-11-01 |
| [224](https://github.com/lentago/solidago/issues/224) | Risk | ECR tag immutability: deploys reference the image by digest, :latest retires, then IMMUTABLE flips (tf-lint AVD-AWS-0031) | 2026-10-30 |
| [223](https://github.com/lentago/solidago/issues/223) | Debt | docs: list the betula and drosera cross-repo roles in ADOPTION.md, and scope BOOTSTRAP's locking note to solidago's own backend | 2026-10-30 |
| [222](https://github.com/lentago/solidago/issues/222) | Risk | monitoring: pass the alert recipient as a sensitive variable, out of committed config and public plan output | 2026-10-30 |
| [220](https://github.com/lentago/solidago/issues/220) | Risk | iam: give the cross-repo Terraform pipeline roles a read-only plan path | 2026-10-30 |
| [167](https://github.com/lentago/solidago/issues/167) | Risk | DMARC posture on our own domains first (precondition for the Email Trust kit) | 2026-08-16 |
| [149](https://github.com/lentago/solidago/issues/149) | Debt | Rotating a Lambda's Axiom token requires an unrelated apply to take effect | 2026-07-25 |
| [144](https://github.com/lentago/solidago/issues/144) | Feature | Ask Lambda logs land in CloudWatch with no path to Axiom | 2026-07-24 |

### uvularia — 15 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [151](https://github.com/lentago/uvularia/issues/151) | Bug | core/evaluate: a record published after the evaluation time can satisfy an obligation | 2026-11-29 |
| [150](https://github.com/lentago/uvularia/issues/150) | Bug | Ask box answered during a live breach and did not surface the red obligation (receipt 2026-11-29) | 2026-11-29 |
| [142](https://github.com/lentago/uvularia/issues/142) | Debt | Template READMEs carry no co-authorship disclosure | 2026-11-04 |
| [141](https://github.com/lentago/uvularia/issues/141) | Feature | Intake hint: name every source kind, and test the whole block it tells you to paste | 2026-11-04 |
| [140](https://github.com/lentago/uvularia/issues/140) | Feature | Update door: close the "Template update waiting" issue once the pull request opens | 2026-11-04 |
| [139](https://github.com/lentago/uvularia/issues/139) | Debt | template-update.yml: "merge or close it and the next run opens a fresh one" is wrong for a closed update | 2026-11-04 |
| [129](https://github.com/lentago/uvularia/issues/129) | Risk | Site template: scope the Pages and OIDC write permissions to the deploy job | 2026-11-02 |
| [126](https://github.com/lentago/uvularia/issues/126) | Debt | demo: carry the public-at-once wording (#114) into the demo's own templates | 2026-11-02 |
| [125](https://github.com/lentago/uvularia/issues/125) | Bug | template-sync: drift on push compares origin/main, so back-to-back merges fail the earlier run | 2026-11-02 |
| [123](https://github.com/lentago/uvularia/issues/123) | Feature | Ask: make the unsourced-answer fallback reply a rules-side setting | 2026-11-02 |
| [95](https://github.com/lentago/uvularia/issues/95) | Feature | Retention ledger as an obligation pack: the org's own retention policy evaluated against live retention | 2026-10-12 |
| [92](https://github.com/lentago/uvularia/issues/92) | Feature | Phase 3 — consumers: the vault-side contract for the funder-report pipeline and Good-Standing reconciliation | 2026-10-09 |
| [85](https://github.com/lentago/uvularia/issues/85) | Debt | Template workflow action pins have no automated updater | 2026-10-07 |
| [57](https://github.com/lentago/uvularia/issues/57) | Feature | Records need an event time, and deadlines a local timezone, for lead rules to match the statute for evening meetings | 2026-10-04 |
| [28](https://github.com/lentago/uvularia/issues/28) | Debt | **Epic** · Template repositories: sync on merge (shipped 2026-10-06), drift, and their upkeep — epic | 2026-10-03 |

<details><summary><b>Epic #28</b> · Template repositories: sync on merge (shipped 2026-10-06), drift, and their upkeep — epic · opened 2026-10-03 · 3 of 10 work items closed</summary>

- ⬜ [uvularia#85](https://github.com/lentago/uvularia/issues/85) Template workflow action pins have no automated updater _(opened 2026-10-07)_
- ⬜ [uvularia#125](https://github.com/lentago/uvularia/issues/125) template-sync: drift on push compares origin/main, so back-to-back merges fail the earlier run _(opened 2026-11-02)_
- ⬜ [uvularia#129](https://github.com/lentago/uvularia/issues/129) Site template: scope the Pages and OIDC write permissions to the deploy job _(opened 2026-11-02)_
- ⬜ [uvularia#139](https://github.com/lentago/uvularia/issues/139) template-update.yml: "merge or close it and the next run opens a fresh one" is wrong for a closed update _(opened 2026-11-04)_
- ⬜ [uvularia#140](https://github.com/lentago/uvularia/issues/140) Update door: close the "Template update waiting" issue once the pull request opens _(opened 2026-11-04)_
- ⬜ [uvularia#141](https://github.com/lentago/uvularia/issues/141) Intake hint: name every source kind, and test the whole block it tells you to paste _(opened 2026-11-04)_
- ⬜ [uvularia#142](https://github.com/lentago/uvularia/issues/142) Template READMEs carry no co-authorship disclosure _(opened 2026-11-04)_
- ✅ [uvularia#91](https://github.com/lentago/uvularia/issues/91) templates/site: tsconfig extends astro/tsconfigs/base and names no strictness _(opened 2026-10-07, closed 2026-11-29)_
- ✅ [uvularia#98](https://github.com/lentago/uvularia/issues/98) Intake hint says "under library/" but validate resolves source.file from the repo root; first record fails the PR _(opened 2026-10-12, closed 2026-11-04)_
- ✅ [uvularia#112](https://github.com/lentago/uvularia/issues/112) Upgrade path: how a repository created from a template receives later template changes _(opened 2026-10-30, closed 2026-11-04)_

</details>

### claytonia — 14 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [251](https://github.com/lentago/claytonia/issues/251) | Risk | terraform plan: run only when the triggering actor is the maintainer (.github#352 guard) | 2026-11-18 |
| [237](https://github.com/lentago/claytonia/issues/237) | Bug | Scheduled jobs: a per-job background-task ceiling; a run with no PR and no file is not a success | 2026-11-13 |
| [236](https://github.com/lentago/claytonia/issues/236) | Feature | google-read: a daily check with a shipped log line; ADR-0010 operational note (published client, mint date) | 2026-11-13 |
| [233](https://github.com/lentago/claytonia/issues/233) | Debt | README § Auth still says installation tokens inherit the full App grant | 2026-11-04 |
| [222](https://github.com/lentago/claytonia/issues/222) | Debt | n8n submit form and transcript-shipper comment still carry pre-rename and stale fleet facts | 2026-11-04 |
| [181](https://github.com/lentago/claytonia/issues/181) | Feature | Pre-run failures (failed checkout, refused runtime) post nothing on the job's issue | 2026-11-02 |
| [166](https://github.com/lentago/claytonia/issues/166) | Feature | Peer worker runtimes: Gemini CLI and Codex CLI behind the queue contract | 2026-11-02 |
| [164](https://github.com/lentago/claytonia/issues/164) | Feature | A failed cr-update is visible only in the worker's journal | 2026-10-31 |
| [157](https://github.com/lentago/claytonia/issues/157) | Bug | gitops: the loop never notices its own installed copy drifting from the checkout | 2026-10-30 |
| [137](https://github.com/lentago/claytonia/issues/137) | Feature | brasenia on the fleet: share mount on the workers, pane command in the worker prompt, fleet beacons | 2026-10-07 |
| [117](https://github.com/lentago/claytonia/issues/117) | Risk | **Epic** · Make never-merge a boundary: required check that blocks runner-App PRs without a human approval | 2026-09-17 |
| [116](https://github.com/lentago/claytonia/issues/116) | Feature | Close the loop after the PR opens: a capped follow-up job for failing checks and review comments | 2026-09-17 |
| [115](https://github.com/lentago/claytonia/issues/115) | Feature | An eval set for the fleet: replayable tasks, deterministic graders, and outcome measures | 2026-09-17 |
| [47](https://github.com/lentago/claytonia/issues/47) | Feature | **Epic** · Roadmap: platform-agnostic workers — Claude Code as one runtime behind the queue contract | 2026-07-04 |

<details><summary><b>Epic #47</b> · Roadmap: platform-agnostic workers — Claude Code as one runtime behind the queue contract · opened 2026-07-04 · 14 of 21 work items closed</summary>

- ⬜ [claytonia#115](https://github.com/lentago/claytonia/issues/115) An eval set for the fleet: replayable tasks, deterministic graders, and outcome measures _(opened 2026-09-17)_
- ⬜ [claytonia#116](https://github.com/lentago/claytonia/issues/116) Close the loop after the PR opens: a capped follow-up job for failing checks and review comments _(opened 2026-09-17)_
- ⬜ [claytonia#166](https://github.com/lentago/claytonia/issues/166) Peer worker runtimes: Gemini CLI and Codex CLI behind the queue contract — 13/17 sub-issues closed _(opened 2026-11-02)_
  - ⬜ [claytonia#222](https://github.com/lentago/claytonia/issues/222) n8n submit form and transcript-shipper comment still carry pre-rename and stale fleet facts _(opened 2026-11-04)_
  - ⬜ [claytonia#233](https://github.com/lentago/claytonia/issues/233) README § Auth still says installation tokens inherit the full App grant _(opened 2026-11-04)_
  - ⬜ [drosera#305](https://github.com/lentago/drosera/issues/305) Live transcript for Gemini and Codex runner jobs (runner-transcript.alloy) _(opened 2026-11-02)_
  - ⬜ [kalmia#256](https://github.com/lentago/kalmia/issues/256) standing: `standing up <repo> --runtime gemini\|codex` — an Engineering Manager on another CLI _(opened 2026-11-02)_
  - ✅ [.github#317](https://github.com/lentago/.github/issues/317) Peer worker runtimes, fleet half: an ADR, disclosure wording for non-Claude agents, and the runtime-label question (claytonia#166) _(opened 2026-11-02, closed 2026-11-13)_
  - ✅ [claytonia#167](https://github.com/lentago/claytonia/issues/167) Extract the Claude invocation into bin/rt-claude with no behavior change _(opened 2026-11-02, closed 2026-11-02)_
  - ✅ [claytonia#168](https://github.com/lentago/claytonia/issues/168) Runtime key in the job spec, registry, runner.env and cr-submit, with runtime-scoped model precedence _(opened 2026-11-02, closed 2026-11-02)_
  - ✅ [claytonia#169](https://github.com/lentago/claytonia/issues/169) Test stubs and bats for the runtime seam _(opened 2026-11-02, closed 2026-11-02)_
  - ✅ [claytonia#170](https://github.com/lentago/claytonia/issues/170) rt-gemini: Gemini CLI adapter _(opened 2026-11-02, closed 2026-11-04)_
  - ✅ [claytonia#171](https://github.com/lentago/claytonia/issues/171) rt-codex: Codex CLI adapter _(opened 2026-11-02, closed 2026-11-04)_
  - ✅ [claytonia#172](https://github.com/lentago/claytonia/issues/172) cr-update: a per-runtime CLI update path _(opened 2026-11-02, closed 2026-11-13)_
  - ✅ [claytonia#173](https://github.com/lentago/claytonia/issues/173) Runtime and token fields in .meta and cr-emit; unknown cost as null _(opened 2026-11-02, closed 2026-11-13)_
  - ✅ [claytonia#174](https://github.com/lentago/claytonia/issues/174) Runtime disclosure on agent PRs: footer and preamble attribution written by run-job _(opened 2026-11-02, closed 2026-11-18)_
  - ✅ [claytonia#239](https://github.com/lentago/claytonia/issues/239) Live-transcript links for Gemini and Codex jobs (claytonia half of drosera#305) _(opened 2026-11-13, closed 2026-11-13)_
  - ✅ [drosera#303](https://github.com/lentago/drosera/issues/303) Claytonia — Runner Fleet: split jobs, failures, duration and cost by runtime, with an unknown cost state _(opened 2026-11-02, closed 2026-11-04)_
  - ✅ [drosera#304](https://github.com/lentago/drosera/issues/304) pricing.json: Gemini and Codex price rows, so non-Claude runner jobs get a cost _(opened 2026-11-02, closed 2026-11-12)_
  - ✅ [kalmia#255](https://github.com/lentago/kalmia/issues/255) forge: the claytonia runner image carries the Gemini and Codex CLIs (claytonia-runner-v3) _(opened 2026-11-02, closed 2026-11-02)_
- ✅ [claytonia#99](https://github.com/lentago/claytonia/issues/99) Second job type: batch document/report jobs through the queue contract _(opened 2026-08-16, closed 2026-11-29)_

</details>

<details><summary><b>Epic #117</b> · Make never-merge a boundary: required check that blocks runner-App PRs without a human approval · opened 2026-09-17 · 2 of 2 work items closed</summary>

- ✅ [.github#289](https://github.com/lentago/.github/issues/289) Require the agent-pr-gate context on every operating repo (claytonia#117 option A) _(opened 2026-10-30, closed 2026-11-02)_
- ✅ [shared-workflows#84](https://github.com/lentago/shared-workflows/issues/84) agent-pr-gate: a required check that fails on runner-App PRs without a human approving review (claytonia#117 option A) _(opened 2026-10-30, closed 2026-11-02)_

</details>

### mitchella — 12 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [37](https://github.com/lentago/mitchella/issues/37) | Debt | StandingProvider tests: lapsed valid_until with no evaluated_at, and a stale no-data row | 2026-11-29 |
| [31](https://github.com/lentago/mitchella/issues/31) | Feature | **Epic** · Roadmap to MVP: prove the desk, file on the user's behalf, run it unattended | 2026-10-30 |
| [12](https://github.com/lentago/mitchella/issues/12) | Feature | Bound the cost: caps and reporting | 2026-08-28 |
| [11](https://github.com/lentago/mitchella/issues/11) | Feature | An eval set, so changes are measurable | 2026-08-28 |
| [10](https://github.com/lentago/mitchella/issues/10) | Feature | Ship telemetry to drosera | 2026-08-28 |
| [9](https://github.com/lentago/mitchella/issues/9) | Feature | Deploy the desk so it outlives a terminal | 2026-08-28 |
| [8](https://github.com/lentago/mitchella/issues/8) | Risk | Filing controls: idempotency, rate limits, kill switch, audit | 2026-08-28 |
| [7](https://github.com/lentago/mitchella/issues/7) | Feature | Decide attribution: service account or per-user OAuth | 2026-08-28 |
| [6](https://github.com/lentago/mitchella/issues/6) | Feature | Issue tracker client: turn a confirmed draft into a filing | 2026-08-28 |
| [5](https://github.com/lentago/mitchella/issues/5) | Feature | Slack: confirm-before-file button and modal | 2026-08-28 |
| [4](https://github.com/lentago/mitchella/issues/4) | Feature | ADR: supersede ADR-0005 to authorise one scoped write path | 2026-08-28 |
| [2](https://github.com/lentago/mitchella/issues/2) | Feature | Hold a conversation: thread context across turns | 2026-08-28 |

<details><summary><b>Epic #31</b> · Roadmap to MVP: prove the desk, file on the user's behalf, run it unattended · opened 2026-10-30 · 2 of 12 work items closed</summary>

- ⬜ [mitchella#2](https://github.com/lentago/mitchella/issues/2) Hold a conversation: thread context across turns _(opened 2026-08-28)_
- ⬜ [mitchella#4](https://github.com/lentago/mitchella/issues/4) ADR: supersede ADR-0005 to authorise one scoped write path _(opened 2026-08-28)_
- ⬜ [mitchella#5](https://github.com/lentago/mitchella/issues/5) Slack: confirm-before-file button and modal _(opened 2026-08-28)_
- ⬜ [mitchella#6](https://github.com/lentago/mitchella/issues/6) Issue tracker client: turn a confirmed draft into a filing _(opened 2026-08-28)_
- ⬜ [mitchella#7](https://github.com/lentago/mitchella/issues/7) Decide attribution: service account or per-user OAuth _(opened 2026-08-28)_
- ⬜ [mitchella#8](https://github.com/lentago/mitchella/issues/8) Filing controls: idempotency, rate limits, kill switch, audit _(opened 2026-08-28)_
- ⬜ [mitchella#9](https://github.com/lentago/mitchella/issues/9) Deploy the desk so it outlives a terminal _(opened 2026-08-28)_
- ⬜ [mitchella#10](https://github.com/lentago/mitchella/issues/10) Ship telemetry to drosera _(opened 2026-08-28)_
- ⬜ [mitchella#11](https://github.com/lentago/mitchella/issues/11) An eval set, so changes are measurable _(opened 2026-08-28)_
- ⬜ [mitchella#12](https://github.com/lentago/mitchella/issues/12) Bound the cost: caps and reporting _(opened 2026-08-28)_
- ✅ [mitchella#1](https://github.com/lentago/mitchella/issues/1) Exercise the real API path end to end _(opened 2026-08-28, closed 2026-11-04)_
- ✅ [mitchella#3](https://github.com/lentago/mitchella/issues/3) Slack hardening: visible failures, block limits, retries _(opened 2026-08-28, closed 2026-10-04)_

</details>

### betula — 11 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [176](https://github.com/lentago/betula/issues/176) | Debt | gitops-sync classifier: list every collector that runs from the clone | 2026-12-20 |
| [164](https://github.com/lentago/betula/issues/164) | Bug | start_log_shipping.sh: two starts can overlap when the Zeek wait outlasts a healthcheck tick | 2026-11-29 |
| [159](https://github.com/lentago/betula/issues/159) | Risk | terraform plan: run only when the triggering actor is the maintainer (.github#352 guard) | 2026-11-18 |
| [148](https://github.com/lentago/betula/issues/148) | Risk | GitHub collector README: dry-run example puts secrets in argv | 2026-10-30 |
| [147](https://github.com/lentago/betula/issues/147) | Feature | Cover the pe-publish runner (LXC 123) in the queued-jobs feed | 2026-10-30 |
| [133](https://github.com/lentago/betula/issues/133) | Feature | GitHub Actions feed: carry the PR number so PR head SHAs join to merge commits (drosera ADR-0010) | 2026-10-07 |
| [130](https://github.com/lentago/betula/issues/130) | Debt | GitHub collector: first-tick backfill ran 7.5 min against a 10 min TimeoutStartSec; checkpoint per repo and reuse connections | 2026-10-07 |
| [126](https://github.com/lentago/betula/issues/126) | Feature | Liberation Pipeline: SaaS-export collectors + restore drills, as betula clients (lentago/.github#123) | 2026-10-07 |
| [106](https://github.com/lentago/betula/issues/106) | Feature | Third AWS emitter: CloudTrail → archive + weekly access digest | 2026-08-16 |
| [89](https://github.com/lentago/betula/issues/89) | Debt | Complete the firewalla-axiom-pipeline → betula rename on-device | 2026-07-21 |
| [74](https://github.com/lentago/betula/issues/74) | Feature | **Epic** · Roadmap: core/client split — Firewalla and solidago (AWS) as peer collector clients | 2026-07-04 |

<details><summary><b>Epic #74</b> · Roadmap: core/client split — Firewalla and solidago (AWS) as peer collector clients · opened 2026-07-04 · 2 of 9 work items closed</summary>

- ⬜ [betula#106](https://github.com/lentago/betula/issues/106) Third AWS emitter: CloudTrail → archive + weekly access digest _(opened 2026-08-16)_
- ⬜ [betula#130](https://github.com/lentago/betula/issues/130) GitHub collector: first-tick backfill ran 7.5 min against a 10 min TimeoutStartSec; checkpoint per repo and reuse connections _(opened 2026-10-07)_
- ⬜ [betula#133](https://github.com/lentago/betula/issues/133) GitHub Actions feed: carry the PR number so PR head SHAs join to merge commits (drosera ADR-0010) _(opened 2026-10-07)_
- ⬜ [betula#147](https://github.com/lentago/betula/issues/147) Cover the pe-publish runner (LXC 123) in the queued-jobs feed _(opened 2026-10-30)_
- ⬜ [betula#148](https://github.com/lentago/betula/issues/148) GitHub collector README: dry-run example puts secrets in argv _(opened 2026-10-30)_
- ⬜ [betula#164](https://github.com/lentago/betula/issues/164) start_log_shipping.sh: two starts can overlap when the Zeek wait outlasts a healthcheck tick _(opened 2026-11-29)_
- ⬜ [solidago#144](https://github.com/lentago/solidago/issues/144) Ask Lambda logs land in CloudWatch with no path to Axiom _(opened 2026-07-24)_
- ✅ [betula#107](https://github.com/lentago/betula/issues/107) Device drift self-report: deployed conf hash vs main _(opened 2026-08-16, closed 2026-11-29)_
- ✅ [betula#119](https://github.com/lentago/betula/issues/119) Terraform the Axiom tokens (exact import + rotation handoff) _(opened 2026-10-06, closed 2026-11-04)_

</details>

### brasenia — 10 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [181](https://github.com/lentago/brasenia/issues/181) | Feature | Move the family screen in the house onto family-screen/ | 2026-12-26 |
| [156](https://github.com/lentago/brasenia/issues/156) | Feature | Design: a touch screen for the homework checklist (standalone Pi kiosk) | 2026-12-05 |
| [145](https://github.com/lentago/brasenia/issues/145) | Debt | Producers: hold the eight copies of the bus helpers to one hash in a test | 2026-11-04 |
| [142](https://github.com/lentago/brasenia/issues/142) | Debt | README: the Roadmap and the "How it works today (Phase 1)" heading still describe Phase 2 as in progress | 2026-11-04 |
| [139](https://github.com/lentago/brasenia/issues/139) | Bug | Compositor: a burst of new focus panes flips the wall 8–10 times in under a minute | 2026-11-04 |
| [130](https://github.com/lentago/brasenia/issues/130) | Feature | **Epic** · Phase 3: the fleet on the display, and what stays open after ADR-0020 | 2026-10-30 |
| [123](https://github.com/lentago/brasenia/issues/123) | Debt | Close out the 1280×720 pane contract once the external search panes move (ADR-0019) | 2026-10-30 |
| [41](https://github.com/lentago/brasenia/issues/41) | Feature | Lobby-pane variant: a visitor-facing screen in a client's own front room | 2026-10-09 |
| [31](https://github.com/lentago/brasenia/issues/31) | Bug | Focus producer: unauthenticated 304s spend the GitHub budget, so focus panes refresh every few minutes, not every minute | 2026-10-07 |
| [15](https://github.com/lentago/brasenia/issues/15) | Debt | Adopt the display guest (LXC 118) capacity from kalmia | 2026-08-14 |

<details><summary><b>Epic #130</b> · Phase 3: the fleet on the display, and what stays open after ADR-0020 · opened 2026-10-30 · 5 of 12 work items closed</summary>

- ⬜ [brasenia#15](https://github.com/lentago/brasenia/issues/15) Adopt the display guest (LXC 118) capacity from kalmia _(opened 2026-08-14)_
- ⬜ [brasenia#31](https://github.com/lentago/brasenia/issues/31) Focus producer: unauthenticated 304s spend the GitHub budget, so focus panes refresh every few minutes, not every minute _(opened 2026-10-07)_
- ⬜ [brasenia#123](https://github.com/lentago/brasenia/issues/123) Close out the 1280×720 pane contract once the external search panes move (ADR-0019) _(opened 2026-10-30)_
- ⬜ [brasenia#139](https://github.com/lentago/brasenia/issues/139) Compositor: a burst of new focus panes flips the wall 8–10 times in under a minute _(opened 2026-11-04)_
- ⬜ [brasenia#142](https://github.com/lentago/brasenia/issues/142) README: the Roadmap and the "How it works today (Phase 1)" heading still describe Phase 2 as in progress _(opened 2026-11-04)_
- ⬜ [brasenia#145](https://github.com/lentago/brasenia/issues/145) Producers: hold the eight copies of the bus helpers to one hash in a test _(opened 2026-11-04)_
- ⬜ [claytonia#137](https://github.com/lentago/claytonia/issues/137) brasenia on the fleet: share mount on the workers, pane command in the worker prompt, fleet beacons _(opened 2026-10-07)_
- ✅ [brasenia#17](https://github.com/lentago/brasenia/issues/17) Live-ingest pane: concept + ADR, acceptance spec, and VideoScene repoint to `live` with board fallback _(opened 2026-08-15, closed 2026-10-30)_
- ✅ [brasenia#43](https://github.com/lentago/brasenia/issues/43) README intro still calls the pane bus and compositor "the roadmap"; ADR-0008 says they run _(opened 2026-10-12, closed 2026-11-04)_
- ✅ [brasenia#51](https://github.com/lentago/brasenia/issues/51) Pane bus: a producer's author check isn't atomic with its write, so a claim made in between gets overwritten _(opened 2026-10-26, closed 2026-11-04)_
- ✅ [brasenia#99](https://github.com/lentago/brasenia/issues/99) Roku: on a switch, show the new pane's still image until the stream catches up _(opened 2026-10-29, closed 2026-11-04)_
- ✅ [kalmia#99](https://github.com/lentago/kalmia/issues/99) Cast client runtime for brasenia: watchdog sender, receiver hosting, then HLS-stack turn-down (brasenia ADR-0006) _(opened 2026-08-14, closed 2026-10-28)_

</details>

### shared-workflows — 9 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [126](https://github.com/lentago/shared-workflows/issues/126) | — | agent-pr-gate: an approval doesn't unblock auto-merge, because the failed pull_request-event run on the same head stays required until it is re-run | 2026-12-21 |
| [117](https://github.com/lentago/shared-workflows/issues/117) | Debt | **Epic** · Site callers: deploy.yml header comments name a stale site-deploy version | 2026-11-30 |
| [115](https://github.com/lentago/shared-workflows/issues/115) | Debt | PR-workflow rule 1: say what a fleet-wide change under one tracking issue does about Closes | 2026-11-30 |
| [109](https://github.com/lentago/shared-workflows/issues/109) | Bug | claude-review soft-fail notice drops the reported error text | 2026-11-09 |
| [108](https://github.com/lentago/shared-workflows/issues/108) | Feature | site-deploy: optional platforms input so a caller can build linux/arm64 (or multi-arch) images | 2026-11-05 |
| [104](https://github.com/lentago/shared-workflows/issues/104) | Debt | Arming rule: does a head that differs from the reviewed commit only by a rebase onto main count as checked? | 2026-11-04 |
| [87](https://github.com/lentago/shared-workflows/issues/87) | Debt | Add `timeout-minutes` to every reusable workflow job (8 of 9 have none) | 2026-11-01 |
| [85](https://github.com/lentago/shared-workflows/issues/85) | Risk | site-deploy: register a digest-pinned task-definition revision per deploy and stop pushing :latest | 2026-10-30 |
| [57](https://github.com/lentago/shared-workflows/issues/57) | Bug | Rapid successive merges cancel site deploys, and `:latest`-pinned task defs make the survivor non-deterministic | 2026-08-30 |

<details><summary><b>Epic #117</b> · Site callers: deploy.yml header comments name a stale site-deploy version · opened 2026-11-30 · 0 of 3 work items closed</summary>

- ⬜ [site-icecreamtofightwith-com#217](https://github.com/lentago/site-icecreamtofightwith-com/issues/217) deploy.yml header comment names site-deploy @ v1.2.3; the pin is @v1.5.1 _(opened 2026-11-02)_
- ⬜ [site-lentago-dev#121](https://github.com/lentago/site-lentago-dev/issues/121) deploy.yml header names a stale site-deploy version _(opened 2026-11-02)_
- ⬜ [site-pondviewlane-com#104](https://github.com/lentago/site-pondviewlane-com/issues/104) deploy.yml header comment names site-deploy @ v1.2.3; the pin is @v1.5.1 _(opened 2026-11-02)_

</details>

### osmunda — 6 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [27](https://github.com/lentago/osmunda/issues/27) | Bug | n8n: music-curator's workflows fail on every run — Redis and their env were left in CT 113 | 2026-11-04 |
| [26](https://github.com/lentago/osmunda/issues/26) | Feature | Adoption receipt: commit the 2026-08-17 EKS drill timings as a receipt under receipts/ | 2026-11-04 |
| [22](https://github.com/lentago/osmunda/issues/22) | Risk | ci: run kube-linter on apps/ and clusters/, with the n8n securityContext as its baseline | 2026-11-02 |
| [16](https://github.com/lentago/osmunda/issues/16) | Debt | Move n8n from n8n.lab.lentago.dev to n8n.onprem.lentago.dev | 2026-10-14 |
| [12](https://github.com/lentago/osmunda/issues/12) | Risk | Decide how Flux-managed workloads receive secrets, before the n8n cutover | 2026-10-07 |
| [4](https://github.com/lentago/osmunda/issues/4) | Debt | osmunda's node-provisioning disclaimer points at kalmia's k3s role by name (the install lives in kalmia#231) | 2026-08-21 |

### site-icecreamtofightwith-com — 3 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [223](https://github.com/lentago/site-icecreamtofightwith-com/issues/223) | Feature | deploy: build the app image for ARM64 (multi-arch) so solidago can run it on Graviton Fargate | 2026-11-05 |
| [217](https://github.com/lentago/site-icecreamtofightwith-com/issues/217) | Debt | deploy.yml header comment names site-deploy @ v1.2.3; the pin is @v1.5.1 | 2026-11-02 |
| [158](https://github.com/lentago/site-icecreamtofightwith-com/issues/158) | Bug | Tier accent swatches fail WCAG AA contrast as chip/step backgrounds (design decision needed) | 2026-08-16 |

### site-lentago-dev — 3 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [131](https://github.com/lentago/site-lentago-dev/issues/131) | Debt | CLAUDE.md still says CodeRabbit reviews and only Build is required | 2026-11-29 |
| [121](https://github.com/lentago/site-lentago-dev/issues/121) | Debt | deploy.yml header names a stale site-deploy version | 2026-11-02 |
| [67](https://github.com/lentago/site-lentago-dev/issues/67) | Bug | a11y gate ignores `color-contrast`: the Tidewater palette fails 4.5:1 at the design-token level | 2026-08-26 |

### site-pondviewlane-com — 3 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [104](https://github.com/lentago/site-pondviewlane-com/issues/104) | Debt | deploy.yml header comment names site-deploy @ v1.2.3; the pin is @v1.5.1 | 2026-11-02 |
| [100](https://github.com/lentago/site-pondviewlane-com/issues/100) | Risk | Ask widget: send a Cloudflare Turnstile token (enables solidago#241's bot check) | 2026-11-02 |
| [46](https://github.com/lentago/site-pondviewlane-com/issues/46) | Risk | Flip Content-Security-Policy from Report-Only to enforcing | 2026-08-16 |

### monarda — 2 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [65](https://github.com/lentago/monarda/issues/65) | Debt | dependabot.yml: hold the two majors the kit cannot take (typescript 7, @types/node above the Node runtime) | 2026-11-29 |
| [17](https://github.com/lentago/monarda/issues/17) | Feature | Processor presets in the donate block, each with a sandbox walkthrough; one of them is the #5 receipt | 2026-10-12 |

### lupinus — 1 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [40](https://github.com/lentago/lupinus/issues/40) | Feature | **Epic** · Epic: adoption guide — Phase 3 (receipts for the four near-Kits) | 2026-11-04 |

<details><summary><b>Epic #40</b> · Epic: adoption guide — Phase 3 (receipts for the four near-Kits) · opened 2026-11-04 · 0 of 4 work items closed</summary>

- ⬜ [.github#331](https://github.com/lentago/.github/issues/331) Adoption receipt: one recorded run of the lock-in ledger from a clean clone _(opened 2026-11-04)_
- ⬜ [drosera#309](https://github.com/lentago/drosera/issues/309) Adoption receipt: one timed drill of the status page to a Pages target _(opened 2026-11-04)_
- ⬜ [kalmia#281](https://github.com/lentago/kalmia/issues/281) Adoption receipt: a runbook of record and one recorded drill for the Ansible workstation layer _(opened 2026-11-04)_
- ⬜ [osmunda#26](https://github.com/lentago/osmunda/issues/26) Adoption receipt: commit the 2026-08-17 EKS drill timings as a receipt under receipts/ _(opened 2026-11-04)_

</details>

### uvularia-demo-records — 1 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [22](https://github.com/lentago/uvularia-demo-records/issues/22) | Risk | Obligation ma-corp-annual-report is red: the deadline passed | 2026-11-02 |

## Activity — last 30 days

**550 events**, one stream, newest first — 🟣 375 PRs merged · 🟢 175 issues closed

- 🟣 2026-12-28 · [monarda#74](https://github.com/lentago/monarda/pull/74) — build(deps): bump the actions-routine group with 2 updates
- 🟣 2026-12-28 · [betula#177](https://github.com/lentago/betula/pull/177) — chore(deps): bump aws-actions/configure-aws-credentials from 6.3.2 to 6.3.3 in the actions-routine group
- 🟣 2026-12-28 · [epigaea#778](https://github.com/lentago/epigaea/pull/778) — context-snapshot: 20261228-044256
- 🟣 2026-12-28 · [epigaea#777](https://github.com/lentago/epigaea/pull/777) — Dim the Govee string lights to 30% of the other office lamps in every scene
- 🟣 2026-12-27 · [solidago#294](https://github.com/lentago/solidago/pull/294) — build(deps): bump aws-actions/configure-aws-credentials from 6.3.2 to 6.3.3 in the actions-routine group
- 🟣 2026-12-27 · [site-icecreamtofightwith-com#241](https://github.com/lentago/site-icecreamtofightwith-com/pull/241) — Bump marocchino/sticky-pull-request-comment from 4.0.0 to 4.0.2 in the actions-routine group
- 🟣 2026-12-27 · [claytonia#269](https://github.com/lentago/claytonia/pull/269) — chore(deps): bump aws-actions/configure-aws-credentials from 6.3.2 to 6.3.3 in the actions-routine group
- 🟢 2026-12-27 · [kalmia#485](https://github.com/lentago/kalmia/issues/485) — start-workflows: --check can hide the token's expiry, and the guide lags the setup
- 🟣 2026-12-27 · [kalmia#486](https://github.com/lentago/kalmia/pull/486) — start-workflows: show the token's expiry from any answer, and bring the guide up to date
- 🟢 2026-12-27 · [kalmia#483](https://github.com/lentago/kalmia/issues/483) — pub: start GitHub workflows from a local timer, not GitHub's schedule
- 🟣 2026-12-27 · [kalmia#484](https://github.com/lentago/kalmia/pull/484) — pub: start GitHub workflows from a local timer, not GitHub's schedule
- 🟣 2026-12-27 · [site-icecreamtofightwith-com#240](https://github.com/lentago/site-icecreamtofightwith-com/pull/240) — Bump astro from 7.5.1 to 7.5.2 in the astro-stack group
- 🟣 2026-12-27 · [kalmia#482](https://github.com/lentago/kalmia/pull/482) — build(deps): bump aws-actions/configure-aws-credentials from 6.3.2 to 6.3.3 in the actions-routine group
- 🟣 2026-12-27 · [site-pondviewlane-com#120](https://github.com/lentago/site-pondviewlane-com/pull/120) — Bump astro from 7.5.1 to 7.5.2 in the astro-stack group
- 🟣 2026-12-27 · [.github#422](https://github.com/lentago/.github/pull/422) — build(deps): bump the actions-routine group with 2 updates
- 🟣 2026-12-26 · [epigaea#776](https://github.com/lentago/epigaea/pull/776) — context-snapshot: 20261226-223154
- 🟢 2026-12-26 · [kalmia#480](https://github.com/lentago/kalmia/issues/480) — pi_kiosk: a good /data image can be reformatted after a check that only half failed
- 🟣 2026-12-26 · [kalmia#481](https://github.com/lentago/kalmia/pull/481) — pi_kiosk: never reformat a /data image that mounts
- 🟣 2026-12-26 · [epigaea#775](https://github.com/lentago/epigaea/pull/775) — Bump .ha-version to 2026.12.3
- 🟢 2026-12-26 · [brasenia#179](https://github.com/lentago/brasenia/issues/179) — Family screen: a Pi that shows the family panes, on kalmia's kiosk base
- 🟣 2026-12-26 · [brasenia#180](https://github.com/lentago/brasenia/pull/180) — Family screen: the page, server and play for the household's Pi
- 🟢 2026-12-26 · [kalmia#478](https://github.com/lentago/kalmia/issues/478) — pi_kiosk role: a Raspberry Pi that boots to one web page
- 🟢 2026-12-26 · [kalmia#477](https://github.com/lentago/kalmia/issues/477) — Forge: write, capture and build Raspberry Pi SD cards
- 🟣 2026-12-26 · [kalmia#479](https://github.com/lentago/kalmia/pull/479) — Raspberry Pi: card scripts in forge/pi and a kiosk role
- 🟣 2026-12-26 · [uvularia#159](https://github.com/lentago/uvularia/pull/159) — build(deps): bump actions/create-github-app-token from 3.4.0 to 3.5.0 in the actions-routine group
- 🟣 2026-12-26 · [uvularia-site-template#30](https://github.com/lentago/uvularia-site-template/pull/30) — Sync from lentago/uvularia@37ffd36
- 🟣 2026-12-26 · [uvularia#158](https://github.com/lentago/uvularia/pull/158) — build(deps-dev): bump astro from 7.5.1 to 7.5.2 in /templates/site in the site-routine group
- 🟣 2026-12-23 · [epigaea#774](https://github.com/lentago/epigaea/pull/774) — Run the office Twinkly wall at 10% in the candle scenes
- 🟣 2026-12-22 · [epigaea#773](https://github.com/lentago/epigaea/pull/773) — context-snapshot: 20261222-160251
- 🟣 2026-12-22 · [epigaea#772](https://github.com/lentago/epigaea/pull/772) — Flicker the office Twinkly wall in the candle scenes
- 🟣 2026-12-22 · [epigaea#771](https://github.com/lentago/epigaea/pull/771) — Add an office button for the Twinkly wall: music, scene, off
- 🟣 2026-12-22 · [epigaea#770](https://github.com/lentago/epigaea/pull/770) — Leave the office Twinkly wall to the music dongle on scene presses
- 🟣 2026-12-22 · [site-lentago-dev#140](https://github.com/lentago/site-lentago-dev/pull/140) — chore(deps-dev): Bump @types/react from 19.3.3 to 19.3.4 in the npm-routine group
- 🟣 2026-12-22 · [shared-workflows#127](https://github.com/lentago/shared-workflows/pull/127) — chore(deps): Bump the actions-routine group with 3 updates
- 🟣 2026-12-21 · [.github#421](https://github.com/lentago/.github/pull/421) — Weekly fleet reports refresh — 2026-12-21
- 🟣 2026-12-21 · [site-lentago-dev#139](https://github.com/lentago/site-lentago-dev/pull/139) — chore(deps): Bump the astro-stack group with 3 updates
- 🟣 2026-12-21 · [monarda#73](https://github.com/lentago/monarda/pull/73) — build(deps-dev): bump @types/node from 22.20.7 to 22.20.8 in the npm-routine group
- 🟣 2026-12-21 · [epigaea#769](https://github.com/lentago/epigaea/pull/769) — context-snapshot: 20261221-062301
- 🟢 2026-12-21 · [epigaea#767](https://github.com/lentago/epigaea/issues/767) — Office Twinkly wall: follow the office scenes; hand it to the music dongle from the Twinkly app (replaces #763's handoff)
- 🟣 2026-12-21 · [epigaea#768](https://github.com/lentago/epigaea/pull/768) — Make the office Twinkly wall an ordinary member of the office scenes
- 🟢 2026-12-21 · [claytonia#267](https://github.com/lentago/claytonia/issues/267) — run-job: the heartbeat's sleep outlives the job and holds the caller's pipe, so queue-tests takes 19 minutes
- 🟣 2026-12-21 · [claytonia#268](https://github.com/lentago/claytonia/pull/268) — run-job: end the heartbeat and live-link sleeps when the job returns
- 🟢 2026-12-21 · [epigaea#764](https://github.com/lentago/epigaea/issues/764) — CI: Bats is the critical path (135 s); run files in parallel, add job timeouts, PR concurrency and token permissions
- 🟣 2026-12-21 · [epigaea#765](https://github.com/lentago/epigaea/pull/765) — ci: run bats files in parallel; add job timeouts, PR concurrency, token permissions
- 🟣 2026-12-21 · [epigaea#766](https://github.com/lentago/epigaea/pull/766) — context-snapshot: 20261221-053422
- 🟣 2026-12-21 · [epigaea#763](https://github.com/lentago/epigaea/pull/763) — Put the office Twinkly wall in the office scene system for on/off, handed to the music dongle
- 🟢 2026-12-21 · [uvularia-demo-site#17](https://github.com/lentago/uvularia-demo-site/issues/17) — Take the uvularia-site-template update to 5f3d7b5
- 🟣 2026-12-21 · [uvularia-demo-site#16](https://github.com/lentago/uvularia-demo-site/pull/16) — Template update: lentago/uvularia-site-template@5f3d7b5
- 🟣 2026-12-21 · [site-icecreamtofightwith-com#237](https://github.com/lentago/site-icecreamtofightwith-com/pull/237) — Bump marocchino/sticky-pull-request-comment from 3.0.5 to 4.0.0 in the actions-major group
- 🟣 2026-12-21 · [epigaea#759](https://github.com/lentago/epigaea/pull/759) — Add the Govee string lights (light.h7039) to the office scene system as the seventh lamp
- 🟣 2026-12-21 · [epigaea#762](https://github.com/lentago/epigaea/pull/762) — context-snapshot: 20261221-044759
- 🟣 2026-12-21 · [epigaea#761](https://github.com/lentago/epigaea/pull/761) — context-snapshot: 20261221-042203
- 🟣 2026-12-20 · [site-icecreamtofightwith-com#236](https://github.com/lentago/site-icecreamtofightwith-com/pull/236) — Bump the astro-stack group with 3 updates
- 🟣 2026-12-20 · [.github#419](https://github.com/lentago/.github/pull/419) — build(deps): bump github/codeql-action/upload-sarif from 4.39.5 to 4.39.6 in the actions-routine group
- 🟢 2026-12-20 · [drosera#373](https://github.com/lentago/drosera/issues/373) — Network map: show traffic on the Firewalla's own ports
- 🟣 2026-12-20 · [drosera#374](https://github.com/lentago/drosera/pull/374) — Network map: show traffic on the Firewalla's own ports
- 🟢 2026-12-20 · [betula#174](https://github.com/lentago/betula/issues/174) — Ship the Firewalla's port counters, link state and speed to Loki
- 🟣 2026-12-20 · [betula#175](https://github.com/lentago/betula/pull/175) — Ship the Firewalla's port counters, link state and speed to Loki
- 🟣 2026-12-20 · [site-pondviewlane-com#118](https://github.com/lentago/site-pondviewlane-com/pull/118) — Bump the astro-stack group with 3 updates
- 🟢 2026-12-20 · [drosera#371](https://github.com/lentago/drosera/issues/371) — Network map: three node icons are broken images on Grafana Cloud
- 🟣 2026-12-20 · [drosera#372](https://github.com/lentago/drosera/pull/372) — Network map: use icons Grafana Cloud serves
- 🟢 2026-12-20 · [drosera#369](https://github.com/lentago/drosera/issues/369) — On-prem — Network map (weathermap panel)
- 🟣 2026-12-20 · [drosera#370](https://github.com/lentago/drosera/pull/370) — On-prem — Network map on the Network Weathermap NG panel
- 🟢 2026-12-19 · [drosera#367](https://github.com/lentago/drosera/issues/367) — On-prem — Switches: link-state bars render grey instead of green or red
- 🟣 2026-12-19 · [drosera#368](https://github.com/lentago/drosera/pull/368) — On-prem — Switches: link-state bars render grey instead of green or red
- 🟢 2026-12-19 · [drosera#365](https://github.com/lentago/drosera/issues/365) — On-prem — Switches dashboard
- 🟣 2026-12-19 · [drosera#366](https://github.com/lentago/drosera/pull/366) — On-prem — Switches dashboard
- 🟢 2026-12-19 · [drosera#363](https://github.com/lentago/drosera/issues/363) — Collect metrics and logs from the SG2008 switches (sw1–sw3)
- 🟣 2026-12-19 · [drosera#364](https://github.com/lentago/drosera/pull/364) — Collect metrics and logs from the SG2008 switches (sw1–sw3)
- 🟣 2026-12-19 · [uvularia-site-template#29](https://github.com/lentago/uvularia-site-template/pull/29) — Sync from lentago/uvularia@f24041d
- 🟣 2026-12-19 · [uvularia#157](https://github.com/lentago/uvularia/pull/157) — build(deps-dev): bump astro from 7.4.14 to 7.5.1 in /templates/site in the site-routine group
- 🟢 2026-12-19 · [kalmia#473](https://github.com/lentago/kalmia/issues/473) — pub: mirror new photos from the Drive photo inbox to the bullpen share
- 🟣 2026-12-19 · [kalmia#474](https://github.com/lentago/kalmia/pull/474) — pub: mirror new photos from the Drive photo inbox to the bullpen share
- 🟢 2026-12-19 · [claytonia#265](https://github.com/lentago/claytonia/issues/265) — cr-schedule: fire a schedule only when files are waiting on the share
- 🟣 2026-12-19 · [claytonia#266](https://github.com/lentago/claytonia/pull/266) — cr-schedule: fire a schedule only when files are waiting on the share
- 🟢 2026-12-18 · [kalmia#471](https://github.com/lentago/kalmia/issues/471) — pub: read the Family Brief document from the bullpen share
- 🟣 2026-12-18 · [kalmia#472](https://github.com/lentago/kalmia/pull/472) — pub: read the Family Brief document from the bullpen share
- 🟢 2026-12-18 · [brasenia#177](https://github.com/lentago/brasenia/issues/177) — family-brief producer: docs name a source and a deployment that have changed
- 🟣 2026-12-18 · [brasenia#178](https://github.com/lentago/brasenia/pull/178) — family-brief producer: docs name a source and a deployment that have changed
- 🟢 2026-12-18 · [claytonia#263](https://github.com/lentago/claytonia/issues/263) — Household write broker: send the daily household brief and add calendar events from the fleet
- 🟣 2026-12-18 · [claytonia#264](https://github.com/lentago/claytonia/pull/264) — Household write broker: send the daily household brief and add calendar events from the fleet
- 🟢 2026-12-18 · [epigaea#756](https://github.com/lentago/epigaea/issues/756) — Rename the Portrait dashboard to Main and remove the Home dashboard
- 🟣 2026-12-18 · [epigaea#758](https://github.com/lentago/epigaea/pull/758) — Rename the Portrait dashboard to Main and remove the Home dashboard
- 🟣 2026-12-18 · [epigaea#755](https://github.com/lentago/epigaea/pull/755) — context-snapshot: 20261218-023828
- 🟢 2026-12-18 · [epigaea#752](https://github.com/lentago/epigaea/issues/752) — gitops-sync: Core API calls via the Supervisor proxy get 401, so reloads, pushes and the deploy event silently never happen
- 🟣 2026-12-18 · [epigaea#754](https://github.com/lentago/epigaea/pull/754) — gitops-sync: call HA's REST API with ha_token, not the Supervisor proxy
- 🟢 2026-12-18 · [epigaea#750](https://github.com/lentago/epigaea/issues/750) — gitops-sync finalize uses flock -w, which HA's BusyBox flock lacks
- 🟣 2026-12-18 · [epigaea#751](https://github.com/lentago/epigaea/pull/751) — gitops-sync: take the finalize lock without flock -w (BusyBox)
- 🟢 2026-12-18 · [epigaea#746](https://github.com/lentago/epigaea/issues/746) — gitops-sync: report when a merge is loaded into the HA runtime
- 🟣 2026-12-18 · [epigaea#749](https://github.com/lentago/epigaea/pull/749) — gitops-sync: report when a merge is loaded into the HA runtime
- 🟢 2026-12-18 · [kalmia#469](https://github.com/lentago/kalmia/issues/469) — pub: hide Blink's camera arming panel from the Home pane
- 🟣 2026-12-18 · [kalmia#470](https://github.com/lentago/kalmia/pull/470) — pub: hide Blink's camera arming panel from the Home pane
- 🟢 2026-12-18 · [epigaea#747](https://github.com/lentago/epigaea/issues/747) — Home and Portrait: add the basement heater, group off TVs and off speakers
- 🟣 2026-12-18 · [epigaea#748](https://github.com/lentago/epigaea/pull/748) — Home and Portrait: add the basement heater, group off TVs and off speakers
- 🟢 2026-12-18 · [brasenia#175](https://github.com/lentago/brasenia/issues/175) — Home pane: fit what can — one row for off TVs, spend a column's leftover space
- 🟣 2026-12-18 · [brasenia#176](https://github.com/lentago/brasenia/pull/176) — Home pane: fit what can — one row for off TVs, spend a column's leftover space
- 🟢 2026-12-18 · [brasenia#173](https://github.com/lentago/brasenia/issues/173) — Home pane: always list the TVs, whatever their state
- 🟢 2026-12-18 · [epigaea#744](https://github.com/lentago/epigaea/issues/744) — Always show the Upstairs and Basement Roku TVs on Portrait and the brasenia Home pane
- 🟣 2026-12-18 · [brasenia#174](https://github.com/lentago/brasenia/pull/174) — Home pane: always list the TVs, whatever their state
- 🟣 2026-12-18 · [epigaea#745](https://github.com/lentago/epigaea/pull/745) — Portrait: always show the Upstairs and Basement Roku TVs
- 🟢 2026-12-18 · [epigaea#743](https://github.com/lentago/epigaea/issues/743) — Kids TVs Firewalla tiles go grey (unavailable) for ~2 min after a tap
- 🟣 2026-12-18 · [epigaea#742](https://github.com/lentago/epigaea/pull/742) — Kids TVs: stop the toggle scripts greying out the Firewalla tiles
- 🟢 2026-12-18 · [kalmia#467](https://github.com/lentago/kalmia/issues/467) — pub: pass the Home pane's named switches (--light, --block) to brasenia-home
- 🟣 2026-12-18 · [kalmia#468](https://github.com/lentago/kalmia/pull/468) — pub: pass the Home pane's named switches (--light, --block) to brasenia-home
- 🟢 2026-12-18 · [brasenia#171](https://github.com/lentago/brasenia/issues/171) — Home pane: carry the rest of the Portrait dashboard (TVs, Kids TVs blocks, Back Porch, date)
- 🟣 2026-12-18 · [brasenia#172](https://github.com/lentago/brasenia/pull/172) — Home pane: carry the rest of the Portrait dashboard (TVs, Kids TVs blocks, Back Porch, date)
- 🟣 2026-12-17 · [epigaea#741](https://github.com/lentago/epigaea/pull/741) — office_roku_brasenia: record the office stick's new Wi-Fi MAC
- 🟣 2026-12-17 · [epigaea#738](https://github.com/lentago/epigaea/pull/738) — Portrait: point the alarm card at the Konnected panel, not Blink
- 🟣 2026-12-16 · [epigaea#737](https://github.com/lentago/epigaea/pull/737) — context-snapshot: 20261216-214251
- 🟣 2026-12-16 · [epigaea#736](https://github.com/lentago/epigaea/pull/736) — Add the Roku TVs and Kids TVs blocks to Home and Portrait; lock Rachel to Portrait
- 🟣 2026-12-16 · [epigaea#734](https://github.com/lentago/epigaea/pull/734) — Retire the Home co-design and UI-edit dashboards
- 🟣 2026-12-16 · [epigaea#735](https://github.com/lentago/epigaea/pull/735) — context-snapshot: 20261216-211331
- 🟣 2026-12-16 · [epigaea#733](https://github.com/lentago/epigaea/pull/733) — context-snapshot: 20261216-020701
- 🟣 2026-12-16 · [epigaea#731](https://github.com/lentago/epigaea/pull/731) — docs: drop Better Thermostat from the integrations table
- 🟣 2026-12-16 · [epigaea#730](https://github.com/lentago/epigaea/pull/730) — context-snapshot: 20261216-001031
- 🟣 2026-12-15 · [site-lentago-dev#138](https://github.com/lentago/site-lentago-dev/pull/138) — chore(deps): Bump the astro-stack group with 2 updates
- 🟣 2026-12-15 · [monarda#71](https://github.com/lentago/monarda/pull/71) — build(deps): bump astro from 7.4.13 to 7.4.14 in the astro-stack group
- 🟣 2026-12-15 · [.github#418](https://github.com/lentago/.github/pull/418) — Weekly fleet reports refresh — 2026-12-15
- 🟣 2026-12-14 · [site-lentago-dev#137](https://github.com/lentago/site-lentago-dev/pull/137) — chore(deps): Bump the actions-routine group with 7 updates
- 🟣 2026-12-14 · [site-icecreamtofightwith-com#235](https://github.com/lentago/site-icecreamtofightwith-com/pull/235) — Bump the actions-routine group with 8 updates
- 🟣 2026-12-14 · [shared-workflows#125](https://github.com/lentago/shared-workflows/pull/125) — chore(deps): Bump the actions-routine group with 5 updates
- 🟣 2026-12-14 · [osmunda#30](https://github.com/lentago/osmunda/pull/30) — build(deps): Bump the actions-routine group with 5 updates
- 🟣 2026-12-14 · [monarda#70](https://github.com/lentago/monarda/pull/70) — build(deps): bump the actions-routine group with 2 updates
- 🟣 2026-12-14 · [epigaea#729](https://github.com/lentago/epigaea/pull/729) — build(deps): bump the actions-routine group with 5 updates
- 🟣 2026-12-14 · [drosera#362](https://github.com/lentago/drosera/pull/362) — chore(deps): Bump the actions-routine group with 7 updates
- 🟢 2026-12-14 · [kalmia#464](https://github.com/lentago/kalmia/issues/464) — Prompt: per-host colored hostname badge so the workstations are distinguishable
- 🟣 2026-12-14 · [kalmia#465](https://github.com/lentago/kalmia/pull/465) — Prompt: per-host colored hostname badge so the workstations are distinguishable
- 🟢 2026-12-14 · [kalmia#442](https://github.com/lentago/kalmia/issues/442) — claude_transcripts: client directory mode flips every run (never changed=0)
- 🟣 2026-12-14 · [kalmia#462](https://github.com/lentago/kalmia/pull/462) — claude_transcripts: keep the package directory traversable (0755)
- 🟣 2026-12-14 · [solidago#293](https://github.com/lentago/solidago/pull/293) — build(deps): bump the actions-routine group with 7 updates
- 🟣 2026-12-14 · [site-pondviewlane-com#117](https://github.com/lentago/site-pondviewlane-com/pull/117) — Bump the astro-stack group with 2 updates
- 🟣 2026-12-14 · [site-icecreamtofightwith-com#234](https://github.com/lentago/site-icecreamtofightwith-com/pull/234) — Bump the astro-stack group with 3 updates
- 🟣 2026-12-14 · [claytonia#262](https://github.com/lentago/claytonia/pull/262) — chore(deps): bump the actions-routine group with 7 updates
- 🟣 2026-12-14 · [brasenia#170](https://github.com/lentago/brasenia/pull/170) — build(deps): bump the actions-routine group with 5 updates
- 🟣 2026-12-14 · [betula#173](https://github.com/lentago/betula/pull/173) — chore(deps): bump the actions-routine group with 7 updates
- 🟣 2026-12-14 · [asclepias#35](https://github.com/lentago/asclepias/pull/35) — build(deps): bump the actions-routine group with 4 updates
- 🟣 2026-12-13 · [uvularia#156](https://github.com/lentago/uvularia/pull/156) — build(deps): bump the actions-routine group with 6 updates
- 🟣 2026-12-13 · [site-pondviewlane-com#116](https://github.com/lentago/site-pondviewlane-com/pull/116) — Bump the actions-routine group with 6 updates
- 🟣 2026-12-13 · [repo-template#37](https://github.com/lentago/repo-template/pull/37) — build(deps): bump the actions-routine group with 4 updates
- 🟣 2026-12-13 · [kalmia#461](https://github.com/lentago/kalmia/pull/461) — build(deps): bump the actions-routine group with 7 updates
- 🟣 2026-12-13 · [.github#417](https://github.com/lentago/.github/pull/417) — build(deps): bump the actions-routine group with 6 updates
- 🟣 2026-12-13 · [uvularia-site-template#28](https://github.com/lentago/uvularia-site-template/pull/28) — Sync from lentago/uvularia@58ddb24
- 🟣 2026-12-13 · [uvularia#155](https://github.com/lentago/uvularia/pull/155) — build(deps-dev): bump astro from 7.4.13 to 7.4.14 in /templates/site in the site-routine group
- 🟣 2026-12-11 · [epigaea#728](https://github.com/lentago/epigaea/pull/728) — context-snapshot: 20261211-152955
- 🟣 2026-12-11 · [mitchella#39](https://github.com/lentago/mitchella/pull/39) — Bump the actions-routine group with 2 updates
- 🟣 2026-12-11 · [epigaea#727](https://github.com/lentago/epigaea/pull/727) — context-snapshot: 20261211-040732
- 🟣 2026-12-11 · [epigaea#726](https://github.com/lentago/epigaea/pull/726) — Bump .ha-version to 2026.12.2
- 🟢 2026-12-10 · [kalmia#459](https://github.com/lentago/kalmia/issues/459) — PVE nodes have not monitored the UPS since 2026-09-03: neptune's upsd moved, renamed the UPS and replaced the NUT user
- 🟣 2026-12-10 · [kalmia#460](https://github.com/lentago/kalmia/pull/460) — UPS monitoring: kalmia's own NUT secondary user on neptune and a codified NUT client
- 🟢 2026-12-10 · [uvularia-demo-site#15](https://github.com/lentago/uvularia-demo-site/issues/15) — Take the uvularia-site-template update to 9d570a3
- 🟣 2026-12-10 · [uvularia-demo-site#14](https://github.com/lentago/uvularia-demo-site/pull/14) — Template update: lentago/uvularia-site-template@9d570a3
- 🟢 2026-12-10 · [betula#171](https://github.com/lentago/betula/issues/171) — Healthcheck misses a Zeek-only stall: ACL writes hide it, and docker restart keeps stale tail DBs
- 🟣 2026-12-10 · [betula#172](https://github.com/lentago/betula/pull/172) — Catch a Zeek-only stall in the healthcheck and recreate on it
- 🟣 2026-12-10 · [kalmia#453](https://github.com/lentago/kalmia/pull/453) — Restore bench: restore_bench role and the nightly isolated restore drill
- 🟣 2026-12-10 · [kalmia#458](https://github.com/lentago/kalmia/pull/458) — Restore bench: first-boot hook ignores the installer's stage argument
- 🟢 2026-12-10 · [kalmia#456](https://github.com/lentago/kalmia/issues/456) — Delete the retired viewer_host role: it removes /etc/claude-code/managed-settings.json on any ubuntu_laptop host
- 🟣 2026-12-10 · [kalmia#457](https://github.com/lentago/kalmia/pull/457) — Delete the retired viewer_host role: it removes /etc/claude-code/managed-settings.json on any ubuntu_laptop host
- 🟣 2026-12-10 · [kalmia#455](https://github.com/lentago/kalmia/pull/455) — ADOPTION.md: runbook of record for the Ansible workstation layer
- 🟣 2026-12-10 · [kalmia#454](https://github.com/lentago/kalmia/pull/454) — backups.json: fold in the restore bench's drill fragment as restore_drill
- 🟣 2026-12-10 · [kalmia#452](https://github.com/lentago/kalmia/pull/452) — Restore bench: automated-install ISO from a committed answer file
- 🟢 2026-12-09 · [epigaea#724](https://github.com/lentago/epigaea/issues/724) — Drop the #719 pending-rename entries from the dashboard allowlist
- 🟣 2026-12-09 · [epigaea#723](https://github.com/lentago/epigaea/pull/723) — Drop the #719 pending-rename entries from the dashboard allowlist
- 🟣 2026-12-09 · [epigaea#722](https://github.com/lentago/epigaea/pull/722) — context-snapshot: 20261209-200444
- 🟢 2026-12-09 · [epigaea#719](https://github.com/lentago/epigaea/issues/719) — Proxmox VE entity IDs carry earlier guests' names (lunaria, claytonia-forge-build, win-11-ws)
- 🟣 2026-12-09 · [epigaea#720](https://github.com/lentago/epigaea/pull/720) — Rename Proxmox VE entity IDs that carry earlier guests' names
- 🟢 2026-12-09 · [epigaea#717](https://github.com/lentago/epigaea/issues/717) — Lens 2: leave agent-pr-gate approval holds out of the failed-checks feed
- 🟣 2026-12-09 · [epigaea#718](https://github.com/lentago/epigaea/pull/718) — Lens 2: leave agent-pr-gate approval holds out of failed checks
- 🟢 2026-12-09 · [drosera#358](https://github.com/lentago/drosera/issues/358) — GitHub — Actions: leave agent-pr-gate approval holds out of the failed-checks panels
- 🟣 2026-12-09 · [drosera#359](https://github.com/lentago/drosera/pull/359) — GitHub — Actions: leave agent-pr-gate approval holds out of the failed-checks panels
- 🟢 2026-12-09 · [drosera#356](https://github.com/lentago/drosera/issues/356) — Alert when the cluster's QDevice vote goes missing (corosync quorum metrics)
- 🟣 2026-12-09 · [drosera#357](https://github.com/lentago/drosera/pull/357) — Corosync quorum and QDevice vote metrics + alerts (#356)
- 🟢 2026-12-09 · [kalmia#447](https://github.com/lentago/kalmia/issues/447) — neptune role: codify the corosync-qnetd QDevice host (UGOS workarounds) and document the QDevice
- 🟣 2026-12-09 · [kalmia#448](https://github.com/lentago/kalmia/pull/448) — neptune: codify corosync-qnetd QDevice host and document it
- 🟢 2026-12-09 · [epigaea#711](https://github.com/lentago/epigaea/issues/711) — HA device name for VM 102 still reads xubuntu-ws; confirm it follows kalmia's xws rename
- 🟢 2026-12-09 · [epigaea#713](https://github.com/lentago/epigaea/issues/713) — Retire pve and pve2 from the Lab Status dashboards and HA's Proxmox VE integration
- 🟣 2026-12-09 · [epigaea#715](https://github.com/lentago/epigaea/pull/715) — context-snapshot: 20261209-183344
- 🟢 2026-12-09 · [claytonia#261](https://github.com/lentago/claytonia/issues/261) — Repoint claytonia off pve: API endpoint to pve4, direct SSH
- 🟣 2026-12-09 · [claytonia#260](https://github.com/lentago/claytonia/pull/260) — Retire pve and pve2: API endpoint to pve4, direct SSH
- 🟢 2026-12-09 · [brasenia#169](https://github.com/lentago/brasenia/issues/169) — Runbooks: reach pve4 directly (pve retired)
- 🟢 2026-12-09 · [drosera#354](https://github.com/lentago/drosera/issues/354) — Retire pve and pve2 from monitoring
- 🟣 2026-12-09 · [drosera#353](https://github.com/lentago/drosera/pull/353) — Retire pve and pve2 from monitoring
- 🟣 2026-12-09 · [brasenia#168](https://github.com/lentago/brasenia/pull/168) — Docs: reach pve4 directly (pve retired)
- 🟢 2026-12-09 · [kalmia#446](https://github.com/lentago/kalmia/issues/446) — Repoint kalmia off pve/pve2: API endpoint to pve4, direct SSH, pve_host lists
- 🟣 2026-12-09 · [kalmia#444](https://github.com/lentago/kalmia/pull/444) — Retire pve and pve2: API endpoint to pve4, no SSH jump host
- 🟣 2026-12-09 · [epigaea#714](https://github.com/lentago/epigaea/pull/714) — Retire pve and pve2 from the Lab Status dashboards
- 🟢 2026-12-09 · [kalmia#439](https://github.com/lentago/kalmia/issues/439) — Rename hosts: cpitzi-ThinkPad → driver, xubuntu-ws → xws
- 🟣 2026-12-09 · [kalmia#443](https://github.com/lentago/kalmia/pull/443) — host_renames: keep the entries rather than prune them
- 🟢 2026-12-09 · [betula#169](https://github.com/lentago/betula/issues/169) — Rename xubuntu-ws to xws (lentago/kalmia#439)
- 🟣 2026-12-09 · [betula#170](https://github.com/lentago/betula/pull/170) — Rename xubuntu-ws to xws (lentago/kalmia#439)
- 🟢 2026-12-09 · [kalmia#441](https://github.com/lentago/kalmia/issues/441) — kalmia code for the driver/xws host rename (#439)
- 🟣 2026-12-09 · [kalmia#440](https://github.com/lentago/kalmia/pull/440) — Rename hosts: cpitzi-ThinkPad → driver, xubuntu-ws → xws
- 🟣 2026-12-09 · [epigaea#712](https://github.com/lentago/epigaea/pull/712) — Drop the xws pending-rename entry from the dashboard allowlist
- 🟣 2026-12-09 · [epigaea#710](https://github.com/lentago/epigaea/pull/710) — context-snapshot: 20261209-164841
- 🟢 2026-12-09 · [epigaea#708](https://github.com/lentago/epigaea/issues/708) — Rename xubuntu-ws → xws: dashboard labels, comments and HA entity IDs (kalmia#439)
- 🟣 2026-12-09 · [epigaea#709](https://github.com/lentago/epigaea/pull/709) — Rename xubuntu-ws → xws: dashboard labels, comments and HA entity IDs (kalmia#439)
- 🟣 2026-12-09 · [kalmia#438](https://github.com/lentago/kalmia/pull/438) — pve_host: XFCE console desktop on pve and pve2
- 🟣 2026-12-09 · [kalmia#437](https://github.com/lentago/kalmia/pull/437) — pve_host: run BlueZ on pve and pve2 for a console keyboard and mouse
- 🟣 2026-12-09 · [epigaea#707](https://github.com/lentago/epigaea/pull/707) — context-snapshot: 20261209-153753
- 🟢 2026-12-09 · [epigaea#705](https://github.com/lentago/epigaea/issues/705) — Lens 2 CI chart: unquoted comma in the header title makes apexcharts-card reject its config
- 🟣 2026-12-09 · [epigaea#706](https://github.com/lentago/epigaea/pull/706) — Lens 2 CI chart: quote the header title so apexcharts-card accepts its config
- 🟣 2026-12-09 · [epigaea#704](https://github.com/lentago/epigaea/pull/704) — context-snapshot: 20261209-151747
- 🟢 2026-12-09 · [epigaea#702](https://github.com/lentago/epigaea/issues/702) — Lens 2 CI checks feed: the full 7-day listing every poll is too heavy and starves the first fill
- 🟣 2026-12-09 · [epigaea#703](https://github.com/lentago/epigaea/pull/703) — Lens 2 CI checks feed: list the last 6 hours between daily full listings
- 🟢 2026-12-09 · [epigaea#699](https://github.com/lentago/epigaea/issues/699) — Lens 2 (Repos): failed CI checks histogram, in parallel with drosera's
- 🟣 2026-12-09 · [epigaea#700](https://github.com/lentago/epigaea/pull/700) — Lens 2 (Repos): failed CI checks histogram and most-failed ranking, in parallel with drosera's
- 🟣 2026-12-09 · [epigaea#701](https://github.com/lentago/epigaea/pull/701) — context-snapshot: 20261209-145255
- 🟢 2026-12-09 · [drosera#351](https://github.com/lentago/drosera/issues/351) — GitHub — Actions: per-day failed-checks panel is off by one bucket and omits today
- 🟣 2026-12-09 · [drosera#352](https://github.com/lentago/drosera/pull/352) — GitHub — Actions: failed-checks panel in 1h buckets, bars aligned to their window
- 🟢 2026-12-09 · [epigaea#696](https://github.com/lentago/epigaea/issues/696) — switch.bonus_room is unavailable: confirm it is expected or fix the flapping group
- 🟣 2026-12-09 · [epigaea#697](https://github.com/lentago/epigaea/pull/697) — Lens 4: leave the play room power switch and its bulbs off the offline list
- 🟢 2026-12-09 · [drosera#349](https://github.com/lentago/drosera/issues/349) — GitHub — Actions: histogram of failed CI checks
- 🟣 2026-12-09 · [drosera#350](https://github.com/lentago/drosera/pull/350) — GitHub — Actions: histogram of failed CI checks
- 🟢 2026-12-09 · [kalmia#435](https://github.com/lentago/kalmia/issues/435) — Drop the removed ZHA door sensors from pub_viewport_home_hide
- 🟣 2026-12-09 · [kalmia#436](https://github.com/lentago/kalmia/pull/436) — Drop the removed ZHA door sensors from pub_viewport_home_hide
- 🟢 2026-12-09 · [epigaea#687](https://github.com/lentago/epigaea/issues/687) — Two Zigbee room sensors (Jacob's Room, Hannah's Room) have been unreachable for 90+ days; Z-Wave Node 4 never interviewed
- 🟣 2026-12-09 · [epigaea#695](https://github.com/lentago/epigaea/pull/695) — context-snapshot: 20261209-065249
- 🟢 2026-12-09 · [epigaea#674](https://github.com/lentago/epigaea/issues/674) — Finish the stub lenses of the Lentago Lab Status dashboard
- 🟣 2026-12-09 · [epigaea#691](https://github.com/lentago/epigaea/pull/691) — Lens 4 (Networks): Wi-Fi access points and clients from drosera's mesh feed
- 🟣 2026-12-09 · [epigaea#692](https://github.com/lentago/epigaea/pull/692) — Lens 6 (Backups): show guests outside every backup job as excluded by design
- 🟢 2026-12-09 · [epigaea#694](https://github.com/lentago/epigaea/issues/694) — alexa_devices logs ERROR every poll when it can't refresh device communications settings, so Lens 5's errors-today count never reads zero
- 🟣 2026-12-09 · [epigaea#693](https://github.com/lentago/epigaea/pull/693) — context-snapshot: 20261209-061749
- 🟢 2026-12-09 · [epigaea#688](https://github.com/lentago/epigaea/issues/688) — Office Roku REST sensor logs ERRORs whenever the stick is off the network, so Lens 5's errors-today count is never quiet
- 🟣 2026-12-09 · [epigaea#690](https://github.com/lentago/epigaea/pull/690) — Office Roku REST sensor logs ERRORs whenever the stick is off the network, so Lens 5's errors-today count is never quiet
- 🟢 2026-12-09 · [epigaea#681](https://github.com/lentago/epigaea/issues/681) — Lens 7 (Issues): low-batteries list renders on one line, and issues.yaml keeps YAML Lint red on main
- 🟣 2026-12-09 · [epigaea#689](https://github.com/lentago/epigaea/pull/689) — Lens 7 (Issues): low-batteries list renders on one line, and issues.yaml keeps YAML Lint red on main
- 🟣 2026-12-09 · [epigaea#685](https://github.com/lentago/epigaea/pull/685) — Lens 6 (Backups): vzdump per guest, HA backups, neptune health, scrub and off-site copy
- 🟣 2026-12-09 · [epigaea#682](https://github.com/lentago/epigaea/pull/682) — Lens 4 (Networks): internet, segments, LAN inventory, meshes and unreachable devices
- 🟢 2026-12-09 · [drosera#347](https://github.com/lentago/drosera/issues/347) — Publish Wi-Fi mesh status JSON for the Lab Status Networks lens
- 🟣 2026-12-09 · [drosera#348](https://github.com/lentago/drosera/pull/348) — Publish Wi-Fi mesh status JSON for the Lab Status Networks lens
- 🟢 2026-12-09 · [betula#167](https://github.com/lentago/betula/issues/167) — Publish LAN inventory counts JSON for the Lab Status Networks lens
- 🟣 2026-12-09 · [betula#168](https://github.com/lentago/betula/pull/168) — Publish LAN inventory counts for the Lab Status Networks lens
- 🟢 2026-12-09 · [epigaea#683](https://github.com/lentago/epigaea/issues/683) — Context dump: the 05:00Z run on 2026-12-09 exited 1 within a second of starting
- 🟣 2026-12-09 · [epigaea#686](https://github.com/lentago/epigaea/pull/686) — Context dump: hold the gitops-sync lock so the two never fetch at once
- 🟣 2026-12-09 · [epigaea#684](https://github.com/lentago/epigaea/pull/684) — context-snapshot: 20261209-052823
- 🟣 2026-12-09 · [epigaea#680](https://github.com/lentago/epigaea/pull/680) — Lens 5 (Automations): silent-failure view with pipeline, CI and error-log health
- 🟢 2026-12-09 · [kalmia#430](https://github.com/lentago/kalmia/issues/430) — Schedule a monthly btrfs scrub on neptune's /volume1
- 🟣 2026-12-09 · [kalmia#432](https://github.com/lentago/kalmia/pull/432) — neptune: monthly btrfs scrub of /volume1
- 🟣 2026-12-09 · [epigaea#679](https://github.com/lentago/epigaea/pull/679) — Lens 3 (Smart Home): alarm, needs-attention list, rooms, and comfort trends
- 🟢 2026-12-09 · [kalmia#428](https://github.com/lentago/kalmia/issues/428) — Publish backup status (per-guest vzdump, NAS scrub) for the Lab Status Backups lens
- 🟣 2026-12-09 · [kalmia#429](https://github.com/lentago/kalmia/pull/429) — Publish backup status (per-guest vzdump, NAS scrub) for the Lab Status Backups lens
- 🟣 2026-12-09 · [epigaea#678](https://github.com/lentago/epigaea/pull/678) — context-snapshot: 20261209-045256
- 🟢 2026-12-09 · [shared-workflows#124](https://github.com/lentago/shared-workflows/issues/124) — agent-pr-verdict hits startup_failure on Dependabot PR #123
- 🟣 2026-12-09 · [shared-workflows#123](https://github.com/lentago/shared-workflows/pull/123) — chore(deps): Bump the actions-routine group with 3 updates
- 🟢 2026-12-09 · [kalmia#426](https://github.com/lentago/kalmia/issues/426) — Pull brasenia onto pub every 15 minutes, not daily
- 🟣 2026-12-09 · [kalmia#427](https://github.com/lentago/kalmia/pull/427) — pub: run brasenia-update every 15 minutes
- 🟣 2026-12-09 · [epigaea#677](https://github.com/lentago/epigaea/pull/677) — Lens 7 (Issues): alarm, low batteries and the GitHub issue queue
- 🟣 2026-12-09 · [epigaea#676](https://github.com/lentago/epigaea/pull/676) — Lens 2 (Repos): GitHub activity counts on the Lab Status dashboard
- 🟢 2026-12-09 · [epigaea#664](https://github.com/lentago/epigaea/issues/664) — Lab status views place grafana-stack (LXC 105) on pve3; it runs on pve5
- 🟣 2026-12-09 · [epigaea#675](https://github.com/lentago/epigaea/pull/675) — Lab status views place grafana-stack (LXC 105) on pve5, where it runs
- 🟢 2026-12-09 · [epigaea#533](https://github.com/lentago/epigaea/issues/533) — Rename the lentago-lab-status dashboard and the pitzilabs_homelab_observability sensor
- 🟢 2026-12-09 · [kalmia#424](https://github.com/lentago/kalmia/issues/424) — pub: brasenia units stay dead after a NAS mount blip (ConditionPathIsMountPoint is never retried)
- 🟣 2026-12-09 · [kalmia#425](https://github.com/lentago/kalmia/pull/425) — pub: brasenia and pub-signals units retry after a NAS mount blip
- 🟢 2026-12-09 · [brasenia#166](https://github.com/lentago/brasenia/issues/166) — Polish the home pane, modeled on epigaea's Portrait dashboard
- 🟣 2026-12-09 · [brasenia#167](https://github.com/lentago/brasenia/pull/167) — Home pane: carry the Portrait dashboard's information
- 🟢 2026-12-09 · [drosera#346](https://github.com/lentago/drosera/issues/346) — Visualize the Synology Wi-Fi mesh metrics
- 🟢 2026-12-09 · [brasenia#164](https://github.com/lentago/brasenia/issues/164) — compositor: exits on a transient OSError from the NAS webroot instead of retrying the tick
- 🟣 2026-12-09 · [brasenia#165](https://github.com/lentago/brasenia/pull/165) — compositor: keep looping on a transient OSError from the NAS webroot
- 🟣 2026-12-08 · [site-lentago-dev#135](https://github.com/lentago/site-lentago-dev/pull/135) — chore(deps): Bump nginx from `84f7876` to `6a3df73`
- 🟣 2026-12-08 · [epigaea#637](https://github.com/lentago/epigaea/pull/637) — Alexa shopping list doc: rename the Alexa device and ids to keep the email out
- 🟣 2026-12-08 · [epigaea#671](https://github.com/lentago/epigaea/pull/671) — Retire the unanswered-texts flags; keep received texts as data
- 🟢 2026-12-08 · [epigaea#628](https://github.com/lentago/epigaea/issues/628) — Credential files in /config are untracked but not gitignored
- 🟣 2026-12-08 · [epigaea#629](https://github.com/lentago/epigaea/pull/629) — Gitignore live-box credentials and backup copies
- 🟢 2026-12-08 · [kalmia#422](https://github.com/lentago/kalmia/issues/422) — Claude Code footer: three-row status line with Remote Control and client, plus GitHub link badges
- 🟣 2026-12-08 · [kalmia#423](https://github.com/lentago/kalmia/pull/423) — Claude Code footer: three-row status line with Remote Control and client, plus GitHub link badges
- 🟢 2026-12-08 · [kalmia#420](https://github.com/lentago/kalmia/issues/420) — Claude Code: Remote Control by default and host/client in every session title
- 🟣 2026-12-08 · [kalmia#421](https://github.com/lentago/kalmia/pull/421) — Claude Code: Remote Control by default and host/client in every session title
- 🟣 2026-12-08 · [epigaea#673](https://github.com/lentago/epigaea/pull/673) — Add synology_srm device tracker for the Synology Wi-Fi mesh
- 🟢 2026-12-08 · [drosera#343](https://github.com/lentago/drosera/issues/343) — Collect metrics and logs from the Synology Wi-Fi mesh (RT6600ax + WRX560)
- 🟣 2026-12-08 · [drosera#344](https://github.com/lentago/drosera/pull/344) — Collect metrics and logs from the Synology Wi-Fi mesh (RT6600ax + WRX560)
- 🟣 2026-12-08 · [epigaea#672](https://github.com/lentago/epigaea/pull/672) — context-snapshot: 20261208-173533
- 🟣 2026-12-08 · [site-lentago-dev#136](https://github.com/lentago/site-lentago-dev/pull/136) — chore(deps-dev): Bump @types/react from 19.3.0 to 19.3.3 in the npm-routine group
- 🟣 2026-12-08 · [drosera#342](https://github.com/lentago/drosera/pull/342) — chore(deps): Bump aws-actions/configure-aws-credentials from 6.3.0 to 6.3.1 in the actions-routine group
- 🟣 2026-12-08 · [.github#415](https://github.com/lentago/.github/pull/415) — Weekly fleet reports refresh — 2026-12-08
- 🟣 2026-12-07 · [epigaea#670](https://github.com/lentago/epigaea/pull/670) — Portrait dashboard: drop the section headings
- 🟣 2026-12-07 · [epigaea#669](https://github.com/lentago/epigaea/pull/669) — context-snapshot: 20261207-173139
- 🟢 2026-12-07 · [kalmia#418](https://github.com/lentago/kalmia/issues/418) — standing: add a `home` subcommand to attach to the standing Home Claude
- 🟣 2026-12-07 · [kalmia#419](https://github.com/lentago/kalmia/pull/419) — standing: add a `home` subcommand to attach to the standing Home Claude
- 🟢 2026-12-07 · [epigaea#666](https://github.com/lentago/epigaea/issues/666) — Kids TVs internet block/unblock tile (Firewalla rule 758)
- 🟣 2026-12-07 · [epigaea#667](https://github.com/lentago/epigaea/pull/667) — Kids TVs internet block/unblock tile (Firewalla rule 758)
- 🟢 2026-12-07 · [epigaea#650](https://github.com/lentago/epigaea/issues/650) — person.rachel_morse reports home while she is away
- 🟣 2026-12-07 · [epigaea#665](https://github.com/lentago/epigaea/pull/665) — context-snapshot: 20261207-162736
- 🟢 2026-12-07 · [epigaea#656](https://github.com/lentago/epigaea/issues/656) — Lab status dashboard references missing binary_sensor.fedora_ws_status
- 🟢 2026-12-07 · [epigaea#649](https://github.com/lentago/epigaea/issues/649) — Dashboard Entities check fails on main: binary_sensor.fedora_ws_status no longer exists
- 🟢 2026-12-07 · [epigaea#644](https://github.com/lentago/epigaea/issues/644) — Dashboard Entities fails: Lentago Lab views still reference retired fedora-ws
- 🟣 2026-12-07 · [epigaea#663](https://github.com/lentago/epigaea/pull/663) — Dashboards: retire fedora-ws from the lab views; prune the Desk allowlist entry
- 🟣 2026-12-07 · [epigaea#662](https://github.com/lentago/epigaea/pull/662) — context-snapshot: 20261207-150900
- 🟣 2026-12-07 · [epigaea#660](https://github.com/lentago/epigaea/pull/660) — context-snapshot: 20261207-145510
- 🟣 2026-12-07 · [epigaea#659](https://github.com/lentago/epigaea/pull/659) — Sonos swap: Play:5 becomes the Desk, the Move becomes the Kitchen
- 🟣 2026-12-07 · [epigaea#658](https://github.com/lentago/epigaea/pull/658) — Portrait dashboard: keep light and opening cards on screen, lit by status
- 🟢 2026-12-07 · [brasenia#162](https://github.com/lentago/brasenia/issues/162) — Remove the browser preview: brs-engine is not reliable enough to test the app
- 🟣 2026-12-07 · [brasenia#163](https://github.com/lentago/brasenia/pull/163) — Remove the browser preview: brs-engine is not reliable enough to test the app
- 🟢 2026-12-07 · [brasenia#160](https://github.com/lentago/brasenia/issues/160) — Preview: sample mode flashes the player's spinner every 3 s over a blank screen
- 🟣 2026-12-07 · [brasenia#161](https://github.com/lentago/brasenia/pull/161) — Preview: play a still test card in sample mode instead of a missing stream
- 🟣 2026-12-07 · [epigaea#657](https://github.com/lentago/epigaea/pull/657) — Portrait dashboard v2: tighter layout, gates on the lights themselves
- 🟣 2026-12-07 · [epigaea#655](https://github.com/lentago/epigaea/pull/655) — Dashboards: kiosk-mode locks only the Kiosk user
- 🟣 2026-12-07 · [epigaea#654](https://github.com/lentago/epigaea/pull/654) — context-snapshot: 20261207-011655
- 🟣 2026-12-07 · [epigaea#653](https://github.com/lentago/epigaea/pull/653) — Portrait dashboard for the Fire Max 11 tablet
- 🟣 2026-12-06 · [epigaea#652](https://github.com/lentago/epigaea/pull/652) — context-snapshot: 20261206-215323
- 🟣 2026-12-06 · [epigaea#651](https://github.com/lentago/epigaea/pull/651) — context-snapshot: 20261206-195458
- 🟢 2026-12-06 · [epigaea#647](https://github.com/lentago/epigaea/issues/647) — Firewalla rule switches in HA are unavailable since 2026-12-05; smoke-test the firewalla_local integration
- 🟣 2026-12-06 · [epigaea#648](https://github.com/lentago/epigaea/pull/648) — Retire the Kids-TVs block switches and Screen Break wiring
- 🟣 2026-12-06 · [site-pondviewlane-com#115](https://github.com/lentago/site-pondviewlane-com/pull/115) — Bump sharp from 0.35.5 to 0.35.6 in the npm-routine group across 1 directory
- 🟣 2026-12-06 · [site-pondviewlane-com#114](https://github.com/lentago/site-pondviewlane-com/pull/114) — Bump @astrojs/starlight from 0.43.1 to 0.43.2 in the astro-stack group
- 🟣 2026-12-06 · [brasenia#159](https://github.com/lentago/brasenia/pull/159) — Preview the Roku app in a browser, keyboard as the remote
- 🟢 2026-12-06 · [brasenia#157](https://github.com/lentago/brasenia/issues/157) — Docs: list the Upstairs TV as a third Roku screen
- 🟣 2026-12-06 · [brasenia#158](https://github.com/lentago/brasenia/pull/158) — Docs: list the Upstairs TV as a third Roku screen
- 🟣 2026-12-05 · [epigaea#646](https://github.com/lentago/epigaea/pull/646) — context-snapshot: 20261205-190745
- 🟣 2026-12-05 · [epigaea#643](https://github.com/lentago/epigaea/pull/643) — Homework list: nightly clear of finished items
- 🟣 2026-12-05 · [kalmia#417](https://github.com/lentago/kalmia/pull/417) — pub: turn on brasenia's homework checklist
- 🟣 2026-12-05 · [brasenia#155](https://github.com/lentago/brasenia/pull/155) — Homework checklist: a kid-facing pane, ticked with the Roku remote
- 🟣 2026-12-05 · [epigaea#642](https://github.com/lentago/epigaea/pull/642) — context-snapshot: 20261205-161920
- 🟢 2026-12-05 · [kalmia#415](https://github.com/lentago/kalmia/issues/415) — pve5: give VM 102 xubuntu-ws 24 GiB; retire fedora-ws (VM 104)
- 🟣 2026-12-05 · [kalmia#413](https://github.com/lentago/kalmia/pull/413) — pve5: VM 102 xubuntu-ws 16 -> 24 GiB; retire fedora-ws (VM 104)
- 🟢 2026-12-05 · [kalmia#414](https://github.com/lentago/kalmia/issues/414) — standing: a bare `up` starts every EM, and each EM loads every MCP server
- 🟣 2026-12-05 · [kalmia#412](https://github.com/lentago/kalmia/pull/412) — standing: bare `up` starts only the Director; EMs get a lean MCP set
- 🟢 2026-12-05 · [brasenia#153](https://github.com/lentago/brasenia/issues/153) — Configurator: hide a produced pane from the rubric settings page
- 🟣 2026-12-05 · [brasenia#154](https://github.com/lentago/brasenia/pull/154) — Configurator: hide a produced pane from the rubric settings page
- 🟣 2026-12-05 · [epigaea#641](https://github.com/lentago/epigaea/pull/641) — context-snapshot: 20261205-042206
- 🟣 2026-12-05 · [epigaea#640](https://github.com/lentago/epigaea/pull/640) — Alexa shopping list doc: lists are pushed, and where the list shows
- 🟢 2026-12-05 · [brasenia#151](https://github.com/lentago/brasenia/issues/151) — Shopping-list pane from Home Assistant's Alexa list
- 🟣 2026-12-05 · [brasenia#152](https://github.com/lentago/brasenia/pull/152) — Shopping-list pane from Home Assistant's Alexa list
- 🟣 2026-12-05 · [epigaea#639](https://github.com/lentago/epigaea/pull/639) — Home dashboard: show the Alexa shopping list
- 🟣 2026-12-05 · [epigaea#638](https://github.com/lentago/epigaea/pull/638) — context-snapshot: 20261205-012442
- 🟣 2026-12-05 · [epigaea#633](https://github.com/lentago/epigaea/pull/633) — Alexa shopping list: keep the list in Alexa, read it in HA
- 🟣 2026-12-05 · [epigaea#635](https://github.com/lentago/epigaea/pull/635) — Bump .ha-version to 2026.12.0
- 🟣 2026-12-05 · [epigaea#632](https://github.com/lentago/epigaea/pull/632) — Alexa shopping list: move voice adds into the HA shopping list
- 🟣 2026-12-04 · [epigaea#631](https://github.com/lentago/epigaea/pull/631) — Office lights: first tap starts at Bright during a meeting
- 🟣 2026-12-03 · [epigaea#630](https://github.com/lentago/epigaea/pull/630) — context-snapshot: 20261203-002744
- 🟣 2026-12-03 · [kalmia#411](https://github.com/lentago/kalmia/pull/411) — viewer_host: retire the "this machine is a viewer" SessionStart hook
- 🟣 2026-12-03 · [epigaea#627](https://github.com/lentago/epigaea/pull/627) — Desk monitors: target the laptop by mDNS name, pin its key by alias
- 🟣 2026-12-02 · [epigaea#626](https://github.com/lentago/epigaea/pull/626) — Office button 2 long press toggles the desk monitors day/night
- 🟣 2026-12-01 · [claytonia#259](https://github.com/lentago/claytonia/pull/259) — ADR-0002: record the third never-merge layer (gate and verdict)
- 🟢 2026-12-01 · [.github#346](https://github.com/lentago/.github/issues/346) — Auto-merge green Dependabot patch and minor updates fleet-wide
- 🟢 2026-12-01 · [.github#276](https://github.com/lentago/.github/issues/276) — Haiku replaces CodeRabbit as the fleet's PR reviewer
- 🟢 2026-12-01 · [kalmia#409](https://github.com/lentago/kalmia/issues/409) — repos: legacy github-cli.list duplicates the deb822 source, 22 apt warnings on every update
- 🟣 2026-12-01 · [kalmia#410](https://github.com/lentago/kalmia/pull/410) — repos: retire the legacy github-cli.list that duplicates the deb822 source
- 🟣 2026-12-01 · [.github#413](https://github.com/lentago/.github/pull/413) — Weekly fleet reports refresh — 2026-12-01
- 🟢 2026-12-01 · [.github#412](https://github.com/lentago/.github/issues/412) — Hold fork-PR workflow runs for every outside contributor, not only first-timers
- 🟣 2026-12-01 · [.github#411](https://github.com/lentago/.github/pull/411) — Weekly fleet reports refresh — 2026-12-01
- 🟢 2026-12-01 · [.github#404](https://github.com/lentago/.github/issues/404) — fleet-reports.yml: the refresh PR's fixed body draws the same two review findings every run
- 🟣 2026-12-01 · [.github#410](https://github.com/lentago/.github/pull/410) — Reviewer caller: pin shared-workflows v1.6.1 (refresh-PR exemption)
- 🟣 2026-12-01 · [shared-workflows#122](https://github.com/lentago/shared-workflows/pull/122) — v1.6.1: the refresh-PR exemption, and internal refs at v1.6.1
- 🟢 2026-12-01 · [shared-workflows#120](https://github.com/lentago/shared-workflows/issues/120) — Reviewer: exempt the weekly fleet-report refresh PR from the closing-keyword rule
- 🟣 2026-12-01 · [shared-workflows#121](https://github.com/lentago/shared-workflows/pull/121) — Reviewer: exempt the weekly fleet-report refresh PR from the closing-keyword rule
- 🟢 2026-12-01 · [.github#390](https://github.com/lentago/.github/issues/390) — Issue types by kind: every issue is a Bug, Feature, Risk or Debt
- 🟣 2026-12-01 · [.github#409](https://github.com/lentago/.github/pull/409) — Weekly fleet reports refresh — 2026-12-01
- 🟢 2026-12-01 · [.github#402](https://github.com/lentago/.github/issues/402) — Epics report: Last activity counts metadata edits, so a housekeeping pass makes every epic look active
- 🟣 2026-12-01 · [.github#408](https://github.com/lentago/.github/pull/408) — Epics report: Last activity comes from work, not from edits
- 🟣 2026-12-01 · [.github#407](https://github.com/lentago/.github/pull/407) — fleet-reports.yml: the refresh PR body says what it closes and why
- 🟢 2026-12-01 · [kalmia#407](https://github.com/lentago/kalmia/issues/407) — gh-issue: accept an issue type
- 🟣 2026-12-01 · [kalmia#408](https://github.com/lentago/kalmia/pull/408) — gh-issue: accept an issue type
- 🟢 2026-12-01 · [.github#399](https://github.com/lentago/.github/issues/399) — renewal-calendar: a failed or cut issue listing files every open reminder again
- 🟣 2026-12-01 · [.github#406](https://github.com/lentago/.github/pull/406) — renewal-calendar: file nothing when the open-issue listing fails or fills its limit
- 🟣 2026-12-01 · [.github#405](https://github.com/lentago/.github/pull/405) — Weekly fleet reports refresh — 2026-12-01
- 🟣 2026-12-01 · [.github#403](https://github.com/lentago/.github/pull/403) — Weekly fleet reports refresh — 2026-12-01
- 🟢 2026-12-01 · [.github#375](https://github.com/lentago/.github/issues/375) — Fleet report: the header promises no on-prem-internal detail, but titles carry host names and guest IDs
- 🟣 2026-12-01 · [.github#398](https://github.com/lentago/.github/pull/398) — Fleet report: the header says titles are printed as written
- 🟢 2026-12-01 · [.github#400](https://github.com/lentago/.github/issues/400) — renewals.yml: an entry's name carries an account handle, against the file's own rule
- 🟣 2026-12-01 · [.github#401](https://github.com/lentago/.github/pull/401) — renewals.yml: drop the account handle from an entry's name
- 🟢 2026-12-01 · [.github#393](https://github.com/lentago/.github/issues/393) — renewal-calendar: file reminder issues with an issue type
- 🟣 2026-12-01 · [.github#396](https://github.com/lentago/.github/pull/396) — renewal-calendar: file reminder issues with an issue type
- 🟣 2026-12-01 · [.github#397](https://github.com/lentago/.github/pull/397) — Weekly fleet reports refresh — 2026-12-01
- 🟣 2026-11-30 · [.github#395](https://github.com/lentago/.github/pull/395) — Weekly fleet reports refresh — 2026-11-30
- 🟢 2026-11-30 · [.github#391](https://github.com/lentago/.github/issues/391) — Fleet reports: show each issue's type and count the untyped ones
- 🟣 2026-11-30 · [.github#394](https://github.com/lentago/.github/pull/394) — Fleet reports: show each issue's type and count the untyped ones
- 🟢 2026-11-30 · [shared-workflows#118](https://github.com/lentago/shared-workflows/issues/118) — Fleet rules: every issue gets an issue type when it is filed
- 🟣 2026-11-30 · [shared-workflows#119](https://github.com/lentago/shared-workflows/pull/119) — Fleet rules: every issue gets an issue type when it is filed
- 🟢 2026-11-30 · [.github#392](https://github.com/lentago/.github/issues/392) — renewal-calendar: file reminder issues with an issue type
- 🟢 2026-11-30 · [.github#386](https://github.com/lentago/.github/issues/386) — Fleet report: the open-issue listing is cut at 200 rows (212 open), with no warning
- 🟣 2026-11-30 · [.github#388](https://github.com/lentago/.github/pull/388) — Fleet report: stop on a search that fills its cap; raise both to 1,000
- 🟣 2026-11-30 · [.github#389](https://github.com/lentago/.github/pull/389) — Weekly fleet reports refresh — 2026-11-30
- 🟢 2026-11-30 · [.github#385](https://github.com/lentago/.github/issues/385) — Fleet reports: creation dates on issues and epics, and collapsible work-item lists per epic
- 🟣 2026-11-30 · [.github#387](https://github.com/lentago/.github/pull/387) — Fleet reports: opened dates and collapsible epic work-item lists
- 🟢 2026-11-30 · [.github#352](https://github.com/lentago/.github/issues/352) — terraform plan-on-PR exposes FLEET_ADMIN_TOKEN to any same-repo branch
- 🟣 2026-11-30 · [.github#360](https://github.com/lentago/.github/pull/360) — terraform plan-on-PR exposes FLEET_ADMIN_TOKEN to any same-repo branch: plan only on a trusted trigger
- 🟢 2026-11-30 · [.github#225](https://github.com/lentago/.github/issues/225) — FLEET_ADMIN_TOKEN cannot resolve GitHub App node ids: merge-gate App allowances are unmanageable by Terraform
- 🟣 2026-11-30 · [.github#351](https://github.com/lentago/.github/pull/351) — FLEET_ADMIN_TOKEN cannot resolve GitHub App node ids: re-mint as a classic PAT and codify the template-sync allowances
- 🟢 2026-11-30 · [site-lentago-dev#112](https://github.com/lentago/site-lentago-dev/issues/112) — Front page: three need-based doors above the suite map (draft PR for review)
- 🟣 2026-11-30 · [site-lentago-dev#114](https://github.com/lentago/site-lentago-dev/pull/114) — Front page: three need-based doors above the suite map
- 🟢 2026-11-30 · [site-lentago-dev#133](https://github.com/lentago/site-lentago-dev/issues/133) — Suite map: five tier chips say Kit or Platform where the registry says provisional
- 🟣 2026-11-30 · [site-lentago-dev#134](https://github.com/lentago/site-lentago-dev/pull/134) — Suite map: re-copy the five provisional tiers from the registry
- 🟢 2026-11-30 · [.github#382](https://github.com/lentago/.github/issues/382) — Sweeper: the audit flags the merges its own run just made
- 🟣 2026-11-30 · [.github#383](https://github.com/lentago/.github/pull/383) — Sweeper audit: accept a merge commit GitHub has not linked yet
- 🟣 2026-11-30 · [uvularia-site-template#27](https://github.com/lentago/uvularia-site-template/pull/27) — Sync from lentago/uvularia@0855996
- 🟣 2026-11-30 · [uvularia#154](https://github.com/lentago/uvularia/pull/154) — build(deps-dev): bump astro from 7.4.10 to 7.4.13 in /templates/site in the site-routine group
- 🟣 2026-11-30 · [shared-workflows#116](https://github.com/lentago/shared-workflows/pull/116) — chore(deps): Bump anthropics/claude-code-action from 1.0.284 to 1.0.286 in the actions-routine group
- 🟢 2026-11-30 · [.github#380](https://github.com/lentago/.github/issues/380) — Dependabot cooldown: let a release age before the sweeper can merge it
- 🟣 2026-11-30 · [.github#381](https://github.com/lentago/.github/pull/381) — Dependabot: wait seven days before adopting a release
- 🟣 2026-11-30 · [claytonia#257](https://github.com/lentago/claytonia/pull/257) — Dependabot: wait seven days before adopting a release
- 🟣 2026-11-30 · [uvularia#153](https://github.com/lentago/uvularia/pull/153) — Dependabot: wait seven days before adopting a release
- 🟣 2026-11-30 · [solidago#292](https://github.com/lentago/solidago/pull/292) — Dependabot: wait seven days before adopting a release
- 🟣 2026-11-30 · [site-pondviewlane-com#113](https://github.com/lentago/site-pondviewlane-com/pull/113) — Dependabot: wait seven days before adopting a release
- 🟣 2026-11-30 · [site-lentago-dev#132](https://github.com/lentago/site-lentago-dev/pull/132) — Dependabot: wait seven days before adopting a release
- 🟣 2026-11-30 · [site-icecreamtofightwith-com#233](https://github.com/lentago/site-icecreamtofightwith-com/pull/233) — Dependabot: wait seven days before adopting a release
- 🟣 2026-11-30 · [shared-workflows#114](https://github.com/lentago/shared-workflows/pull/114) — Dependabot: wait seven days before adopting a release
- 🟣 2026-11-30 · [repo-template#36](https://github.com/lentago/repo-template/pull/36) — Dependabot: wait seven days before adopting a release
- 🟣 2026-11-30 · [osmunda#29](https://github.com/lentago/osmunda/pull/29) — Dependabot: wait seven days before adopting a release
- 🟣 2026-11-30 · [monarda#69](https://github.com/lentago/monarda/pull/69) — Dependabot: wait seven days before adopting a release
- 🟣 2026-11-30 · [mitchella#38](https://github.com/lentago/mitchella/pull/38) — Dependabot: wait seven days before adopting a release
- 🟣 2026-11-30 · [lupinus#45](https://github.com/lentago/lupinus/pull/45) — Dependabot: wait seven days before adopting a release
- 🟣 2026-11-30 · [kalmia#405](https://github.com/lentago/kalmia/pull/405) — Dependabot: wait seven days before adopting a release
- 🟣 2026-11-30 · [epigaea#624](https://github.com/lentago/epigaea/pull/624) — Dependabot: wait seven days before adopting a release
- 🟣 2026-11-30 · [drosera#341](https://github.com/lentago/drosera/pull/341) — Dependabot: wait seven days before adopting a release
- 🟣 2026-11-30 · [brasenia#150](https://github.com/lentago/brasenia/pull/150) — Dependabot: wait seven days before adopting a release
- 🟣 2026-11-30 · [betula#166](https://github.com/lentago/betula/pull/166) — Dependabot: wait seven days before adopting a release
- 🟣 2026-11-30 · [asclepias#34](https://github.com/lentago/asclepias/pull/34) — Dependabot: wait seven days before adopting a release
- 🟢 2026-11-30 · [shared-workflows#112](https://github.com/lentago/shared-workflows/issues/112) — PR-workflow text: name the Dependabot sweeper (ADR-0016)
- 🟣 2026-11-30 · [shared-workflows#113](https://github.com/lentago/shared-workflows/pull/113) — PR-workflow text: name the Dependabot sweeper
- 🟢 2026-11-30 · [.github#378](https://github.com/lentago/.github/issues/378) — Sweeper: turn on the hourly schedule in merge mode
- 🟣 2026-11-30 · [.github#379](https://github.com/lentago/.github/pull/379) — Sweeper: run hourly in merge mode
- 🟢 2026-11-30 · [.github#376](https://github.com/lentago/.github/issues/376) — Sweeper: a dry run passes a token that cannot write; probe write access
- 🟣 2026-11-30 · [.github#377](https://github.com/lentago/.github/pull/377) — Sweeper: probe write access in a dry run
- 🟣 2026-11-30 · [solidago#291](https://github.com/lentago/solidago/pull/291) — build(deps): bump aws-actions/configure-aws-credentials from 6.3.0 to 6.3.1 in the actions-routine group
- 🟣 2026-11-30 · [claytonia#256](https://github.com/lentago/claytonia/pull/256) — chore(deps): bump aws-actions/configure-aws-credentials from 6.3.0 to 6.3.1 in the actions-routine group
- 🟣 2026-11-30 · [betula#165](https://github.com/lentago/betula/pull/165) — chore(deps): bump aws-actions/configure-aws-credentials from 6.3.0 to 6.3.1 in the actions-routine group
- 🟣 2026-11-30 · [.github#374](https://github.com/lentago/.github/pull/374) — Weekly fleet reports refresh — 2026-11-30
- 🟢 2026-11-30 · [epigaea#541](https://github.com/lentago/epigaea/issues/541) — UPS monitoring blind since ~2026-08-31: NUT connection refused at the NAS
- 🟣 2026-11-29 · [epigaea#623](https://github.com/lentago/epigaea/pull/623) — context-snapshot: 20261129-184130
- 🟣 2026-11-29 · [site-icecreamtofightwith-com#232](https://github.com/lentago/site-icecreamtofightwith-com/pull/232) — Bump nginx from `165ddde` to `6a3df73`
- 🟢 2026-11-29 · [epigaea#614](https://github.com/lentago/epigaea/issues/614) — check-config passes when a script or automation fails validation
- 🟣 2026-11-29 · [epigaea#620](https://github.com/lentago/epigaea/pull/620) — check-config: fail when Home Assistant refuses part of the config
- 🟢 2026-11-29 · [uvularia#148](https://github.com/lentago/uvularia/issues/148) — demo seed hard-codes the annual-report years, so the public demo board turns red every 1 November
- 🟣 2026-11-29 · [uvularia#149](https://github.com/lentago/uvularia/pull/149) — demo seed: derive the annual-report years from the as-of; record the Ask box's answer during a breach
- 🟢 2026-11-29 · [mitchella#32](https://github.com/lentago/mitchella/issues/32) — StandingProvider: treat a standing row evaluated more than a day ago as degraded, not green
- 🟣 2026-11-29 · [mitchella#36](https://github.com/lentago/mitchella/pull/36) — StandingProvider: a standing row past its valid_until or 24 hours, or dated in the future, is stale and unknown
- 🟢 2026-11-29 · [claytonia#254](https://github.com/lentago/claytonia/issues/254) — Runner pool (CTs 110–112, 116, 117): codify the agent-worker guest profile (class tags, cpuunits 50)
- 🟣 2026-11-29 · [claytonia#255](https://github.com/lentago/claytonia/pull/255) — terraform: codify agent-worker profile on the runner containers (#254)
- 🟢 2026-11-29 · [site-pondviewlane-com#99](https://github.com/lentago/site-pondviewlane-com/issues/99) — Sync the Ask handler reference copy: key read from SSM (solidago#230)
- 🟣 2026-11-29 · [site-pondviewlane-com#112](https://github.com/lentago/site-pondviewlane-com/pull/112) — fix(ask): sync reference handler body with solidago main
- 🟢 2026-11-29 · [lupinus#42](https://github.com/lentago/lupinus/issues/42) — Define "rung" once in the guide; it is used across tiers, picker and stories without a definition
- 🟣 2026-11-29 · [lupinus#44](https://github.com/lentago/lupinus/pull/44) — Define "rung" once in the guide; correct three tier registry facts
- 🟢 2026-11-29 · [solidago#213](https://github.com/lentago/solidago/issues/213) — Fail the apply when an out-of-band secret still holds its placeholder
- 🟣 2026-11-29 · [solidago#289](https://github.com/lentago/solidago/pull/289) — ci: check Axiom Secrets Manager secrets for placeholder values (#213)
- 🟢 2026-11-29 · [.github#316](https://github.com/lentago/.github/issues/316) — ADR-0009: add an amendment note that the Ask box is now called source-linked, not grounded
- 🟣 2026-11-29 · [.github#373](https://github.com/lentago/.github/pull/373) — ADR-0009: add an amendment note that the Ask box is now called source-linked, not grounded
- 🟢 2026-11-29 · [kalmia#374](https://github.com/lentago/kalmia/issues/374) — terraform: service LXCs (105, 113, 114, 118, 125, 128) to the service profile: class tags, cpuunits codified
- 🟣 2026-11-29 · [kalmia#404](https://github.com/lentago/kalmia/pull/404) — terraform: cpuunits = 100 on service containers via the service profile
- 🟢 2026-11-29 · [epigaea#615](https://github.com/lentago/epigaea/issues/615) — UI- and MCP-made scripts land in scripts.yaml, not .storage, and gitops-sync resets them
- 🟣 2026-11-29 · [epigaea#618](https://github.com/lentago/epigaea/pull/618) — gitops-sync: save UI edits before reset; correct docs; snapshot scripts/scenes yaml
- 🟣 2026-11-29 · [uvularia-site-template#26](https://github.com/lentago/uvularia-site-template/pull/26) — Sync from lentago/uvularia@e76c166
- 🟢 2026-11-29 · [uvularia#91](https://github.com/lentago/uvularia/issues/91) — templates/site: tsconfig extends astro/tsconfigs/base and names no strictness
- 🟣 2026-11-29 · [uvularia#152](https://github.com/lentago/uvularia/pull/152) — build(site): extend astro strict tsconfig in templates/site
- 🟢 2026-11-29 · [kalmia#274](https://github.com/lentago/kalmia/issues/274) — docs: README's CI table and CLAUDE.md's CI section lag the workflows (pinned shared-workflows tags, five required checks, agent-pr-gate)
- 🟣 2026-11-29 · [kalmia#403](https://github.com/lentago/kalmia/pull/403) — docs: name the six required checks; reusable workflows at pinned tags
- 🟣 2026-11-29 · [solidago#288](https://github.com/lentago/solidago/pull/288) — feat(dns): no-mail SPF and DMARC for icecreamtofightwith.com
- 🟣 2026-11-29 · [drosera#340](https://github.com/lentago/drosera/pull/340) — docs: record the #169 rename as complete and fix the betula clone path
- 🟢 2026-11-29 · [.github#312](https://github.com/lentago/.github/issues/312) — fleet-reports.yml: arm the refresh PR on its pushed head and drop the immediate-merge fallback
- 🟣 2026-11-29 · [.github#372](https://github.com/lentago/.github/pull/372) — fleet-reports.yml: arm the refresh PR on its pushed head and drop the immediate-merge fallback
- 🟢 2026-11-29 · [solidago#286](https://github.com/lentago/solidago/issues/286) — A ProxmoxMCP debug log is tracked at the repo root; a dead TF_VAR still carries the pitzilabs name
- 🟣 2026-11-29 · [solidago#287](https://github.com/lentago/solidago/pull/287) — Remove a stray ProxmoxMCP debug log and the dead pitzilabs preview-host variable
- 🟣 2026-11-29 · [epigaea#617](https://github.com/lentago/epigaea/pull/617) — context-snapshot: 20261129-173319
- 🟢 2026-11-29 · [kalmia#328](https://github.com/lentago/kalmia/issues/328) — CI: run tests/bedrock-lan-sync-decide.py
- 🟢 2026-11-29 · [kalmia#348](https://github.com/lentago/kalmia/issues/348) — minecraft-lan: a restart can leave the Bedrock server with no join port (TCP 19132), and nothing notices
- 🟣 2026-11-29 · [kalmia#401](https://github.com/lentago/kalmia/pull/401) — minecraft_lan: heal and avoid a missing Bedrock join port (#348)
- 🟢 2026-11-29 · [kalmia#376](https://github.com/lentago/kalmia/issues/376) — k3s nodes (119, 122): stable addressing instead of plain DHCP (decision: Firewalla reservation or static IP)
- 🟢 2026-11-29 · [kalmia#375](https://github.com/lentago/kalmia/issues/375) — terraform: k3s nodes (119, 122) to the cluster-node profile: class tags, cpuunits codified, MACs pinned
- 🟣 2026-11-29 · [kalmia#400](https://github.com/lentago/kalmia/pull/400) — terraform: k3s nodes (119, 122) to the k8s_node profile; pin MACs, record addressing
- 🟢 2026-11-29 · [kalmia#382](https://github.com/lentago/kalmia/issues/382) — docs: Firewalla "New Device Quarantine" notes look stale - a new guest reached the internet with no approval
- 🟣 2026-11-29 · [kalmia#402](https://github.com/lentago/kalmia/pull/402) — docs: drop false Firewalla quarantine premise
- 🟣 2026-11-29 · [drosera#339](https://github.com/lentago/drosera/pull/339) — Alert on a thin pool over 80% with no VG headroom (#338)
- 🟣 2026-11-29 · [epigaea#616](https://github.com/lentago/epigaea/pull/616) — automations: alert when UPS monitoring has been down over an hour
- 🟣 2026-11-29 · [epigaea#611](https://github.com/lentago/epigaea/pull/611) — packages: codify the Play Room lighting scenes as YAML
- 🟢 2026-11-29 · [site-lentago-dev#86](https://github.com/lentago/site-lentago-dev/issues/86) — Remove committed .playwright-mcp/ scratch output and gitignore it
- 🟣 2026-11-29 · [site-lentago-dev#130](https://github.com/lentago/site-lentago-dev/pull/130) — chore: untrack .playwright-mcp scratch and gitignore it
- 🟢 2026-11-29 · [asclepias#31](https://github.com/lentago/asclepias/issues/31) — pattern-catalog: claytonia's gitops loop is claytonia-gitops, not bullpen-gitops
- 🟣 2026-11-29 · [asclepias#33](https://github.com/lentago/asclepias/pull/33) — docs(pattern-catalog): name claytonia's gitops artifact claytonia-gitops
- 🟣 2026-11-29 · [kalmia#399](https://github.com/lentago/kalmia/pull/399) — build(deps): bump aws-actions/configure-aws-credentials from 6.3.0 to 6.3.1 in the actions-routine group
- 🟢 2026-11-29 · [.github#175](https://github.com/lentago/.github/issues/175) — A public repo entry with a null template_source cannot receive its first commit
- 🟢 2026-11-29 · [claytonia#99](https://github.com/lentago/claytonia/issues/99) — Second job type: batch document/report jobs through the queue contract
- 🟢 2026-11-29 · [solidago#184](https://github.com/lentago/solidago/issues/184) — CI plans are never clean: standing task-definition replacements and a recreating SNS email subscription
- 🟢 2026-11-29 · [brasenia#144](https://github.com/lentago/brasenia/issues/144) — Pane bus: nothing clears leftovers from viewport/staging/
- 🟢 2026-11-29 · [betula#107](https://github.com/lentago/betula/issues/107) — Device drift self-report: deployed conf hash vs main
- 🟢 2026-11-29 · [drosera#264](https://github.com/lentago/drosera/issues/264) — terraform: cloud_usage rule group shows a perpetual repeat_interval diff (1d vs 24h)
- 🟢 2026-11-29 · [site-icecreamtofightwith-com#198](https://github.com/lentago/site-icecreamtofightwith-com/issues/198) — Clear the npm security-alert backlog (45 open, 42 patchable)
- 🟢 2026-11-29 · [epigaea#581](https://github.com/lentago/epigaea/issues/581) — gitops-sync: a change to dashboards/entity-allowlist.txt forces a full Core restart
- 🟢 2026-11-29 · [.github#335](https://github.com/lentago/.github/issues/335) — Profile: review "a person always decides" after the ADR-0014 amendment
- 🟢 2026-11-29 · [monarda#18](https://github.com/lentago/monarda/issues/18) — Rung 2: the plain organization site, with a rescue import and editing without git — epic
- 🟢 2026-11-29 · [uvularia#102](https://github.com/lentago/uvularia/issues/102) — Dependabot alert 27: http-cache-semantics in templates/site, no fix yet
- 🟢 2026-11-29 · [uvularia#81](https://github.com/lentago/uvularia/issues/81) — http-cache-semantics GHSA-ch52-4w7c-c8xp: no patched release; not reachable in static builds
- 🟢 2026-11-29 · [kalmia#397](https://github.com/lentago/kalmia/issues/397) — claude-review prompt: the server-playbook list omits pm-publish.yml
- 🟣 2026-11-29 · [kalmia#398](https://github.com/lentago/kalmia/pull/398) — claude-review prompt: the server-playbook list omits pm-publish.yml
- 🟣 2026-11-29 · [monarda#68](https://github.com/lentago/monarda/pull/68) — build(deps-dev): bump typescript from 5.9.3 to 6.0.3 in the npm-major group
- 🟣 2026-11-29 · [site-pondviewlane-com#110](https://github.com/lentago/site-pondviewlane-com/pull/110) — Bump the astro-stack group across 1 directory with 3 updates
- 🟣 2026-11-29 · [monarda#67](https://github.com/lentago/monarda/pull/67) — build(deps-dev): bump @types/node from 22.20.5 to 22.20.7 in the npm-routine group
- 🟣 2026-11-29 · [monarda#66](https://github.com/lentago/monarda/pull/66) — build(deps): hold @types/node and typescript majors in dependabot.yml
- 🟣 2026-11-29 · [monarda#63](https://github.com/lentago/monarda/pull/63) — build(deps-dev): bump turndown from 7.2.4 to 7.2.5 in the npm-routine group
- 🟣 2026-11-29 · [monarda#62](https://github.com/lentago/monarda/pull/62) — build(deps): bump aws-actions/configure-aws-credentials from 6.3.0 to 6.3.1 in the actions-routine group
- 🟢 2026-11-29 · [monarda#11](https://github.com/lentago/monarda/issues/11) — Clear the npm security-alert backlog; add npm to dependabot.yml
- 🟣 2026-11-29 · [monarda#61](https://github.com/lentago/monarda/pull/61) — build(deps): move the kit to Astro 7; add npm to dependabot.yml
- 🟣 2026-11-29 · [betula#152](https://github.com/lentago/betula/pull/152) — Complete the firewalla-axiom-pipeline → betula rename on-device: clone path and Fluent Bit container
- 🟣 2026-11-29 · [epigaea#613](https://github.com/lentago/epigaea/pull/613) — context-snapshot: 20261129-073902
- 🟣 2026-11-29 · [monarda#59](https://github.com/lentago/monarda/pull/59) — build(deps): bump svgo from 4.0.2 to 4.1.0
- 🟣 2026-11-29 · [monarda#56](https://github.com/lentago/monarda/pull/56) — build(deps): bump source-map-js from 1.2.1 to 1.2.4
- 🟣 2026-11-29 · [uvularia-demo-site#13](https://github.com/lentago/uvularia-demo-site/pull/13) — Template update: lentago/uvularia-site-template@a68b3b2
- 🟣 2026-11-29 · [monarda#55](https://github.com/lentago/monarda/pull/55) — build(deps): bump js-yaml from 4.3.1 to 4.3.2
- 🟢 2026-11-29 · [kalmia#391](https://github.com/lentago/kalmia/issues/391) — Publish runner for cpitzi/personal-matters (pub.lan/personal/), on the pe-publish model
- 🟣 2026-11-29 · [kalmia#392](https://github.com/lentago/kalmia/pull/392) — pm-publish: publish runner for cpitzi/personal-matters (LXC 130) (#391)
- 🟣 2026-11-29 · [monarda#45](https://github.com/lentago/monarda/pull/45) — build(deps): bump lodash and pa11y-ci
- 🟣 2026-11-29 · [site-icecreamtofightwith-com#226](https://github.com/lentago/site-icecreamtofightwith-com/pull/226) — Bump fast-xml-parser from 5.8.0 to 5.12.1
- 🟣 2026-11-29 · [monarda#48](https://github.com/lentago/monarda/pull/48) — build(deps): bump devalue from 5.9.0 to 5.9.4
- 🟢 2026-11-29 · [kalmia#371](https://github.com/lentago/kalmia/issues/371) — terraform: workstation VMs (102, 104) to the workstation profile: protection, class tags, balloon, vga/hotplug codified
- 🟣 2026-11-29 · [kalmia#388](https://github.com/lentago/kalmia/pull/388) — terraform: workstation VMs (102, 104) to the workstation profile (#371)
- 🟢 2026-11-29 · [kalmia#377](https://github.com/lentago/kalmia/issues/377) — backup policy: exclude rebuildable CI runners and agent workers from guests-weekly (decision)
- 🟣 2026-11-29 · [kalmia#389](https://github.com/lentago/kalmia/pull/389) — terraform: guests-weekly skips CI runners (not 115), agent workers (#377)
- 🟢 2026-11-29 · [kalmia#387](https://github.com/lentago/kalmia/issues/387) — terraform: resource pools per purpose (home, dev, platform, ci, k8s, minecraft) for the PVE tree's Pool View
- 🟣 2026-11-29 · [kalmia#390](https://github.com/lentago/kalmia/pull/390) — terraform: resource pools per purpose for the PVE Pool View (#387)
- 🟣 2026-11-29 · [uvularia-site-template#25](https://github.com/lentago/uvularia-site-template/pull/25) — Sync from lentago/uvularia@99ef206
- 🟣 2026-11-29 · [monarda#47](https://github.com/lentago/monarda/pull/47) — build(deps-dev): bump fast-uri from 3.1.5 to 3.1.9
- 🟣 2026-11-29 · [site-icecreamtofightwith-com#230](https://github.com/lentago/site-icecreamtofightwith-com/pull/230) — Bump crate-ci/typos from 1.52.0 to 1.52.2 in the actions-routine group
- 🟣 2026-11-29 · [uvularia#147](https://github.com/lentago/uvularia/pull/147) — build(deps): bump actions/create-github-app-token from 3.3.0 to 3.4.0 in the actions-routine group
- 🟣 2026-11-29 · [site-lentago-dev#128](https://github.com/lentago/site-lentago-dev/pull/128) — chore(deps): Bump nginx from `165ddde` to `84f7876`
- 🟣 2026-11-29 · [uvularia-demo-site#11](https://github.com/lentago/uvularia-demo-site/pull/11) — Bump astro from 7.4.1 to 7.4.7
- 🟣 2026-11-29 · [uvularia-site-template#23](https://github.com/lentago/uvularia-site-template/pull/23) — Bump astro from 7.4.5 to 7.4.7
- 🟣 2026-11-29 · [site-pondviewlane-com#111](https://github.com/lentago/site-pondviewlane-com/pull/111) — Bump nginx from `332d0be` to `6a3df73`
- 🟣 2026-11-29 · [monarda#46](https://github.com/lentago/monarda/pull/46) — build(deps): bump smol-toml from 1.8.0 to 1.9.1
- 🟣 2026-11-29 · [uvularia#146](https://github.com/lentago/uvularia/pull/146) — build(deps-dev): bump astro from 7.4.5 to 7.4.10 in /templates/site in the site-routine group
- 🟣 2026-11-29 · [site-lentago-dev#129](https://github.com/lentago/site-lentago-dev/pull/129) — chore(deps): Bump the astro-stack group across 1 directory with 3 updates
- 🟣 2026-11-29 · [site-icecreamtofightwith-com#231](https://github.com/lentago/site-icecreamtofightwith-com/pull/231) — Bump the astro-stack group across 1 directory with 3 updates
- 🟣 2026-11-29 · [shared-workflows#111](https://github.com/lentago/shared-workflows/pull/111) — chore(deps): Bump the actions-routine group across 1 directory with 6 updates
- 🟣 2026-11-29 · [.github#371](https://github.com/lentago/.github/pull/371) — build(deps): bump the actions-routine group across 1 directory with 7 updates
- 🟢 2026-11-29 · [kalmia#395](https://github.com/lentago/kalmia/issues/395) — pull-all: clone repositories that are not yet checked out
- 🟣 2026-11-29 · [kalmia#396](https://github.com/lentago/kalmia/pull/396) — pull-all: clone repositories that are not yet checked out
- 🟣 2026-11-29 · [epigaea#612](https://github.com/lentago/epigaea/pull/612) — context-snapshot: 20261129-055620
- 🟢 2026-11-29 · [kalmia#381](https://github.com/lentago/kalmia/issues/381) — android-bench (CT 129): hand steps after the apply, then retire when the SMS spikes report
- 🟣 2026-11-29 · [kalmia#394](https://github.com/lentago/kalmia/pull/394) — terraform: retire android-bench (CT 129) (#381)
- 🟢 2026-11-29 · [kalmia#373](https://github.com/lentago/kalmia/issues/373) — terraform: CI runner LXCs (115, 123, 124, 126, 127) to the CI-runner profile: class tags, cpuunits 50, pin CT 115's MAC
- 🟣 2026-11-29 · [kalmia#386](https://github.com/lentago/kalmia/pull/386) — terraform: CI runner LXCs to cpuunits 50, pin CT 115's MAC (#373)
- 🟣 2026-11-29 · [epigaea#610](https://github.com/lentago/epigaea/pull/610) — context-snapshot: 20261129-045414
- 🟢 2026-11-29 · [kalmia#304](https://github.com/lentago/kalmia/issues/304) — minecraft-lan: update the container description to the Servers join path
- 🟢 2026-11-29 · [kalmia#384](https://github.com/lentago/kalmia/issues/384) — PVE tags and Notes: workload metadata taxonomy for the dashboard (tier, area, backup, constraints; tag-style colours)
- 🟣 2026-11-29 · [kalmia#385](https://github.com/lentago/kalmia/pull/385) — PVE tags and Notes: workload metadata taxonomy for the dashboard (tier, area, backup, constraints; tag-style colours)
- 🟢 2026-11-29 · [kalmia#372](https://github.com/lentago/kalmia/issues/372) — terraform: HAOS (100) to the appliance profile: protection, class tags, startup order 1, balloon/vga/hotplug codified
- 🟣 2026-11-29 · [kalmia#383](https://github.com/lentago/kalmia/pull/383) — terraform: HAOS (100) to the appliance profile: protection, class tags, startup order 1, balloon/vga/hotplug codified
- 🟢 2026-11-29 · [kalmia#370](https://github.com/lentago/kalmia/issues/370) — terraform: express guest class profiles once (profiles.tf locals), plan shows no changes
- 🟣 2026-11-29 · [kalmia#378](https://github.com/lentago/kalmia/pull/378) — terraform: express guest class profiles once (profiles.tf locals), plan shows no changes
- 🟣 2026-11-29 · [epigaea#609](https://github.com/lentago/epigaea/pull/609) — context-snapshot: 20261129-012753
- 🟢 2026-11-29 · [kalmia#379](https://github.com/lentago/kalmia/issues/379) — android-bench (CT 129): provision a disposable Android emulator bench for the SMS spikes
- 🟣 2026-11-29 · [kalmia#380](https://github.com/lentago/kalmia/pull/380) — terraform: android-bench (CT 129), a disposable Android emulator bench for the SMS spikes
- 🟣 2026-11-29 · [kalmia#369](https://github.com/lentago/kalmia/pull/369) — docs: per-class guest profiles (ADR-0007), profiles reference and gap table
- 🟢 2026-11-29 · [kalmia#365](https://github.com/lentago/kalmia/issues/365) — VMs 100, 102, 104, 120, 121: CPU models omit md-clear and ssbd, so guests report MDS and Spectre v4 unmitigated
- 🟣 2026-11-29 · [kalmia#368](https://github.com/lentago/kalmia/pull/368) — terraform: VMs 100/102/104 cpu flags +md-clear +ssbd (#365)
- 🟣 2026-11-28 · [epigaea#606](https://github.com/lentago/epigaea/pull/606) — dashboards: drop the kalmia#363 pending-rename allowlist entries
- 🟣 2026-11-28 · [epigaea#605](https://github.com/lentago/epigaea/pull/605) — gitops-sync: treat dashboards/entity-allowlist.txt as a no-op (#604)
- 🟣 2026-11-28 · [epigaea#603](https://github.com/lentago/epigaea/pull/603) — context-snapshot: 20261128-160135
- 🟣 2026-11-28 · [epigaea#602](https://github.com/lentago/epigaea/pull/602) — dashboards: follow VM 100 rename haos-17.1 → haos (kalmia#363)
- 🟣 2026-11-28 · [kalmia#364](https://github.com/lentago/kalmia/pull/364) — terraform: rename VM 100 haos-17.1 → haos (#363)
- 🟣 2026-11-28 · [kalmia#362](https://github.com/lentago/kalmia/pull/362) — terraform: VMs 100/102/104 cpu Broadwell-noTSX-IBRS (#361)
- 🟣 2026-11-28 · [kalmia#360](https://github.com/lentago/kalmia/pull/360) — terraform: haos cpu x86-64-v3, virtio-scsi-single + iothread (#357)
- 🟣 2026-11-28 · [kalmia#359](https://github.com/lentago/kalmia/pull/359) — terraform: fedora-ws (104) on_boot off, v3 single-socket cpu, ssd (#356)
- 🟣 2026-11-28 · [kalmia#355](https://github.com/lentago/kalmia/pull/355) — terraform: xubuntu-ws cpu x86-64-v3 + ssd scsi0

---

## Site error budgets — last 30 days

_Unavailable this run: not configured. The `FLEET_REPORTS_GRAFANA_TOKEN` secret is unset, so this run did not query Grafana Cloud (setup: [`fleet-reports.yml`](../.github/workflows/fleet-reports.yml)). The rest of the report is unaffected._

---

## Code census

**The lens:** a `CLAUDE.md` (and its kin — `AGENTS.md`, skill `SKILL.md`, and the LLM prompt-programs that *are* a tool's logic) is an instruction set maintained for hygiene, so it's counted as **natural-language code**. Documentation, content/data, and community-health markdown are tallied separately and excluded from the code total, as are data payloads and generated files. This is a deliberate re-cut of the canonical [`metrics/language-census.md`](../metrics/language-census.md), which instead counts all Markdown/JSON/HTML as code.

### Languages

cloc *code* lines (blank + comment excluded). Shell folds Bourne + Bash. Instruction-markdown is promoted into the count (**bold**); the excluded buckets sit below the total.

| # | Language | Code | Files | Share |
|---|----------|-----:|------:|------:|
| 1 | JSON | 56,726 | 500 | 30.0% |
| 2 | Python | 56,027 | 368 | 29.6% |
| 3 | YAML | 25,137 | 430 | 13.3% |
| 4 | Shell (Bourne + Bash) | 12,017 | 149 | 6.3% |
| 5 | HCL | 11,382 | 159 | 6.0% |
| 6 | JavaScript | 6,234 | 61 | 3.3% |
| 7 | Text | 4,692 | 230 | 2.5% |
| 8 | Astro | 4,340 | 56 | 2.3% |
| 9 | HTML | 2,760 | 12 | 1.5% |
| 10 | **Instructions (CLAUDE.md family + prompt-programs)** | 2,754 | 20 | 1.5% |
| 11 | Jinja Template | 1,798 | 59 | 0.9% |
| 12 | CSS | 1,681 | 12 | 0.9% |
| 13 | JSX | 1,398 | 13 | 0.7% |
| 14 | XML | 1,160 | 10 | 0.6% |
| 15 | TypeScript | 966 | 42 | 0.5% |
| 16 | TOML | 286 | 23 | 0.2% |
| 17 | Other (TOML / Dockerfile / …) | 30 | 4 | 0.0% |
| | **CODE TOTAL** | **189,388** | **2148** | 100% |
| — | _Data / exports — excluded_ | 0 | 0 | — |
| — | _Generated (lockfiles, SVG, brand artefacts) — excluded_ | 47,799 | 131 | — |

### Instruction-markdown as code

- **Hygiene family** (20 files · `CLAUDE.md`, `AGENTS.md`, `SKILL.md`): **2,754 lines**
- **Prompt-programs** (0 files · reference-checker auditors): **0 lines**

#### Hygiene surface — each file is a maintenance obligation

| Repo | File | Lines |
|------|------|------:|
| epigaea | `CLAUDE.md` | 424 |
| shared-workflows | `CLAUDE.md` | 341 |
| .github | `CLAUDE.md` | 297 |
| site-pondviewlane-com | `CLAUDE.md` | 227 |
| betula | `CLAUDE.md` | 213 |
| kalmia | `CLAUDE.md` | 173 |
| drosera | `CLAUDE.md` | 115 |
| brasenia | `CLAUDE.md` | 108 |
| site-lentago-dev | `CLAUDE.md` | 108 |
| solidago | `CLAUDE.md` | 99 |
| site-icecreamtofightwith-com | `CLAUDE.md` | 98 |
| uvularia | `CLAUDE.md` | 79 |
| lupinus | `CLAUDE.md` | 74 |
| asclepias | `CLAUDE.md` | 70 |
| claytonia | `CLAUDE.md` | 69 |
| drosera | `AGENTS.md` | 68 |
| mitchella | `CLAUDE.md` | 62 |
| monarda | `CLAUDE.md` | 54 |
| osmunda | `CLAUDE.md` | 53 |
| repo-template | `CLAUDE.md` | 22 |
| **20 files** | | **2,754** |

### Per-repo

| Repo | Code | Instr | Doc-md | Content-md | Data |
|------|-----:|------:|-------:|-----------:|-----:|
| drosera | 34,170 | 183 | 3,121 | 0 | 0 |
| epigaea | 29,534 | 424 | 2,185 | 0 | 0 |
| uvularia | 19,157 | 79 | 6,966 | 0 | 0 |
| kalmia | 14,940 | 173 | 5,117 | 0 | 0 |
| brasenia | 14,739 | 108 | 4,572 | 0 | 0 |
| uvularia-demo-records | 9,011 | 0 | 3,850 | 0 | 0 |
| solidago | 8,428 | 99 | 2,842 | 0 | 0 |
| site-pondviewlane-com | 7,655 | 227 | 2,898 | 0 | 0 |
| uvularia-records-template | 6,313 | 0 | 1,042 | 0 | 0 |
| .github | 6,207 | 297 | 3,310 | 5,193 | 0 |
| betula | 5,564 | 213 | 2,375 | 0 | 0 |
| claytonia | 4,719 | 69 | 2,490 | 0 | 0 |
| mitchella | 3,902 | 62 | 775 | 0 | 0 |
| monarda | 3,621 | 54 | 1,693 | 0 | 0 |
| uvularia-demo-ask-rules | 3,589 | 0 | 517 | 0 | 0 |
| site-icecreamtofightwith-com | 3,557 | 98 | 893 | 6,004 | 0 |
| uvularia-site-template | 2,817 | 0 | 245 | 0 | 0 |
| uvularia-demo-site | 2,815 | 0 | 245 | 0 | 0 |
| shared-workflows | 2,634 | 341 | 1,292 | 0 | 0 |
| site-lentago-dev | 2,488 | 108 | 671 | 0 | 0 |
| uvularia-rules-template | 1,538 | 0 | 270 | 0 | 0 |
| lupinus | 920 | 74 | 1,474 | 0 | 0 |
| osmunda | 476 | 53 | 454 | 0 | 0 |
| asclepias | 247 | 70 | 736 | 0 | 0 |
| coderabbit _(arch)_ | 201 | 0 | 38 | 0 | 0 |
| repo-template | 146 | 22 | 271 | 0 | 0 |

### Markdown taxonomy

The fleet carries **64,769 lines of Markdown across 845 files**; only 4.3% is instruction-code.

| Class | Lines | Files | Disposition |
|-------|------:|------:|-------------|
| **Instructions** | 2,754 | 20 | **counted as code** |
| Content / data | 11,197 | 95 | payload (vault notes, recipes, test-sets) — excluded |
| Documentation | 50,342 | 714 | READMEs, docs, ADRs, runbooks — excluded |
| Community-health | 476 | 16 | CONTRIBUTING/SECURITY/templates — excluded |
| **All Markdown** | **64,769** | **845** | |

---

## Method

- **Types:** each open issue's GitHub issue type, an org-level field with one value per issue. The fleet uses 4: Bug, Feature, Risk, Debt. An issue filed without one is untyped, shown as a dash, until someone triages it.
- **Issues:** open issues via `gh issue list` per repo, each with the date it was filed; an epic is an issue labelled `epic` or an open parent of sub-issues, and its work items are GitHub's native sub-issue links (see the [epics report](epics.md)); activity from `gh search prs --owner lentago --merged` and closed issues filtered to the 30-day window. Public GitHub metadata only, with titles printed as written: no transcript harvest and no ops items (those live in the LAN copy).
- **Error budgets:** drosera's SLO-board and burn-rule PromQL over `probe_success`, sent to the Grafana Cloud stack's Prometheus data source through Grafana's data-source proxy with a read-only Viewer token (`FLEET_REPORTS_GRAFANA_TOKEN`). Without the token the section says so and the rest of the report is unchanged.
- **Census tool:** `cloc`, run per-repo as `cloc --by-file --vcs=git` so only git-tracked files count (build output, `node_modules`, `.terraform`, venvs never enter). Lines are cloc *code* lines.
- **Scope:** the active repos owned by the `lentago` org, derived at runtime — personal repos and third-party clones are out of scope; archived repos are frozen and excluded.
- **Markdown classifier:** instruction-code = `CLAUDE.md`/`AGENTS.md`/`SKILL.md` or a versioned `prompts/*-auditor.md`; community-health = governance filenames + issue/PR templates; content = repo-scoped payload paths (ice-cream `recipes/`·manuscript, reference-checker `test-sets/`·`reports/`, dotgithub `fleet-reports/`); everything else = documentation.
- **Data / generated carve-outs:** exported payloads under the declared data dirs (homeassistant-config `context/`) count as data whatever their serialisation — JSON, JSONL, CSV/TSV, XML, YAML — as does reference-checker's rendered `reports/*.html`; lockfiles, SVG and `.github/brand/generated/` (emitted from `brand/fleet.json`) are generated. drosera's `dashboards/*.json` stay in code as Terraform-enforced dashboards-as-code.
- **Regenerating:** `python3 metrics/generate-fleet-reports.py --out-dir .`

_Generated with Claude Code (Repo Claude)._

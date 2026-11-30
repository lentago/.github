# Lentago Labs Fleet Report

> [!NOTE]
> **Co-authored with [Claude](https://claude.ai)** (Repo Claude, the Lentago Labs fleet steward). Auto-generated weekly from the fleet's public state (GitHub issues/PRs + `cloc` over public repo contents) and the public sites' availability probes — no personal, security, or on-prem-internal detail is included (on-prem: the machines in our own building). A prettier, editorialised copy renders on the on-prem LAN.

**Generated:** 2026-11-30 19:41 UTC · Scope: the **26 active** `lentago` repos (archived repos frozen &amp; excluded) · Activity window: last 30 days (since 2026-10-31).

## Snapshot

| Open issues | PRs merged (30d) | Issues closed (30d) | Code (incl. instructions) | Instruction-markdown |
|---:|---:|---:|---:|---:|
| **218** | 480 | 239 | **173,735** | 2,701 (20 files) |

The fleet's hand-maintained natural-language instruction surface (**2,701 lines** across 20 files) is among the largest "languages" in the code base — `reference-checker` alone is almost entirely prompt-program source.

---

## Open issues — 218 across 18 repos

**By type:** 29 Bug · 99 Feature · 0 Risk · 0 Debt · **90 untyped**

*Type* is the kind of work. A **Bug** behaves differently from what was intended, a **Feature** adds something that does not exist yet, a **Risk** reduces an exposure, and **Debt** is upkeep owed on something that works. A dash means the issue has no type yet, which is to say nobody has triaged it. *Opened* is the day the issue was filed. The **24** rows marked **Epic** are tracking issues. An epic's work items (its sub-issues, which can sit in other repos) are in a collapsible list under its repo's table, with the date each was opened and closed. An epic with no list tracks its work in a checklist; the [epics report](epics.md) shows that, along with progress and the merged work.

### .github — 45 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [393](https://github.com/lentago/.github/issues/393) | — | renewal-calendar: file reminder issues with an issue type | 2026-11-30 |
| [390](https://github.com/lentago/.github/issues/390) | — | **Epic** · Issue types by kind: every issue is a Bug, Feature, Risk or Debt | 2026-11-30 |
| [384](https://github.com/lentago/.github/issues/384) | — | Local agent sessions act under the operator's login, so login-based holds cannot tell them apart | 2026-11-30 |
| [375](https://github.com/lentago/.github/issues/375) | — | Fleet report: the header promises no on-prem-internal detail, but titles carry host names and guest IDs | 2026-11-30 |
| [368](https://github.com/lentago/.github/issues/368) | — | voice.md: name the org profile's reader, and drop em-dashes from canonical blocks | 2026-11-23 |
| [359](https://github.com/lentago/.github/issues/359) | — | Merge gate: enforce_admins so org owners can't pass the push allowlist unnamed | 2026-11-18 |
| [346](https://github.com/lentago/.github/issues/346) | Feature | **Epic** · Auto-merge green Dependabot patch and minor updates fleet-wide | 2026-11-18 |
| [343](https://github.com/lentago/.github/issues/343) | — | Disclosure surfaces that name only Claude, after ADR-0015 (peer worker runtimes) | 2026-11-13 |
| [331](https://github.com/lentago/.github/issues/331) | Feature | Adoption receipt: one recorded run of the lock-in ledger from a clean clone | 2026-11-04 |
| [329](https://github.com/lentago/.github/issues/329) | Bug | Census: surface a failed cloc run instead of skipping the repo; add --timeout 0 to the hand-run language-census recipe | 2026-11-04 |
| [319](https://github.com/lentago/.github/issues/319) | — | agent-pr-gate verdict: a per-check source in rulesets.tf and a main-only agent-pr-gate environment per gated repo (shared-workflows#97) | 2026-11-02 |
| [318](https://github.com/lentago/.github/issues/318) | — | **Epic** · Security review 2026-11-02: fleet follow-through | 2026-11-02 |
| [313](https://github.com/lentago/.github/issues/313) | — | Voice guide: the pull-request definition says "someone else reviews", which the solo-operator merge promise doesn't keep | 2026-11-02 |
| [307](https://github.com/lentago/.github/issues/307) | — | Immutable releases for shared-workflows once the provider supports it | 2026-11-01 |
| [304](https://github.com/lentago/.github/issues/304) | — | **Epic** · External review 2026-11-01: fleet follow-through | 2026-11-01 |
| [286](https://github.com/lentago/.github/issues/286) | — | **Epic** · Fleet secrets handling (ADR-0011): the follow-through | 2026-10-30 |
| [285](https://github.com/lentago/.github/issues/285) | — | **Epic** · Rename debt: the tier 3–4 renames still open across the fleet | 2026-10-30 |
| [282](https://github.com/lentago/.github/issues/282) | Bug | brand: genus marks render with black-filled leaves in banners and social cards | 2026-10-29 |
| [276](https://github.com/lentago/.github/issues/276) | Feature | **Epic** · Haiku replaces CodeRabbit as the fleet's PR reviewer | 2026-10-29 |
| [253](https://github.com/lentago/.github/issues/253) | Feature | Offering: Offboarding drill — the access register made real | 2026-10-12 |
| [252](https://github.com/lentago/.github/issues/252) | Feature | Offering: Backup with a receipt — object-locked copies and a drilled restore | 2026-10-12 |
| [251](https://github.com/lentago/.github/issues/251) | Feature | Offering: Email trust receipt — SPF, DKIM and DMARC as code, an MFA audit, the phishing habit | 2026-10-12 |
| [249](https://github.com/lentago/.github/issues/249) | Feature | Offering: Board pack — a one-page monthly operations report the board actually reads | 2026-10-09 |
| [248](https://github.com/lentago/.github/issues/248) | Feature | Offering: EOL radar — support end dates open Issues before they bite | 2026-10-09 |
| [247](https://github.com/lentago/.github/issues/247) | Feature | Offering: Accessible by default — every page checked, a receipt per build | 2026-10-09 |
| [243](https://github.com/lentago/.github/issues/243) | — | Credential register: every fleet credential's store, scope, issuer and expiry (names only) | 2026-10-07 |
| [242](https://github.com/lentago/.github/issues/242) | — | Re-mint two over-broad GitHub tokens: FLEET_REPORTS_TOKEN and the workstation PAT | 2026-10-07 |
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

<details><summary><b>Epic #285</b> · Rename debt: the tier 3–4 renames still open across the fleet · opened 2026-10-30 · 4 of 13 work items closed</summary>

- ⬜ [betula#89](https://github.com/lentago/betula/issues/89) Complete the firewalla-axiom-pipeline → betula rename on-device _(opened 2026-07-21)_
- ⬜ [drosera#169](https://github.com/lentago/drosera/issues/169) Complete the homelab-observability → drosera rename through CI and hosts — 2/3 sub-issues closed _(opened 2026-07-21)_
  - ⬜ [solidago#223](https://github.com/lentago/solidago/issues/223) docs: list the betula and drosera cross-repo roles in ADOPTION.md, and scope BOOTSTRAP's locking note to solidago's own backend _(opened 2026-10-30)_
  - ✅ [drosera#299](https://github.com/lentago/drosera/issues/299) On or after 2026-11-06: remove LXC 105's pre-move Alloy volume and unit copies (#169) _(opened 2026-10-30, closed 2026-11-12)_
  - ✅ [solidago#221](https://github.com/lentago/solidago/issues/221) On or after 2026-11-06: retire the pre-rename drosera Terraform role and state key (drosera#169 Phase 3) _(opened 2026-10-30, closed 2026-11-12)_
- ⬜ [drosera#282](https://github.com/lentago/drosera/issues/282) Migrate the cluster="lentago-lab" label value to "onprem" across emitters _(opened 2026-10-14)_
- ⬜ [epigaea#518](https://github.com/lentago/epigaea/issues/518) Complete the epigaea rename through runtime (tiers 3–4) _(opened 2026-08-17)_
- ⬜ [epigaea#533](https://github.com/lentago/epigaea/issues/533) Rename the lentago-lab-status dashboard and the pitzilabs_homelab_observability sensor _(opened 2026-10-14)_
- ⬜ [kalmia#158](https://github.com/lentago/kalmia/issues/158) Rename the Proxmox cluster "homelab-cluster" to "onprem" (tier 4) _(opened 2026-10-14)_
- ⬜ [osmunda#16](https://github.com/lentago/osmunda/issues/16) Move n8n from n8n.lab.lentago.dev to n8n.onprem.lentago.dev _(opened 2026-10-14)_
- ✅ [claytonia#65](https://github.com/lentago/claytonia/issues/65) Complete the bullpen → claytonia rename on-host — 1/2 sub-issues closed _(opened 2026-07-21, closed 2026-11-04)_
  - ⬜ [claytonia#157](https://github.com/lentago/claytonia/issues/157) gitops: the loop never notices its own installed copy drifting from the checkout _(opened 2026-10-30)_
  - ✅ [kalmia#228](https://github.com/lentago/kalmia/issues/228) forge: the egress check passes on DNS alone _(opened 2026-10-30, closed 2026-11-04)_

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

<details><summary><b>Epic #346</b> · Auto-merge green Dependabot patch and minor updates fleet-wide · opened 2026-11-18 · 5 of 5 work items closed</summary>

- ✅ [.github#348](https://github.com/lentago/.github/issues/348) ADR-0016: record Dependabot patch and minor updates as a routine with a deterministic gate _(opened 2026-11-18, closed 2026-11-18)_
- ✅ [.github#349](https://github.com/lentago/.github/issues/349) Create the main-only dependabot-merge environment for the Dependabot sweeper's token _(opened 2026-11-18, closed 2026-11-18)_
- ✅ [.github#353](https://github.com/lentago/.github/issues/353) Dependabot sweeper: workflow and gate, dispatch-only dry run first (ADR-0016) _(opened 2026-11-18, closed 2026-11-18)_
- ✅ [.github#355](https://github.com/lentago/.github/issues/355) Record DEPENDABOT_MERGE_TOKEN's expiry in the renewal calendar _(opened 2026-11-18, closed 2026-11-18)_
- ✅ [.github#357](https://github.com/lentago/.github/issues/357) Dependabot sweeper: measure the token and probe auth before sweeping _(opened 2026-11-18, closed 2026-11-18)_

</details>

<details><summary><b>Epic #390</b> · Issue types by kind: every issue is a Bug, Feature, Risk or Debt · opened 2026-11-30 · 2 of 4 work items closed</summary>

- ⬜ [.github#393](https://github.com/lentago/.github/issues/393) renewal-calendar: file reminder issues with an issue type _(opened 2026-11-30)_
- ⬜ [kalmia#407](https://github.com/lentago/kalmia/issues/407) gh-issue: accept an issue type _(opened 2026-11-30)_
- ✅ [.github#391](https://github.com/lentago/.github/issues/391) Fleet reports: show each issue's type and count the untyped ones _(opened 2026-11-30, closed 2026-11-30)_
- ✅ [shared-workflows#118](https://github.com/lentago/shared-workflows/issues/118) Fleet rules: every issue gets an issue type when it is filed _(opened 2026-11-30, closed 2026-11-30)_

</details>

### kalmia — 30 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [407](https://github.com/lentago/kalmia/issues/407) | Feature | gh-issue: accept an issue type | 2026-11-30 |
| [406](https://github.com/lentago/kalmia/issues/406) | Feature | **Epic** · Session launchers and the session host: finish the move to xubuntu-ws and close the standing gaps | 2026-11-30 |
| [393](https://github.com/lentago/kalmia/issues/393) | — | android-bench (CT 129) retired: two optional operator leftovers | 2026-11-29 |
| [367](https://github.com/lentago/kalmia/issues/367) | Feature | **Epic** · Guest target profiles: a target configuration per guest class, derived from its purpose, with every guest codified against it | 2026-11-28 |
| [366](https://github.com/lentago/kalmia/issues/366) | Bug | pve5: NVMe sustained writes down to ~160–190 MB/s with the thin pool 81% full (pve4's identical drive: 230–290) | 2026-11-28 |
| [358](https://github.com/lentago/kalmia/issues/358) | — | Testbeds (VMs 120, 121): CPU model hides AVX2 from provisioning tests; a config change needs a re-taken pristine | 2026-11-28 |
| [350](https://github.com/lentago/kalmia/issues/350) | — | In-pool static guest IPs have no Firewalla reservation (brasenia .19) | 2026-11-22 |
| [332](https://github.com/lentago/kalmia/issues/332) | Feature | Host-qualify names of ad-hoc claude sessions | 2026-11-19 |
| [329](https://github.com/lentago/kalmia/issues/329) | — | terraform plan: run only when the triggering actor is the maintainer (.github#352 guard) | 2026-11-18 |
| [325](https://github.com/lentago/kalmia/issues/325) | Bug | pve3: the NVMe stops answering writes for seconds during a Home Assistant write burst, and the whole host stalls | 2026-11-17 |
| [309](https://github.com/lentago/kalmia/issues/309) | Feature | minecraft-lan (LXC 125): three Bedrock instances, one per world slot | 2026-11-12 |
| [290](https://github.com/lentago/kalmia/issues/290) | — | standing: repeatable test for the model-selection helpers (effective_model / claude_argv) | 2026-11-05 |
| [286](https://github.com/lentago/kalmia/issues/286) | Feature | Host the Director and standing EMs on xubuntu-ws: resize VM 102 and provision it as the session host | 2026-11-04 |
| [281](https://github.com/lentago/kalmia/issues/281) | Feature | Adoption receipt: a runbook of record and one recorded drill for the Ansible workstation layer | 2026-11-04 |
| [277](https://github.com/lentago/kalmia/issues/277) | — | docs: record that standing and director start sessions with Remote Control by default, and the opt-out | 2026-11-02 |
| [262](https://github.com/lentago/kalmia/issues/262) | — | Downloads, part 2: rpm_key fingerprints, the forge substrate's installers, and fzf | 2026-11-02 |
| [258](https://github.com/lentago/kalmia/issues/258) | Feature | standing: a running EM can't find a replacement Director; add a fallback order and `standing redirect` | 2026-11-02 |
| [256](https://github.com/lentago/kalmia/issues/256) | Feature | standing: `standing up <repo> --runtime gemini\|codex` — an Engineering Manager on another CLI | 2026-11-02 |
| [247](https://github.com/lentago/kalmia/issues/247) | Bug | standing: concurrent first launches race on new-session; one EM silently not started | 2026-10-31 |
| [231](https://github.com/lentago/kalmia/issues/231) | Feature | k3s install as a kalmia role: take the k3s guests (119, 122) to a joined cluster, with the unprivileged-LXC accommodations | 2026-10-30 |
| [230](https://github.com/lentago/kalmia/issues/230) | Bug | containers: remove or refuse the docker snap, which takes over apt docker-ce's socket | 2026-10-30 |
| [198](https://github.com/lentago/kalmia/issues/198) | Bug | pe-publish: close the job guard's cancellation window with a publish the runner can't trigger alone | 2026-10-29 |
| [158](https://github.com/lentago/kalmia/issues/158) | — | Rename the Proxmox cluster "homelab-cluster" to "onprem" (tier 4) | 2026-10-14 |
| [151](https://github.com/lentago/kalmia/issues/151) | Feature | OS stance for a nonprofit fleet; ChromeOS Flex as the first donated-hardware profile | 2026-10-12 |
| [124](https://github.com/lentago/kalmia/issues/124) | — | Retire CT 113 (n8n LXC) after the osmunda burn-in window | 2026-08-18 |
| [108](https://github.com/lentago/kalmia/issues/108) | Feature | Forge: golden images with receipts (checksums, SBOM, provenance) | 2026-08-16 |
| [107](https://github.com/lentago/kalmia/issues/107) | Feature | Donated-hardware refresh profiles (new client class) | 2026-08-16 |
| [51](https://github.com/lentago/kalmia/issues/51) | — | Guarantee vzdump coverage for every Terraform-enforced guest (CT 113 had none) | 2026-07-13 |
| [20](https://github.com/lentago/kalmia/issues/20) | Feature | **Epic** · Roadmap: provisioning clients beyond Ansible-on-workstations — VMs and containers as peer targets | 2026-07-04 |
| [14](https://github.com/lentago/kalmia/issues/14) | — | Live-test the ubuntu_laptop profile on real ThinkPad hardware | 2026-07-01 |

<details><summary><b>Epic #20</b> · Roadmap: provisioning clients beyond Ansible-on-workstations — VMs and containers as peer targets · opened 2026-07-04 · 0 of 7 work items closed</summary>

- ⬜ [drosera#194](https://github.com/lentago/drosera/issues/194) Adopt grafana-stack (LXC 105) guest capacity from kalmia _(opened 2026-08-14)_
- ⬜ [kalmia#51](https://github.com/lentago/kalmia/issues/51) Guarantee vzdump coverage for every Terraform-enforced guest (CT 113 had none) _(opened 2026-07-13)_
- ⬜ [kalmia#108](https://github.com/lentago/kalmia/issues/108) Forge: golden images with receipts (checksums, SBOM, provenance) _(opened 2026-08-16)_
- ⬜ [kalmia#124](https://github.com/lentago/kalmia/issues/124) Retire CT 113 (n8n LXC) after the osmunda burn-in window _(opened 2026-08-18)_
- ⬜ [kalmia#230](https://github.com/lentago/kalmia/issues/230) containers: remove or refuse the docker snap, which takes over apt docker-ce's socket _(opened 2026-10-30)_
- ⬜ [kalmia#231](https://github.com/lentago/kalmia/issues/231) k3s install as a kalmia role: take the k3s guests (119, 122) to a joined cluster, with the unprivileged-LXC accommodations — 0/1 sub-issues closed _(opened 2026-10-30)_
  - ⬜ [osmunda#4](https://github.com/lentago/osmunda/issues/4) osmunda's node-provisioning disclaimer points at kalmia's k3s role by name (the install lives in kalmia#231) _(opened 2026-08-21)_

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

### drosera — 23 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [338](https://github.com/lentago/drosera/issues/338) | Feature | Two alerts the 2026-11-29 backup failure showed are missing: thin pool past its refusal threshold, and a failed vzdump job | 2026-11-29 |
| [334](https://github.com/lentago/drosera/issues/334) | — | terraform plan: run only when the triggering actor is the maintainer (.github#352 guard) | 2026-11-18 |
| [330](https://github.com/lentago/drosera/issues/330) | — | **Epic** · Get Grafana Cloud billable series back under the 90% cap alert | 2026-11-13 |
| [329](https://github.com/lentago/drosera/issues/329) | Feature | Alert when a worker's google-read check line is missing or non-zero for 24 hours | 2026-11-13 |
| [319](https://github.com/lentago/drosera/issues/319) | — | Pick up a betula token rotation without depending on a Terraform-touching merge | 2026-11-04 |
| [309](https://github.com/lentago/drosera/issues/309) | Feature | Adoption receipt: one timed drill of the status page to a Pages target | 2026-11-04 |
| [305](https://github.com/lentago/drosera/issues/305) | Feature | Live transcript for Gemini and Codex runner jobs (runner-transcript.alloy) | 2026-11-02 |
| [295](https://github.com/lentago/drosera/issues/295) | Bug | Map-keyed dynamic rule blocks rewrite every later rule when a new key sorts mid-list | 2026-10-30 |
| [282](https://github.com/lentago/drosera/issues/282) | — | Migrate the cluster="lentago-lab" label value to "onprem" across emitters | 2026-10-14 |
| [276](https://github.com/lentago/drosera/issues/276) | Feature | Change pipeline producer on LXC 105: logs:read token and deploy | 2026-10-13 |
| [272](https://github.com/lentago/drosera/issues/272) | Feature | Notification-sink contract: one event shape, four sinks, "who gets the call" as a file | 2026-10-12 |
| [204](https://github.com/lentago/drosera/issues/204) | Feature | Main-branch workflow failures notify nobody — alert on red deploys/applies | 2026-08-17 |
| [200](https://github.com/lentago/drosera/issues/200) | Feature | Queue SLO for the agent fleet (pickup latency) + burn alert | 2026-08-16 |
| [199](https://github.com/lentago/drosera/issues/199) | Feature | Error-budget monthly section in the fleet report | 2026-08-16 |
| [198](https://github.com/lentago/drosera/issues/198) | Feature | Threat Weather: anonymized daily network weather report | 2026-08-16 |
| [197](https://github.com/lentago/drosera/issues/197) | Feature | "Are we open" single source of truth | 2026-08-16 |
| [194](https://github.com/lentago/drosera/issues/194) | — | Adopt grafana-stack (LXC 105) guest capacity from kalmia | 2026-08-14 |
| [169](https://github.com/lentago/drosera/issues/169) | — | Complete the homelab-observability → drosera rename through CI and hosts | 2026-07-21 |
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
| [290](https://github.com/lentago/solidago/issues/290) | — | CI: nothing runs tests/ci/*.test.sh | 2026-11-29 |
| [285](https://github.com/lentago/solidago/issues/285) | — | terraform plan: run only when the triggering actor is the maintainer (.github#352 guard) | 2026-11-18 |
| [278](https://github.com/lentago/solidago/issues/278) | — | docs/reference-notes.md: the resource-ID table predates the rebuild | 2026-11-05 |
| [276](https://github.com/lentago/solidago/issues/276) | Bug | teardown: targets still use pre-#82 resource addresses and miss site_pondview | 2026-11-05 |
| [269](https://github.com/lentago/solidago/issues/269) | — | Source the two Axiom ingest secrets from betula's state at their next planned rotation (betula#119) | 2026-11-04 |
| [261](https://github.com/lentago/solidago/issues/261) | — | terraform: bump the AWS provider past 5.100.0 so GuardDuty's newer plans and sub-settings can be declared | 2026-11-02 |
| [255](https://github.com/lentago/solidago/issues/255) | — | docs: ADOPTION.md line references into environments/dev/main.tf have drifted again | 2026-11-02 |
| [240](https://github.com/lentago/solidago/issues/240) | — | Terraform CI roles can read every stack's state in the shared tfstate bucket (Bucket Key blocks per-object KMS scoping) | 2026-11-02 |
| [239](https://github.com/lentago/solidago/issues/239) | — | uvularia-demo SSM slots use the aws/ssm key, which any ReadOnlyAccess principal can decrypt | 2026-11-01 |
| [237](https://github.com/lentago/solidago/issues/237) | — | iam: one shared deploy role and task role span every site, so a trusted site repo can roll any service | 2026-11-01 |
| [233](https://github.com/lentago/solidago/issues/233) | Feature | Adoption receipt: one supervised cold run in a fresh AWS account | 2026-11-01 |
| [224](https://github.com/lentago/solidago/issues/224) | — | ECR tag immutability: deploys reference the image by digest, :latest retires, then IMMUTABLE flips (tf-lint AVD-AWS-0031) | 2026-10-30 |
| [223](https://github.com/lentago/solidago/issues/223) | — | docs: list the betula and drosera cross-repo roles in ADOPTION.md, and scope BOOTSTRAP's locking note to solidago's own backend | 2026-10-30 |
| [222](https://github.com/lentago/solidago/issues/222) | — | monitoring: pass the alert recipient as a sensitive variable, out of committed config and public plan output | 2026-10-30 |
| [220](https://github.com/lentago/solidago/issues/220) | — | iam: give the cross-repo Terraform pipeline roles a read-only plan path | 2026-10-30 |
| [167](https://github.com/lentago/solidago/issues/167) | — | DMARC posture on our own domains first (precondition for the Email Trust kit) | 2026-08-16 |
| [149](https://github.com/lentago/solidago/issues/149) | — | Rotating a Lambda's Axiom token requires an unrelated apply to take effect | 2026-07-25 |
| [144](https://github.com/lentago/solidago/issues/144) | Feature | Ask Lambda logs land in CloudWatch with no path to Axiom | 2026-07-24 |

### epigaea — 16 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [625](https://github.com/lentago/epigaea/issues/625) | Feature | **Epic** · SMS awareness: a near-real-time two-way copy of the phone's messages | 2026-11-30 |
| [622](https://github.com/lentago/epigaea/issues/622) | — | CLAUDE.md and README describe a review and merge process the repo no longer has | 2026-11-29 |
| [621](https://github.com/lentago/epigaea/issues/621) | Bug | gitops-sync: the pre-reload config check passes config Home Assistant refuses to load | 2026-11-29 |
| [619](https://github.com/lentago/epigaea/issues/619) | Feature | gitops-sync saved copies: notify, prune, and decide whether the context dump should capture UI-made scripts | 2026-11-29 |
| [608](https://github.com/lentago/epigaea/issues/608) | Feature | SMS awareness: spike a two-way SMS/MMS copy with RCS turned off | 2026-11-28 |
| [607](https://github.com/lentago/epigaea/issues/607) | Feature | SMS awareness: spike Android's official RCS archival interface with a non-partner app | 2026-11-28 |
| [601](https://github.com/lentago/epigaea/issues/601) | Feature | SMS awareness: spike a Google Messages linked-device bridge for a near-real-time two-way copy | 2026-11-24 |
| [598](https://github.com/lentago/epigaea/issues/598) | Bug | sms_answered is stale: replies are not being recorded | 2026-11-23 |
| [596](https://github.com/lentago/epigaea/issues/596) | Feature | Signage: a 3 by 5 card form, or keep 3 by 5 prints off the books | 2026-11-20 |
| [552](https://github.com/lentago/epigaea/issues/552) | — | Retired RDM001 office remote still registered in ZHA | 2026-10-31 |
| [551](https://github.com/lentago/epigaea/issues/551) | — | Meeting button ESPHome config is not in git | 2026-10-31 |
| [548](https://github.com/lentago/epigaea/issues/548) | Feature | **Epic** · Signage: cards, labels and sheets posted at the point of use | 2026-10-31 |
| [544](https://github.com/lentago/epigaea/issues/544) | Bug | Sonos entity ids inverted: media_player.office is the Basement Arc, media_player.office_office is the Office Playbar | 2026-10-31 |
| [542](https://github.com/lentago/epigaea/issues/542) | Bug | Proxmox VE integration no longer creates button entities (113 restored orphans; #376 regressed) | 2026-10-31 |
| [533](https://github.com/lentago/epigaea/issues/533) | — | Rename the lentago-lab-status dashboard and the pitzilabs_homelab_observability sensor | 2026-10-14 |
| [518](https://github.com/lentago/epigaea/issues/518) | — | Complete the epigaea rename through runtime (tiers 3–4) | 2026-08-17 |

<details><summary><b>Epic #548</b> · Signage: cards, labels and sheets posted at the point of use · opened 2026-10-31 · 0 of 1 work items closed</summary>

- ⬜ [epigaea#596](https://github.com/lentago/epigaea/issues/596) Signage: a 3 by 5 card form, or keep 3 by 5 prints off the books _(opened 2026-11-20)_

</details>

<details><summary><b>Epic #625</b> · SMS awareness: a near-real-time two-way copy of the phone's messages · opened 2026-11-30 · 0 of 4 work items closed</summary>

- ⬜ [epigaea#598](https://github.com/lentago/epigaea/issues/598) sms_answered is stale: replies are not being recorded _(opened 2026-11-23)_
- ⬜ [epigaea#601](https://github.com/lentago/epigaea/issues/601) SMS awareness: spike a Google Messages linked-device bridge for a near-real-time two-way copy _(opened 2026-11-24)_
- ⬜ [epigaea#607](https://github.com/lentago/epigaea/issues/607) SMS awareness: spike Android's official RCS archival interface with a non-partner app _(opened 2026-11-28)_
- ⬜ [epigaea#608](https://github.com/lentago/epigaea/issues/608) SMS awareness: spike a two-way SMS/MMS copy with RCS turned off _(opened 2026-11-28)_

</details>

### uvularia — 15 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [151](https://github.com/lentago/uvularia/issues/151) | Bug | core/evaluate: a record published after the evaluation time can satisfy an obligation | 2026-11-29 |
| [150](https://github.com/lentago/uvularia/issues/150) | Bug | Ask box answered during a live breach and did not surface the red obligation (receipt 2026-11-29) | 2026-11-29 |
| [142](https://github.com/lentago/uvularia/issues/142) | — | Template READMEs carry no co-authorship disclosure | 2026-11-04 |
| [141](https://github.com/lentago/uvularia/issues/141) | Feature | Intake hint: name every source kind, and test the whole block it tells you to paste | 2026-11-04 |
| [140](https://github.com/lentago/uvularia/issues/140) | Feature | Update door: close the "Template update waiting" issue once the pull request opens | 2026-11-04 |
| [139](https://github.com/lentago/uvularia/issues/139) | — | template-update.yml: "merge or close it and the next run opens a fresh one" is wrong for a closed update | 2026-11-04 |
| [129](https://github.com/lentago/uvularia/issues/129) | — | Site template: scope the Pages and OIDC write permissions to the deploy job | 2026-11-02 |
| [126](https://github.com/lentago/uvularia/issues/126) | — | demo: carry the public-at-once wording (#114) into the demo's own templates | 2026-11-02 |
| [125](https://github.com/lentago/uvularia/issues/125) | Bug | template-sync: drift on push compares origin/main, so back-to-back merges fail the earlier run | 2026-11-02 |
| [123](https://github.com/lentago/uvularia/issues/123) | Feature | Ask: make the unsourced-answer fallback reply a rules-side setting | 2026-11-02 |
| [95](https://github.com/lentago/uvularia/issues/95) | Feature | Retention ledger as an obligation pack: the org's own retention policy evaluated against live retention | 2026-10-12 |
| [92](https://github.com/lentago/uvularia/issues/92) | Feature | Phase 3 — consumers: the vault-side contract for the funder-report pipeline and Good-Standing reconciliation | 2026-10-09 |
| [85](https://github.com/lentago/uvularia/issues/85) | — | Template workflow action pins have no automated updater | 2026-10-07 |
| [57](https://github.com/lentago/uvularia/issues/57) | Feature | Records need an event time, and deadlines a local timezone, for lead rules to match the statute for evening meetings | 2026-10-04 |
| [28](https://github.com/lentago/uvularia/issues/28) | — | **Epic** · Template repositories: sync on merge (shipped 2026-10-06), drift, and their upkeep — epic | 2026-10-03 |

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
| [251](https://github.com/lentago/claytonia/issues/251) | — | terraform plan: run only when the triggering actor is the maintainer (.github#352 guard) | 2026-11-18 |
| [237](https://github.com/lentago/claytonia/issues/237) | Bug | Scheduled jobs: a per-job background-task ceiling; a run with no PR and no file is not a success | 2026-11-13 |
| [236](https://github.com/lentago/claytonia/issues/236) | Feature | google-read: a daily check with a shipped log line; ADR-0010 operational note (published client, mint date) | 2026-11-13 |
| [233](https://github.com/lentago/claytonia/issues/233) | — | README § Auth still says installation tokens inherit the full App grant | 2026-11-04 |
| [222](https://github.com/lentago/claytonia/issues/222) | — | n8n submit form and transcript-shipper comment still carry pre-rename and stale fleet facts | 2026-11-04 |
| [181](https://github.com/lentago/claytonia/issues/181) | Feature | Pre-run failures (failed checkout, refused runtime) post nothing on the job's issue | 2026-11-02 |
| [166](https://github.com/lentago/claytonia/issues/166) | Feature | Peer worker runtimes: Gemini CLI and Codex CLI behind the queue contract | 2026-11-02 |
| [164](https://github.com/lentago/claytonia/issues/164) | Feature | A failed cr-update is visible only in the worker's journal | 2026-10-31 |
| [157](https://github.com/lentago/claytonia/issues/157) | Bug | gitops: the loop never notices its own installed copy drifting from the checkout | 2026-10-30 |
| [137](https://github.com/lentago/claytonia/issues/137) | Feature | brasenia on the fleet: share mount on the workers, pane command in the worker prompt, fleet beacons | 2026-10-07 |
| [117](https://github.com/lentago/claytonia/issues/117) | — | **Epic** · Make never-merge a boundary: required check that blocks runner-App PRs without a human approval | 2026-09-17 |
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
| [37](https://github.com/lentago/mitchella/issues/37) | — | StandingProvider tests: lapsed valid_until with no evaluated_at, and a stale no-data row | 2026-11-29 |
| [31](https://github.com/lentago/mitchella/issues/31) | Feature | **Epic** · Roadmap to MVP: prove the desk, file on the user's behalf, run it unattended | 2026-10-30 |
| [12](https://github.com/lentago/mitchella/issues/12) | Feature | Bound the cost: caps and reporting | 2026-08-28 |
| [11](https://github.com/lentago/mitchella/issues/11) | Feature | An eval set, so changes are measurable | 2026-08-28 |
| [10](https://github.com/lentago/mitchella/issues/10) | Feature | Ship telemetry to drosera | 2026-08-28 |
| [9](https://github.com/lentago/mitchella/issues/9) | Feature | Deploy the desk so it outlives a terminal | 2026-08-28 |
| [8](https://github.com/lentago/mitchella/issues/8) | — | Filing controls: idempotency, rate limits, kill switch, audit | 2026-08-28 |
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

### betula — 10 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [164](https://github.com/lentago/betula/issues/164) | Bug | start_log_shipping.sh: two starts can overlap when the Zeek wait outlasts a healthcheck tick | 2026-11-29 |
| [159](https://github.com/lentago/betula/issues/159) | — | terraform plan: run only when the triggering actor is the maintainer (.github#352 guard) | 2026-11-18 |
| [148](https://github.com/lentago/betula/issues/148) | — | GitHub collector README: dry-run example puts secrets in argv | 2026-10-30 |
| [147](https://github.com/lentago/betula/issues/147) | Feature | Cover the pe-publish runner (LXC 123) in the queued-jobs feed | 2026-10-30 |
| [133](https://github.com/lentago/betula/issues/133) | Feature | GitHub Actions feed: carry the PR number so PR head SHAs join to merge commits (drosera ADR-0010) | 2026-10-07 |
| [130](https://github.com/lentago/betula/issues/130) | — | GitHub collector: first-tick backfill ran 7.5 min against a 10 min TimeoutStartSec; checkpoint per repo and reuse connections | 2026-10-07 |
| [126](https://github.com/lentago/betula/issues/126) | Feature | Liberation Pipeline: SaaS-export collectors + restore drills, as betula clients (lentago/.github#123) | 2026-10-07 |
| [106](https://github.com/lentago/betula/issues/106) | Feature | Third AWS emitter: CloudTrail → archive + weekly access digest | 2026-08-16 |
| [89](https://github.com/lentago/betula/issues/89) | — | Complete the firewalla-axiom-pipeline → betula rename on-device | 2026-07-21 |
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

### brasenia — 8 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [145](https://github.com/lentago/brasenia/issues/145) | — | Producers: hold the eight copies of the bus helpers to one hash in a test | 2026-11-04 |
| [142](https://github.com/lentago/brasenia/issues/142) | — | README: the Roadmap and the "How it works today (Phase 1)" heading still describe Phase 2 as in progress | 2026-11-04 |
| [139](https://github.com/lentago/brasenia/issues/139) | Bug | Compositor: a burst of new focus panes flips the wall 8–10 times in under a minute | 2026-11-04 |
| [130](https://github.com/lentago/brasenia/issues/130) | Feature | **Epic** · Phase 3: the fleet on the display, and what stays open after ADR-0020 | 2026-10-30 |
| [123](https://github.com/lentago/brasenia/issues/123) | — | Close out the 1280×720 pane contract once the external search panes move (ADR-0019) | 2026-10-30 |
| [41](https://github.com/lentago/brasenia/issues/41) | Feature | Lobby-pane variant: a visitor-facing screen in a client's own front room | 2026-10-09 |
| [31](https://github.com/lentago/brasenia/issues/31) | Bug | Focus producer: unauthenticated 304s spend the GitHub budget, so focus panes refresh every few minutes, not every minute | 2026-10-07 |
| [15](https://github.com/lentago/brasenia/issues/15) | — | Adopt the display guest (LXC 118) capacity from kalmia | 2026-08-14 |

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

### shared-workflows — 8 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [117](https://github.com/lentago/shared-workflows/issues/117) | — | **Epic** · Site callers: deploy.yml header comments name a stale site-deploy version | 2026-11-30 |
| [115](https://github.com/lentago/shared-workflows/issues/115) | — | PR-workflow rule 1: say what a fleet-wide change under one tracking issue does about Closes | 2026-11-30 |
| [109](https://github.com/lentago/shared-workflows/issues/109) | Bug | claude-review soft-fail notice drops the reported error text | 2026-11-09 |
| [108](https://github.com/lentago/shared-workflows/issues/108) | Feature | site-deploy: optional platforms input so a caller can build linux/arm64 (or multi-arch) images | 2026-11-05 |
| [104](https://github.com/lentago/shared-workflows/issues/104) | — | Arming rule: does a head that differs from the reviewed commit only by a rebase onto main count as checked? | 2026-11-04 |
| [87](https://github.com/lentago/shared-workflows/issues/87) | — | Add `timeout-minutes` to every reusable workflow job (8 of 9 have none) | 2026-11-01 |
| [85](https://github.com/lentago/shared-workflows/issues/85) | — | site-deploy: register a digest-pinned task-definition revision per deploy and stop pushing :latest | 2026-10-30 |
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
| [22](https://github.com/lentago/osmunda/issues/22) | — | ci: run kube-linter on apps/ and clusters/, with the n8n securityContext as its baseline | 2026-11-02 |
| [16](https://github.com/lentago/osmunda/issues/16) | — | Move n8n from n8n.lab.lentago.dev to n8n.onprem.lentago.dev | 2026-10-14 |
| [12](https://github.com/lentago/osmunda/issues/12) | — | Decide how Flux-managed workloads receive secrets, before the n8n cutover | 2026-10-07 |
| [4](https://github.com/lentago/osmunda/issues/4) | — | osmunda's node-provisioning disclaimer points at kalmia's k3s role by name (the install lives in kalmia#231) | 2026-08-21 |

### site-icecreamtofightwith-com — 3 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [223](https://github.com/lentago/site-icecreamtofightwith-com/issues/223) | Feature | deploy: build the app image for ARM64 (multi-arch) so solidago can run it on Graviton Fargate | 2026-11-05 |
| [217](https://github.com/lentago/site-icecreamtofightwith-com/issues/217) | — | deploy.yml header comment names site-deploy @ v1.2.3; the pin is @v1.5.1 | 2026-11-02 |
| [158](https://github.com/lentago/site-icecreamtofightwith-com/issues/158) | Bug | Tier accent swatches fail WCAG AA contrast as chip/step backgrounds (design decision needed) | 2026-08-16 |

### site-lentago-dev — 3 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [131](https://github.com/lentago/site-lentago-dev/issues/131) | — | CLAUDE.md still says CodeRabbit reviews and only Build is required | 2026-11-29 |
| [121](https://github.com/lentago/site-lentago-dev/issues/121) | — | deploy.yml header names a stale site-deploy version | 2026-11-02 |
| [67](https://github.com/lentago/site-lentago-dev/issues/67) | Bug | a11y gate ignores `color-contrast`: the Tidewater palette fails 4.5:1 at the design-token level | 2026-08-26 |

### site-pondviewlane-com — 3 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [104](https://github.com/lentago/site-pondviewlane-com/issues/104) | — | deploy.yml header comment names site-deploy @ v1.2.3; the pin is @v1.5.1 | 2026-11-02 |
| [100](https://github.com/lentago/site-pondviewlane-com/issues/100) | — | Ask widget: send a Cloudflare Turnstile token (enables solidago#241's bot check) | 2026-11-02 |
| [46](https://github.com/lentago/site-pondviewlane-com/issues/46) | — | Flip Content-Security-Policy from Report-Only to enforcing | 2026-08-16 |

### monarda — 2 open

| # | Type | Title | Opened |
|---|------|-------|--------|
| [65](https://github.com/lentago/monarda/issues/65) | — | dependabot.yml: hold the two majors the kit cannot take (typescript 7, @types/node above the Node runtime) | 2026-11-29 |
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
| [22](https://github.com/lentago/uvularia-demo-records/issues/22) | — | Obligation ma-corp-annual-report is red: the deadline passed | 2026-11-02 |

## Activity — last 30 days

**719 events**, one stream, newest first — 🟣 480 PRs merged · 🟢 239 issues closed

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
- 🟢 2026-11-28 · [kalmia#363](https://github.com/lentago/kalmia/issues/363) — HAOS (VM 100): rename haos-17.1 → haos, through HA entity IDs and dashboards
- 🟣 2026-11-28 · [epigaea#606](https://github.com/lentago/epigaea/pull/606) — dashboards: drop the kalmia#363 pending-rename allowlist entries
- 🟢 2026-11-28 · [epigaea#604](https://github.com/lentago/epigaea/issues/604) — gitops-sync: dashboards/entity-allowlist.txt (CI-only) forces a full Core restart
- 🟣 2026-11-28 · [epigaea#605](https://github.com/lentago/epigaea/pull/605) — gitops-sync: treat dashboards/entity-allowlist.txt as a no-op (#604)
- 🟣 2026-11-28 · [epigaea#603](https://github.com/lentago/epigaea/pull/603) — context-snapshot: 20261128-160135
- 🟣 2026-11-28 · [epigaea#602](https://github.com/lentago/epigaea/pull/602) — dashboards: follow VM 100 rename haos-17.1 → haos (kalmia#363)
- 🟣 2026-11-28 · [kalmia#364](https://github.com/lentago/kalmia/pull/364) — terraform: rename VM 100 haos-17.1 → haos (#363)
- 🟢 2026-11-28 · [kalmia#361](https://github.com/lentago/kalmia/issues/361) — VMs 100, 102, 104: PVE's x86-64-v3 model omits PCLMULQDQ, so AES-GCM runs 8× slower than the host; switch to Broadwell-noTSX-IBRS
- 🟣 2026-11-28 · [kalmia#362](https://github.com/lentago/kalmia/pull/362) — terraform: VMs 100/102/104 cpu Broadwell-noTSX-IBRS (#361)
- 🟢 2026-11-28 · [kalmia#357](https://github.com/lentago/kalmia/issues/357) — HAOS (VM 100): runs on the default kvm64 CPU model — no SSE4.2, POPCNT, AES-NI or AVX
- 🟣 2026-11-28 · [kalmia#360](https://github.com/lentago/kalmia/pull/360) — terraform: haos cpu x86-64-v3, virtio-scsi-single + iothread (#357)
- 🟢 2026-11-28 · [kalmia#356](https://github.com/lentago/kalmia/issues/356) — fedora-ws (VM 104): parked but on_boot = true — a pve5 reboot autostarts it into ~3 GiB of headroom
- 🟣 2026-11-28 · [kalmia#359](https://github.com/lentago/kalmia/pull/359) — terraform: fedora-ws (104) on_boot off, v3 single-socket cpu, ssd (#356)
- 🟢 2026-11-28 · [kalmia#354](https://github.com/lentago/kalmia/issues/354) — xubuntu-ws (VM 102): expose AVX2 with cpu type x86-64-v3, mark scsi0 as ssd
- 🟣 2026-11-28 · [kalmia#355](https://github.com/lentago/kalmia/pull/355) — terraform: xubuntu-ws cpu x86-64-v3 + ssd scsi0
- 🟣 2026-11-23 · [epigaea#600](https://github.com/lentago/epigaea/pull/600) — context-snapshot: 20261123-233939
- 🟣 2026-11-23 · [epigaea#599](https://github.com/lentago/epigaea/pull/599) — SMS flags: staleness guard for the reply signal
- 🟣 2026-11-23 · [.github#370](https://github.com/lentago/.github/pull/370) — Weekly fleet reports refresh — 2026-11-23
- 🟢 2026-11-23 · [.github#369](https://github.com/lentago/.github/issues/369) — Simplify the org profile for a nonprofit director
- 🟣 2026-11-23 · [.github#367](https://github.com/lentago/.github/pull/367) — Simplify the org profile for a nonprofit director
- 🟢 2026-11-23 · [kalmia#353](https://github.com/lentago/kalmia/issues/353) — Roll out the Claude Code transcript client (betula#161)
- 🟣 2026-11-23 · [kalmia#352](https://github.com/lentago/kalmia/pull/352) — claude_transcripts: roll out the Claude Code transcript client
- 🟢 2026-11-23 · [betula#163](https://github.com/lentago/betula/issues/163) — claude-code client: project-thread Remote Control sessions labelled surface=desktop
- 🟣 2026-11-23 · [betula#162](https://github.com/lentago/betula/pull/162) — fix(clients/claude-code): document surface for project-thread Remote Control; record host session id
- 🟢 2026-11-23 · [betula#161](https://github.com/lentago/betula/issues/161) — Centralize Claude Code transcripts from every host (NAS archive + Loki narration)
- 🟣 2026-11-23 · [betula#160](https://github.com/lentago/betula/pull/160) — feat(clients/claude-code): central Claude Code transcripts (NAS archive + Loki narration)
- 🟣 2026-11-22 · [epigaea#597](https://github.com/lentago/epigaea/pull/597) — context-snapshot: 20261122-042557
- 🟣 2026-11-22 · [kalmia#351](https://github.com/lentago/kalmia/pull/351) — terraform: record the kiosk-sim Firewalla reservation
- 🟣 2026-11-22 · [kalmia#349](https://github.com/lentago/kalmia/pull/349) — terraform: add LXC 128 kiosk-sim
- 🟢 2026-11-19 · [kalmia#346](https://github.com/lentago/kalmia/issues/346) — dev_host: NAS mount-point task reports changed on every run (CIFS ignores chmod)
- 🟣 2026-11-19 · [kalmia#347](https://github.com/lentago/kalmia/pull/347) — dev_host: make the NAS mount point task idempotent
- 🟢 2026-11-19 · [kalmia#343](https://github.com/lentago/kalmia/issues/343) — dev_host: Bitwarden Secrets Manager CLI (bws) and per-task bw unlock for sessions
- 🟣 2026-11-19 · [kalmia#345](https://github.com/lentago/kalmia/pull/345) — dev_host: Bitwarden Secrets Manager CLI (bws) and per-task bw unlock
- 🟢 2026-11-19 · [kalmia#337](https://github.com/lentago/kalmia/issues/337) — dev_host admin parity: rclone, op, kubeconfig, guest SSH keys for xubuntu-ws
- 🟣 2026-11-19 · [kalmia#344](https://github.com/lentago/kalmia/pull/344) — terraform: seed the xubuntu-ws SSH public key into guest definitions
- 🟣 2026-11-19 · [epigaea#595](https://github.com/lentago/epigaea/pull/595) — Bump .ha-version to 2026.11.2
- 🟢 2026-11-19 · [kalmia#341](https://github.com/lentago/kalmia/issues/341) — dev_host: Bitwarden CLI instead of the 1Password CLI
- 🟣 2026-11-19 · [kalmia#342](https://github.com/lentago/kalmia/pull/342) — dev_host: the Bitwarden CLI instead of the 1Password CLI
- 🟣 2026-11-19 · [kalmia#339](https://github.com/lentago/kalmia/pull/339) — dev_host: rclone, the 1Password CLI and the k3s kubeconfig
- 🟢 2026-11-19 · [kalmia#251](https://github.com/lentago/kalmia/issues/251) — site.yml: tagged runs skip the profile/family pre_tasks, so --tags shell renders .bashrc with role defaults
- 🟣 2026-11-19 · [kalmia#340](https://github.com/lentago/kalmia/pull/340) — site.yml: tag the pre_tasks always so tagged runs detect the profile
- 🟢 2026-11-19 · [kalmia#335](https://github.com/lentago/kalmia/issues/335) — director launcher: default the Director to Opus 5.5
- 🟣 2026-11-19 · [kalmia#338](https://github.com/lentago/kalmia/pull/338) — director: default the Director to Opus 5.5
- 🟣 2026-11-19 · [drosera#337](https://github.com/lentago/drosera/pull/337) — Keep the push-alloy-config test off real hosts (#330)
- 🟣 2026-11-19 · [kalmia#336](https://github.com/lentago/kalmia/pull/336) — common: retire legacy one-line Docker and VS Code apt sources
- 🟣 2026-11-19 · [drosera#336](https://github.com/lentago/drosera/pull/336) — Add push-alloy-config.sh to roll the host Alloy config without touching credentials (#330)
- 🟣 2026-11-19 · [kalmia#334](https://github.com/lentago/kalmia/pull/334) — dev_host and viewer_host roles: codify the xubuntu-ws extras, guard the ThinkPad
- 🟣 2026-11-19 · [drosera#335](https://github.com/lentago/drosera/pull/335) — Trim 704 more unread node series in the host Alloy (#330)
- 🟣 2026-11-19 · [.github#364](https://github.com/lentago/.github/pull/364) — language census: refresh to 25 active repos (2026-11-19)
- 🟣 2026-11-19 · [.github#363](https://github.com/lentago/.github/pull/363) — renewals: epigaea sync PAT expires 2027-11-20
- 🟣 2026-11-19 · [kalmia#333](https://github.com/lentago/kalmia/pull/333) — terraform: grow xubuntu-ws (VM 102) disk 64 -> 96 GiB
- 🟢 2026-11-19 · [.github#361](https://github.com/lentago/.github/issues/361) — Refresh hand-maintained fleet reports (renewals, language census, lock-in ledger)
- 🟣 2026-11-19 · [.github#365](https://github.com/lentago/.github/pull/365) — lock-in ledger: review the 2026-08-17 self-audit against the current estate
- 🟢 2026-11-19 · [kalmia#330](https://github.com/lentago/kalmia/issues/330) — Host-qualified session names for standing EMs and the Director
- 🟣 2026-11-19 · [kalmia#331](https://github.com/lentago/kalmia/pull/331) — standing, director: host-qualified session names
- 🟣 2026-11-19 · [.github#362](https://github.com/lentago/.github/pull/362) — Weekly fleet reports refresh — 2026-11-19
- 🟣 2026-11-19 · [epigaea#594](https://github.com/lentago/epigaea/pull/594) — Bump .ha-version to 2026.11.1
- 🟢 2026-11-19 · [epigaea#546](https://github.com/lentago/epigaea/issues/546) — HA-side GitHub PAT returns 403 since the org transfer: version sync and context snapshot pipelines silent since 2026-06-24
- 🟣 2026-11-19 · [epigaea#593](https://github.com/lentago/epigaea/pull/593) — context-snapshot: 20261119-181317
- 🟣 2026-11-19 · [epigaea#592](https://github.com/lentago/epigaea/pull/592) — Docs: record the tested MacroDroid reply recipe and its results
- 🟣 2026-11-19 · [epigaea#591](https://github.com/lentago/epigaea/pull/591) — Fix the flags sync: an empty normalized name never matches a reply
- 🟣 2026-11-19 · [epigaea#590](https://github.com/lentago/epigaea/pull/590) — Fix the flags sync's run lock on BusyBox: no flock -w
- 🟢 2026-11-19 · [claytonia#253](https://github.com/lentago/claytonia/issues/253) — Schedule the Claude pass for unanswered-text flagging (sms-flags)
- 🟣 2026-11-19 · [epigaea#589](https://github.com/lentago/epigaea/pull/589) — Fix the SMS scripts' Core API read: use a long-lived token, not SUPERVISOR_TOKEN
- 🟣 2026-11-19 · [epigaea#588](https://github.com/lentago/epigaea/pull/588) — Flag unanswered texts, clear them on reply, nudge three times a day
- 🟣 2026-11-19 · [epigaea#587](https://github.com/lentago/epigaea/pull/587) — Mirror the SMS inbox to the NAS job share for the agent fleet
- 🟣 2026-11-18 · [epigaea#586](https://github.com/lentago/epigaea/pull/586) — Filter Messages' own notices out of the SMS inbox
- 🟢 2026-11-18 · [claytonia#174](https://github.com/lentago/claytonia/issues/174) — Runtime disclosure on agent PRs: footer and preamble attribution written by run-job
- 🟣 2026-11-18 · [claytonia#241](https://github.com/lentago/claytonia/pull/241) — Runtime disclosure on agent PRs: footer and preamble attribution written by run-job
- 🟢 2026-11-18 · [.github#355](https://github.com/lentago/.github/issues/355) — Record DEPENDABOT_MERGE_TOKEN's expiry in the renewal calendar
- 🟣 2026-11-18 · [.github#356](https://github.com/lentago/.github/pull/356) — Record DEPENDABOT_MERGE_TOKEN's expiry in the renewal calendar
- 🟢 2026-11-18 · [.github#357](https://github.com/lentago/.github/issues/357) — Dependabot sweeper: measure the token and probe auth before sweeping
- 🟣 2026-11-18 · [.github#358](https://github.com/lentago/.github/pull/358) — Dependabot sweeper: measure the token and probe auth before sweeping
- 🟢 2026-11-18 · [.github#353](https://github.com/lentago/.github/issues/353) — Dependabot sweeper: workflow and gate, dispatch-only dry run first (ADR-0016)
- 🟣 2026-11-18 · [.github#354](https://github.com/lentago/.github/pull/354) — Dependabot sweeper: workflow and gate, dispatch-only dry run first (ADR-0016)
- 🟢 2026-11-18 · [.github#349](https://github.com/lentago/.github/issues/349) — Create the main-only dependabot-merge environment for the Dependabot sweeper's token
- 🟣 2026-11-18 · [.github#350](https://github.com/lentago/.github/pull/350) — Create the main-only dependabot-merge environment for the Dependabot sweeper's token
- 🟢 2026-11-18 · [.github#348](https://github.com/lentago/.github/issues/348) — ADR-0016: record Dependabot patch and minor updates as a routine with a deterministic gate
- 🟣 2026-11-18 · [.github#347](https://github.com/lentago/.github/pull/347) — ADR-0016: Dependabot patch and minor updates merge on a deterministic gate
- 🟣 2026-11-18 · [.github#290](https://github.com/lentago/.github/pull/290) — feat(fleet-report): per-site error budgets from drosera's SLO queries
- 🟢 2026-11-18 · [kalmia#323](https://github.com/lentago/kalmia/issues/323) — minecraft-lan: a new release of the world being played waits until nobody is on
- 🟣 2026-11-18 · [kalmia#324](https://github.com/lentago/kalmia/pull/324) — minecraft_lan: a new copy of the world being played waits until nobody is on
- 🟣 2026-11-18 · [epigaea#585](https://github.com/lentago/epigaea/pull/585) — Add an SMS inbox package that keeps message text out of history and Grafana
- 🟣 2026-11-18 · [drosera#333](https://github.com/lentago/drosera/pull/333) — ha_trim: drop the notification and SMS inbox entities
- 🟢 2026-11-17 · [kalmia#326](https://github.com/lentago/kalmia/issues/326) — standing status: show tmux pane and working directory for sessions outside its tmux
- 🟣 2026-11-17 · [kalmia#327](https://github.com/lentago/kalmia/pull/327) — standing: show each outside session's tmux pane and working directory
- 🟣 2026-11-16 · [.github#345](https://github.com/lentago/.github/pull/345) — Weekly fleet reports refresh — 2026-11-16
- 🟣 2026-11-16 · [epigaea#584](https://github.com/lentago/epigaea/pull/584) — fix(context-dump): read the v3 device registry and refuse an unjoined snapshot
- 🟣 2026-11-16 · [epigaea#583](https://github.com/lentago/epigaea/pull/583) — fix(ha-sync): fail fast with a named error when HA_SYNC_PAT is empty
- 🟢 2026-11-15 · [claytonia#242](https://github.com/lentago/claytonia/issues/242) — Runner image: make and python3-venv are missing, so a project's setup hook and make targets can't run
- 🟣 2026-11-15 · [claytonia#250](https://github.com/lentago/claytonia/pull/250) — terraform: restore prevent_destroy on the workers (#242 guard)
- 🟣 2026-11-15 · [epigaea#582](https://github.com/lentago/epigaea/pull/582) — fix(context-dump): survive null config_entries and log why a run failed
- 🟣 2026-11-15 · [claytonia#249](https://github.com/lentago/claytonia/pull/249) — terraform: rebuild claude-runner (110) from runner image v4 (#242 R5)
- 🟣 2026-11-15 · [claytonia#248](https://github.com/lentago/claytonia/pull/248) — terraform: rebuild claude-runner-2 (111) from runner image v4 (#242 R4)
- 🟣 2026-11-15 · [epigaea#580](https://github.com/lentago/epigaea/pull/580) — feat(dashboard): Kids TVs block tiles on the Home dashboard
- 🟣 2026-11-15 · [claytonia#247](https://github.com/lentago/claytonia/pull/247) — terraform: rebuild claude-runner-3 (112) from runner image v4 (#242 R3)
- 🟣 2026-11-15 · [epigaea#579](https://github.com/lentago/epigaea/pull/579) — feat(firewalla): stable block switches for the kids' TVs
- 🟣 2026-11-15 · [claytonia#246](https://github.com/lentago/claytonia/pull/246) — terraform: rebuild claude-runner-4 (116) from runner image v4 (#242 R2)
- 🟣 2026-11-15 · [claytonia#245](https://github.com/lentago/claytonia/pull/245) — terraform: rebuild claude-runner-5 (117) from runner image v4 (#242 R1)
- 🟣 2026-11-15 · [claytonia#244](https://github.com/lentago/claytonia/pull/244) — terraform: new workers are cut from runner image v4 (#242)
- 🟣 2026-11-15 · [claytonia#243](https://github.com/lentago/claytonia/pull/243) — provision: add python3-venv and make to the base package set (#242)
- 🟣 2026-11-15 · [kalmia#322](https://github.com/lentago/kalmia/pull/322) — forge: the runner substrate installs make and python3-venv (claytonia#242)
- 🟢 2026-11-14 · [kalmia#320](https://github.com/lentago/kalmia/issues/320) — minecraft-runner: a third runner on pve3, so runner capacity is not all on one node
- 🟣 2026-11-14 · [kalmia#321](https://github.com/lentago/kalmia/pull/321) — minecraft-runner: a third runner (LXC 127) on pve3, so runner capacity is not all on one node
- 🟢 2026-11-14 · [kalmia#318](https://github.com/lentago/kalmia/issues/318) — minecraft-runner: a second runner (LXC 126) so a release doesn't hold every PR's canary
- 🟣 2026-11-14 · [kalmia#319](https://github.com/lentago/kalmia/pull/319) — minecraft-runner: a second runner (LXC 126) so a release doesn't hold every PR's canary
- 🟢 2026-11-13 · [drosera#332](https://github.com/lentago/drosera/issues/332) — ha_trim: drop the UGREEN NAS sensors, keeping the three the Neptune NAS dashboard reads
- 🟣 2026-11-13 · [drosera#331](https://github.com/lentago/drosera/pull/331) — ha_trim: drop the UGREEN NAS sensors no panel reads
- 🟣 2026-11-13 · [site-icecreamtofightwith-com#227](https://github.com/lentago/site-icecreamtofightwith-com/pull/227) — Correct nginx version comment to match pinned digest
- 🟣 2026-11-13 · [uvularia-site-template#22](https://github.com/lentago/uvularia-site-template/pull/22) — Sync from lentago/uvularia@d7e0c37
- 🟣 2026-11-13 · [monarda#52](https://github.com/lentago/monarda/pull/52) — Move kit workflows to Node 22 and declare @types/node
- 🟣 2026-11-13 · [uvularia#144](https://github.com/lentago/uvularia/pull/144) — Fix stale version comment and the Astro 7 Node floor
- 🟢 2026-11-13 · [claytonia#239](https://github.com/lentago/claytonia/issues/239) — Live-transcript links for Gemini and Codex jobs (claytonia half of drosera#305)
- 🟣 2026-11-13 · [claytonia#240](https://github.com/lentago/claytonia/pull/240) — Live-transcript links for Gemini and Codex jobs (claytonia half of drosera#305)
- 🟢 2026-11-13 · [claytonia#172](https://github.com/lentago/claytonia/issues/172) — cr-update: a per-runtime CLI update path
- 🟣 2026-11-13 · [claytonia#238](https://github.com/lentago/claytonia/pull/238) — cr-update: a per-runtime CLI update path
- 🟢 2026-11-13 · [.github#317](https://github.com/lentago/.github/issues/317) — Peer worker runtimes, fleet half: an ADR, disclosure wording for non-Claude agents, and the runtime-label question (claytonia#166)
- 🟣 2026-11-13 · [.github#344](https://github.com/lentago/.github/pull/344) — ADR-0015: peer worker runtimes behind the queue contract; runner-PR disclosure wording
- 🟢 2026-11-13 · [claytonia#173](https://github.com/lentago/claytonia/issues/173) — Runtime and token fields in .meta and cr-emit; unknown cost as null
- 🟣 2026-11-13 · [claytonia#235](https://github.com/lentago/claytonia/pull/235) — Runtime and token fields in .meta and cr-emit; unknown cost as null
- 🟢 2026-11-13 · [.github#341](https://github.com/lentago/.github/issues/341) — Require drosera's transcript-test, logql-test and cost-export-test on main
- 🟣 2026-11-13 · [.github#342](https://github.com/lentago/.github/pull/342) — Require drosera's transcript-test, logql-test and cost-export-test on main
- 🟣 2026-11-13 · [drosera#328](https://github.com/lentago/drosera/pull/328) — Give each test workflow's job a distinct check name
- 🟢 2026-11-13 · [drosera#325](https://github.com/lentago/drosera/issues/325) — Claude transcript secret scrub never redacts the value (stage.replace swaps capture groups)
- 🟣 2026-11-13 · [drosera#327](https://github.com/lentago/drosera/pull/327) — Redact the value in the transcript secret scrub: capture only the value
- 🟣 2026-11-12 · [drosera#326](https://github.com/lentago/drosera/pull/326) — Ship Gemini and Codex runner transcripts through claytonia's labelled links
- 🟢 2026-11-12 · [drosera#304](https://github.com/lentago/drosera/issues/304) — pricing.json: Gemini and Codex price rows, so non-Claude runner jobs get a cost
- 🟣 2026-11-12 · [drosera#324](https://github.com/lentago/drosera/pull/324) — Price Gemini and Codex runner jobs from pricing.json on the runner-fleet dashboard
- 🟢 2026-11-12 · [solidago#221](https://github.com/lentago/solidago/issues/221) — On or after 2026-11-06: retire the pre-rename drosera Terraform role and state key (drosera#169 Phase 3)
- 🟢 2026-11-12 · [.github#271](https://github.com/lentago/.github/issues/271) — [renewal] FLEET_REPORTS_TOKEN — fine-grained PAT expiry — due 2026-10-30
- 🟣 2026-11-12 · [.github#340](https://github.com/lentago/.github/pull/340) — renewals: move FLEET_REPORTS_TOKEN's due date to its listed expiry, 2027-07-14
- 🟢 2026-11-12 · [kalmia#316](https://github.com/lentago/kalmia/issues/316) — Manage the global git ignore so local agent files never dirty a clone
- 🟣 2026-11-12 · [kalmia#317](https://github.com/lentago/kalmia/pull/317) — common: manage the global git ignore file
- 🟢 2026-11-12 · [drosera#299](https://github.com/lentago/drosera/issues/299) — On or after 2026-11-06: remove LXC 105's pre-move Alloy volume and unit copies (#169)
- 🟢 2026-11-12 · [kalmia#315](https://github.com/lentago/kalmia/issues/315) — Ignore a local AGENTS.md at the repo root
- 🟣 2026-11-12 · [kalmia#314](https://github.com/lentago/kalmia/pull/314) — Ignore a local AGENTS.md
- 🟢 2026-11-12 · [kalmia#312](https://github.com/lentago/kalmia/issues/312) — pub: allow a dismiss-company action on the signal sink
- 🟣 2026-11-12 · [kalmia#313](https://github.com/lentago/kalmia/pull/313) — pub: allow a dismiss-company action on the signal sink
- 🟢 2026-11-12 · [kalmia#310](https://github.com/lentago/kalmia/issues/310) — pub: allow a pursue action on the signal sink
- 🟣 2026-11-12 · [kalmia#311](https://github.com/lentago/kalmia/pull/311) — pub: allow a pursue action on the signal sink
- 🟣 2026-11-12 · [uvularia-site-template#21](https://github.com/lentago/uvularia-site-template/pull/21) — Sync from lentago/uvularia@59619c4
- 🟣 2026-11-12 · [drosera#323](https://github.com/lentago/drosera/pull/323) — Drop per-guest virtual interface series in the host Alloy node trim
- 🟣 2026-11-12 · [site-icecreamtofightwith-com#224](https://github.com/lentago/site-icecreamtofightwith-com/pull/224) — Bump nginx from `4c41e2d` to `165ddde`
- 🟣 2026-11-12 · [site-icecreamtofightwith-com#222](https://github.com/lentago/site-icecreamtofightwith-com/pull/222) — Bump follow-redirects from 1.16.1 to 1.16.2
- 🟣 2026-11-12 · [site-icecreamtofightwith-com#221](https://github.com/lentago/site-icecreamtofightwith-com/pull/221) — Bump sharp from 0.35.4 to 0.35.5
- 🟣 2026-11-12 · [site-icecreamtofightwith-com#220](https://github.com/lentago/site-icecreamtofightwith-com/pull/220) — Bump undici from 7.30.0 to 7.30.1
- 🟣 2026-11-12 · [site-lentago-dev#125](https://github.com/lentago/site-lentago-dev/pull/125) — chore(deps): Bump nginx from `4c41e2d` to `165ddde`
- 🟣 2026-11-12 · [monarda#41](https://github.com/lentago/monarda/pull/41) — build(deps): bump vite from 6.4.3 to 6.4.5
- 🟣 2026-11-12 · [site-icecreamtofightwith-com#213](https://github.com/lentago/site-icecreamtofightwith-com/pull/213) — Bump the astro-stack group across 1 directory with 2 updates
- 🟣 2026-11-12 · [site-lentago-dev#119](https://github.com/lentago/site-lentago-dev/pull/119) — chore(deps): Bump the astro-stack group across 1 directory with 2 updates
- 🟣 2026-11-12 · [uvularia#113](https://github.com/lentago/uvularia/pull/113) — build(deps-dev): bump the site-routine group across 1 directory with 2 updates
- 🟣 2026-11-12 · [site-pondviewlane-com#98](https://github.com/lentago/site-pondviewlane-com/pull/98) — Bump the astro-stack group across 1 directory with 2 updates
- 🟣 2026-11-12 · [monarda#40](https://github.com/lentago/monarda/pull/40) — build(deps): bump undici
- 🟣 2026-11-12 · [site-icecreamtofightwith-com#225](https://github.com/lentago/site-icecreamtofightwith-com/pull/225) — Bump the actions-routine group across 1 directory with 5 updates
- 🟣 2026-11-12 · [site-lentago-dev#126](https://github.com/lentago/site-lentago-dev/pull/126) — chore(deps): Bump the actions-routine group across 1 directory with 4 updates
- 🟣 2026-11-12 · [uvularia#143](https://github.com/lentago/uvularia/pull/143) — build(deps): bump the actions-routine group with 3 updates
- 🟣 2026-11-12 · [site-pondviewlane-com#107](https://github.com/lentago/site-pondviewlane-com/pull/107) — Bump the actions-routine group across 1 directory with 3 updates
- 🟣 2026-11-12 · [mitchella#35](https://github.com/lentago/mitchella/pull/35) — Bump the actions-routine group across 1 directory with 2 updates
- 🟣 2026-11-12 · [repo-template#35](https://github.com/lentago/repo-template/pull/35) — build(deps): bump the actions-routine group across 1 directory with 2 updates
- 🟣 2026-11-12 · [kalmia#295](https://github.com/lentago/kalmia/pull/295) — build(deps): bump the actions-routine group across 1 directory with 4 updates
- 🟣 2026-11-12 · [claytonia#234](https://github.com/lentago/claytonia/pull/234) — chore(deps): bump the actions-routine group across 1 directory with 4 updates
- 🟣 2026-11-12 · [solidago#284](https://github.com/lentago/solidago/pull/284) — build(deps): bump lentago/shared-workflows/.github/workflows/claude-review.yml from 1.5.0 to 1.6.0 in the actions-routine group
- 🟣 2026-11-12 · [betula#158](https://github.com/lentago/betula/pull/158) — chore(deps): bump the actions-routine group across 1 directory with 4 updates
- 🟣 2026-11-12 · [asclepias#32](https://github.com/lentago/asclepias/pull/32) — build(deps): bump the actions-routine group across 1 directory with 2 updates
- 🟣 2026-11-12 · [brasenia#149](https://github.com/lentago/brasenia/pull/149) — build(deps): bump the actions-routine group across 1 directory with 4 updates
- 🟣 2026-11-12 · [osmunda#28](https://github.com/lentago/osmunda/pull/28) — build(deps): Bump the actions-routine group across 1 directory with 3 updates
- 🟣 2026-11-12 · [drosera#322](https://github.com/lentago/drosera/pull/322) — chore(deps): Bump the actions-routine group across 1 directory with 4 updates
- 🟣 2026-11-12 · [epigaea#578](https://github.com/lentago/epigaea/pull/578) — build(deps): bump the actions-routine group across 1 directory with 3 updates
- 🟣 2026-11-09 · [.github#339](https://github.com/lentago/.github/pull/339) — Weekly fleet reports refresh — 2026-11-09
- 🟢 2026-11-09 · [.github#338](https://github.com/lentago/.github/issues/338) — Claude OAuth token revoked 2026-11-09: PR reviewer and bullpen Claude runtime down
- 🟢 2026-11-09 · [kalmia#307](https://github.com/lentago/kalmia/issues/307) — ubuntu_laptop: codify GNOME Shell extensions (Dash to Panel)
- 🟣 2026-11-09 · [kalmia#308](https://github.com/lentago/kalmia/pull/308) — ubuntu_laptop: codify GNOME Shell extensions (Dash to Panel)
- 🟢 2026-11-08 · [kalmia#305](https://github.com/lentago/kalmia/issues/305) — minecraft-lan: builds far from a player are invisible (client-side chunk generation)
- 🟣 2026-11-08 · [kalmia#306](https://github.com/lentago/kalmia/pull/306) — minecraft-lan: send real chunks to the clients' render distance
- 🟢 2026-11-08 · [kalmia#299](https://github.com/lentago/kalmia/issues/299) — minecraft-lan: joining fails (InitialConnection-145) on NetherNet
- 🟣 2026-11-08 · [kalmia#303](https://github.com/lentago/kalmia/pull/303) — minecraft-lan docs: clients join it as an added server
- 🟢 2026-11-08 · [kalmia#302](https://github.com/lentago/kalmia/issues/302) — minecraft-lan: #300's RakNet transport is unsupported by 1.26 clients
- 🟣 2026-11-08 · [kalmia#301](https://github.com/lentago/kalmia/pull/301) — minecraft-lan: back to NetherNet (1.26 clients don't use RakNet)
- 🟣 2026-11-08 · [kalmia#300](https://github.com/lentago/kalmia/pull/300) — minecraft-lan: switch the transport to RakNet
- 🟢 2026-11-08 · [kalmia#297](https://github.com/lentago/kalmia/issues/297) — LXC 125 minecraft-lan: Bedrock Dedicated Server for the LAN
- 🟣 2026-11-08 · [kalmia#298](https://github.com/lentago/kalmia/pull/298) — LXC 125 minecraft-lan: Bedrock Dedicated Server for the LAN
- 🟣 2026-11-08 · [kalmia#296](https://github.com/lentago/kalmia/pull/296) — minecraft_runner: install make
- 🟢 2026-11-08 · [kalmia#293](https://github.com/lentago/kalmia/issues/293) — LXC 124 minecraft-runner: self-hosted Actions runner for cpitzi/minecraft-builds
- 🟣 2026-11-08 · [kalmia#294](https://github.com/lentago/kalmia/pull/294) — LXC 124 minecraft-runner: self-hosted Actions runner for cpitzi/minecraft-builds
- 🟣 2026-11-05 · [brasenia#148](https://github.com/lentago/brasenia/pull/148) — Family week: wrap instead of cutting text, and fit the type to the band (ADR-0023)
- 🟣 2026-11-05 · [brasenia#147](https://github.com/lentago/brasenia/pull/147) — Family pane: wrap instead of cutting text, and fit the type to the band (ADR-0023)
- 🟢 2026-11-05 · [kalmia#291](https://github.com/lentago/kalmia/issues/291) — standing: detect the Director and EMs running outside tmux
- 🟣 2026-11-05 · [kalmia#292](https://github.com/lentago/kalmia/pull/292) — standing: detect the Director and EMs running outside tmux
- 🟢 2026-11-05 · [solidago#277](https://github.com/lentago/solidago/issues/277) — cost: app service to one task on ARM64, Fargate Spot for the site tasks, WAF to two rule groups
- 🟣 2026-11-05 · [solidago#283](https://github.com/lentago/solidago/pull/283) — cost: remove the temporary bridge services; README cost after #277 (#277, Spot 3/3)
- 🟣 2026-11-05 · [solidago#282](https://github.com/lentago/solidago/pull/282) — cost: lentago and pondview site services on Fargate Spot; ADR-0010 (#277, Spot 2/3)
- 🟢 2026-11-05 · [drosera#320](https://github.com/lentago/drosera/issues/320) — SLO fast-burn page fires on a short Fargate Spot interruption of lentago.dev / pondviewlane.com
- 🟣 2026-11-05 · [drosera#321](https://github.com/lentago/drosera/pull/321) — Tolerate a short single-task gap on the Spot-backed sites' SLO fast-burn page
- 🟣 2026-11-05 · [solidago#281](https://github.com/lentago/solidago/pull/281) — cost: Fargate capacity providers and temporary bridge services for the sites (#277, Spot 1/3)
- 🟣 2026-11-05 · [solidago#280](https://github.com/lentago/solidago/pull/280) — cost: app service floor to one task (#277)
- 🟣 2026-11-05 · [solidago#279](https://github.com/lentago/solidago/pull/279) — cost: WAF to two rules — Common Rule Set and the rate limit (#277)
- 🟢 2026-11-05 · [solidago#271](https://github.com/lentago/solidago/issues/271) — cost: one NAT gateway, Container Insights off, Single-AZ RDS, and a budget that matches the bill
- 🟣 2026-11-05 · [solidago#275](https://github.com/lentago/solidago/pull/275) — cost: raise the dev budget to $175 and update the README cost section (#271, 4/4)
- 🟢 2026-11-05 · [kalmia#288](https://github.com/lentago/kalmia/issues/288) — standing: EMs default to Sonnet 5.5 (supersedes judgment #3)
- 🟣 2026-11-05 · [kalmia#289](https://github.com/lentago/kalmia/pull/289) — standing: make Sonnet 5.5 the default EM model; print the effective model
- 🟣 2026-11-05 · [solidago#274](https://github.com/lentago/solidago/pull/274) — cost: run the dev database Single-AZ (#271, 3/4)
- 🟣 2026-11-05 · [solidago#273](https://github.com/lentago/solidago/pull/273) — cost: turn Container Insights off (#271, 2/4)
- 🟣 2026-11-05 · [solidago#272](https://github.com/lentago/solidago/pull/272) — cost: one NAT gateway for dev (#271, 1/4)
- 🟢 2026-11-05 · [claytonia#213](https://github.com/lentago/claytonia/issues/213) — docs/adr/README.md says every ADR was reconstructed on 2026-08-13
- 🟣 2026-11-05 · [claytonia#225](https://github.com/lentago/claytonia/pull/225) — docs(adr): scope reconstruction note in README to ADR-0001 through ADR-0008
- 🟣 2026-11-05 · [kalmia#287](https://github.com/lentago/kalmia/pull/287) — Resize xubuntu-ws (VM 102) to 16 GiB and 6 vCPU (#286, step 1)
- 🟢 2026-11-04 · [claytonia#212](https://github.com/lentago/claytonia/issues/212) — provision/README.md step 1 keeps a manual PVE pool step that Terraform now does
- 🟣 2026-11-04 · [claytonia#223](https://github.com/lentago/claytonia/pull/223) — docs: remove manual PVE pool step from provision/README.md (#212)
- 🟢 2026-11-04 · [claytonia#210](https://github.com/lentago/claytonia/issues/210) — docs/roadmap.md names the dashboard by its pre-rename title
- 🟣 2026-11-04 · [claytonia#224](https://github.com/lentago/claytonia/pull/224) — docs(roadmap): retitle fleet dashboard to Claytonia — Runner Fleet (#210)
- 🟢 2026-11-04 · [claytonia#209](https://github.com/lentago/claytonia/issues/209) — README § Metrics names the dashboard by its pre-rename title
- 🟣 2026-11-04 · [claytonia#221](https://github.com/lentago/claytonia/pull/221) — docs: retitle fleet dashboard in README § Metrics
- 🟢 2026-11-04 · [claytonia#227](https://github.com/lentago/claytonia/issues/227) — ADR-0008's status line lost its reconstruction tag when it was retired
- 🟣 2026-11-04 · [claytonia#232](https://github.com/lentago/claytonia/pull/232) — docs: restore ADR-0008 acceptance and reconstruction dates
- 🟢 2026-11-04 · [claytonia#218](https://github.com/lentago/claytonia/issues/218) — ADR-0004 says installation tokens inherit the full App grant, which ended with #176
- 🟣 2026-11-04 · [claytonia#231](https://github.com/lentago/claytonia/pull/231) — docs: correct ADR-0004 token permission scope
- 🟢 2026-11-04 · [claytonia#217](https://github.com/lentago/claytonia/issues/217) — ADR-0010 states that jobs run with sudo, which ended with #177
- 🟣 2026-11-04 · [claytonia#230](https://github.com/lentago/claytonia/pull/230) — docs: correct historical sudo access in ADR-0010
- 🟢 2026-11-04 · [claytonia#216](https://github.com/lentago/claytonia/issues/216) — ADR-0009 gives the pre-#186 .meta format for an armed auto-merge
- 🟣 2026-11-04 · [claytonia#229](https://github.com/lentago/claytonia/pull/229) — docs: update ADR-0009 armed auto-merge metadata
- 🟢 2026-11-04 · [claytonia#215](https://github.com/lentago/claytonia/issues/215) — test/fixtures/runtimes/README.md: two capture notes that the adapters have since settled
- 🟣 2026-11-04 · [claytonia#228](https://github.com/lentago/claytonia/pull/228) — docs: refresh runtime capture notes
- 🟢 2026-11-04 · [claytonia#211](https://github.com/lentago/claytonia/issues/211) — test/README.md says the queue-tests workflow ships under test/ci/
- 🟣 2026-11-04 · [claytonia#226](https://github.com/lentago/claytonia/pull/226) — docs(test): update queue-tests workflow location
- 🟢 2026-11-04 · [.github#334](https://github.com/lentago/.github/issues/334) — ADR-0014: the Director may submit the runner-App approval
- 🟣 2026-11-04 · [shared-workflows#107](https://github.com/lentago/shared-workflows/pull/107) — PR-workflow: the Director may submit the runner-App approval
- 🟣 2026-11-04 · [.github#336](https://github.com/lentago/.github/pull/336) — ADR-0014 amendment: the Director may submit the runner-App approval
- 🟢 2026-11-04 · [claytonia#171](https://github.com/lentago/claytonia/issues/171) — rt-codex: Codex CLI adapter
- 🟢 2026-11-04 · [claytonia#170](https://github.com/lentago/claytonia/issues/170) — rt-gemini: Gemini CLI adapter
- 🟢 2026-11-04 · [shared-workflows#105](https://github.com/lentago/shared-workflows/issues/105) — Live-state table: betula now manages the Axiom consumer tokens (betula#119)
- 🟣 2026-11-04 · [shared-workflows#106](https://github.com/lentago/shared-workflows/pull/106) — Live-state table: betula now manages the Axiom consumer tokens
- 🟣 2026-11-04 · [claytonia#220](https://github.com/lentago/claytonia/pull/220) — rt-codex: hand the key to Codex as CODEX_API_KEY, the name exec reads
- 🟣 2026-11-04 · [betula#157](https://github.com/lentago/betula/pull/157) — Describe terraform/'s Axiom tokens and the rotation guard in CLAUDE.md (#119 follow-up)
- 🟣 2026-11-04 · [claytonia#214](https://github.com/lentago/claytonia/pull/214) — rt-gemini: keep the GitHub credential helper through Gemini's git overrides
- 🟢 2026-11-04 · [betula#119](https://github.com/lentago/betula/issues/119) — Terraform the Axiom tokens (exact import + rotation handoff)
- 🟣 2026-11-04 · [claytonia#219](https://github.com/lentago/claytonia/pull/219) — rt-codex: create Codex's home when a worker has none
- 🟢 2026-11-04 · [mitchella#1](https://github.com/lentago/mitchella/issues/1) — Exercise the real API path end to end
- 🟣 2026-11-04 · [mitchella#34](https://github.com/lentago/mitchella/pull/34) — Exercise the real API path end to end
- 🟢 2026-11-04 · [drosera#313](https://github.com/lentago/drosera/issues/313) — Read the Solidago Axiom datasource token from betula's state (betula#119)
- 🟣 2026-11-04 · [drosera#318](https://github.com/lentago/drosera/pull/318) — Take the Solidago Axiom token from betula's state only; drop the variable and the repo secret (#313)
- 🟣 2026-11-04 · [betula#156](https://github.com/lentago/betula/pull/156) — Record what the bootstrap Axiom token needs (#119 step 4)
- 🟣 2026-11-04 · [betula#155](https://github.com/lentago/betula/pull/155) — Narrow cjp-solidago-alb-query to the ALB dataset as a planned rotation (#119 step 3)
- 🟢 2026-11-04 · [.github#332](https://github.com/lentago/.github/issues/332) — Scoped label for betula's token rotation guard override (betula#119)
- 🟣 2026-11-04 · [.github#333](https://github.com/lentago/.github/pull/333) — Scoped label for betula's token rotation guard override (betula#119)
- 🟣 2026-11-04 · [drosera#317](https://github.com/lentago/drosera/pull/317) — Read the Solidago Axiom token from betula's state, falling back to the repo secret (#313, first half)
- 🟣 2026-11-04 · [drosera#316](https://github.com/lentago/drosera/pull/316) — Lift the #169 hold on runner-transcript.alloy: all five workers sync from /opt/drosera
- 🟢 2026-11-04 · [solidago#268](https://github.com/lentago/solidago/issues/268) — iam: let drosera's Terraform role read betula's state key (betula#119)
- 🟣 2026-11-04 · [solidago#270](https://github.com/lentago/solidago/pull/270) — iam: let drosera's Terraform role read betula's state key (betula#119)
- 🟢 2026-11-04 · [drosera#314](https://github.com/lentago/drosera/issues/314) — Stat and bar-gauge splits of a Loki instant query reduce to one value (Runner Fleet runtime split, uvularia demand loop)
- 🟣 2026-11-04 · [drosera#315](https://github.com/lentago/drosera/pull/315) — Show stat and bar-gauge splits of Loki instant queries as one value per row (#314)
- 🟢 2026-11-04 · [drosera#303](https://github.com/lentago/drosera/issues/303) — Claytonia — Runner Fleet: split jobs, failures, duration and cost by runtime, with an unknown cost state
- 🟣 2026-11-04 · [drosera#312](https://github.com/lentago/drosera/pull/312) — Runner Fleet: name stat values, drop the range zero fill, keep the Unpriced column (#303 follow-up)
- 🟣 2026-11-04 · [betula#154](https://github.com/lentago/betula/pull/154) — Export the Axiom token values for consumers to read from betula's state (#119 step 2)
- 🟣 2026-11-04 · [betula#153](https://github.com/lentago/betula/pull/153) — Terraform the Axiom tokens: exact import of the three consumer tokens (#119 step 1)
- 🟣 2026-11-04 · [drosera#310](https://github.com/lentago/drosera/pull/310) — Claytonia — Runner Fleet: split jobs, failures, duration and cost by runtime, with an unknown cost state
- 🟢 2026-11-04 · [brasenia#137](https://github.com/lentago/brasenia/issues/137) — PRs pane: checks, auto-merge and review state on open PRs (needs the ADR-0021 token)
- 🟣 2026-11-04 · [brasenia#146](https://github.com/lentago/brasenia/pull/146) — PRs pane: checks, auto-merge and review state on open PRs (needs the ADR-0021 token)
- 🟢 2026-11-04 · [uvularia#112](https://github.com/lentago/uvularia/issues/112) — Upgrade path: how a repository created from a template receives later template changes
- 🟢 2026-11-04 · [uvularia-demo-site#9](https://github.com/lentago/uvularia-demo-site/issues/9) — Template update waiting
- 🟣 2026-11-04 · [uvularia-demo-site#10](https://github.com/lentago/uvularia-demo-site/pull/10) — Template update: lentago/uvularia-site-template@f72f21f
- 🟢 2026-11-04 · [uvularia-demo-ask-rules#18](https://github.com/lentago/uvularia-demo-ask-rules/issues/18) — Template update waiting
- 🟣 2026-11-04 · [uvularia-demo-ask-rules#19](https://github.com/lentago/uvularia-demo-ask-rules/pull/19) — Template update: lentago/uvularia-rules-template@a4ac573
- 🟢 2026-11-04 · [uvularia-demo-records#24](https://github.com/lentago/uvularia-demo-records/issues/24) — Template update waiting
- 🟣 2026-11-04 · [uvularia-demo-records#25](https://github.com/lentago/uvularia-demo-records/pull/25) — Template update: lentago/uvularia-records-template@0d38258
- 🟣 2026-11-04 · [epigaea#577](https://github.com/lentago/epigaea/pull/577) — feat(signage): one shared stylesheet, copied into every piece and checked in CI
- 🟢 2026-11-04 · [kalmia#280](https://github.com/lentago/kalmia/issues/280) — pub: seed a public-repo read-only GitHub token for brasenia-prs and brasenia-focus (ADR-0021)
- 🟣 2026-11-04 · [kalmia#285](https://github.com/lentago/kalmia/pull/285) — docs(pub): record the first GitHub token seed in the rotation record
- 🟣 2026-11-04 · [epigaea#575](https://github.com/lentago/epigaea/pull/575) — feat(signage): add the label type, a label-maker strip and a sheet label, with the Tap Dial's label
- 🟣 2026-11-04 · [epigaea#571](https://github.com/lentago/epigaea/pull/571) — feat(signage): a QR code on every card and sheet that opens its own live page
- 🟣 2026-11-04 · [claytonia#208](https://github.com/lentago/claytonia/pull/208) — docs: the worker-runtime interface, as shipped for claude, gemini and codex (#47)
- 🟢 2026-11-04 · [claytonia#206](https://github.com/lentago/claytonia/issues/206) — shellcheck.yml: lint the runtime adapters (bin/rt-*)
- 🟣 2026-11-04 · [claytonia#203](https://github.com/lentago/claytonia/pull/203) — rt-codex: Codex CLI adapter (#171)
- 🟣 2026-11-04 · [epigaea#574](https://github.com/lentago/epigaea/pull/574) — feat(signage): render every piece to PDF in CI and publish it beside the HTML
- 🟣 2026-11-04 · [kalmia#284](https://github.com/lentago/kalmia/pull/284) — pub: load a shared GitHub token into brasenia-prs and brasenia-focus (ADR-0021)
- 🟣 2026-11-04 · [epigaea#576](https://github.com/lentago/epigaea/pull/576) — fix(gitops): treat scripts/*.py as a no-op instead of a full Core restart
- 🟢 2026-11-04 · [brasenia#51](https://github.com/lentago/brasenia/issues/51) — Pane bus: a producer's author check isn't atomic with its write, so a claim made in between gets overwritten
- 🟣 2026-11-04 · [brasenia#143](https://github.com/lentago/brasenia/pull/143) — Pane bus: make the author check atomic with the write (a new pane is renamed in whole; ADR-0022)
- 🟢 2026-11-04 · [brasenia#140](https://github.com/lentago/brasenia/issues/140) — Office Roku: nothing brings the brasenia channel back after a reboot or an exit
- 🟣 2026-11-04 · [epigaea#573](https://github.com/lentago/epigaea/pull/573) — feat(signage): an index page listing every piece by room
- 🟣 2026-11-04 · [kalmia#283](https://github.com/lentago/kalmia/pull/283) — Downloads, part 2: rpm_key fingerprints, fzf pinned to a tag, and the AWS CLI's PGP signature
- 🟢 2026-11-04 · [drosera#301](https://github.com/lentago/drosera/issues/301) — uvularia-pipeline: count unsourced Ask turns in the demand panel
- 🟣 2026-11-04 · [drosera#311](https://github.com/lentago/drosera/pull/311) — uvularia-pipeline: count unsourced Ask turns in the demand panel
- 🟣 2026-11-04 · [epigaea#572](https://github.com/lentago/epigaea/pull/572) — feat(signage): check signage meta tags against the files they name
- 🟢 2026-11-04 · [monarda#42](https://github.com/lentago/monarda/issues/42) — Document how a copy takes template updates
- 🟣 2026-11-04 · [monarda#44](https://github.com/lentago/monarda/pull/44) — Document how a copy takes template updates: adopt uvularia's update door
- 🟣 2026-11-04 · [epigaea#570](https://github.com/lentago/epigaea/pull/570) — feat(signage): add the sheet type with the hallway meeting-light placard; move cards under signage/
- 🟢 2026-11-04 · [kalmia#228](https://github.com/lentago/kalmia/issues/228) — forge: the egress check passes on DNS alone
- 🟣 2026-11-04 · [kalmia#282](https://github.com/lentago/kalmia/pull/282) — forge: the egress check passes on DNS alone
- 🟢 2026-11-04 · [brasenia#43](https://github.com/lentago/brasenia/issues/43) — README intro still calls the pane bus and compositor "the roadmap"; ADR-0008 says they run
- 🟣 2026-11-04 · [brasenia#141](https://github.com/lentago/brasenia/pull/141) — README intro: the pane bus and compositor run, they are not the roadmap
- 🟣 2026-11-04 · [uvularia-records-template#21](https://github.com/lentago/uvularia-records-template/pull/21) — Sync from lentago/uvularia@bf5b5b7
- 🟢 2026-11-04 · [lupinus#33](https://github.com/lentago/lupinus/issues/33) — Epic: adoption guide — Phase 2 (receipts for the near-Kits, and the template reconciled)
- 🟢 2026-11-04 · [lupinus#9](https://github.com/lentago/lupinus/issues/9) — Reconcile the single-file ADOPTION.md template with the INTAKE/DRY-RUN split the exemplar uses
- 🟣 2026-11-04 · [lupinus#43](https://github.com/lentago/lupinus/pull/43) — Reconcile the single-file ADOPTION.md template with the INTAKE/DRY-RUN split the exemplar uses
- 🟢 2026-11-04 · [shared-workflows#102](https://github.com/lentago/shared-workflows/issues/102) — Rename discipline: record claytonia#65 (on-host bullpen names) as paid
- 🟣 2026-11-04 · [shared-workflows#103](https://github.com/lentago/shared-workflows/pull/103) — Rename discipline: record claytonia#65 (on-host bullpen names) as paid
- 🟢 2026-11-04 · [uvularia#98](https://github.com/lentago/uvularia/issues/98) — Intake hint says "under library/" but validate resolves source.file from the repo root; first record fails the PR
- 🟣 2026-11-04 · [uvularia#138](https://github.com/lentago/uvularia/pull/138) — Intake hint and validator: source.file is a path from the repository root, library/ included
- 🟢 2026-11-04 · [claytonia#205](https://github.com/lentago/claytonia/issues/205) — rt-gemini: a root-owned Gemini system settings file, so a checkout cannot lift the turn cap or re-enable usage statistics
- 🟣 2026-11-04 · [claytonia#207](https://github.com/lentago/claytonia/pull/207) — Gemini system settings owned by root, and a checkout cannot lift a job's turn cap (#205)
- 🟢 2026-11-04 · [shared-workflows#90](https://github.com/lentago/shared-workflows/issues/90) — PR-workflow text: arm the checked head; a runner-App PR needs a human approval (.github ADR-0014)
- 🟣 2026-11-04 · [shared-workflows#91](https://github.com/lentago/shared-workflows/pull/91) — PR-workflow text: arm the checked head; a runner-App PR needs a human approval (.github ADR-0014)
- 🟢 2026-11-04 · [brasenia#136](https://github.com/lentago/brasenia/issues/136) — ADR-0021: a public-repo read-only GitHub token on pub for the PRs pane
- 🟣 2026-11-04 · [brasenia#138](https://github.com/lentago/brasenia/pull/138) — ADR-0021: a public-read-only GitHub token on pub for the PRs and focus producers
- 🟣 2026-11-04 · [epigaea#569](https://github.com/lentago/epigaea/pull/569) — docs(roku): name the relaunch automation by its live entity id
- 🟢 2026-11-04 · [lupinus#39](https://github.com/lentago/lupinus/issues/39) — Cite monarda's rung-2 receipt in the tiers.md monarda row
- 🟣 2026-11-04 · [lupinus#41](https://github.com/lentago/lupinus/pull/41) — Cite monarda's rung-2 receipt in the tiers.md monarda row
- 🟢 2026-11-04 · [monarda#39](https://github.com/lentago/monarda/issues/39) — Rung-2 drill: switch the rung-1 drill site to rung 2, time it, and record its receipt
- 🟣 2026-11-04 · [monarda#43](https://github.com/lentago/monarda/pull/43) — Rung-2 drill: switch the rung-1 drill site to rung 2, time it, and record its receipt
- 🟣 2026-11-04 · [claytonia#204](https://github.com/lentago/claytonia/pull/204) — rt-gemini: Gemini CLI adapter (#170)
- 🟣 2026-11-04 · [epigaea#568](https://github.com/lentago/epigaea/pull/568) — feat(roku): relaunch the brasenia channel when the office Roku sits on its home screen
- 🟢 2026-11-04 · [claytonia#65](https://github.com/lentago/claytonia/issues/65) — Complete the bullpen → claytonia rename on-host
- 🟣 2026-11-04 · [claytonia#202](https://github.com/lentago/claytonia/pull/202) — Finish the on-host rename: prevent_destroy back on, rebuild runbook in the repo (#65 PR C)
- 🟢 2026-11-04 · [brasenia#99](https://github.com/lentago/brasenia/issues/99) — Roku: on a switch, show the new pane's still image until the stream catches up
- 🟣 2026-11-04 · [claytonia#201](https://github.com/lentago/claytonia/pull/201) — Source the Claude token in rt-claude only (#170 prerequisite)
- 🟣 2026-11-04 · [uvularia-demo-site#8](https://github.com/lentago/uvularia-demo-site/pull/8) — Install the template update door (lentago/uvularia ADR-0003)
- 🟣 2026-11-04 · [uvularia-demo-ask-rules#17](https://github.com/lentago/uvularia-demo-ask-rules/pull/17) — Install the template update door (lentago/uvularia ADR-0003)
- 🟣 2026-11-04 · [uvularia-demo-records#23](https://github.com/lentago/uvularia-demo-records/pull/23) — Install the template update door (lentago/uvularia ADR-0003)
- 🟣 2026-11-04 · [uvularia-rules-template#13](https://github.com/lentago/uvularia-rules-template/pull/13) — Sync from lentago/uvularia@5189e45
- 🟣 2026-11-04 · [uvularia-site-template#20](https://github.com/lentago/uvularia-site-template/pull/20) — Sync from lentago/uvularia@5189e45
- 🟣 2026-11-04 · [uvularia-records-template#20](https://github.com/lentago/uvularia-records-template/pull/20) — Sync from lentago/uvularia@5189e45
- 🟣 2026-11-04 · [uvularia#137](https://github.com/lentago/uvularia/pull/137) — Update door: fail closed on a bad base, an uncommitted file in the way, or an unreadable branch list; recover a half-finished run
- 🟣 2026-11-04 · [claytonia#200](https://github.com/lentago/claytonia/pull/200) — terraform: rebuild claude-runner (110) from runner image v3 (#65 R5)
- 🟢 2026-11-04 · [.github#234](https://github.com/lentago/.github/issues/234) — Enable Dependabot security updates fleet-wide (codified in terraform)
- 🟣 2026-11-04 · [.github#330](https://github.com/lentago/.github/pull/330) — Enable Dependabot security updates fleet-wide (codified in terraform)
- 🟣 2026-11-04 · [uvularia-records-template#19](https://github.com/lentago/uvularia-records-template/pull/19) — Sync from lentago/uvularia@7d6baef
- 🟣 2026-11-04 · [uvularia-site-template#19](https://github.com/lentago/uvularia-site-template/pull/19) — Sync from lentago/uvularia@7d6baef
- 🟣 2026-11-04 · [uvularia-rules-template#12](https://github.com/lentago/uvularia-rules-template/pull/12) — Sync from lentago/uvularia@7d6baef
- 🟣 2026-11-04 · [uvularia#136](https://github.com/lentago/uvularia/pull/136) — Template upgrade path: an update door that opens a pull request in the client's repository (ADR-0003)
- 🟣 2026-11-04 · [claytonia#199](https://github.com/lentago/claytonia/pull/199) — terraform: rebuild claude-runner-2 (111) from runner image v3 (#65 R4)
- 🟢 2026-11-04 · [.github#327](https://github.com/lentago/.github/issues/327) — Weekly fleet-reports refresh fails: cloc's per-file timeout writes a notice after its JSON
- 🟣 2026-11-04 · [.github#328](https://github.com/lentago/.github/pull/328) — Weekly fleet-reports refresh fails: run cloc with --timeout 0 in the census
- 🟢 2026-11-04 · [.github#237](https://github.com/lentago/.github/issues/237) — Retire DeepWiki across the fleet
- 🟣 2026-11-03 · [claytonia#198](https://github.com/lentago/claytonia/pull/198) — terraform: rebuild claude-runner-3 (112) from runner image v3 (#65 R3)
- 🟣 2026-11-03 · [claytonia#197](https://github.com/lentago/claytonia/pull/197) — terraform: rebuild claude-runner-4 (116) from runner image v3 (#65 R2)
- 🟢 2026-11-02 · [kalmia#278](https://github.com/lentago/kalmia/issues/278) — pub: run brasenia's PRs producer (brasenia-prs.service)
- 🟣 2026-11-02 · [kalmia#279](https://github.com/lentago/kalmia/pull/279) — pub: run brasenia's PRs producer (brasenia-prs.service)
- 🟢 2026-11-02 · [brasenia#134](https://github.com/lentago/brasenia/issues/134) — PRs pane: a running list of the fleet's pull requests and their merge status
- 🟣 2026-11-02 · [brasenia#135](https://github.com/lentago/brasenia/pull/135) — PRs pane: a running list of the fleet's pull requests and their merge status
- 🟢 2026-11-02 · [kalmia#275](https://github.com/lentago/kalmia/issues/275) — standing and director: start every EM and the Director with Remote Control enabled
- 🟣 2026-11-02 · [kalmia#276](https://github.com/lentago/kalmia/pull/276) — standing, director: start sessions with Remote Control enabled
- 🟢 2026-11-02 · [claytonia#178](https://github.com/lentago/claytonia/issues/178) — cr-automerge: pin the reviewed head commit and re-check after later pushes (ADR-0014)
- 🟣 2026-11-02 · [claytonia#195](https://github.com/lentago/claytonia/pull/195) — terraform: rebuild claude-runner-5 (117) from runner image v3 (#65 R1)
- 🟣 2026-11-02 · [claytonia#194](https://github.com/lentago/claytonia/pull/194) — terraform: cut new workers from runner image v3 (part of #65)
- 🟣 2026-11-02 · [.github#326](https://github.com/lentago/.github/pull/326) — Require agent-pr-verdict from the gate App on shared-workflows; each required check's source App is set per check (#319)
- 🟢 2026-11-02 · [.github#289](https://github.com/lentago/.github/issues/289) — Require the agent-pr-gate context on every operating repo (claytonia#117 option A)
- 🟣 2026-11-02 · [.github#325](https://github.com/lentago/.github/pull/325) — Require agent-pr-gate on the kits, lupinus and monarda (#289)
- 🟢 2026-11-02 · [shared-workflows#99](https://github.com/lentago/shared-workflows/issues/99) — Run the ci/ unit tests in CI (nothing runs ci/test_*.py today)
- 🟣 2026-11-02 · [shared-workflows#100](https://github.com/lentago/shared-workflows/pull/100) — Run the ci/ unit tests in CI (nothing runs ci/test_*.py today)
- 🟢 2026-11-02 · [monarda#19](https://github.com/lentago/monarda/issues/19) — First run is red: deploy-pages triggers on the template's initial commit before Pages is enabled
- 🟣 2026-11-02 · [monarda#34](https://github.com/lentago/monarda/pull/34) — docs: explain the expected first deploy-pages run
- 🟣 2026-11-02 · [.github#324](https://github.com/lentago/.github/pull/324) — agent-pr-gate: set the gate App ID by hand beside the key, not by Terraform (#319)
- 🟢 2026-11-02 · [shared-workflows#97](https://github.com/lentago/shared-workflows/issues/97) — agent-pr-gate, part 2: a verdict check posted by a dedicated GitHub App and required by its integration ID
- 🟣 2026-11-02 · [shared-workflows#98](https://github.com/lentago/shared-workflows/pull/98) — agent-pr-gate, part 2: a verdict check posted by a dedicated GitHub App and required by its integration ID
- 🟢 2026-11-02 · [monarda#37](https://github.com/lentago/monarda/issues/37) — agent-pr-gate: check the script out from the base branch, not base.sha
- 🟣 2026-11-02 · [monarda#38](https://github.com/lentago/monarda/pull/38) — fix(agent-pr-gate): check the script out from base.ref, not base.sha
- 🟢 2026-11-02 · [lupinus#37](https://github.com/lentago/lupinus/issues/37) — agent-pr-gate: check the script out from the base branch, not base.sha
- 🟣 2026-11-02 · [lupinus#38](https://github.com/lentago/lupinus/pull/38) — ci(agent-pr-gate): check the script out from base.ref, not base.sha
- 🟣 2026-11-02 · [.github#323](https://github.com/lentago/.github/pull/323) — agent-pr-gate environment on shared-workflows: main only, no admin bypass, with the gate App ID (#319)
- 🟢 2026-11-02 · [monarda#35](https://github.com/lentago/monarda/issues/35) — Vendor the agent-pr-gate: a local workflow plus ci/agent_pr_gate.py, no cross-org caller (lentago/.github#289)
- 🟣 2026-11-02 · [monarda#36](https://github.com/lentago/monarda/pull/36) — ci: vendor the agent-pr-gate (shared-workflows v1.6.0)
- 🟢 2026-11-02 · [lupinus#35](https://github.com/lentago/lupinus/issues/35) — Vendor the agent-pr-gate: a local workflow plus ci/agent_pr_gate.py, no cross-org caller (lentago/.github#289)
- 🟣 2026-11-02 · [lupinus#36](https://github.com/lentago/lupinus/pull/36) — ci: vendor the agent-pr-gate from shared-workflows v1.6.0
- 🟣 2026-11-02 · [.github#322](https://github.com/lentago/.github/pull/322) — Require agent-pr-gate on the 17 repos whose callers report it (#289)
- 🟢 2026-11-02 · [kalmia#265](https://github.com/lentago/kalmia/issues/265) — standing: color each session by level and repo for at-a-glance switching
- 🟣 2026-11-02 · [kalmia#273](https://github.com/lentago/kalmia/pull/273) — standing: color each session by level and repo for at-a-glance switching
- 🟢 2026-11-02 · [solidago#265](https://github.com/lentago/solidago/issues/265) — ci: shared-workflows callers sit on three different tags, and the README says docs-check runs @main
- 🟣 2026-11-02 · [solidago#266](https://github.com/lentago/solidago/pull/266) — ci: move the responder, shellcheck and tf-lint callers to shared-workflows v1.6.0; README no longer says @main
- 🟣 2026-11-02 · [claytonia#193](https://github.com/lentago/claytonia/pull/193) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 🟣 2026-11-02 · [site-pondviewlane-com#103](https://github.com/lentago/site-pondviewlane-com/pull/103) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 🟣 2026-11-02 · [site-icecreamtofightwith-com#215](https://github.com/lentago/site-icecreamtofightwith-com/pull/215) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 🟣 2026-11-02 · [uvularia#135](https://github.com/lentago/uvularia/pull/135) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 🟣 2026-11-02 · [solidago#264](https://github.com/lentago/solidago/pull/264) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 🟣 2026-11-02 · [site-lentago-dev#123](https://github.com/lentago/site-lentago-dev/pull/123) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 🟣 2026-11-02 · [repo-template#33](https://github.com/lentago/repo-template/pull/33) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 🟣 2026-11-02 · [osmunda#24](https://github.com/lentago/osmunda/pull/24) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 🟣 2026-11-02 · [mitchella#33](https://github.com/lentago/mitchella/pull/33) — Add the agent-pr-gate caller (lentago/.github#289)
- 🟣 2026-11-02 · [kalmia#271](https://github.com/lentago/kalmia/pull/271) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 🟣 2026-11-02 · [epigaea#566](https://github.com/lentago/epigaea/pull/566) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 🟣 2026-11-02 · [drosera#307](https://github.com/lentago/drosera/pull/307) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 🟣 2026-11-02 · [brasenia#132](https://github.com/lentago/brasenia/pull/132) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 🟣 2026-11-02 · [betula#150](https://github.com/lentago/betula/pull/150) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 🟣 2026-11-02 · [asclepias#29](https://github.com/lentago/asclepias/pull/29) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 🟢 2026-11-02 · [site-pondviewlane-com#101](https://github.com/lentago/site-pondviewlane-com/issues/101) — Bump site-deploy caller to shared-workflows@v1.5.1
- 🟣 2026-11-02 · [site-pondviewlane-com#102](https://github.com/lentago/site-pondviewlane-com/pull/102) — ci: bump site-deploy shared workflow to v1.5.1
- 🟢 2026-11-02 · [site-icecreamtofightwith-com#214](https://github.com/lentago/site-icecreamtofightwith-com/issues/214) — Bump site-deploy caller to shared-workflows@v1.5.1
- 🟣 2026-11-02 · [site-icecreamtofightwith-com#216](https://github.com/lentago/site-icecreamtofightwith-com/pull/216) — ci: bump site-deploy reusable workflow pin to v1.5.1
- 🟢 2026-11-02 · [kalmia#255](https://github.com/lentago/kalmia/issues/255) — forge: the claytonia runner image carries the Gemini and Codex CLIs (claytonia-runner-v3)
- 🟣 2026-11-02 · [.github#320](https://github.com/lentago/.github/pull/320) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 🟢 2026-11-02 · [site-lentago-dev#117](https://github.com/lentago/site-lentago-dev/issues/117) — Bump site-deploy caller to shared-workflows@v1.5.1
- 🟣 2026-11-02 · [site-lentago-dev#120](https://github.com/lentago/site-lentago-dev/pull/120) — Bump site-deploy caller to shared-workflows@v1.5.1
- 🟢 2026-11-02 · [kalmia#264](https://github.com/lentago/kalmia/issues/264) — forge: replace the runner image's blanket sudoers rule with claytonia#177's narrow entries
- 🟣 2026-11-02 · [kalmia#270](https://github.com/lentago/kalmia/pull/270) — forge: replace the runner image's blanket sudoers rule with claytonia#177's narrow entries
- 🟢 2026-11-02 · [claytonia#190](https://github.com/lentago/claytonia/issues/190) — gitops: a run that loses the lock reports success, and install.sh races its own first deploy
- 🟣 2026-11-02 · [claytonia#192](https://github.com/lentago/claytonia/pull/192) — gitops: a run that loses the lock waits instead of reporting success; install.sh deploys before enabling the timer
- 🟢 2026-11-02 · [claytonia#177](https://github.com/lentago/claytonia/issues/177) — Keep the App private key out of the agent's reach: root-owned token broker
- 🟣 2026-11-02 · [claytonia#191](https://github.com/lentago/claytonia/pull/191) — Keep the App private key out of the agent's reach: root-owned token broker
- 🟢 2026-11-02 · [solidago#260](https://github.com/lentago/solidago/issues/260) — budgets: the account budget ($100) sits below the ~$220 run rate, so it alerts every month; README cost figures are stale
- 🟣 2026-11-02 · [solidago#263](https://github.com/lentago/solidago/pull/263) — docs: correct the stated run rate to the observed $212–222/month; note the $100 budget is below it by choice
- 🟢 2026-11-02 · [kalmia#268](https://github.com/lentago/kalmia/issues/268) — forge: the claytonia layer races claytonia-gitops' own timer for its lock, so the forced deploy can exit 0 having deployed nothing (v3 attempt 2 failed)
- 🟣 2026-11-02 · [kalmia#269](https://github.com/lentago/kalmia/pull/269) — forge: the claytonia layer races claytonia-gitops' own timer for its lock, so the forced deploy can exit 0 having deployed nothing (v3 attempt 2 failed)
- 🟢 2026-11-02 · [solidago#262](https://github.com/lentago/solidago/issues/262) — guardduty: feature sub-settings force a replacement every plan, and RDS data-activity monitoring is on by default (+$6/month)
- 🟣 2026-11-02 · [solidago#259](https://github.com/lentago/solidago/pull/259) — guardduty: correct the header on the AI plans, stop a perpetual replace-diff, turn off RDS data-activity monitoring
- 🟢 2026-11-02 · [kalmia#266](https://github.com/lentago/kalmia/issues/266) — forge: build.sh feeds scripts to pct exec on stdin, so a command that reads stdin silently ends the substrate (v3 build failed)
- 🟣 2026-11-02 · [kalmia#267](https://github.com/lentago/kalmia/pull/267) — forge: build.sh feeds scripts to pct exec on stdin, so a command that reads stdin silently ends the substrate (v3 build failed)
- 🟣 2026-11-02 · [solidago#258](https://github.com/lentago/solidago/pull/258) — guardduty: enable the detector, email findings of severity 4+ to the alert topic, add a GuardDuty budget alarm (#243)
- 🟢 2026-11-02 · [solidago#245](https://github.com/lentago/solidago/issues/245) — waf logging and ECS deployment circuit breaker
- 🟣 2026-11-02 · [solidago#257](https://github.com/lentago/solidago/pull/257) — waf: log every request to a 30-day aws-waf-logs group, authorization and cookie redacted (#245, WAF-logging half)
- 🟢 2026-11-02 · [solidago#243](https://github.com/lentago/solidago/issues/243) — guardduty: enable the detector in Terraform (decision 2 on the epic)
- 🟣 2026-11-02 · [solidago#256](https://github.com/lentago/solidago/pull/256) — iam: let the apply role manage the GuardDuty detector and this stack's EventBridge rules (#243, step 1)
- 🟢 2026-11-02 · [claytonia#188](https://github.com/lentago/claytonia/issues/188) — cr-publish-share stamps every copy 'unknown': git refuses the root-owned gitops checkout
- 🟣 2026-11-02 · [claytonia#189](https://github.com/lentago/claytonia/pull/189) — cr-publish-share: read the stamp from the root-owned checkout
- 🟢 2026-11-02 · [claytonia#185](https://github.com/lentago/claytonia/issues/185) — Put the queue's NAS README under version control and publish it to the share from main
- 🟣 2026-11-02 · [claytonia#187](https://github.com/lentago/claytonia/pull/187) — Put the queue's NAS README under version control and publish it to the share from main
- 🟢 2026-11-02 · [shared-workflows#95](https://github.com/lentago/shared-workflows/issues/95) — docs-check: github.job_workflow_ref is empty, so callers run main's link resolver instead of the pinned tag's
- 🟣 2026-11-02 · [shared-workflows#96](https://github.com/lentago/shared-workflows/pull/96) — docs-check: run the resolver at the ref the caller pinned (github.job_workflow_ref is empty)
- 🟢 2026-11-02 · [shared-workflows#84](https://github.com/lentago/shared-workflows/issues/84) — agent-pr-gate: a required check that fails on runner-App PRs without a human approving review (claytonia#117 option A)
- 🟣 2026-11-02 · [shared-workflows#94](https://github.com/lentago/shared-workflows/pull/94) — agent-pr-gate: a required check that fails on runner-App PRs without a human approving review (claytonia#117 option A)
- 🟣 2026-11-02 · [claytonia#186](https://github.com/lentago/claytonia/pull/186) — cr-automerge: pin the reviewed head commit and re-check after later pushes
- 🟢 2026-11-02 · [claytonia#176](https://github.com/lentago/claytonia/issues/176) — gh-token: scope installation tokens to the job's repository and minimum permissions
- 🟣 2026-11-02 · [claytonia#184](https://github.com/lentago/claytonia/pull/184) — gh-token: scope installation tokens to the job's repository and minimum permissions
- 🟢 2026-11-02 · [claytonia#169](https://github.com/lentago/claytonia/issues/169) — Test stubs and bats for the runtime seam
- 🟣 2026-11-02 · [claytonia#183](https://github.com/lentago/claytonia/pull/183) — Test stubs and bats for the runtime seam
- 🟢 2026-11-02 · [claytonia#179](https://github.com/lentago/claytonia/issues/179) — run-job: two workers lack uuidgen, so ~45% of jobs record no session id and lose their transcript
- 🟣 2026-11-02 · [claytonia#182](https://github.com/lentago/claytonia/pull/182) — run-job: a session id is never empty, uuidgen or not
- 🟢 2026-11-02 · [claytonia#168](https://github.com/lentago/claytonia/issues/168) — Runtime key in the job spec, registry, runner.env and cr-submit, with runtime-scoped model precedence
- 🟣 2026-11-02 · [claytonia#180](https://github.com/lentago/claytonia/pull/180) — Runtime key in the job spec, registry, runner.env and cr-submit, with runtime-scoped model precedence
- 🟢 2026-11-02 · [shared-workflows#92](https://github.com/lentago/shared-workflows/issues/92) — site-deploy: fail the job when ECS rolls the deployment back (circuit breaker makes services-stable report green)
- 🟣 2026-11-02 · [shared-workflows#93](https://github.com/lentago/shared-workflows/pull/93) — site-deploy: fail the job when ECS rolls the deployment back (circuit breaker makes services-stable report green)
- 🟢 2026-11-02 · [solidago#246](https://github.com/lentago/solidago/issues/246) — logs: decide on a CMK for the CloudWatch log groups (default key today)
- 🟣 2026-11-02 · [solidago#254](https://github.com/lentago/solidago/pull/254) — logs: decide on a CMK for the CloudWatch log groups (default key, except the Ask log)
- 🟣 2026-11-02 · [solidago#253](https://github.com/lentago/solidago/pull/253) — ecs: deployment circuit breaker with rollback on every service (#245, circuit-breaker half)
- 🟢 2026-11-02 · [solidago#242](https://github.com/lentago/solidago/issues/242) — iam: scope the ECS task and execution roles' secret read to the one RDS secret in use
- 🟣 2026-11-02 · [solidago#249](https://github.com/lentago/solidago/pull/249) — iam: remove the shared ECS roles' database secret grants (no service uses the RDS secret)
- 🟢 2026-11-02 · [claytonia#167](https://github.com/lentago/claytonia/issues/167) — Extract the Claude invocation into bin/rt-claude with no behavior change
- 🟣 2026-11-02 · [claytonia#175](https://github.com/lentago/claytonia/pull/175) — Extract the Claude invocation into bin/rt-claude with no behavior change
- 🟢 2026-11-02 · [solidago#244](https://github.com/lentago/solidago/issues/244) — cloudtrail: metric filters and alarms for root use, no-MFA sign-in, IAM and trail changes, unauthorized calls
- 🟣 2026-11-02 · [solidago#252](https://github.com/lentago/solidago/pull/252) — cloudtrail: metric filters and alarms for root use, no-MFA sign-in, IAM and trail changes, unauthorized calls
- 🟢 2026-11-02 · [kalmia#259](https://github.com/lentago/kalmia/issues/259) — Downloads: checksums on every get_url and pinned releases instead of curl\|sh installers
- 🟣 2026-11-02 · [kalmia#263](https://github.com/lentago/kalmia/pull/263) — Downloads: checksums on every get_url and pinned releases instead of curl\|sh installers
- 🟢 2026-11-02 · [solidago#250](https://github.com/lentago/solidago/issues/250) — monitoring: alert topics' policies block CloudWatch alarms from publishing, so no alarm notifies
- 🟣 2026-11-02 · [solidago#251](https://github.com/lentago/solidago/pull/251) — monitoring: let CloudWatch alarms publish to the alert topics
- 🟢 2026-11-02 · [osmunda#20](https://github.com/lentago/osmunda/issues/20) — n8n: complete the pod securityContext (privilege escalation, capabilities, seccomp)
- 🟣 2026-11-02 · [osmunda#21](https://github.com/lentago/osmunda/pull/21) — fix(n8n): complete pod and container securityContext
- 🟢 2026-11-02 · [kalmia#260](https://github.com/lentago/kalmia/issues/260) — forge: the runner substrate installs uuid-runtime, so workers have uuidgen (claytonia#179)
- 🟣 2026-11-02 · [kalmia#261](https://github.com/lentago/kalmia/pull/261) — forge: the runner substrate installs uuid-runtime, so workers have uuidgen (claytonia#179)
- 🟣 2026-11-02 · [solidago#248](https://github.com/lentago/solidago/pull/248) — ask-lambda: harden the public Ask endpoint (durable cap, Turnstile, concurrency, timeout, alarms)
- 🟢 2026-11-02 · [site-lentago-dev#115](https://github.com/lentago/site-lentago-dev/issues/115) — CSP: enforce the policy; report-only with no report endpoint does nothing
- 🟣 2026-11-02 · [site-lentago-dev#116](https://github.com/lentago/site-lentago-dev/pull/116) — fix(nginx): enforce the Content-Security-Policy
- 🟢 2026-11-02 · [solidago#241](https://github.com/lentago/solidago/issues/241) — ask-lambda: harden the public Ask endpoint (shared cap, Turnstile, reserved concurrency, timeout, alarm)
- 🟣 2026-11-02 · [solidago#247](https://github.com/lentago/solidago/pull/247) — iam: let the apply role manage this stack's DynamoDB tables (#241 step 1 of 2)
- 🟣 2026-11-02 · [kalmia#257](https://github.com/lentago/kalmia/pull/257) — forge: the claytonia runner image carries the Gemini and Codex CLIs (claytonia-runner-v3)
- 🟢 2026-11-02 · [drosera#300](https://github.com/lentago/drosera/issues/300) — README: replace "humans own every merge" with the ADR-0014 wording
- 🟣 2026-11-02 · [drosera#302](https://github.com/lentago/drosera/pull/302) — docs(readme): replace merge-ownership sentence with ADR-0014 wording
- 🟢 2026-11-02 · [asclepias#26](https://github.com/lentago/asclepias/issues/26) — estate-atlas: replace "humans own every merge" with the ADR-0014 wording
- 🟣 2026-11-02 · [asclepias#27](https://github.com/lentago/asclepias/pull/27) — docs(estate-atlas): adopt ADR-0014 merge-promise wording
- 🟢 2026-11-02 · [lupinus#8](https://github.com/lentago/lupinus/issues/8) — Kit rows carry no receipt: mark them provisional or demote until a drill is recorded
- 🟣 2026-11-02 · [lupinus#34](https://github.com/lentago/lupinus/pull/34) — tiers: add Readiness column; mark unreceipted Kit/Platform rows provisional
- 🟢 2026-11-02 · [shared-workflows#88](https://github.com/lentago/shared-workflows/issues/88) — ADR-0005: 'immutable' is a convention until the tag ruleset lands; say so and reference it
- 🟣 2026-11-02 · [shared-workflows#89](https://github.com/lentago/shared-workflows/pull/89) — docs(adr): ADR-0005 addendum on tag immutability and SHA pinning
- 🟢 2026-11-02 · [uvularia#132](https://github.com/lentago/uvularia/issues/132) — README banner alt text still says "grounded Ask"
- 🟣 2026-11-02 · [uvularia#134](https://github.com/lentago/uvularia/pull/134) — Banner: source-linked Ask, regenerated from the brand output
- 🟢 2026-11-02 · [.github#310](https://github.com/lentago/.github/issues/310) — uvularia repo description and banner alt still say "grounded Ask"; align with the source-linked wording
- 🟣 2026-11-02 · [.github#315](https://github.com/lentago/.github/pull/315) — uvularia repo description and banner: source-linked Ask, not grounded
- 🟢 2026-11-02 · [.github#311](https://github.com/lentago/.github/issues/311) — Codify solidago's GitHub environments: terraform with a main-only branch policy, terraform-plan with no rules
- 🟣 2026-11-02 · [.github#314](https://github.com/lentago/.github/pull/314) — Codify solidago's GitHub environments: terraform with a main-only branch policy, terraform-plan with no rules
- 🟢 2026-11-02 · [solidago#156](https://github.com/lentago/solidago/issues/156) — Split plan/apply OIDC environments so the terraform environment can carry a branch policy
- 🟣 2026-11-02 · [solidago#227](https://github.com/lentago/solidago/pull/227) — ci(terraform): plan in the terraform-plan environment on the read-only role (#225 step 2 of 2)
- 🟢 2026-11-02 · [solidago#180](https://github.com/lentago/solidago/issues/180) — Hardening backlog from tf-lint's first trivy run (ECR immutability, CI-role least-privilege, SNS encryption)
- 🟢 2026-11-02 · [solidago#225](https://github.com/lentago/solidago/issues/225) — Split the Terraform CI role: read-only plan credentials on pull requests, write apply credentials on main (tf-lint AVD-AWS-0345)
- 🟣 2026-11-02 · [solidago#226](https://github.com/lentago/solidago/pull/226) — feat(iam): read-only Terraform plan role on the terraform-plan environment (#225 step 1 of 2)
- 🟢 2026-11-02 · [.github#306](https://github.com/lentago/.github/issues/306) — ADR: the merge promise, humans approve agent PRs, policy-owned merges for routines and session-armed PRs
- 🟣 2026-11-02 · [.github#309](https://github.com/lentago/.github/pull/309) — ADR-0014: the merge promise — humans approve agent PRs, policy-owned merges for routines and session-armed PRs
- 🟣 2026-11-02 · [uvularia#133](https://github.com/lentago/uvularia/pull/133) — README banner alt text: source-linked Ask, not grounded Ask
- 🟢 2026-11-02 · [solidago#230](https://github.com/lentago/solidago/issues/230) — ask-lambda: read the Anthropic key from SSM at runtime instead of a Terraform variable, then rotate it
- 🟣 2026-11-02 · [solidago#236](https://github.com/lentago/solidago/pull/236) — ask-lambda: read the Anthropic key from SSM at runtime instead of a Terraform variable
- 🟣 2026-11-02 · [uvularia-demo-ask-rules#16](https://github.com/lentago/uvularia-demo-ask-rules/pull/16) — Sync the 2026-11-01 review batch from lentago/uvularia@4b2226e
- 🟣 2026-11-02 · [uvularia-demo-site#7](https://github.com/lentago/uvularia-demo-site/pull/7) — Sync the 2026-11-01 review batch from lentago/uvularia@4b2226e
- 🟣 2026-11-02 · [uvularia-site-template#17](https://github.com/lentago/uvularia-site-template/pull/17) — Sync from lentago/uvularia@90aac48
- 🟣 2026-11-02 · [uvularia-site-template#18](https://github.com/lentago/uvularia-site-template/pull/18) — Sync from lentago/uvularia@99973ee
- 🟢 2026-11-02 · [uvularia#128](https://github.com/lentago/uvularia/issues/128) — Ask: README overstates the source rule; the question-log wiring test matches a commented line
- 🟣 2026-11-02 · [uvularia#131](https://github.com/lentago/uvularia/pull/131) — Ask: README states the source rule precisely; the question-log wiring test ignores commented lines
- 🟢 2026-11-02 · [uvularia#127](https://github.com/lentago/uvularia/issues/127) — Site home page counts lapsed standing rows as their colour
- 🟣 2026-11-02 · [uvularia#130](https://github.com/lentago/uvularia/pull/130) — Site home page: count lapsed standing rows as unknown
- 🟣 2026-11-02 · [uvularia-demo-records#21](https://github.com/lentago/uvularia-demo-records/pull/21) — Sync the 2026-11-01 review batch from lentago/uvularia@4b2226e
- 🟣 2026-11-02 · [uvularia-site-template#16](https://github.com/lentago/uvularia-site-template/pull/16) — Sync from lentago/uvularia@4b2226e
- 🟣 2026-11-02 · [uvularia-records-template#18](https://github.com/lentago/uvularia-records-template/pull/18) — Sync from lentago/uvularia@4b2226e
- 🟣 2026-11-02 · [uvularia-records-template#17](https://github.com/lentago/uvularia-records-template/pull/17) — Sync from lentago/uvularia@a08509d
- 🟣 2026-11-02 · [uvularia-rules-template#11](https://github.com/lentago/uvularia-rules-template/pull/11) — Sync from lentago/uvularia@4b2226e
- 🟢 2026-11-02 · [uvularia#117](https://github.com/lentago/uvularia/issues/117) — Ask function: require a valid source for an answered reply, call it source-linked, disclose question logging
- 🟣 2026-11-02 · [uvularia#122](https://github.com/lentago/uvularia/pull/122) — Ask: require a valid source for an answered reply; call it source-linked; disclose question logging
- 🟢 2026-11-02 · [uvularia#116](https://github.com/lentago/uvularia/issues/116) — Massachusetts pack: label proxy rules as operational reminders, add 2027 holidays, fail unknown on a missing holiday year
- 🟣 2026-11-02 · [uvularia#124](https://github.com/lentago/uvularia/pull/124) — Massachusetts pack: proxy labels, 2027 holidays, no-data on a missing holiday year, and a fixed-date rule kind
- 🟣 2026-11-02 · [uvularia-site-template#15](https://github.com/lentago/uvularia-site-template/pull/15) — Sync from lentago/uvularia@7ab8ddc
- 🟣 2026-11-02 · [uvularia-records-template#16](https://github.com/lentago/uvularia-records-template/pull/16) — Sync from lentago/uvularia@7ab8ddc
- 🟣 2026-11-02 · [uvularia-rules-template#10](https://github.com/lentago/uvularia-rules-template/pull/10) — Sync from lentago/uvularia@7ab8ddc
- 🟣 2026-11-02 · [uvularia-site-template#14](https://github.com/lentago/uvularia-site-template/pull/14) — Sync from lentago/uvularia@0390524
- 🟢 2026-11-02 · [uvularia#118](https://github.com/lentago/uvularia/issues/118) — Templates carry no license: add LICENSE to templates/records, templates/site and templates/ask-rules
- 🟣 2026-11-02 · [uvularia#119](https://github.com/lentago/uvularia/pull/119) — templates: add an MIT LICENSE to the three template subtrees
- 🟣 2026-11-02 · [uvularia-records-template#15](https://github.com/lentago/uvularia-records-template/pull/15) — Sync from lentago/uvularia@0390524
- 🟣 2026-11-02 · [uvularia-site-template#13](https://github.com/lentago/uvularia-site-template/pull/13) — Sync from lentago/uvularia@ee9fc33
- 🟣 2026-11-02 · [uvularia-records-template#14](https://github.com/lentago/uvularia-records-template/pull/14) — Sync from lentago/uvularia@ee9fc33
- 🟢 2026-11-02 · [uvularia#114](https://github.com/lentago/uvularia/issues/114) — Records template: say that issues, branches and attachments in the public repository are visible at once
- 🟣 2026-11-02 · [uvularia#120](https://github.com/lentago/uvularia/pull/120) — records template: say that issues, branches and attachments are public at once
- 🟢 2026-11-02 · [uvularia#115](https://github.com/lentago/uvularia/issues/115) — Board standing goes stale between publishes: re-evaluate on a schedule and show when it was evaluated
- 🟣 2026-11-02 · [uvularia#121](https://github.com/lentago/uvularia/pull/121) — Board standing: re-evaluate on a schedule and show when it was evaluated
- 🟢 2026-11-01 · [solidago#232](https://github.com/lentago/solidago/issues/232) — docs: BOOTSTRAP and ADOPTION drift from the code (backend file, state key, required check, role bootstrap order)
- 🟣 2026-11-01 · [solidago#238](https://github.com/lentago/solidago/pull/238) — docs: BOOTSTRAP and ADOPTION drift from the code (backend file, state key, required check, role bootstrap order)
- 🟢 2026-11-01 · [solidago#229](https://github.com/lentago/solidago/issues/229) — iam: drop Terraform state and KMS access from the app deploy role
- 🟣 2026-11-01 · [solidago#234](https://github.com/lentago/solidago/pull/234) — iam: drop Terraform state and KMS access from the app deploy role
- 🟢 2026-11-01 · [solidago#231](https://github.com/lentago/solidago/issues/231) — rds: module header says deletion protection is enabled; the code sets it off
- 🟣 2026-11-01 · [solidago#235](https://github.com/lentago/solidago/pull/235) — rds: module header says deletion protection is enabled; the code sets it off
- 🟢 2026-11-01 · [.github#305](https://github.com/lentago/.github/issues/305) — Tag ruleset for shared-workflows: forbid deleting or moving v* tags
- 🟣 2026-11-01 · [.github#308](https://github.com/lentago/.github/pull/308) — Tag ruleset for shared-workflows: forbid deleting or moving v* tags
- 🟢 2026-11-01 · [site-lentago-dev#111](https://github.com/lentago/site-lentago-dev/issues/111) — Copy: response-time and migration promises match the support page; form labels lead with the task
- 🟣 2026-11-01 · [site-lentago-dev#113](https://github.com/lentago/site-lentago-dev/pull/113) — Copy: response-time and migration promises match the support page; form labels lead with the task
- 🟣 2026-10-31 · [kalmia#253](https://github.com/lentago/kalmia/pull/253) — standing: a tmux-hosted Engineering Director and a 'director' command
- 🟣 2026-10-31 · [.github#302](https://github.com/lentago/.github/pull/302) — labels.json: drop the unread ensure field and its validator rule
- 🟣 2026-10-31 · [.github#301](https://github.com/lentago/.github/pull/301) — fleet-apply.sh: remove the legacy settings flags that race terraform/
- 🟣 2026-10-31 · [epigaea#564](https://github.com/lentago/epigaea/pull/564) — feat(tap-dial): kitchen follows another first-floor room's music; one gesture scheme
- 🟣 2026-10-31 · [.github#299](https://github.com/lentago/.github/pull/299) — fleet-apply.sh: check-mode summary still says to re-run with --apply for merge/topic drift
- 🟣 2026-10-31 · [.github#296](https://github.com/lentago/.github/pull/296) — fleet-apply.sh: end-of-run hint still points at --require-checks
- 🟣 2026-10-31 · [.github#294](https://github.com/lentago/.github/pull/294) — fleet-ops: run the required-context preflight in the read-only check
- 🟣 2026-10-31 · [.github#292](https://github.com/lentago/.github/pull/292) — epigaea: make the Bats check required
- 🟣 2026-10-31 · [epigaea#563](https://github.com/lentago/epigaea/pull/563) — fix(cards): fit every card in 7 by 5 inches and check it in CI
- 🟣 2026-10-31 · [epigaea#562](https://github.com/lentago/epigaea/pull/562) — fix(cards): draw the Tap Dial's buttons as the hardware marks them
- 🟣 2026-10-31 · [epigaea#561](https://github.com/lentago/epigaea/pull/561) — feat(tap-dial): limit Sonos grouping to the first floor; drop the Basement
- 🟣 2026-10-31 · [kalmia#250](https://github.com/lentago/kalmia/pull/250) — standing: show\|hide <repo> and provision the Director /em skill
- 🟣 2026-10-31 · [kalmia#248](https://github.com/lentago/kalmia/pull/248) — standing: one terminal window per EM, launched on demand
- 🟣 2026-10-31 · [claytonia#163](https://github.com/lentago/claytonia/pull/163) — cr-update: every scheduled run has failed; call claude by absolute path
- 🟣 2026-10-31 · [epigaea#558](https://github.com/lentago/epigaea/pull/558) — feat(cards): instruction card for the meeting button
- 🟣 2026-10-31 · [epigaea#555](https://github.com/lentago/epigaea/pull/555) — feat(cards): instruction card for the downstairs lights button (Sonoff Button 1)
- 🟣 2026-10-31 · [epigaea#557](https://github.com/lentago/epigaea/pull/557) — fix(gitops-sync): route cards/ and other non-runtime paths to no reload
- 🟣 2026-10-31 · [epigaea#554](https://github.com/lentago/epigaea/pull/554) — feat(cards): instruction card for the office scene button (Sonoff Button 2)
- 🟣 2026-10-31 · [epigaea#553](https://github.com/lentago/epigaea/pull/553) — feat(cards): instruction card for the office wall switch (ZEN77)
- 🟣 2026-10-31 · [epigaea#549](https://github.com/lentago/epigaea/pull/549) — docs(roadmap): replace § Instruction cards with § Signage
- 🟣 2026-10-31 · [epigaea#547](https://github.com/lentago/epigaea/pull/547) — feat(cards): adopt printable instruction cards; first card is the Kitchen Speaker Dial
- 🟣 2026-10-31 · [epigaea#545](https://github.com/lentago/epigaea/pull/545) — feat(tap-dial): long and multi-presses group the Kitchen Sonos
- 🟣 2026-10-31 · [epigaea#543](https://github.com/lentago/epigaea/pull/543) — feat(dashboard): move clock-weather-card to its v3 config
- 🟣 2026-10-31 · [epigaea#540](https://github.com/lentago/epigaea/pull/540) — fix(tap-dial): CCW turns lower Kitchen Sonos volume again
- 🟣 2026-10-31 · [epigaea#539](https://github.com/lentago/epigaea/pull/539) — feat(tap-dial): buttons 2-4 set Kitchen Sonos volume presets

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
| 1 | JSON | 51,732 | 494 | 29.8% |
| 2 | Python | 50,933 | 339 | 29.3% |
| 3 | YAML | 22,886 | 401 | 13.2% |
| 4 | HCL | 11,377 | 159 | 6.5% |
| 5 | Shell (Bourne + Bash) | 10,206 | 130 | 5.9% |
| 6 | JavaScript | 6,101 | 60 | 3.5% |
| 7 | Text | 4,672 | 230 | 2.7% |
| 8 | Astro | 4,340 | 56 | 2.5% |
| 9 | **Instructions (CLAUDE.md family + prompt-programs)** | 2,701 | 20 | 1.6% |
| 10 | HTML | 2,442 | 10 | 1.4% |
| 11 | CSS | 1,611 | 11 | 0.9% |
| 12 | Jinja Template | 1,446 | 42 | 0.8% |
| 13 | JSX | 1,398 | 13 | 0.8% |
| 14 | TypeScript | 966 | 42 | 0.6% |
| 15 | XML | 635 | 8 | 0.4% |
| 16 | TOML | 259 | 22 | 0.1% |
| 17 | Other (TOML / Dockerfile / …) | 30 | 4 | 0.0% |
| | **CODE TOTAL** | **173,735** | **2041** | 100% |
| — | _Data / exports — excluded_ | 0 | 0 | — |
| — | _Generated (lockfiles, SVG, brand artefacts) — excluded_ | 48,727 | 131 | — |

### Instruction-markdown as code

- **Hygiene family** (20 files · `CLAUDE.md`, `AGENTS.md`, `SKILL.md`): **2,701 lines**
- **Prompt-programs** (0 files · reference-checker auditors): **0 lines**

#### Hygiene surface — each file is a maintenance obligation

| Repo | File | Lines |
|------|------|------:|
| epigaea | `CLAUDE.md` | 420 |
| shared-workflows | `CLAUDE.md` | 335 |
| .github | `CLAUDE.md` | 286 |
| site-pondviewlane-com | `CLAUDE.md` | 227 |
| betula | `CLAUDE.md` | 205 |
| kalmia | `CLAUDE.md` | 173 |
| drosera | `CLAUDE.md` | 108 |
| site-lentago-dev | `CLAUDE.md` | 108 |
| solidago | `CLAUDE.md` | 99 |
| site-icecreamtofightwith-com | `CLAUDE.md` | 98 |
| brasenia | `CLAUDE.md` | 91 |
| uvularia | `CLAUDE.md` | 79 |
| lupinus | `CLAUDE.md` | 74 |
| asclepias | `CLAUDE.md` | 70 |
| claytonia | `CLAUDE.md` | 69 |
| drosera | `AGENTS.md` | 68 |
| mitchella | `CLAUDE.md` | 62 |
| monarda | `CLAUDE.md` | 54 |
| osmunda | `CLAUDE.md` | 53 |
| repo-template | `CLAUDE.md` | 22 |
| **20 files** | | **2,701** |

### Per-repo

| Repo | Code | Instr | Doc-md | Content-md | Data |
|------|-----:|------:|-------:|-----------:|-----:|
| epigaea | 29,603 | 420 | 2,249 | 0 | 0 |
| drosera | 26,656 | 176 | 2,940 | 0 | 0 |
| uvularia | 19,157 | 79 | 6,966 | 0 | 0 |
| brasenia | 12,444 | 91 | 4,190 | 0 | 0 |
| kalmia | 9,755 | 173 | 3,968 | 0 | 0 |
| uvularia-demo-records | 9,011 | 0 | 3,850 | 0 | 0 |
| solidago | 8,428 | 99 | 2,842 | 0 | 0 |
| site-pondviewlane-com | 7,655 | 227 | 2,898 | 0 | 0 |
| uvularia-records-template | 6,313 | 0 | 1,042 | 0 | 0 |
| .github | 6,020 | 286 | 3,306 | 5,480 | 0 |
| betula | 5,347 | 205 | 2,300 | 0 | 0 |
| claytonia | 4,406 | 69 | 2,337 | 0 | 0 |
| mitchella | 3,902 | 62 | 775 | 0 | 0 |
| monarda | 3,621 | 54 | 1,693 | 0 | 0 |
| uvularia-demo-ask-rules | 3,589 | 0 | 517 | 0 | 0 |
| site-icecreamtofightwith-com | 3,557 | 98 | 893 | 6,004 | 0 |
| uvularia-site-template | 2,817 | 0 | 245 | 0 | 0 |
| uvularia-demo-site | 2,815 | 0 | 245 | 0 | 0 |
| shared-workflows | 2,623 | 335 | 1,257 | 0 | 0 |
| site-lentago-dev | 2,488 | 108 | 671 | 0 | 0 |
| uvularia-rules-template | 1,538 | 0 | 270 | 0 | 0 |
| lupinus | 920 | 74 | 1,474 | 0 | 0 |
| osmunda | 476 | 53 | 454 | 0 | 0 |
| asclepias | 247 | 70 | 736 | 0 | 0 |
| coderabbit _(arch)_ | 201 | 0 | 38 | 0 | 0 |
| repo-template | 146 | 22 | 271 | 0 | 0 |

### Markdown taxonomy

The fleet carries **63,088 lines of Markdown across 827 files**; only 4.3% is instruction-code.

| Class | Lines | Files | Disposition |
|-------|------:|------:|-------------|
| **Instructions** | 2,701 | 20 | **counted as code** |
| Content / data | 11,484 | 95 | payload (vault notes, recipes, test-sets) — excluded |
| Documentation | 48,427 | 696 | READMEs, docs, ADRs, runbooks — excluded |
| Community-health | 476 | 16 | CONTRIBUTING/SECURITY/templates — excluded |
| **All Markdown** | **63,088** | **827** | |

---

## Method

- **Types:** each open issue's GitHub issue type, an org-level field with one value per issue. The fleet uses 4: Bug, Feature, Risk, Debt. An issue filed without one is untyped, shown as a dash, until someone triages it.
- **Issues:** open issues via `gh issue list` per repo, each with the date it was filed; an epic is an issue labelled `epic` or an open parent of sub-issues, and its work items are GitHub's native sub-issue links (see the [epics report](epics.md)); activity from `gh search prs --owner lentago --merged` and closed issues filtered to the 30-day window. Public metadata only — no transcript harvest, ops items, or on-prem detail (those live in the LAN copy).
- **Error budgets:** drosera's SLO-board and burn-rule PromQL over `probe_success`, sent to the Grafana Cloud stack's Prometheus data source through Grafana's data-source proxy with a read-only Viewer token (`FLEET_REPORTS_GRAFANA_TOKEN`). Without the token the section says so and the rest of the report is unchanged.
- **Census tool:** `cloc`, run per-repo as `cloc --by-file --vcs=git` so only git-tracked files count (build output, `node_modules`, `.terraform`, venvs never enter). Lines are cloc *code* lines.
- **Scope:** the active repos owned by the `lentago` org, derived at runtime — personal repos and third-party clones are out of scope; archived repos are frozen and excluded.
- **Markdown classifier:** instruction-code = `CLAUDE.md`/`AGENTS.md`/`SKILL.md` or a versioned `prompts/*-auditor.md`; community-health = governance filenames + issue/PR templates; content = repo-scoped payload paths (ice-cream `recipes/`·manuscript, reference-checker `test-sets/`·`reports/`, dotgithub `fleet-reports/`); everything else = documentation.
- **Data / generated carve-outs:** exported payloads under the declared data dirs (homeassistant-config `context/`) count as data whatever their serialisation — JSON, JSONL, CSV/TSV, XML, YAML — as does reference-checker's rendered `reports/*.html`; lockfiles, SVG and `.github/brand/generated/` (emitted from `brand/fleet.json`) are generated. drosera's `dashboards/*.json` stay in code as Terraform-enforced dashboards-as-code.
- **Regenerating:** `python3 metrics/generate-fleet-reports.py --out-dir .`

_Generated with Claude Code (Repo Claude)._

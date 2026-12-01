# Lentago Labs Epics Report

> [!NOTE]
> **Co-authored with [Claude](https://claude.ai)** (Repo Claude, the Lentago Labs fleet steward). Auto-generated weekly from the fleet's public state. An **epic** here is a tracking issue: one labelled `epic`, or an open issue with sub-issues and no parent of its own. Progress is GitHub's own sub-issue count plus the issue's checklist, so an epic that is not kept up to date shows as not moving — that is the point. The sibling [fleet report](fleet-report.md) lists every open issue; this one asks what the issues add up to, and how much of the merged work they describe.

**Generated:** 2026-12-01 01:50 UTC · Scope: the **26 active** `lentago` repos · Merged-PR window: last 30 days (since 2026-11-01) · closed epics shown for 90 days.

## Snapshot

| Open epics | Closed epics (90d) | Open issues under an epic | Merged PRs (30d) | …that trace to an epic | …loose, with an issue | …loose, no issue | …bots |
|---:|---:|---:|---:|---:|---:|---:|---:|
| **24** | 13 | **145 / 191** (76%) | 466 | **228** (61% of non-bot) | 115 | 29 | 94 |

The *trace to an epic* share is the headline: how much of the month's merged work the epics describe. The two loose columns are work that happened outside any epic — tracked by a stand-alone issue, or by nothing but the PR. Bots are Dependabot and the fleet's own automation, excluded from the share. *Open issues under an epic* counts the issues other than the epics themselves; its complement is the list at the end.

| Open issues, epics aside | Under an epic | Stand-alone, with a type | Stand-alone, untyped | Untyped, every open issue |
|---:|---:|---:|---:|---:|
| 191 | 145 (76%) | 46 (24%) | 0 (0%) | **0** |

An issue is described when it sits under an epic or carries a type; stand-alone work is expected, and a defect or a stale page does not need a parent. The first three shares add up to the whole. *Untyped* counts every open issue with no type, epics and their sub-issues included: nobody has triaged it. The number to drive down is that one, to zero, not the stand-alone share.

---

## Open epics — 24

| Epic | Opened | Sub-issues closed | Checklist | PRs (30d) | Last activity |
|------|-------|-------------------|-----------|----------:|---------------|
| [.github#318](https://github.com/lentago/.github/issues/318) Security review 2026-11-02: fleet follow-through | 2026-11-02 | `████████░░` 20/25 | 12/12 | 60 | 2026-11-15 |
| [.github#304](https://github.com/lentago/.github/issues/304) External review 2026-11-01: fleet follow-through | 2026-11-01 | `███████░░░` 23/31 | 23/30 | 38 | 2026-11-30 |
| [claytonia#117](https://github.com/lentago/claytonia/issues/117) Make never-merge a boundary: required check that blocks runner-App PRs without a human approval | 2026-09-17 | `██████████` 2/2 | — | 33 ⚠︎ 6 known from comments only | 2026-11-04 |
| [claytonia#47](https://github.com/lentago/claytonia/issues/47) Roadmap: platform-agnostic workers — Claude Code as one runtime behind the queue contract | 2026-07-04 | `███████░░░` 14/21 | 1/3 | 31 | 2026-11-29 |
| [.github#285](https://github.com/lentago/.github/issues/285) Rename debt: the tier 3–4 renames still open across the fleet | 2026-10-30 | `███░░░░░░░` 4/13 | — | 26 | 2026-11-29 |
| [kalmia#367](https://github.com/lentago/kalmia/issues/367) Guest target profiles: a target configuration per guest class, derived from its purpose, with every guest codified against it | 2026-11-28 | `█████░░░░░` 3/6 | — | 14 ⚠︎ 2 known from comments only | 2026-11-29 |
| [uvularia#28](https://github.com/lentago/uvularia/issues/28) Template repositories: sync on merge (shipped 2026-10-06), drift, and their upkeep — epic | 2026-10-03 | `███░░░░░░░` 3/10 | — | 13 | 2026-11-29 |
| [.github#346](https://github.com/lentago/.github/issues/346) Auto-merge green Dependabot patch and minor updates fleet-wide | 2026-11-18 | `██████████` 5/5 | 5/5 | 11 ⚠︎ 2 known from comments only | 2026-11-30 |
| [betula#74](https://github.com/lentago/betula/issues/74) Roadmap: core/client split — Firewalla and solidago (AWS) as peer collector clients | 2026-07-04 | `██░░░░░░░░` 2/9 | 0/3 | 10 | 2026-11-29 |
| [.github#286](https://github.com/lentago/.github/issues/286) Fleet secrets handling (ADR-0011): the follow-through | 2026-10-30 | `██░░░░░░░░` 4/16 | — | 9 | 2026-11-30 |
| [epigaea#548](https://github.com/lentago/epigaea/issues/548) Signage: cards, labels and sheets posted at the point of use | 2026-10-31 | `░░░░░░░░░░` 0/1 | 14/15 | 9 | 2026-11-30 |
| [.github#134](https://github.com/lentago/.github/issues/134) Offerings roadmap — tracking epic (refreshed 2026-10-06) | 2026-08-16 | `████░░░░░░` 18/51 | 8/8 | 7 | 2026-11-30 |
| [kalmia#406](https://github.com/lentago/kalmia/issues/406) Session launchers and the session host: finish the move to xubuntu-ws and close the standing gaps | 2026-11-30 | `░░░░░░░░░░` 0/6 | — | 6 | 2026-11-30 |
| [.github#390](https://github.com/lentago/.github/issues/390) Issue types by kind: every issue is a Bug, Feature, Risk or Debt | 2026-11-30 | `██████████` 4/4 | 4/5 | 5 | 2026-12-01 |
| [brasenia#130](https://github.com/lentago/brasenia/issues/130) Phase 3: the fleet on the display, and what stays open after ADR-0020 | 2026-10-30 | `████░░░░░░` 5/12 | — | 5 | 2026-11-04 |
| [drosera#330](https://github.com/lentago/drosera/issues/330) Get Grafana Cloud billable series back under the 90% cap alert | 2026-11-13 | `██████████` 1/1 | 3/4 | 5 | 2026-11-19 |
| [epigaea#625](https://github.com/lentago/epigaea/issues/625) SMS awareness: a near-real-time two-way copy of the phone's messages | 2026-11-30 | `░░░░░░░░░░` 0/4 | — | 5 | 2026-11-30 |
| [kalmia#20](https://github.com/lentago/kalmia/issues/20) Roadmap: provisioning clients beyond Ansible-on-workstations — VMs and containers as peer targets | 2026-07-04 | `░░░░░░░░░░` 0/7 | 0/3 | 3 | 2026-11-29 |
| [mitchella#31](https://github.com/lentago/mitchella/issues/31) Roadmap to MVP: prove the desk, file on the user's behalf, run it unattended | 2026-10-30 | `██░░░░░░░░` 2/12 | — | 3 | 2026-11-29 |
| [lupinus#40](https://github.com/lentago/lupinus/issues/40) Epic: adoption guide — Phase 3 (receipts for the four near-Kits) | 2026-11-04 | `░░░░░░░░░░` 0/4 | — | 2 | 2026-11-29 |
| [.github#276](https://github.com/lentago/.github/issues/276) Haiku replaces CodeRabbit as the fleet's PR reviewer | 2026-10-29 | — | 24/25 | 1 | 2026-11-30 |
| [drosera#131](https://github.com/lentago/drosera/issues/131) Roadmap: multi-client telemetry pane — on-prem and solidago (AWS) as peer sources | 2026-07-04 | `░░░░░░░░░░` 0/7 | 0/3 | 1 ⚠︎ 1 known from comments only | 2026-08-17 |
| [.github#235](https://github.com/lentago/.github/issues/235) Genus marks for the eight unmarked species | 2026-10-07 | `░░░░░░░░░░` 0/2 | 11/13 | 0 | 2026-10-29 |
| [shared-workflows#117](https://github.com/lentago/shared-workflows/issues/117) Site callers: deploy.yml header comments name a stale site-deploy version | 2026-11-30 | `░░░░░░░░░░` 0/3 | — | 0 | 2026-11-30 |

*Opened* is the day the epic was filed. *Sub-issues closed* is GitHub's native parent/child count (it crosses repos). *Checklist* is the `- [ ]` boxes in the epic's body. *Last activity* is the newest date of real movement: a merged PR attributed to the epic, or a sub-issue opened or closed (see Method). Each epic's section below lists both as its work items, in collapsible lists, with the date every sub-issue was opened and closed. ⚠︎ counts merged PRs this report could attribute to the epic only because a comment on the epic cites them: neither the body nor a sub-issue names them, so a reader of the epic's face would miss that work.

### Offerings roadmap — tracking epic (refreshed 2026-10-06)

[.github#134](https://github.com/lentago/.github/issues/134) · opened 2026-08-16 · last activity 2026-11-30

> Tracking epic for the offerings roadmap: the kits we would build next for the reader ADR-0008 names — the one tech person at an organization that runs on volunteers and donations.

Progress: **18/51** sub-issues closed · checklist **8/8** · **7** PRs merged in the window

<details><summary>Work items — 18 of 51 closed</summary>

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

<details><summary>Checklist — 8 of 8 done</summary>

- ✅ [#119](https://github.com/lentago/.github/issues/119) Kubernetes platform repo → osmunda
- ✅ [#120](https://github.com/lentago/.github/issues/120) campaign-site kit → monarda
- ✅ [#121](https://github.com/lentago/.github/issues/121) lock-in ledger → fleet-reports/lock-in-ledger.md + the fleet-reports/lock-in/ kit
- ✅ [site-lentago-dev#49](https://github.com/lentago/site-lentago-dev/issues/49) site v3: the pledge + offerings section
- ✅ [#128](https://github.com/lentago/.github/issues/128) Ask-the-Records kit → superseded by [#200](https://github.com/lentago/.github/issues/200) (ADR-0009)
- ✅ [#200](https://github.com/lentago/.github/issues/200) uvularia, rung 1 — Kit with a receipt (2026-10-03), live on the profile and lentago.dev. Phases 1–2 merged; the live-answer receipt…
- ✅ [monarda#5](https://github.com/lentago/monarda/issues/5) — timed dry-run and first receipt: 3 min 01 s on 2026-10-12 ([monarda#21](https://github.com/lentago/monarda/issues/21)); two defects filed ([monarda#19](https://github.com/lentago/monarda/issues/19)…
- ✅ mitchella M1 — first live answer through mitchella's own front end ([mitchella#1](https://github.com/lentago/mitchella/issues/1)) — passed live, closed 2026-11-04. Reframed…

</details>

<details><summary>Merged PRs attributed (30d)</summary>

- 2026-11-30 · [site-lentago-dev#114](https://github.com/lentago/site-lentago-dev/pull/114) — Front page: three need-based doors above the suite map
- 2026-11-29 · [lupinus#44](https://github.com/lentago/lupinus/pull/44) — Define "rung" once in the guide; correct three tier registry facts
- 2026-11-29 · [solidago#288](https://github.com/lentago/solidago/pull/288) — feat(dns): no-mail SPF and DMARC for icecreamtofightwith.com
- 2026-11-23 · [.github#367](https://github.com/lentago/.github/pull/367) — Simplify the org profile for a nonprofit director
- 2026-11-04 · [epigaea#577](https://github.com/lentago/epigaea/pull/577) — feat(signage): one shared stylesheet, copied into every piece and checked in CI
- 2026-11-04 · [monarda#43](https://github.com/lentago/monarda/pull/43) — Rung-2 drill: switch the rung-1 drill site to rung 2, time it, and record its receipt
- 2026-11-01 · [site-lentago-dev#113](https://github.com/lentago/site-lentago-dev/pull/113) — Copy: response-time and migration promises match the support page; form labels lead with the task

</details>

### Genus marks for the eight unmarked species

[.github#235](https://github.com/lentago/.github/issues/235) · opened 2026-10-07 · last activity 2026-10-29

> Six of the fourteen in-org species carry a genus mark (lentago, solidago, drosera, kalmia, claytonia, betula).

Progress: **0/2** sub-issues closed · checklist **11/13** · **0** PRs merged in the window

<details><summary>Work items — 0 of 2 closed</summary>

- ⬜ [.github#239](https://github.com/lentago/.github/issues/239) brand: shared-workflows' OpenSSF Scorecard badge sits inside the generated README header block _(opened 2026-10-07)_
- ⬜ [.github#282](https://github.com/lentago/.github/issues/282) brand: genus marks render with black-filled leaves in banners and social cards _(opened 2026-10-29)_

</details>

<details><summary>Checklist — 11 of 13 done</summary>

- ✅ Phase 1: brand/marks/GRAMMAR.md (optional: a color and stroke-width lint in ci/validate.py)
- ✅ Phase 2: contact sheet of sketch options, choose one motif per species
- ✅ Phase 3, one PR here — [#236](https://github.com/lentago/.github/issues/236) (merged 2026-10-07):
  - ✅ 8 SVGs in brand/marks/
  - ✅ repoint fleet.json (8 species and 6 uvularia satellites)
  - ✅ regenerate generated/
  - ✅ render.sh for the OG cards
  - ✅ add the marks to the profile README rows and profile/assets/marks/
- ⬜ Phase 4, roll out:
  - ✅ per-repo PRs copying in the new assets/banner.svg — bullpen (haiku) PRs merged 2026-10-07, each byte-identical to…
  - ✅ the 6 uvularia satellites carry no banner and no README header at all (never had the brand header applied; not registered bullpen projects)…
  - ✅ update the genus-mark paragraph in site-lentago-dev BRAND.md and record the canon move — [site-lentago-dev#93](https://github.com/lentago/site-lentago-dev/issues/93) (merged 2026-10-07). Follow-up…
  - ⬜ upload og.png social previews by hand (GitHub has no API for this) — one upload per repo with a generated card: the eleven from the…

</details>

### Haiku replaces CodeRabbit as the fleet's PR reviewer

[.github#276](https://github.com/lentago/.github/issues/276) · opened 2026-10-29 · last activity 2026-11-30

> Replace CodeRabbit with the fleet's own Haiku reviewer (lentago/shared-workflows claude-review.yml) on every org repo except the kits and the uvularia demo repos.

Progress: checklist **24/25** · **1** PR merged in the window

_No sub-issues linked — progress is visible only through the checklist and cited PRs._

<details><summary>Checklist — 24 of 25 done</summary>

- ✅ ADR-0013, plus the re-review and review:sonnet labels in fleet-ops/labels.json; the terraform apply creates them fleet-wide ([#278](https://github.com/lentago/.github/issues/278), PR [#277](https://github.com/lentago/.github/issues/277)…
- ✅ Write the arming rule (a posted review, every finding triaged) into shared-workflows' canonical CLAUDE.md "Fleet PR-workflow", plus the…
- ✅ CLAUDE\_CODE\_OAUTH\_TOKEN reaches the repos. Real CI reviews have posted on [repo-template#31](https://github.com/lentago/repo-template/issues/31), [brasenia#107](https://github.com/lentago/brasenia/issues/107) and [kalmia#211](https://github.com/lentago/kalmia/issues/211)/#212, and every…
- ✅ .github
- ✅ asclepias
- ✅ betula
- ✅ brasenia
- ✅ claytonia
- ✅ drosera
- ✅ epigaea
- ✅ kalmia
- ✅ mitchella
- ✅ osmunda
- ✅ repo-template
- ✅ shared-workflows
- ✅ site-icecreamtofightwith-com
- ✅ site-lentago-dev
- ✅ site-pondviewlane-com
- ✅ solidago
- ✅ uvularia
- ✅ Turn auto-review off in lentago/coderabbit .coderabbit.yaml. Superseded: the app uninstall stops all activity, and the repo is archived…
- ✅ Uninstall the CodeRabbit app from the org. Done 2026-10-29 and verified: it's absent from the org's installations.
- ✅ Archive lentago/coderabbit and remove it from fleet config and state: archived 2026-10-29; 14 resources state rm'd (state version…
- ✅ Update the fleet docs that name CodeRabbit (the ~/repos/CLAUDE.md inventory and its mirrors, and brand/fleet.json) Done: ~/repos/CLAUDE.md…
- ⬜ Decide whether the six apply-on-merge repos get a model-free, required review-gate job (ADR-0013 § Revisit)

</details>

<details><summary>Merged PRs attributed (30d)</summary>

- 2026-11-30 · [.github#387](https://github.com/lentago/.github/pull/387) — Fleet reports: opened dates and collapsible epic work-item lists

</details>

### Rename debt: the tier 3–4 renames still open across the fleet

[.github#285](https://github.com/lentago/.github/issues/285) · opened 2026-10-30 · last activity 2026-11-29

> Tracking issue for the fleet's remaining rename debt under the rename discipline (shared-workflows/CLAUDE.md, "Rename discipline"): a rename is done when no surface carries the old name, or every surface that does is owned by an open tracking issue.

Progress: **4/13** sub-issues closed · **26** PRs merged in the window

<details><summary>Work items — 4 of 13 closed</summary>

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

<details><summary>Merged PRs attributed (30d)</summary>

- 2026-11-29 · [drosera#340](https://github.com/lentago/drosera/pull/340) — docs: record the #169 rename as complete and fix the betula clone path
- 2026-11-29 · [asclepias#33](https://github.com/lentago/asclepias/pull/33) — docs(pattern-catalog): name claytonia's gitops artifact claytonia-gitops
- 2026-11-29 · [betula#152](https://github.com/lentago/betula/pull/152) — Complete the firewalla-axiom-pipeline → betula rename on-device: clone path and Fluent Bit container
- 2026-11-15 · [claytonia#250](https://github.com/lentago/claytonia/pull/250) — terraform: restore prevent_destroy on the workers (#242 guard)
- 2026-11-15 · [claytonia#245](https://github.com/lentago/claytonia/pull/245) — terraform: rebuild claude-runner-5 (117) from runner image v4 (#242 R1)
- 2026-11-12 · [drosera#326](https://github.com/lentago/drosera/pull/326) — Ship Gemini and Codex runner transcripts through claytonia's labelled links
- 2026-11-05 · [drosera#321](https://github.com/lentago/drosera/pull/321) — Tolerate a short single-task gap on the Spot-backed sites' SLO fast-burn page
- 2026-11-04 · [claytonia#223](https://github.com/lentago/claytonia/pull/223) — docs: remove manual PVE pool step from provision/README.md (#212)
- 2026-11-04 · [betula#157](https://github.com/lentago/betula/pull/157) — Describe terraform/'s Axiom tokens and the rotation guard in CLAUDE.md (#119 follow-up)
- 2026-11-04 · [claytonia#219](https://github.com/lentago/claytonia/pull/219) — rt-codex: create Codex's home when a worker has none
- 2026-11-04 · [drosera#316](https://github.com/lentago/drosera/pull/316) — Lift the #169 hold on runner-transcript.alloy: all five workers sync from /opt/drosera
- 2026-11-04 · [kalmia#282](https://github.com/lentago/kalmia/pull/282) — forge: the egress check passes on DNS alone
- 2026-11-04 · [shared-workflows#103](https://github.com/lentago/shared-workflows/pull/103) — Rename discipline: record claytonia#65 (on-host bullpen names) as paid
- 2026-11-04 · [claytonia#202](https://github.com/lentago/claytonia/pull/202) — Finish the on-host rename: prevent_destroy back on, rebuild runbook in the repo (#65 PR C)
- 2026-11-04 · [claytonia#200](https://github.com/lentago/claytonia/pull/200) — terraform: rebuild claude-runner (110) from runner image v3 (#65 R5)
- 2026-11-04 · [claytonia#199](https://github.com/lentago/claytonia/pull/199) — terraform: rebuild claude-runner-2 (111) from runner image v3 (#65 R4)
- 2026-11-03 · [claytonia#198](https://github.com/lentago/claytonia/pull/198) — terraform: rebuild claude-runner-3 (112) from runner image v3 (#65 R3)
- 2026-11-03 · [claytonia#197](https://github.com/lentago/claytonia/pull/197) — terraform: rebuild claude-runner-4 (116) from runner image v3 (#65 R2)
- 2026-11-02 · [claytonia#195](https://github.com/lentago/claytonia/pull/195) — terraform: rebuild claude-runner-5 (117) from runner image v3 (#65 R1)
- 2026-11-02 · [claytonia#194](https://github.com/lentago/claytonia/pull/194) — terraform: cut new workers from runner image v3 (part of #65)
- 2026-11-02 · [claytonia#192](https://github.com/lentago/claytonia/pull/192) — gitops: a run that loses the lock waits instead of reporting success; install.sh deploys before enabling the timer
- 2026-11-02 · [claytonia#191](https://github.com/lentago/claytonia/pull/191) — Keep the App private key out of the agent's reach: root-owned token broker
- 2026-11-02 · [claytonia#187](https://github.com/lentago/claytonia/pull/187) — Put the queue's NAS README under version control and publish it to the share from main
- 2026-11-02 · [kalmia#261](https://github.com/lentago/kalmia/pull/261) — forge: the runner substrate installs uuid-runtime, so workers have uuidgen (claytonia#179)
- 2026-11-02 · [kalmia#257](https://github.com/lentago/kalmia/pull/257) — forge: the claytonia runner image carries the Gemini and Codex CLIs (claytonia-runner-v3)
- 2026-11-01 · [solidago#238](https://github.com/lentago/solidago/pull/238) — docs: BOOTSTRAP and ADOPTION drift from the code (backend file, state key, required check, role bootstrap order)

</details>

### Fleet secrets handling (ADR-0011): the follow-through

[.github#286](https://github.com/lentago/.github/issues/286) · opened 2026-10-30 · last activity 2026-11-30

> Tracking issue for the work ADR-0011 (how the fleet handles secrets, accepted 2026-10-07) left open: identity before secrets, values only in approved stores, Terraform holds slots not values, out-of-band values verified, scanning and push protection on every repo, leaks rotated not scrubbed.

Progress: **4/16** sub-issues closed · **9** PRs merged in the window

<details><summary>Work items — 4 of 16 closed</summary>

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

<details><summary>Merged PRs attributed (30d)</summary>

- 2026-11-30 · [.github#360](https://github.com/lentago/.github/pull/360) — terraform plan-on-PR exposes FLEET_ADMIN_TOKEN to any same-repo branch: plan only on a trusted trigger
- 2026-11-30 · [.github#351](https://github.com/lentago/.github/pull/351) — FLEET_ADMIN_TOKEN cannot resolve GitHub App node ids: re-mint as a classic PAT and codify the template-sync allowances
- 2026-11-29 · [solidago#289](https://github.com/lentago/solidago/pull/289) — ci: check Axiom Secrets Manager secrets for placeholder values (#213)
- 2026-11-18 · [.github#347](https://github.com/lentago/.github/pull/347) — ADR-0016: Dependabot patch and minor updates merge on a deterministic gate
- 2026-11-18 · [.github#290](https://github.com/lentago/.github/pull/290) — feat(fleet-report): per-site error budgets from drosera's SLO queries
- 2026-11-12 · [.github#340](https://github.com/lentago/.github/pull/340) — renewals: move FLEET_REPORTS_TOKEN's due date to its listed expiry, 2027-07-14
- 2026-11-02 · [solidago#227](https://github.com/lentago/solidago/pull/227) — ci(terraform): plan in the terraform-plan environment on the read-only role (#225 step 2 of 2)
- 2026-11-02 · [solidago#226](https://github.com/lentago/solidago/pull/226) — feat(iam): read-only Terraform plan role on the terraform-plan environment (#225 step 1 of 2)
- 2026-11-02 · [solidago#236](https://github.com/lentago/solidago/pull/236) — ask-lambda: read the Anthropic key from SSM at runtime instead of a Terraform variable

</details>

### External review 2026-11-01: fleet follow-through

[.github#304](https://github.com/lentago/.github/issues/304) · opened 2026-11-01 · last activity 2026-11-30

> On 2026-11-01 an outside-style review of the public organization, the website, selected implementation paths and commit history reached the maintainer: 12 findings and 6 product and marketing critiques.

Progress: **23/31** sub-issues closed · checklist **23/30** · **38** PRs merged in the window

<details><summary>Work items — 23 of 31 closed</summary>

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

<details><summary>Checklist — 23 of 30 done</summary>

- ✅ [uvularia#114](https://github.com/lentago/uvularia/issues/114) intake privacy boundary, shipped in [uvularia#120](https://github.com/lentago/uvularia/issues/120) on 2026-11-01
- ✅ [uvularia#115](https://github.com/lentago/uvularia/issues/115) board standing re-evaluated on a schedule (top defect), shipped in [uvularia#121](https://github.com/lentago/uvularia/issues/121) on 2026-11-01
- ✅ [uvularia#116](https://github.com/lentago/uvularia/issues/116) Massachusetts pack: proxy labels, 2027 holidays, unknown on a missing year, shipped in [uvularia#124](https://github.com/lentago/uvularia/issues/124) on…
- ✅ [uvularia#117](https://github.com/lentago/uvularia/issues/117) Ask: valid source required, source-linked wording, question logging disclosed, shipped in [uvularia#122](https://github.com/lentago/uvularia/issues/122) on…
- ✅ [uvularia#132](https://github.com/lentago/uvularia/issues/132) README banner alt text and regenerated banner, shipped in [uvularia#133](https://github.com/lentago/uvularia/issues/133) and [#134](https://github.com/lentago/.github/issues/134) on 2026-11-02
- ✅ [uvularia#118](https://github.com/lentago/uvularia/issues/118) template licenses, shipped in [uvularia#119](https://github.com/lentago/uvularia/issues/119) on 2026-11-01
- ✅ [solidago#229](https://github.com/lentago/solidago/issues/229) drop state and KMS access from the app deploy role, shipped in [solidago#234](https://github.com/lentago/solidago/issues/234) on 2026-11-01, canary deploy green
- ✅ [solidago#230](https://github.com/lentago/solidago/issues/230) Ask key from SSM at runtime, shipped in [solidago#236](https://github.com/lentago/solidago/issues/236) on 2026-11-02 (apply green; the Ask box returns 502 until…
- ✅ [solidago#231](https://github.com/lentago/solidago/issues/231) RDS header comment, shipped in [solidago#235](https://github.com/lentago/solidago/issues/235) on 2026-11-01
- ✅ [solidago#232](https://github.com/lentago/solidago/issues/232) BOOTSTRAP and ADOPTION drift, shipped in [solidago#238](https://github.com/lentago/solidago/issues/238) on 2026-11-02
- ⬜ [solidago#233](https://github.com/lentago/solidago/issues/233) cold run in a fresh account (decision 4); plan posted, waits on the maintainer's account and domain
- ✅ [solidago#225](https://github.com/lentago/solidago/issues/225) and [solidago#156](https://github.com/lentago/solidago/issues/156) shipped as option C in [solidago#226](https://github.com/lentago/solidago/issues/226) and [#227](https://github.com/lentago/.github/issues/227) on 2026-11-02: plan role in…
- ✅ [.github#305](https://github.com/lentago/.github/issues/305) tag ruleset for shared-workflows, shipped in [.github#308](https://github.com/lentago/.github/issues/308) on 2026-11-01; ruleset release-tags live
- ⬜ [.github#307](https://github.com/lentago/.github/issues/307) immutable releases: not in the GitHub provider yet (6.13.0)
- ✅ [.github#310](https://github.com/lentago/.github/issues/310) uvularia description and banner regenerated as source-linked, shipped in [.github#315](https://github.com/lentago/.github/issues/315) on 2026-11-02; ADR-0009…
- ✅ [.github#311](https://github.com/lentago/.github/issues/311) codify solidago GitHub environments, shipped in [.github#314](https://github.com/lentago/.github/issues/314) on 2026-11-02 (import 3, change 0; live re-read…
- ✅ [.github#306](https://github.com/lentago/.github/issues/306) ADR-0014, the merge promise (decision 1, wording option B), shipped in [.github#309](https://github.com/lentago/.github/issues/309) on 2026-11-02; follow-ups…
- ✅ [shared-workflows#88](https://github.com/lentago/shared-workflows/issues/88) ADR-0005 addendum, shipped in [shared-workflows#89](https://github.com/lentago/shared-workflows/issues/89) on 2026-11-02 after the maintainer's approving review…
- ✅ [shared-workflows#90](https://github.com/lentago/shared-workflows/issues/90) PR-workflow canonical text: the two arming rules, PR [shared-workflows#91](https://github.com/lentago/shared-workflows/issues/91) held on judgment 2 — merged…
- ✅ [site-lentago-dev#111](https://github.com/lentago/site-lentago-dev/issues/111) copy and labels (decision 3), shipped in [site-lentago-dev#113](https://github.com/lentago/site-lentago-dev/issues/113) on 2026-11-01
- ⬜ [site-lentago-dev#112](https://github.com/lentago/site-lentago-dev/issues/112) need-based doors, draft [site-lentago-dev#114](https://github.com/lentago/site-lentago-dev/issues/114) awaiting Chris
- ✅ [asclepias#26](https://github.com/lentago/asclepias/issues/26) estate-atlas wording, shipped in [asclepias#27](https://github.com/lentago/asclepias/issues/27) on 2026-11-02 after the maintainer's approving review
- ✅ [drosera#300](https://github.com/lentago/drosera/issues/300) README wording, shipped in [drosera#302](https://github.com/lentago/drosera/issues/302) on 2026-11-02 after the maintainer's approving review
- ✅ [lupinus#8](https://github.com/lentago/lupinus/issues/8) tier rows: built, agent-drilled, human-drilled; shipped in [lupinus#34](https://github.com/lentago/lupinus/issues/34) on 2026-11-02 after a local Haiku review…
- ⬜ Unpin site-pondviewlane-com; pin uvularia, monarda, lupinus (org profile settings; pins are not Terraform-manageable).
- ✅ Rotate the pondview Anthropic key in the Anthropic console once the SSM migration ([solidago#230](https://github.com/lentago/solidago/issues/230)) lands, and write the new value to…
- ⬜ Provide the fresh AWS account for the cold run ([solidago#233](https://github.com/lentago/solidago/issues/233)).
- ⬜ Upload the regenerated og.png social preview on lentago/uvularia (repository settings; no API for it).
- ✅ Delete the unreferenced ANTHROPIC\_API\_KEY Actions secret on lentago/solidago after [solidago#236](https://github.com/lentago/solidago/issues/236) (the EM's session is blocked from…
- ⬜ Say "go" in the site-lentago-dev EM's pane for PR [#114](https://github.com/lentago/.github/issues/114), and tell the dotgithub EM in its pane to apply the ~/repos/CLAUDE.md mirror patch…

</details>

<details><summary>Merged PRs attributed (30d)</summary>

- 2026-11-30 · [site-lentago-dev#114](https://github.com/lentago/site-lentago-dev/pull/114) — Front page: three need-based doors above the suite map
- 2026-11-29 · [site-pondviewlane-com#112](https://github.com/lentago/site-pondviewlane-com/pull/112) — fix(ask): sync reference handler body with solidago main
- 2026-11-29 · [lupinus#44](https://github.com/lentago/lupinus/pull/44) — Define "rung" once in the guide; correct three tier registry facts
- 2026-11-29 · [.github#373](https://github.com/lentago/.github/pull/373) — ADR-0009: add an amendment note that the Ask box is now called source-linked, not grounded
- 2026-11-29 · [.github#372](https://github.com/lentago/.github/pull/372) — fleet-reports.yml: arm the refresh PR on its pushed head and drop the immediate-merge fallback
- 2026-11-04 · [solidago#270](https://github.com/lentago/solidago/pull/270) — iam: let drosera's Terraform role read betula's state key (betula#119)
- 2026-11-04 · [betula#154](https://github.com/lentago/betula/pull/154) — Export the Axiom token values for consumers to read from betula's state (#119 step 2)
- 2026-11-04 · [shared-workflows#91](https://github.com/lentago/shared-workflows/pull/91) — PR-workflow text: arm the checked head; a runner-App PR needs a human approval (.github ADR-0014)
- 2026-11-04 · [uvularia#136](https://github.com/lentago/uvularia/pull/136) — Template upgrade path: an update door that opens a pull request in the client's repository (ADR-0003)
- 2026-11-02 · [solidago#249](https://github.com/lentago/solidago/pull/249) — iam: remove the shared ECS roles' database secret grants (no service uses the RDS secret)
- 2026-11-02 · [solidago#248](https://github.com/lentago/solidago/pull/248) — ask-lambda: harden the public Ask endpoint (durable cap, Turnstile, concurrency, timeout, alarms)
- 2026-11-02 · [drosera#302](https://github.com/lentago/drosera/pull/302) — docs(readme): replace merge-ownership sentence with ADR-0014 wording
- 2026-11-02 · [asclepias#27](https://github.com/lentago/asclepias/pull/27) — docs(estate-atlas): adopt ADR-0014 merge-promise wording
- 2026-11-02 · [lupinus#34](https://github.com/lentago/lupinus/pull/34) — tiers: add Readiness column; mark unreceipted Kit/Platform rows provisional
- 2026-11-02 · [shared-workflows#89](https://github.com/lentago/shared-workflows/pull/89) — docs(adr): ADR-0005 addendum on tag immutability and SHA pinning
- 2026-11-02 · [uvularia#134](https://github.com/lentago/uvularia/pull/134) — Banner: source-linked Ask, regenerated from the brand output
- 2026-11-02 · [.github#315](https://github.com/lentago/.github/pull/315) — uvularia repo description and banner: source-linked Ask, not grounded
- 2026-11-02 · [.github#314](https://github.com/lentago/.github/pull/314) — Codify solidago's GitHub environments: terraform with a main-only branch policy, terraform-plan with no rules
- 2026-11-02 · [solidago#227](https://github.com/lentago/solidago/pull/227) — ci(terraform): plan in the terraform-plan environment on the read-only role (#225 step 2 of 2)
- 2026-11-02 · [solidago#226](https://github.com/lentago/solidago/pull/226) — feat(iam): read-only Terraform plan role on the terraform-plan environment (#225 step 1 of 2)
- 2026-11-02 · [.github#309](https://github.com/lentago/.github/pull/309) — ADR-0014: the merge promise — humans approve agent PRs, policy-owned merges for routines and session-armed PRs
- 2026-11-02 · [uvularia#133](https://github.com/lentago/uvularia/pull/133) — README banner alt text: source-linked Ask, not grounded Ask
- 2026-11-02 · [solidago#236](https://github.com/lentago/solidago/pull/236) — ask-lambda: read the Anthropic key from SSM at runtime instead of a Terraform variable
- 2026-11-02 · [uvularia-demo-ask-rules#16](https://github.com/lentago/uvularia-demo-ask-rules/pull/16) — Sync the 2026-11-01 review batch from lentago/uvularia@4b2226e
- 2026-11-02 · [uvularia-demo-site#7](https://github.com/lentago/uvularia-demo-site/pull/7) — Sync the 2026-11-01 review batch from lentago/uvularia@4b2226e
- 2026-11-02 · [uvularia#131](https://github.com/lentago/uvularia/pull/131) — Ask: README states the source rule precisely; the question-log wiring test ignores commented lines
- 2026-11-02 · [uvularia#130](https://github.com/lentago/uvularia/pull/130) — Site home page: count lapsed standing rows as unknown
- 2026-11-02 · [uvularia-demo-records#21](https://github.com/lentago/uvularia-demo-records/pull/21) — Sync the 2026-11-01 review batch from lentago/uvularia@4b2226e
- 2026-11-02 · [uvularia#122](https://github.com/lentago/uvularia/pull/122) — Ask: require a valid source for an answered reply; call it source-linked; disclose question logging
- 2026-11-02 · [uvularia#124](https://github.com/lentago/uvularia/pull/124) — Massachusetts pack: proxy labels, 2027 holidays, no-data on a missing holiday year, and a fixed-date rule kind
- 2026-11-02 · [uvularia#119](https://github.com/lentago/uvularia/pull/119) — templates: add an MIT LICENSE to the three template subtrees
- 2026-11-02 · [uvularia#120](https://github.com/lentago/uvularia/pull/120) — records template: say that issues, branches and attachments are public at once
- 2026-11-02 · [uvularia#121](https://github.com/lentago/uvularia/pull/121) — Board standing: re-evaluate on a schedule and show when it was evaluated
- 2026-11-01 · [solidago#238](https://github.com/lentago/solidago/pull/238) — docs: BOOTSTRAP and ADOPTION drift from the code (backend file, state key, required check, role bootstrap order)
- 2026-11-01 · [solidago#234](https://github.com/lentago/solidago/pull/234) — iam: drop Terraform state and KMS access from the app deploy role
- 2026-11-01 · [solidago#235](https://github.com/lentago/solidago/pull/235) — rds: module header says deletion protection is enabled; the code sets it off
- 2026-11-01 · [.github#308](https://github.com/lentago/.github/pull/308) — Tag ruleset for shared-workflows: forbid deleting or moving v* tags
- 2026-11-01 · [site-lentago-dev#113](https://github.com/lentago/site-lentago-dev/pull/113) — Copy: response-time and migration promises match the support page; form labels lead with the task

</details>

### Security review 2026-11-02: fleet follow-through

[.github#318](https://github.com/lentago/.github/issues/318) · opened 2026-11-02 · last activity 2026-11-15

> Follow-on to lentago/.github#304.

Progress: **20/25** sub-issues closed · checklist **12/12** · **60** PRs merged in the window

<details><summary>Work items — 20 of 25 closed</summary>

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

<details><summary>Checklist — 12 of 12 done</summary>

- ✅ [solidago#241](https://github.com/lentago/solidago/issues/241) Ask Lambda hardening (sequence with decision 1) — closed 2026-11-02
- ✅ [solidago#242](https://github.com/lentago/solidago/issues/242) scope ECS roles' secret read — closed 2026-11-02
- ✅ [solidago#243](https://github.com/lentago/solidago/issues/243) GuardDuty (decision 2) — closed 2026-11-02
- ✅ [solidago#244](https://github.com/lentago/solidago/issues/244) CloudTrail metric filters and alarms — closed 2026-11-02
- ✅ [solidago#245](https://github.com/lentago/solidago/issues/245) WAF logging (decision 2) and ECS circuit breaker — closed 2026-11-02
- ✅ [solidago#246](https://github.com/lentago/solidago/issues/246) log-group CMK decision note — closed 2026-11-02
- ✅ [claytonia#176](https://github.com/lentago/claytonia/issues/176) scoped installation tokens — closed 2026-11-02
- ✅ [claytonia#177](https://github.com/lentago/claytonia/issues/177) root-owned token broker, PEM out of the agent's reach — closed 2026-11-02
- ✅ [claytonia#178](https://github.com/lentago/claytonia/issues/178) cr-automerge head pin and re-check — closed 2026-11-02
- ✅ [kalmia#259](https://github.com/lentago/kalmia/issues/259) checksums and pinned downloads (after image v3) — closed 2026-11-02
- ✅ [site-lentago-dev#115](https://github.com/lentago/site-lentago-dev/issues/115) enforce the CSP (bullpen) — closed 2026-11-02
- ✅ [osmunda#20](https://github.com/lentago/osmunda/issues/20) n8n securityContext (bullpen) — closed 2026-11-02

</details>

<details><summary>Merged PRs attributed (30d)</summary>

- 2026-11-15 · [claytonia#244](https://github.com/lentago/claytonia/pull/244) — terraform: new workers are cut from runner image v4 (#242)
- 2026-11-15 · [kalmia#322](https://github.com/lentago/kalmia/pull/322) — forge: the runner substrate installs make and python3-venv (claytonia#242)
- 2026-11-05 · [solidago#279](https://github.com/lentago/solidago/pull/279) — cost: WAF to two rules — Common Rule Set and the rate limit (#277)
- 2026-11-04 · [claytonia#231](https://github.com/lentago/claytonia/pull/231) — docs: correct ADR-0004 token permission scope
- 2026-11-04 · [claytonia#230](https://github.com/lentago/claytonia/pull/230) — docs: correct historical sudo access in ADR-0010
- 2026-11-04 · [claytonia#203](https://github.com/lentago/claytonia/pull/203) — rt-codex: Codex CLI adapter (#171)
- 2026-11-04 · [kalmia#283](https://github.com/lentago/kalmia/pull/283) — Downloads, part 2: rpm_key fingerprints, fzf pinned to a tag, and the AWS CLI's PGP signature
- 2026-11-02 · [claytonia#195](https://github.com/lentago/claytonia/pull/195) — terraform: rebuild claude-runner-5 (117) from runner image v3 (#65 R1)
- 2026-11-02 · [claytonia#194](https://github.com/lentago/claytonia/pull/194) — terraform: cut new workers from runner image v3 (part of #65)
- 2026-11-02 · [.github#326](https://github.com/lentago/.github/pull/326) — Require agent-pr-verdict from the gate App on shared-workflows; each required check's source App is set per check (#319)
- 2026-11-02 · [.github#325](https://github.com/lentago/.github/pull/325) — Require agent-pr-gate on the kits, lupinus and monarda (#289)
- 2026-11-02 · [.github#324](https://github.com/lentago/.github/pull/324) — agent-pr-gate: set the gate App ID by hand beside the key, not by Terraform (#319)
- 2026-11-02 · [shared-workflows#98](https://github.com/lentago/shared-workflows/pull/98) — agent-pr-gate, part 2: a verdict check posted by a dedicated GitHub App and required by its integration ID
- 2026-11-02 · [.github#323](https://github.com/lentago/.github/pull/323) — agent-pr-gate environment on shared-workflows: main only, no admin bypass, with the gate App ID (#319)
- 2026-11-02 · [monarda#36](https://github.com/lentago/monarda/pull/36) — ci: vendor the agent-pr-gate (shared-workflows v1.6.0)
- 2026-11-02 · [.github#322](https://github.com/lentago/.github/pull/322) — Require agent-pr-gate on the 17 repos whose callers report it (#289)
- 2026-11-02 · [claytonia#193](https://github.com/lentago/claytonia/pull/193) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [site-pondviewlane-com#103](https://github.com/lentago/site-pondviewlane-com/pull/103) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [site-icecreamtofightwith-com#215](https://github.com/lentago/site-icecreamtofightwith-com/pull/215) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [uvularia#135](https://github.com/lentago/uvularia/pull/135) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [solidago#264](https://github.com/lentago/solidago/pull/264) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [site-lentago-dev#123](https://github.com/lentago/site-lentago-dev/pull/123) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [repo-template#33](https://github.com/lentago/repo-template/pull/33) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [osmunda#24](https://github.com/lentago/osmunda/pull/24) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [mitchella#33](https://github.com/lentago/mitchella/pull/33) — Add the agent-pr-gate caller (lentago/.github#289)
- 2026-11-02 · [kalmia#271](https://github.com/lentago/kalmia/pull/271) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [epigaea#566](https://github.com/lentago/epigaea/pull/566) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [drosera#307](https://github.com/lentago/drosera/pull/307) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [brasenia#132](https://github.com/lentago/brasenia/pull/132) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [betula#150](https://github.com/lentago/betula/pull/150) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [asclepias#29](https://github.com/lentago/asclepias/pull/29) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [site-pondviewlane-com#102](https://github.com/lentago/site-pondviewlane-com/pull/102) — ci: bump site-deploy shared workflow to v1.5.1
- 2026-11-02 · [site-icecreamtofightwith-com#216](https://github.com/lentago/site-icecreamtofightwith-com/pull/216) — ci: bump site-deploy reusable workflow pin to v1.5.1
- 2026-11-02 · [.github#320](https://github.com/lentago/.github/pull/320) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [site-lentago-dev#120](https://github.com/lentago/site-lentago-dev/pull/120) — Bump site-deploy caller to shared-workflows@v1.5.1
- 2026-11-02 · [kalmia#270](https://github.com/lentago/kalmia/pull/270) — forge: replace the runner image's blanket sudoers rule with claytonia#177's narrow entries
- 2026-11-02 · [claytonia#191](https://github.com/lentago/claytonia/pull/191) — Keep the App private key out of the agent's reach: root-owned token broker
- 2026-11-02 · [solidago#263](https://github.com/lentago/solidago/pull/263) — docs: correct the stated run rate to the observed $212–222/month; note the $100 budget is below it by choice
- 2026-11-02 · [solidago#259](https://github.com/lentago/solidago/pull/259) — guardduty: correct the header on the AI plans, stop a perpetual replace-diff, turn off RDS data-activity monitoring
- 2026-11-02 · [solidago#258](https://github.com/lentago/solidago/pull/258) — guardduty: enable the detector, email findings of severity 4+ to the alert topic, add a GuardDuty budget alarm (#243)
- 2026-11-02 · [solidago#257](https://github.com/lentago/solidago/pull/257) — waf: log every request to a 30-day aws-waf-logs group, authorization and cookie redacted (#245, WAF-logging half)
- 2026-11-02 · [solidago#256](https://github.com/lentago/solidago/pull/256) — iam: let the apply role manage the GuardDuty detector and this stack's EventBridge rules (#243, step 1)
- 2026-11-02 · [shared-workflows#96](https://github.com/lentago/shared-workflows/pull/96) — docs-check: run the resolver at the ref the caller pinned (github.job_workflow_ref is empty)
- 2026-11-02 · [shared-workflows#94](https://github.com/lentago/shared-workflows/pull/94) — agent-pr-gate: a required check that fails on runner-App PRs without a human approving review (claytonia#117 option A)
- 2026-11-02 · [claytonia#186](https://github.com/lentago/claytonia/pull/186) — cr-automerge: pin the reviewed head commit and re-check after later pushes
- 2026-11-02 · [claytonia#184](https://github.com/lentago/claytonia/pull/184) — gh-token: scope installation tokens to the job's repository and minimum permissions
- 2026-11-02 · [shared-workflows#93](https://github.com/lentago/shared-workflows/pull/93) — site-deploy: fail the job when ECS rolls the deployment back (circuit breaker makes services-stable report green)
- 2026-11-02 · [solidago#254](https://github.com/lentago/solidago/pull/254) — logs: decide on a CMK for the CloudWatch log groups (default key, except the Ask log)
- 2026-11-02 · [solidago#253](https://github.com/lentago/solidago/pull/253) — ecs: deployment circuit breaker with rollback on every service (#245, circuit-breaker half)
- 2026-11-02 · [solidago#249](https://github.com/lentago/solidago/pull/249) — iam: remove the shared ECS roles' database secret grants (no service uses the RDS secret)
- 2026-11-02 · [solidago#252](https://github.com/lentago/solidago/pull/252) — cloudtrail: metric filters and alarms for root use, no-MFA sign-in, IAM and trail changes, unauthorized calls
- 2026-11-02 · [kalmia#263](https://github.com/lentago/kalmia/pull/263) — Downloads: checksums on every get_url and pinned releases instead of curl\|sh installers
- 2026-11-02 · [solidago#251](https://github.com/lentago/solidago/pull/251) — monitoring: let CloudWatch alarms publish to the alert topics
- 2026-11-02 · [osmunda#21](https://github.com/lentago/osmunda/pull/21) — fix(n8n): complete pod and container securityContext
- 2026-11-02 · [solidago#248](https://github.com/lentago/solidago/pull/248) — ask-lambda: harden the public Ask endpoint (durable cap, Turnstile, concurrency, timeout, alarms)
- 2026-11-02 · [site-lentago-dev#116](https://github.com/lentago/site-lentago-dev/pull/116) — fix(nginx): enforce the Content-Security-Policy
- 2026-11-02 · [solidago#247](https://github.com/lentago/solidago/pull/247) — iam: let the apply role manage this stack's DynamoDB tables (#241 step 1 of 2)
- 2026-11-02 · [.github#314](https://github.com/lentago/.github/pull/314) — Codify solidago's GitHub environments: terraform with a main-only branch policy, terraform-plan with no rules
- 2026-11-02 · [solidago#227](https://github.com/lentago/solidago/pull/227) — ci(terraform): plan in the terraform-plan environment on the read-only role (#225 step 2 of 2)
- 2026-11-02 · [solidago#226](https://github.com/lentago/solidago/pull/226) — feat(iam): read-only Terraform plan role on the terraform-plan environment (#225 step 1 of 2)

</details>

### Auto-merge green Dependabot patch and minor updates fleet-wide

[.github#346](https://github.com/lentago/.github/issues/346) · opened 2026-11-18 · last activity 2026-11-30

Progress: **5/5** sub-issues closed · checklist **5/5** · **11** PRs merged in the window

<details><summary>Work items — 5 of 5 closed</summary>

- ✅ [.github#348](https://github.com/lentago/.github/issues/348) ADR-0016: record Dependabot patch and minor updates as a routine with a deterministic gate _(opened 2026-11-18, closed 2026-11-18)_
- ✅ [.github#349](https://github.com/lentago/.github/issues/349) Create the main-only dependabot-merge environment for the Dependabot sweeper's token _(opened 2026-11-18, closed 2026-11-18)_
- ✅ [.github#353](https://github.com/lentago/.github/issues/353) Dependabot sweeper: workflow and gate, dispatch-only dry run first (ADR-0016) _(opened 2026-11-18, closed 2026-11-18)_
- ✅ [.github#355](https://github.com/lentago/.github/issues/355) Record DEPENDABOT_MERGE_TOKEN's expiry in the renewal calendar _(opened 2026-11-18, closed 2026-11-18)_
- ✅ [.github#357](https://github.com/lentago/.github/issues/357) Dependabot sweeper: measure the token and probe auth before sweeping _(opened 2026-11-18, closed 2026-11-18)_

</details>

<details><summary>Checklist — 5 of 5 done</summary>

- ✅ ADR-0016 naming Dependabot patch and minor updates as a routine with this gate ([#347](https://github.com/lentago/.github/issues/347))
- ✅ Merge identity (maintainer's decision 2026-11-17: a fine-grained PAT authenticating as cpitzi, no App, no gate change): the main-only…
- ✅ The sweeper workflow in this repo (hourly, dry-run first; @dependabot rebase on BEHIND PRs in strict repos) ([#354](https://github.com/lentago/.github/issues/354), [#358](https://github.com/lentago/.github/issues/358); write probe [#377](https://github.com/lentago/.github/issues/377)…
- ✅ One line in the canonical PR-workflow text (shared-workflows) and its ~/repos mirror ([shared-workflows#113](https://github.com/lentago/shared-workflows/issues/113))
- ✅ The existing green backlog drains through the new rule (verify on live PRs: each merge carries the sweeper's comment and Merged-by-routine…

</details>

<details><summary>Merged PRs attributed (30d)</summary>

- 2026-11-30 · [.github#383](https://github.com/lentago/.github/pull/383) — Sweeper audit: accept a merge commit GitHub has not linked yet
- 2026-11-30 · [shared-workflows#113](https://github.com/lentago/shared-workflows/pull/113) — PR-workflow text: name the Dependabot sweeper
- 2026-11-30 · [.github#379](https://github.com/lentago/.github/pull/379) — Sweeper: run hourly in merge mode
- 2026-11-30 · [.github#377](https://github.com/lentago/.github/pull/377) — Sweeper: probe write access in a dry run
- 2026-11-19 · [.github#363](https://github.com/lentago/.github/pull/363) — renewals: epigaea sync PAT expires 2027-11-20
- 2026-11-18 · [.github#356](https://github.com/lentago/.github/pull/356) — Record DEPENDABOT_MERGE_TOKEN's expiry in the renewal calendar
- 2026-11-18 · [.github#358](https://github.com/lentago/.github/pull/358) — Dependabot sweeper: measure the token and probe auth before sweeping
- 2026-11-18 · [.github#354](https://github.com/lentago/.github/pull/354) — Dependabot sweeper: workflow and gate, dispatch-only dry run first (ADR-0016)
- 2026-11-18 · [.github#350](https://github.com/lentago/.github/pull/350) — Create the main-only dependabot-merge environment for the Dependabot sweeper's token
- 2026-11-18 · [.github#347](https://github.com/lentago/.github/pull/347) — ADR-0016: Dependabot patch and minor updates merge on a deterministic gate
- 2026-11-18 · [.github#290](https://github.com/lentago/.github/pull/290) — feat(fleet-report): per-site error budgets from drosera's SLO queries

</details>

### Issue types by kind: every issue is a Bug, Feature, Risk or Debt

[.github#390](https://github.com/lentago/.github/issues/390) · opened 2026-11-30 · last activity 2026-12-01

> As the Lentago operator, I want every issue to say what kind of work it is, so that the work no epic describes is still sorted, and the fleet reports can show how much of the backlog is defects, new capability, exposure or upkeep.

Progress: **4/4** sub-issues closed · checklist **4/5** · **5** PRs merged in the window

<details><summary>Work items — 4 of 4 closed</summary>

- ✅ [.github#391](https://github.com/lentago/.github/issues/391) Fleet reports: show each issue's type and count the untyped ones _(opened 2026-11-30, closed 2026-11-30)_
- ✅ [.github#393](https://github.com/lentago/.github/issues/393) renewal-calendar: file reminder issues with an issue type _(opened 2026-11-30, closed 2026-12-01)_
- ✅ [kalmia#407](https://github.com/lentago/kalmia/issues/407) gh-issue: accept an issue type _(opened 2026-11-30, closed 2026-12-01)_
- ✅ [shared-workflows#118](https://github.com/lentago/shared-workflows/issues/118) Fleet rules: every issue gets an issue type when it is filed _(opened 2026-11-30, closed 2026-11-30)_

</details>

<details><summary>Checklist — 4 of 5 done</summary>

- ✅ Org types: Risk and Debt added and Task turned off on 2026-11-30 (by API, once the maintainer added the admin:org scope to the session's…
- ✅ Every open issue in the fleet given a type on 2026-11-30: 99 Feature, 58 Debt, 33 Risk, 28 Bug, none untyped (the table is in the first…
- ✅ The fleet reports show each issue's type and count the untyped ones ([#391](https://github.com/lentago/.github/issues/391), merged as PR [#394](https://github.com/lentago/.github/issues/394) on 2026-11-30; the published reports change at…
- ✅ The filing rule in the canonical fleet rules and its mirror: every issue gets a type when it is filed ([shared-workflows#118](https://github.com/lentago/shared-workflows/issues/118), merged…
- ⬜ The fleet's own automation that files issues sets a type: the renewal calendar does ([#393](https://github.com/lentago/.github/issues/393), merged as PR [#396](https://github.com/lentago/.github/issues/396); whether the workflow's…

</details>

<details><summary>Merged PRs attributed (30d)</summary>

- 2026-12-01 · [.github#408](https://github.com/lentago/.github/pull/408) — Epics report: Last activity comes from work, not from edits
- 2026-12-01 · [kalmia#408](https://github.com/lentago/kalmia/pull/408) — gh-issue: accept an issue type
- 2026-12-01 · [.github#396](https://github.com/lentago/.github/pull/396) — renewal-calendar: file reminder issues with an issue type
- 2026-11-30 · [.github#394](https://github.com/lentago/.github/pull/394) — Fleet reports: show each issue's type and count the untyped ones
- 2026-11-30 · [shared-workflows#119](https://github.com/lentago/shared-workflows/pull/119) — Fleet rules: every issue gets an issue type when it is filed

</details>

### Roadmap: core/client split — Firewalla and solidago (AWS) as peer collector clients

[betula#74](https://github.com/lentago/betula/issues/74) · opened 2026-07-04 · last activity 2026-11-29

> Roadmap for betula's shape: a source-agnostic core and self-contained collector clients, so a new log source lands without touching an existing one.

Progress: **2/9** sub-issues closed · checklist **0/3** · **10** PRs merged in the window

<details><summary>Work items — 2 of 9 closed</summary>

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

<details><summary>Checklist — 0 of 3 done</summary>

- ⬜ Core as a thing you can point at. A core/ (or docs/contract.md) stating the conventions a new client must meet: the Loki label contract…
- ⬜ The Firewalla tree under clients/firewalla/. The first client still sits at the repo root. Moving it must update scripts/gitops-sync.sh's…
- ⬜ The acceptance test, written down. "Adding a client touches no other client" has held for three AWS emitters, the GitHub client and the…

</details>

<details><summary>Merged PRs attributed (30d)</summary>

- 2026-11-04 · [shared-workflows#106](https://github.com/lentago/shared-workflows/pull/106) — Live-state table: betula now manages the Axiom consumer tokens
- 2026-11-04 · [betula#157](https://github.com/lentago/betula/pull/157) — Describe terraform/'s Axiom tokens and the rotation guard in CLAUDE.md (#119 follow-up)
- 2026-11-04 · [drosera#318](https://github.com/lentago/drosera/pull/318) — Take the Solidago Axiom token from betula's state only; drop the variable and the repo secret (#313)
- 2026-11-04 · [betula#156](https://github.com/lentago/betula/pull/156) — Record what the bootstrap Axiom token needs (#119 step 4)
- 2026-11-04 · [betula#155](https://github.com/lentago/betula/pull/155) — Narrow cjp-solidago-alb-query to the ALB dataset as a planned rotation (#119 step 3)
- 2026-11-04 · [.github#333](https://github.com/lentago/.github/pull/333) — Scoped label for betula's token rotation guard override (betula#119)
- 2026-11-04 · [drosera#317](https://github.com/lentago/drosera/pull/317) — Read the Solidago Axiom token from betula's state, falling back to the repo secret (#313, first half)
- 2026-11-04 · [solidago#270](https://github.com/lentago/solidago/pull/270) — iam: let drosera's Terraform role read betula's state key (betula#119)
- 2026-11-04 · [betula#154](https://github.com/lentago/betula/pull/154) — Export the Axiom token values for consumers to read from betula's state (#119 step 2)
- 2026-11-04 · [betula#153](https://github.com/lentago/betula/pull/153) — Terraform the Axiom tokens: exact import of the three consumer tokens (#119 step 1)

</details>

### Phase 3: the fleet on the display, and what stays open after ADR-0020

[brasenia#130](https://github.com/lentago/brasenia/issues/130) · opened 2026-10-30 · last activity 2026-11-04

> Tracking issue for the display's third phase (docs/concept.md, Phase 3: the governance snippet reaches every local Claude and the fleet, and panes arrive from real activity) and for the items left open after October's wall work.

Progress: **5/12** sub-issues closed · **5** PRs merged in the window

<details><summary>Work items — 5 of 12 closed</summary>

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

<details><summary>Merged PRs attributed (30d)</summary>

- 2026-11-04 · [kalmia#285](https://github.com/lentago/kalmia/pull/285) — docs(pub): record the first GitHub token seed in the rotation record
- 2026-11-04 · [kalmia#284](https://github.com/lentago/kalmia/pull/284) — pub: load a shared GitHub token into brasenia-prs and brasenia-focus (ADR-0021)
- 2026-11-04 · [brasenia#143](https://github.com/lentago/brasenia/pull/143) — Pane bus: make the author check atomic with the write (a new pane is renamed in whole; ADR-0022)
- 2026-11-04 · [brasenia#141](https://github.com/lentago/brasenia/pull/141) — README intro: the pane bus and compositor run, they are not the roadmap
- 2026-11-04 · [brasenia#138](https://github.com/lentago/brasenia/pull/138) — ADR-0021: a public-read-only GitHub token on pub for the PRs and focus producers

</details>

### Roadmap: platform-agnostic workers — Claude Code as one runtime behind the queue contract

[claytonia#47](https://github.com/lentago/claytonia/issues/47) · opened 2026-07-04 · last activity 2026-11-29

> Roadmap for claytonia's thesis: the queue contract (plain-file inbox, atomic claim, branch-and-PR-never-merge, per-project context, at-least-once delivery) is the product; Claude Code headless is today's only worker runtime, and another agent CLI should slot in as a peer runtime without changing the dispatch spec, the…

Progress: **14/21** sub-issues closed · checklist **1/3** · **31** PRs merged in the window

<details><summary>Work items — 14 of 21 closed</summary>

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

<details><summary>Checklist — 1 of 3 done</summary>

- ✅ The worker-runtime interface, written down. claim → checkout → run with project context → PR → log/metrics, as a document a second runtime…
- ⬜ Queue transport off the LAN. The NAS write-then-rename claim does not travel; a non-Proxmox or off-LAN runner needs a transport with the…
- ⬜ A second runtime, or a recorded decision not to build one. The acceptance test: it lands without a change to the dispatch spec or the…

</details>

<details><summary>Merged PRs attributed (30d)</summary>

- 2026-11-18 · [claytonia#241](https://github.com/lentago/claytonia/pull/241) — Runtime disclosure on agent PRs: footer and preamble attribution written by run-job
- 2026-11-13 · [claytonia#240](https://github.com/lentago/claytonia/pull/240) — Live-transcript links for Gemini and Codex jobs (claytonia half of drosera#305)
- 2026-11-13 · [claytonia#238](https://github.com/lentago/claytonia/pull/238) — cr-update: a per-runtime CLI update path
- 2026-11-13 · [.github#344](https://github.com/lentago/.github/pull/344) — ADR-0015: peer worker runtimes behind the queue contract; runner-PR disclosure wording
- 2026-11-13 · [claytonia#235](https://github.com/lentago/claytonia/pull/235) — Runtime and token fields in .meta and cr-emit; unknown cost as null
- 2026-11-13 · [drosera#327](https://github.com/lentago/drosera/pull/327) — Redact the value in the transcript secret scrub: capture only the value
- 2026-11-12 · [drosera#326](https://github.com/lentago/drosera/pull/326) — Ship Gemini and Codex runner transcripts through claytonia's labelled links
- 2026-11-12 · [drosera#324](https://github.com/lentago/drosera/pull/324) — Price Gemini and Codex runner jobs from pricing.json on the runner-fleet dashboard
- 2026-11-04 · [claytonia#220](https://github.com/lentago/claytonia/pull/220) — rt-codex: hand the key to Codex as CODEX_API_KEY, the name exec reads
- 2026-11-04 · [claytonia#214](https://github.com/lentago/claytonia/pull/214) — rt-gemini: keep the GitHub credential helper through Gemini's git overrides
- 2026-11-04 · [claytonia#219](https://github.com/lentago/claytonia/pull/219) — rt-codex: create Codex's home when a worker has none
- 2026-11-04 · [drosera#315](https://github.com/lentago/drosera/pull/315) — Show stat and bar-gauge splits of Loki instant queries as one value per row (#314)
- 2026-11-04 · [drosera#312](https://github.com/lentago/drosera/pull/312) — Runner Fleet: name stat values, drop the range zero fill, keep the Unpriced column (#303 follow-up)
- 2026-11-04 · [drosera#310](https://github.com/lentago/drosera/pull/310) — Claytonia — Runner Fleet: split jobs, failures, duration and cost by runtime, with an unknown cost state
- 2026-11-04 · [claytonia#208](https://github.com/lentago/claytonia/pull/208) — docs: the worker-runtime interface, as shipped for claude, gemini and codex (#47)
- 2026-11-04 · [claytonia#203](https://github.com/lentago/claytonia/pull/203) — rt-codex: Codex CLI adapter (#171)
- 2026-11-04 · [claytonia#207](https://github.com/lentago/claytonia/pull/207) — Gemini system settings owned by root, and a checkout cannot lift a job's turn cap (#205)
- 2026-11-04 · [claytonia#204](https://github.com/lentago/claytonia/pull/204) — rt-gemini: Gemini CLI adapter (#170)
- 2026-11-04 · [claytonia#202](https://github.com/lentago/claytonia/pull/202) — Finish the on-host rename: prevent_destroy back on, rebuild runbook in the repo (#65 PR C)
- 2026-11-04 · [claytonia#201](https://github.com/lentago/claytonia/pull/201) — Source the Claude token in rt-claude only (#170 prerequisite)
- 2026-11-02 · [claytonia#195](https://github.com/lentago/claytonia/pull/195) — terraform: rebuild claude-runner-5 (117) from runner image v3 (#65 R1)
- 2026-11-02 · [claytonia#194](https://github.com/lentago/claytonia/pull/194) — terraform: cut new workers from runner image v3 (part of #65)
- 2026-11-02 · [kalmia#270](https://github.com/lentago/kalmia/pull/270) — forge: replace the runner image's blanket sudoers rule with claytonia#177's narrow entries
- 2026-11-02 · [kalmia#269](https://github.com/lentago/kalmia/pull/269) — forge: the claytonia layer races claytonia-gitops' own timer for its lock, so the forced deploy can exit 0 having deployed nothing (v3 attempt 2 failed)
- 2026-11-02 · [kalmia#267](https://github.com/lentago/kalmia/pull/267) — forge: build.sh feeds scripts to pct exec on stdin, so a command that reads stdin silently ends the substrate (v3 build failed)
- 2026-11-02 · [claytonia#183](https://github.com/lentago/claytonia/pull/183) — Test stubs and bats for the runtime seam
- 2026-11-02 · [claytonia#182](https://github.com/lentago/claytonia/pull/182) — run-job: a session id is never empty, uuidgen or not
- 2026-11-02 · [claytonia#180](https://github.com/lentago/claytonia/pull/180) — Runtime key in the job spec, registry, runner.env and cr-submit, with runtime-scoped model precedence
- 2026-11-02 · [claytonia#175](https://github.com/lentago/claytonia/pull/175) — Extract the Claude invocation into bin/rt-claude with no behavior change
- 2026-11-02 · [kalmia#261](https://github.com/lentago/kalmia/pull/261) — forge: the runner substrate installs uuid-runtime, so workers have uuidgen (claytonia#179)
- 2026-11-02 · [kalmia#257](https://github.com/lentago/kalmia/pull/257) — forge: the claytonia runner image carries the Gemini and Codex CLIs (claytonia-runner-v3)

</details>

### Make never-merge a boundary: required check that blocks runner-App PRs without a human approval

[claytonia#117](https://github.com/lentago/claytonia/issues/117) · opened 2026-09-17 · last activity 2026-11-04

> From the 2026-09-17 agentic-patterns review (Claude-assisted), which compared claytonia with the published design of commercial and in-house background coding agents.

Progress: **2/2** sub-issues closed · **33** PRs merged in the window

<details><summary>Work items — 2 of 2 closed</summary>

- ✅ [.github#289](https://github.com/lentago/.github/issues/289) Require the agent-pr-gate context on every operating repo (claytonia#117 option A) _(opened 2026-10-30, closed 2026-11-02)_
- ✅ [shared-workflows#84](https://github.com/lentago/shared-workflows/issues/84) agent-pr-gate: a required check that fails on runner-App PRs without a human approving review (claytonia#117 option A) _(opened 2026-10-30, closed 2026-11-02)_

</details>

<details><summary>Merged PRs attributed (30d)</summary>

- 2026-11-04 · [claytonia#223](https://github.com/lentago/claytonia/pull/223) — docs: remove manual PVE pool step from provision/README.md (#212)
- 2026-11-04 · [claytonia#221](https://github.com/lentago/claytonia/pull/221) — docs: retitle fleet dashboard in README § Metrics
- 2026-11-04 · [claytonia#232](https://github.com/lentago/claytonia/pull/232) — docs: restore ADR-0008 acceptance and reconstruction dates
- 2026-11-04 · [claytonia#228](https://github.com/lentago/claytonia/pull/228) — docs: refresh runtime capture notes
- 2026-11-04 · [claytonia#226](https://github.com/lentago/claytonia/pull/226) — docs(test): update queue-tests workflow location
- 2026-11-04 · [shared-workflows#91](https://github.com/lentago/shared-workflows/pull/91) — PR-workflow text: arm the checked head; a runner-App PR needs a human approval (.github ADR-0014)
- 2026-11-02 · [.github#325](https://github.com/lentago/.github/pull/325) — Require agent-pr-gate on the kits, lupinus and monarda (#289)
- 2026-11-02 · [shared-workflows#98](https://github.com/lentago/shared-workflows/pull/98) — agent-pr-gate, part 2: a verdict check posted by a dedicated GitHub App and required by its integration ID
- 2026-11-02 · [.github#323](https://github.com/lentago/.github/pull/323) — agent-pr-gate environment on shared-workflows: main only, no admin bypass, with the gate App ID (#319)
- 2026-11-02 · [monarda#36](https://github.com/lentago/monarda/pull/36) — ci: vendor the agent-pr-gate (shared-workflows v1.6.0)
- 2026-11-02 · [lupinus#36](https://github.com/lentago/lupinus/pull/36) — ci: vendor the agent-pr-gate from shared-workflows v1.6.0
- 2026-11-02 · [.github#322](https://github.com/lentago/.github/pull/322) — Require agent-pr-gate on the 17 repos whose callers report it (#289)
- 2026-11-02 · [claytonia#193](https://github.com/lentago/claytonia/pull/193) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [site-pondviewlane-com#103](https://github.com/lentago/site-pondviewlane-com/pull/103) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [site-icecreamtofightwith-com#215](https://github.com/lentago/site-icecreamtofightwith-com/pull/215) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [uvularia#135](https://github.com/lentago/uvularia/pull/135) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [solidago#264](https://github.com/lentago/solidago/pull/264) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [site-lentago-dev#123](https://github.com/lentago/site-lentago-dev/pull/123) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [repo-template#33](https://github.com/lentago/repo-template/pull/33) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [osmunda#24](https://github.com/lentago/osmunda/pull/24) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [mitchella#33](https://github.com/lentago/mitchella/pull/33) — Add the agent-pr-gate caller (lentago/.github#289)
- 2026-11-02 · [kalmia#271](https://github.com/lentago/kalmia/pull/271) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [epigaea#566](https://github.com/lentago/epigaea/pull/566) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [drosera#307](https://github.com/lentago/drosera/pull/307) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [brasenia#132](https://github.com/lentago/brasenia/pull/132) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [betula#150](https://github.com/lentago/betula/pull/150) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [asclepias#29](https://github.com/lentago/asclepias/pull/29) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [.github#320](https://github.com/lentago/.github/pull/320) — Add the agent-pr-gate caller and move docs-check to v1.6.0 (lentago/.github#289)
- 2026-11-02 · [claytonia#191](https://github.com/lentago/claytonia/pull/191) — Keep the App private key out of the agent's reach: root-owned token broker
- 2026-11-02 · [shared-workflows#94](https://github.com/lentago/shared-workflows/pull/94) — agent-pr-gate: a required check that fails on runner-App PRs without a human approving review (claytonia#117 option A)
- 2026-11-02 · [claytonia#186](https://github.com/lentago/claytonia/pull/186) — cr-automerge: pin the reviewed head commit and re-check after later pushes
- 2026-11-02 · [claytonia#184](https://github.com/lentago/claytonia/pull/184) — gh-token: scope installation tokens to the job's repository and minimum permissions
- 2026-11-02 · [.github#309](https://github.com/lentago/.github/pull/309) — ADR-0014: the merge promise — humans approve agent PRs, policy-owned merges for routines and session-armed PRs

</details>

### Roadmap: multi-client telemetry pane — on-prem and solidago (AWS) as peer sources

[drosera#131](https://github.com/lentago/drosera/issues/131) · opened 2026-07-04 · last activity 2026-08-17

> Roadmap for drosera's shape: one live pane with every telemetry source as a peer client, the on-prem estate first and solidago (AWS) second, structured so that adding a source touches no other source's dashboards or Alloy config.

Progress: **0/7** sub-issues closed · checklist **0/3** · **1** PR merged in the window

<details><summary>Work items — 0 of 7 closed</summary>

- ⬜ [drosera#93](https://github.com/lentago/drosera/issues/93) feat(alloy): attach runid label to the transcript stream from the <sid>.runid sidecar _(opened 2026-06-19)_
- ⬜ [drosera#101](https://github.com/lentago/drosera/issues/101) Heartbeat blind spot: tool-less reasoning turns show no activity while tokens burn _(opened 2026-07-01)_
- ⬜ [drosera#103](https://github.com/lentago/drosera/issues/103) Scrape node_exporter on the Firewalla via Alloy (bring the gateway into node dashboards) _(opened 2026-07-02)_
- ⬜ [drosera#165](https://github.com/lentago/drosera/issues/165) New-domain radar: alert when an IoT/smart-home device queries a never-before-seen domain (migrated from betula#11) _(opened 2026-07-20)_
- ⬜ [drosera#198](https://github.com/lentago/drosera/issues/198) Threat Weather: anonymized daily network weather report _(opened 2026-08-16)_
- ⬜ [drosera#200](https://github.com/lentago/drosera/issues/200) Queue SLO for the agent fleet (pickup latency) + burn alert _(opened 2026-08-16)_
- ⬜ [drosera#204](https://github.com/lentago/drosera/issues/204) Main-branch workflow failures notify nobody — alert on red deploys/applies _(opened 2026-08-17)_

</details>

<details><summary>Checklist — 0 of 3 done</summary>

- ⬜ Structure by source. The repo is organised by mechanism (alloy/, dashboards/, terraform/); the on-prem tree and the solidago set sit side…
- ⬜ Core, named. What is shared: the Grafana Cloud stack config, the Lentago folder and frozen dashboard UIDs (ADR-0007), the label discipline…
- ⬜ The acceptance test, run once. Add the next source (the Firewalla host itself, [#103](https://github.com/lentago/drosera/issues/103), is the candidate) without editing an existing source's…

</details>

<details><summary>Merged PRs attributed (30d)</summary>

- 2026-11-12 · [drosera#326](https://github.com/lentago/drosera/pull/326) — Ship Gemini and Codex runner transcripts through claytonia's labelled links

</details>

### Get Grafana Cloud billable series back under the 90% cap alert

[drosera#330](https://github.com/lentago/drosera/issues/330) · opened 2026-11-13 · last activity 2026-11-19

> As the Lentago operator, I want Grafana Cloud billable series back under the 90% line of the included free-tier series, so that the "Grafana Cloud billable series near cap" alert resolves and I keep real headroom for new series before ingestion is at risk.

Progress: **1/1** sub-issues closed · checklist **3/4** · **5** PRs merged in the window

<details><summary>Work items — 1 of 1 closed</summary>

- ✅ [drosera#332](https://github.com/lentago/drosera/issues/332) ha_trim: drop the UGREEN NAS sensors, keeping the three the Neptune NAS dashboard reads _(opened 2026-11-13, closed 2026-11-13)_

</details>

<details><summary>Checklist — 3 of 4 done</summary>

- ✅ ha\_trim drops sensor.ugreen\_nas\_ series; after deploy, count({job="homeassistant", entity=~"sensor\\\\.ugreen\_nas\_."}) returns no data. —…
- ✅ Docs (config comment, README, docs/metrics-flow.md) describe the NAS drop. — done in [#331](https://github.com/lentago/drosera/issues/331).
- ✅ Blackbox cadence: either the operator approved 60s and it is applied with the ADR-0005 amendment and rule-window check above, or the…
- ⬜ grafanacloud\_org\_metrics\_billable\_series / grafanacloud\_org\_metrics\_included\_series reads under 0.90 a day after the last change lands, and…

</details>

<details><summary>Merged PRs attributed (30d)</summary>

- 2026-11-19 · [drosera#337](https://github.com/lentago/drosera/pull/337) — Keep the push-alloy-config test off real hosts (#330)
- 2026-11-19 · [drosera#336](https://github.com/lentago/drosera/pull/336) — Add push-alloy-config.sh to roll the host Alloy config without touching credentials (#330)
- 2026-11-19 · [drosera#335](https://github.com/lentago/drosera/pull/335) — Trim 704 more unread node series in the host Alloy (#330)
- 2026-11-13 · [drosera#331](https://github.com/lentago/drosera/pull/331) — ha_trim: drop the UGREEN NAS sensors no panel reads
- 2026-11-12 · [drosera#323](https://github.com/lentago/drosera/pull/323) — Drop per-guest virtual interface series in the host Alloy node trim

</details>

### Signage: cards, labels and sheets posted at the point of use

[epigaea#548](https://github.com/lentago/epigaea/issues/548) · opened 2026-10-31 · last activity 2026-11-30

> Make the paper half of every automation a first-class, versioned surface.

Progress: **0/1** sub-issues closed · checklist **14/15** · **9** PRs merged in the window

<details><summary>Work items — 0 of 1 closed</summary>

- ⬜ [epigaea#596](https://github.com/lentago/epigaea/issues/596) Signage: a 3 by 5 card form, or keep 3 by 5 prints off the books _(opened 2026-11-20)_

</details>

<details><summary>Checklist — 14 of 15 done</summary>

- ✅ Cards for the remaining controls (all four merged and published 2026-10-31: [#553](https://github.com/lentago/epigaea/issues/553), [#554](https://github.com/lentago/epigaea/issues/554), [#555](https://github.com/lentago/epigaea/issues/555), [#558](https://github.com/lentago/epigaea/issues/558)), one PR per control, each read against…
  - ✅ Office ZEN77 paddle: [#553](https://github.com/lentago/epigaea/issues/553), merged 2026-10-31, published at /cards/office-wall-switch/; declares two packages since it prints the scene list…
  - ✅ Sonoff Button 2 (office scene button): [#554](https://github.com/lentago/epigaea/issues/554), merged 2026-10-31, published at /cards/office-scene-button/.
  - ✅ Meeting button: [#558](https://github.com/lentago/epigaea/issues/558), merged 2026-10-31, published at /cards/meeting-button/. A second press ends the meeting (Chris, 2026-10-31); the…
  - ✅ Sonoff Button 1 (downstairs lights button): [#555](https://github.com/lentago/epigaea/issues/555), merged 2026-10-31, published at /cards/downstairs-lights-button/. Widened the contract to…
- ✅ Index page: a generated listing at /cards/ (at /signage/ once a second type exists) built from the index tables, so a phone can find any…
- ✅ Signage-to-package check in CI: fail a PR that changes a package named by a signage meta tag without touching that signage, and one whose…
- ✅ PDF export in CI: render each piece to PDF so a facility without a browser on the printer PC still gets the same output; publish the PDF…
- ✅ QR codes on cards: each card carries a QR to its own live URL, so the printed copy always points at the current one. Generated by a script…
- ✅ Label type: the contract and the first label, for the Tap Dial (its name, "see the card on the fridge", the short URL or QR). Settles open…
- ✅ Sheet type: the contract and the first sheet. Candidate: the meeting indicator placard for the hallway ("red light means a meeting is on…
- ✅ One stylesheet, one source: shared type scale, accent and cut lines across the three types without introducing a build step; the reference…
  - ✅ Fixed: three of the five cards printed taller than the 7 by 5 contract ([#560](https://github.com/lentago/epigaea/issues/560), closed by [#563](https://github.com/lentago/epigaea/issues/563) on 2026-10-31). New guard…
- ⬜ Facilities-kit extraction: decide what generalises (the contract, the publisher, the index generator, the CI check, the three templates)…
- ✅ ROADMAP.md and README ([#549](https://github.com/lentago/epigaea/issues/549), merged 2026-10-31 as a82c7ab): § Instruction cards is now § Signage pointing here; the README says signage…

</details>

<details><summary>Merged PRs attributed (30d)</summary>

- 2026-11-30 · [.github#387](https://github.com/lentago/.github/pull/387) — Fleet reports: opened dates and collapsible epic work-item lists
- 2026-11-04 · [epigaea#577](https://github.com/lentago/epigaea/pull/577) — feat(signage): one shared stylesheet, copied into every piece and checked in CI
- 2026-11-04 · [epigaea#575](https://github.com/lentago/epigaea/pull/575) — feat(signage): add the label type, a label-maker strip and a sheet label, with the Tap Dial's label
- 2026-11-04 · [epigaea#571](https://github.com/lentago/epigaea/pull/571) — feat(signage): a QR code on every card and sheet that opens its own live page
- 2026-11-04 · [epigaea#574](https://github.com/lentago/epigaea/pull/574) — feat(signage): render every piece to PDF in CI and publish it beside the HTML
- 2026-11-04 · [epigaea#576](https://github.com/lentago/epigaea/pull/576) — fix(gitops): treat scripts/*.py as a no-op instead of a full Core restart
- 2026-11-04 · [epigaea#573](https://github.com/lentago/epigaea/pull/573) — feat(signage): an index page listing every piece by room
- 2026-11-04 · [epigaea#572](https://github.com/lentago/epigaea/pull/572) — feat(signage): check signage meta tags against the files they name
- 2026-11-04 · [epigaea#570](https://github.com/lentago/epigaea/pull/570) — feat(signage): add the sheet type with the hallway meeting-light placard; move cards under signage/

</details>

### SMS awareness: a near-real-time two-way copy of the phone's messages

[epigaea#625](https://github.com/lentago/epigaea/issues/625) · opened 2026-11-30 · last activity 2026-11-30

> As the Lentago operator, I want a near-real-time, two-way copy of the phone's text messages (received and sent, SMS, MMS and RCS), so that the texts-to-answer list clears itself when a reply goes out and nothing depends on one notification at a time.

Progress: **0/4** sub-issues closed · **5** PRs merged in the window

<details><summary>Work items — 0 of 4 closed</summary>

- ⬜ [epigaea#598](https://github.com/lentago/epigaea/issues/598) sms_answered is stale: replies are not being recorded _(opened 2026-11-23)_
- ⬜ [epigaea#601](https://github.com/lentago/epigaea/issues/601) SMS awareness: spike a Google Messages linked-device bridge for a near-real-time two-way copy _(opened 2026-11-24)_
- ⬜ [epigaea#607](https://github.com/lentago/epigaea/issues/607) SMS awareness: spike Android's official RCS archival interface with a non-partner app _(opened 2026-11-28)_
- ⬜ [epigaea#608](https://github.com/lentago/epigaea/issues/608) SMS awareness: spike a two-way SMS/MMS copy with RCS turned off _(opened 2026-11-28)_

</details>

<details><summary>Merged PRs attributed (30d)</summary>

- 2026-11-29 · [kalmia#388](https://github.com/lentago/kalmia/pull/388) — terraform: workstation VMs (102, 104) to the workstation profile (#371)
- 2026-11-29 · [kalmia#394](https://github.com/lentago/kalmia/pull/394) — terraform: retire android-bench (CT 129) (#381)
- 2026-11-29 · [kalmia#380](https://github.com/lentago/kalmia/pull/380) — terraform: android-bench (CT 129), a disposable Android emulator bench for the SMS spikes
- 2026-11-29 · [kalmia#369](https://github.com/lentago/kalmia/pull/369) — docs: per-class guest profiles (ADR-0007), profiles reference and gap table
- 2026-11-23 · [epigaea#599](https://github.com/lentago/epigaea/pull/599) — SMS flags: staleness guard for the reply signal

</details>

### Roadmap: provisioning clients beyond Ansible-on-workstations — VMs and containers as peer targets

[kalmia#20](https://github.com/lentago/kalmia/issues/20) · opened 2026-07-04 · last activity 2026-11-29

> Roadmap for kalmia's shape: a provisioning system whose target classes are peer clients sharing conventions (the idempotency contract, the profile and toggle model, the secrets posture) without sharing implementation, so adding a target class touches no existing one.

Progress: **0/7** sub-issues closed · checklist **0/3** · **3** PRs merged in the window

<details><summary>Work items — 0 of 7 closed</summary>

- ⬜ [drosera#194](https://github.com/lentago/drosera/issues/194) Adopt grafana-stack (LXC 105) guest capacity from kalmia _(opened 2026-08-14)_
- ⬜ [kalmia#51](https://github.com/lentago/kalmia/issues/51) Guarantee vzdump coverage for every Terraform-enforced guest (CT 113 had none) _(opened 2026-07-13)_
- ⬜ [kalmia#108](https://github.com/lentago/kalmia/issues/108) Forge: golden images with receipts (checksums, SBOM, provenance) _(opened 2026-08-16)_
- ⬜ [kalmia#124](https://github.com/lentago/kalmia/issues/124) Retire CT 113 (n8n LXC) after the osmunda burn-in window _(opened 2026-08-18)_
- ⬜ [kalmia#230](https://github.com/lentago/kalmia/issues/230) containers: remove or refuse the docker snap, which takes over apt docker-ce's socket _(opened 2026-10-30)_
- ⬜ [kalmia#231](https://github.com/lentago/kalmia/issues/231) k3s install as a kalmia role: take the k3s guests (119, 122) to a joined cluster, with the unprivileged-LXC accommodations — 0/1 sub-issues closed _(opened 2026-10-30)_
  - ⬜ [osmunda#4](https://github.com/lentago/osmunda/issues/4) osmunda's node-provisioning disclaimer points at kalmia's k3s role by name (the install lives in kalmia#231) _(opened 2026-08-21)_

</details>

<details><summary>Checklist — 0 of 3 done</summary>

- ⬜ The shared conventions, written once. Idempotency, the profile and toggle model, the secrets posture (lentago/.github ADR-0011) as a short…
- ⬜ The acceptance test, run. The next class (donated hardware, [#107](https://github.com/lentago/kalmia/issues/107), with the OS stance in [#151](https://github.com/lentago/kalmia/issues/151)) lands without a change to the workstation…
- ⬜ Image classes beyond the runner. The forge README's roadmap: workstation, container and server classes, each with receipts ([#108](https://github.com/lentago/kalmia/issues/108)).

</details>

<details><summary>Merged PRs attributed (30d)</summary>

- 2026-11-29 · [lupinus#44](https://github.com/lentago/lupinus/pull/44) — Define "rung" once in the guide; correct three tier registry facts
- 2026-11-29 · [kalmia#404](https://github.com/lentago/kalmia/pull/404) — terraform: cpuunits = 100 on service containers via the service profile
- 2026-11-29 · [kalmia#400](https://github.com/lentago/kalmia/pull/400) — terraform: k3s nodes (119, 122) to the k8s_node profile; pin MACs, record addressing

</details>

### Guest target profiles: a target configuration per guest class, derived from its purpose, with every guest codified against it

[kalmia#367](https://github.com/lentago/kalmia/issues/367) · opened 2026-11-28 · last activity 2026-11-29

> The guests on homelab-cluster came from hand builds, community-scripts installers and Terraform, and were imported as they stood.

Progress: **3/6** sub-issues closed · **14** PRs merged in the window

<details><summary>Work items — 3 of 6 closed</summary>

- ⬜ [kalmia#350](https://github.com/lentago/kalmia/issues/350) In-pool static guest IPs have no Firewalla reservation (brasenia .19) _(opened 2026-11-22)_
- ⬜ [kalmia#358](https://github.com/lentago/kalmia/issues/358) Testbeds (VMs 120, 121): CPU model hides AVX2 from provisioning tests; a config change needs a re-taken pristine _(opened 2026-11-28)_
- ⬜ [kalmia#366](https://github.com/lentago/kalmia/issues/366) pve5: NVMe sustained writes down to ~160–190 MB/s with the thin pool 81% full (pve4's identical drive: 230–290) _(opened 2026-11-28)_
- ✅ [kalmia#374](https://github.com/lentago/kalmia/issues/374) terraform: service LXCs (105, 113, 114, 118, 125, 128) to the service profile: class tags, cpuunits codified _(opened 2026-11-28, closed 2026-11-29)_
- ✅ [kalmia#375](https://github.com/lentago/kalmia/issues/375) terraform: k3s nodes (119, 122) to the cluster-node profile: class tags, cpuunits codified, MACs pinned _(opened 2026-11-28, closed 2026-11-29)_
- ✅ [kalmia#376](https://github.com/lentago/kalmia/issues/376) k3s nodes (119, 122): stable addressing instead of plain DHCP (decision: Firewalla reservation or static IP) _(opened 2026-11-28, closed 2026-11-29)_

</details>

<details><summary>Merged PRs attributed (30d)</summary>

- 2026-11-29 · [kalmia#404](https://github.com/lentago/kalmia/pull/404) — terraform: cpuunits = 100 on service containers via the service profile
- 2026-11-29 · [kalmia#400](https://github.com/lentago/kalmia/pull/400) — terraform: k3s nodes (119, 122) to the k8s_node profile; pin MACs, record addressing
- 2026-11-29 · [kalmia#388](https://github.com/lentago/kalmia/pull/388) — terraform: workstation VMs (102, 104) to the workstation profile (#371)
- 2026-11-29 · [kalmia#389](https://github.com/lentago/kalmia/pull/389) — terraform: guests-weekly skips CI runners (not 115), agent workers (#377)
- 2026-11-29 · [kalmia#390](https://github.com/lentago/kalmia/pull/390) — terraform: resource pools per purpose for the PVE Pool View (#387)
- 2026-11-29 · [kalmia#386](https://github.com/lentago/kalmia/pull/386) — terraform: CI runner LXCs to cpuunits 50, pin CT 115's MAC (#373)
- 2026-11-29 · [kalmia#385](https://github.com/lentago/kalmia/pull/385) — PVE tags and Notes: workload metadata taxonomy for the dashboard (tier, area, backup, constraints; tag-style colours)
- 2026-11-29 · [kalmia#383](https://github.com/lentago/kalmia/pull/383) — terraform: HAOS (100) to the appliance profile: protection, class tags, startup order 1, balloon/vga/hotplug codified
- 2026-11-29 · [kalmia#378](https://github.com/lentago/kalmia/pull/378) — terraform: express guest class profiles once (profiles.tf locals), plan shows no changes
- 2026-11-29 · [kalmia#380](https://github.com/lentago/kalmia/pull/380) — terraform: android-bench (CT 129), a disposable Android emulator bench for the SMS spikes
- 2026-11-29 · [kalmia#369](https://github.com/lentago/kalmia/pull/369) — docs: per-class guest profiles (ADR-0007), profiles reference and gap table
- 2026-11-29 · [kalmia#368](https://github.com/lentago/kalmia/pull/368) — terraform: VMs 100/102/104 cpu flags +md-clear +ssbd (#365)
- 2026-11-28 · [kalmia#362](https://github.com/lentago/kalmia/pull/362) — terraform: VMs 100/102/104 cpu Broadwell-noTSX-IBRS (#361)
- 2026-11-22 · [kalmia#351](https://github.com/lentago/kalmia/pull/351) — terraform: record the kiosk-sim Firewalla reservation

</details>

### Session launchers and the session host: finish the move to xubuntu-ws and close the standing gaps

[kalmia#406](https://github.com/lentago/kalmia/issues/406) · opened 2026-11-30 · last activity 2026-11-30

> As the Lentago operator, I want the session launchers (standing, director) to start, name and re-point sessions reliably on the session host, so that the Director and the Engineering Managers can be run from one hosted workstation without hand repair.

Progress: **0/6** sub-issues closed · **6** PRs merged in the window

<details><summary>Work items — 0 of 6 closed</summary>

- ⬜ [kalmia#247](https://github.com/lentago/kalmia/issues/247) standing: concurrent first launches race on new-session; one EM silently not started _(opened 2026-10-31)_
- ⬜ [kalmia#258](https://github.com/lentago/kalmia/issues/258) standing: a running EM can't find a replacement Director; add a fallback order and `standing redirect` _(opened 2026-11-02)_
- ⬜ [kalmia#277](https://github.com/lentago/kalmia/issues/277) docs: record that standing and director start sessions with Remote Control by default, and the opt-out _(opened 2026-11-02)_
- ⬜ [kalmia#286](https://github.com/lentago/kalmia/issues/286) Host the Director and standing EMs on xubuntu-ws: resize VM 102 and provision it as the session host _(opened 2026-11-04)_
- ⬜ [kalmia#290](https://github.com/lentago/kalmia/issues/290) standing: repeatable test for the model-selection helpers (effective_model / claude_argv) _(opened 2026-11-05)_
- ⬜ [kalmia#332](https://github.com/lentago/kalmia/issues/332) Host-qualify names of ad-hoc claude sessions _(opened 2026-11-19)_

</details>

<details><summary>Merged PRs attributed (30d)</summary>

- 2026-11-19 · [kalmia#336](https://github.com/lentago/kalmia/pull/336) — common: retire legacy one-line Docker and VS Code apt sources
- 2026-11-19 · [kalmia#334](https://github.com/lentago/kalmia/pull/334) — dev_host and viewer_host roles: codify the xubuntu-ws extras, guard the ThinkPad
- 2026-11-19 · [kalmia#333](https://github.com/lentago/kalmia/pull/333) — terraform: grow xubuntu-ws (VM 102) disk 64 -> 96 GiB
- 2026-11-12 · [kalmia#317](https://github.com/lentago/kalmia/pull/317) — common: manage the global git ignore file
- 2026-11-05 · [kalmia#287](https://github.com/lentago/kalmia/pull/287) — Resize xubuntu-ws (VM 102) to 16 GiB and 6 vCPU (#286, step 1)
- 2026-11-02 · [kalmia#273](https://github.com/lentago/kalmia/pull/273) — standing: color each session by level and repo for at-a-glance switching

</details>

### Epic: adoption guide — Phase 3 (receipts for the four near-Kits)

[lupinus#40](https://github.com/lentago/lupinus/issues/40) · opened 2026-11-04 · last activity 2026-11-29

> Phase 2 (#33) closed on 2026-11-04 when #9 landed, with the four near-Kit rows in guide/tiers.md marked provisional instead of receipted.

Progress: **0/4** sub-issues closed · **2** PRs merged in the window

<details><summary>Work items — 0 of 4 closed</summary>

- ⬜ [.github#331](https://github.com/lentago/.github/issues/331) Adoption receipt: one recorded run of the lock-in ledger from a clean clone _(opened 2026-11-04)_
- ⬜ [drosera#309](https://github.com/lentago/drosera/issues/309) Adoption receipt: one timed drill of the status page to a Pages target _(opened 2026-11-04)_
- ⬜ [kalmia#281](https://github.com/lentago/kalmia/issues/281) Adoption receipt: a runbook of record and one recorded drill for the Ansible workstation layer _(opened 2026-11-04)_
- ⬜ [osmunda#26](https://github.com/lentago/osmunda/issues/26) Adoption receipt: commit the 2026-08-17 EKS drill timings as a receipt under receipts/ _(opened 2026-11-04)_

</details>

<details><summary>Merged PRs attributed (30d)</summary>

- 2026-11-29 · [lupinus#44](https://github.com/lentago/lupinus/pull/44) — Define "rung" once in the guide; correct three tier registry facts
- 2026-11-04 · [lupinus#43](https://github.com/lentago/lupinus/pull/43) — Reconcile the single-file ADOPTION.md template with the INTAKE/DRY-RUN split the exemplar uses

</details>

### Roadmap to MVP: prove the desk, file on the user's behalf, run it unattended

[mitchella#31](https://github.com/lentago/mitchella/issues/31) · opened 2026-10-30 · last activity 2026-11-29

> Tracking issue for ROADMAP.md, so the three milestones show their progress as sub-issues.

Progress: **2/12** sub-issues closed · **3** PRs merged in the window

<details><summary>Work items — 2 of 12 closed</summary>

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

<details><summary>Merged PRs attributed (30d)</summary>

- 2026-11-29 · [mitchella#36](https://github.com/lentago/mitchella/pull/36) — StandingProvider: a standing row past its valid_until or 24 hours, or dated in the future, is stale and unknown
- 2026-11-04 · [mitchella#34](https://github.com/lentago/mitchella/pull/34) — Exercise the real API path end to end
- 2026-11-02 · [uvularia#122](https://github.com/lentago/uvularia/pull/122) — Ask: require a valid source for an answered reply; call it source-linked; disclose question logging

</details>

### Site callers: deploy.yml header comments name a stale site-deploy version

[shared-workflows#117](https://github.com/lentago/shared-workflows/issues/117) · opened 2026-11-30 · last activity 2026-11-30

> As a maintainer reading a site repo's deploy.yml, I want its header comment to stay true when the site-deploy.yml pin moves, so that the comment never names a version the caller no longer uses.

Progress: **0/3** sub-issues closed · **0** PRs merged in the window

<details><summary>Work items — 0 of 3 closed</summary>

- ⬜ [site-icecreamtofightwith-com#217](https://github.com/lentago/site-icecreamtofightwith-com/issues/217) deploy.yml header comment names site-deploy @ v1.2.3; the pin is @v1.5.1 _(opened 2026-11-02)_
- ⬜ [site-lentago-dev#121](https://github.com/lentago/site-lentago-dev/issues/121) deploy.yml header names a stale site-deploy version _(opened 2026-11-02)_
- ⬜ [site-pondviewlane-com#104](https://github.com/lentago/site-pondviewlane-com/issues/104) deploy.yml header comment names site-deploy @ v1.2.3; the pin is @v1.5.1 _(opened 2026-11-02)_

</details>

### Template repositories: sync on merge (shipped 2026-10-06), drift, and their upkeep — epic

[uvularia#28](https://github.com/lentago/uvularia/issues/28) · opened 2026-10-03 · last activity 2026-11-29

> The App's push-allowlist entry on the three template repositories is still live-only; that is lentago/.github#225, under the secrets epic lentago/.github#286.

Progress: **3/10** sub-issues closed · **13** PRs merged in the window

<details><summary>Work items — 3 of 10 closed</summary>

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

<details><summary>Merged PRs attributed (30d)</summary>

- 2026-11-29 · [uvularia#152](https://github.com/lentago/uvularia/pull/152) — build(site): extend astro strict tsconfig in templates/site
- 2026-11-04 · [uvularia-demo-site#10](https://github.com/lentago/uvularia-demo-site/pull/10) — Template update: lentago/uvularia-site-template@f72f21f
- 2026-11-04 · [uvularia-demo-ask-rules#19](https://github.com/lentago/uvularia-demo-ask-rules/pull/19) — Template update: lentago/uvularia-rules-template@a4ac573
- 2026-11-04 · [uvularia-demo-records#25](https://github.com/lentago/uvularia-demo-records/pull/25) — Template update: lentago/uvularia-records-template@0d38258
- 2026-11-04 · [uvularia#138](https://github.com/lentago/uvularia/pull/138) — Intake hint and validator: source.file is a path from the repository root, library/ included
- 2026-11-04 · [uvularia-demo-site#8](https://github.com/lentago/uvularia-demo-site/pull/8) — Install the template update door (lentago/uvularia ADR-0003)
- 2026-11-04 · [uvularia-demo-ask-rules#17](https://github.com/lentago/uvularia-demo-ask-rules/pull/17) — Install the template update door (lentago/uvularia ADR-0003)
- 2026-11-04 · [uvularia-demo-records#23](https://github.com/lentago/uvularia-demo-records/pull/23) — Install the template update door (lentago/uvularia ADR-0003)
- 2026-11-04 · [uvularia#137](https://github.com/lentago/uvularia/pull/137) — Update door: fail closed on a bad base, an uncommitted file in the way, or an unreadable branch list; recover a half-finished run
- 2026-11-04 · [uvularia#136](https://github.com/lentago/uvularia/pull/136) — Template upgrade path: an update door that opens a pull request in the client's repository (ADR-0003)
- 2026-11-02 · [uvularia#124](https://github.com/lentago/uvularia/pull/124) — Massachusetts pack: proxy labels, 2027 holidays, no-data on a missing holiday year, and a fixed-date rule kind
- 2026-11-02 · [uvularia#119](https://github.com/lentago/uvularia/pull/119) — templates: add an MIT LICENSE to the three template subtrees
- 2026-11-02 · [uvularia#121](https://github.com/lentago/uvularia/pull/121) — Board standing: re-evaluate on a schedule and show when it was evaluated

</details>

---

## Closed in the last 90 days — 13

| Closed | Epic | Opened | Sub-issues | Still open underneath | PRs (30d) |
|--------|------|--------|-----------:|----------------------:|----------:|
| 2026-11-29 | [monarda#18](https://github.com/lentago/monarda/issues/18) Rung 2: the plain organization site, with a rescue import and editing without git — epic | 2026-10-12 | 5 | 0 | 3 |
| 2026-11-04 | [.github#234](https://github.com/lentago/.github/issues/234) Enable Dependabot security updates fleet-wide (codified in terraform) | 2026-10-07 | 4 | 0 | 1 |
| 2026-11-04 | [.github#237](https://github.com/lentago/.github/issues/237) Retire DeepWiki across the fleet | 2026-10-07 | 0 | 0 | 0 |
| 2026-11-04 | [lupinus#33](https://github.com/lentago/lupinus/issues/33) Epic: adoption guide — Phase 2 (receipts for the near-Kits, and the template reconciled) | 2026-10-30 | 2 | 0 | 3 |
| 2026-11-02 | [solidago#180](https://github.com/lentago/solidago/issues/180) Hardening backlog from tf-lint's first trivy run (ECR immutability, CI-role least-privilege, SNS encryption) | 2026-08-17 | 3 | **2** | 5 |
| 2026-10-30 | [kalmia#63](https://github.com/lentago/kalmia/issues/63) Complete the lunaria → brasenia rename through runtime | 2026-07-21 | 0 | 0 | 2 |
| 2026-10-28 | [brasenia#12](https://github.com/lentago/brasenia/issues/12) Second functional path: Cast-native rendering, then deprecate and turn down the Roku/HLS chain | 2026-08-14 | 0 | 0 | 0 |
| 2026-10-14 | [.github#269](https://github.com/lentago/.github/issues/269) Scrub "homelab" and kin: the on-prem half of the estate is "on-prem" | 2026-10-14 | 0 | 0 | 0 |
| 2026-10-13 | [.github#257](https://github.com/lentago/.github/issues/257) Adopt the six-promise map (ADR-0012) — rollout epic | 2026-10-12 | 0 | 0 | 0 |
| 2026-10-13 | [brasenia#26](https://github.com/lentago/brasenia/issues/26) Phase 2: pane bus, compositor, and the first live panes (Cast-first) | 2026-10-07 | 0 | 0 | 0 |
| 2026-10-13 | [drosera#251](https://github.com/lentago/drosera/issues/251) Change pipeline: see every merge travel from push to live, keyed by commit SHA | 2026-10-07 | 1 | **1** | 0 |
| 2026-10-13 | [lupinus#4](https://github.com/lentago/lupinus/issues/4) Epic: adoption guide — Phase 1 (launch set: solidago + monarda) | 2026-08-21 | 5 | 0 | 0 |
| 2026-10-04 | [.github#192](https://github.com/lentago/.github/issues/192) Epic: reposition every reader-facing surface to the pro-bono practice, one reader, one voice (ADR-0008) | 2026-09-30 | 0 | 0 | 0 |

A closed epic with open sub-issues is a hand-off: the work was spun out and still owes a result. Each closed epic's work items follow, newest closure first.

<details><summary><b>monarda#18</b> · Rung 2: the plain organization site, with a rescue import and editing without git — epic · opened 2026-10-12 · closed 2026-11-29 · 5 of 5 work items closed</summary>

- ✅ [lupinus#39](https://github.com/lentago/lupinus/issues/39) Cite monarda's rung-2 receipt in the tiers.md monarda row _(opened 2026-11-04, closed 2026-11-04)_
- ✅ [monarda#22](https://github.com/lentago/monarda/issues/22) Rung 2: the plain organization site page set (home, about, programs, events, donate, contact) _(opened 2026-10-12, closed 2026-10-12)_
- ✅ [monarda#23](https://github.com/lentago/monarda/issues/23) Rescue import: WordPress and Squarespace exports to rung-2 Markdown; Wayback as the last resort _(opened 2026-10-12, closed 2026-10-12)_
- ✅ [monarda#24](https://github.com/lentago/monarda/issues/24) Editing without git: a git-backed editor (Sveltia CMS or Pages CMS) in front of the organization's own repository _(opened 2026-10-12, closed 2026-10-12)_
- ✅ [monarda#39](https://github.com/lentago/monarda/issues/39) Rung-2 drill: switch the rung-1 drill site to rung 2, time it, and record its receipt _(opened 2026-11-04, closed 2026-11-04)_

</details>

<details><summary>Checklist — 4 of 4 done</summary>

- ✅ [#22](https://github.com/lentago/monarda/issues/22) — the rung-2 page set, same bones as rung 1, accessibility gate on every page, a separately timed rung-2 drill in DRY-RUN.md — [#26](https://github.com/lentago/monarda/issues/26)…
- ✅ [#23](https://github.com/lentago/monarda/issues/23) — rescue import runbook and script (WordPress, Squarespace; Wayback last resort; explicit loss lists) — [#28](https://github.com/lentago/monarda/issues/28), merged 2026-10-12
- ✅ [#24](https://github.com/lentago/monarda/issues/24) — editing without git (Sveltia CMS recommended, Pages CMS alternative; optional layer, nothing hosted by us) — [#27](https://github.com/lentago/monarda/issues/27), merged 2026-10-12
- ✅ Run the rung-2 drill as an adopter outside the org and record its receipt under receipts/, then update the lupinus picker row — [#39](https://github.com/lentago/monarda/issues/39) (closed…

</details>

<details><summary><b>.github#234</b> · Enable Dependabot security updates fleet-wide (codified in terraform) · opened 2026-10-07 · closed 2026-11-04 · 4 of 4 work items closed</summary>

- ✅ [monarda#11](https://github.com/lentago/monarda/issues/11) Clear the npm security-alert backlog; add npm to dependabot.yml _(opened 2026-10-07, closed 2026-11-29)_
- ✅ [site-icecreamtofightwith-com#198](https://github.com/lentago/site-icecreamtofightwith-com/issues/198) Clear the npm security-alert backlog (45 open, 42 patchable) _(opened 2026-10-07, closed 2026-11-29)_
- ✅ [uvularia#81](https://github.com/lentago/uvularia/issues/81) http-cache-semantics GHSA-ch52-4w7c-c8xp: no patched release; not reachable in static builds _(opened 2026-10-07, closed 2026-11-29)_
- ✅ [uvularia#102](https://github.com/lentago/uvularia/issues/102) Dependabot alert 27: http-cache-semantics in templates/site, no fix yet _(opened 2026-10-12, closed 2026-11-29)_

</details>

<details><summary><b>.github#237</b> · Retire DeepWiki across the fleet · opened 2026-10-07 · closed 2026-11-04 · checklist 6 of 7 done</summary>

- ✅ [#238](https://github.com/lentago/.github/issues/238) (merged 2026-10-07) — .github PR: generator, canonical footer, profile, homepages, own README, regenerated header blocks, ADR-0010
- ✅ per-repo PRs (badge + section + footer) — all merged 2026-10-07: [betula#127](https://github.com/lentago/betula/issues/127), [brasenia#24](https://github.com/lentago/brasenia/issues/24), [claytonia#135](https://github.com/lentago/claytonia/issues/135)…
- ✅ coderabbit: footer only — [coderabbit#4](https://github.com/lentago/coderabbit/issues/4) (merged 2026-10-07)
- ✅ asclepias: delete Lab 00 and its links, day-one step 4, glossary/pattern-catalog rows, CLAUDE.md, README — [asclepias#15](https://github.com/lentago/asclepias/issues/15) (also the…
- ✅ lupinus: CLAUDE.md, six story footers, README — [lupinus#16](https://github.com/lentago/lupinus/issues/16) (merged 2026-10-07)
- ✅ local deepwiki MCP server removed (2026-10-07)
- ⬜ Chris: uninstall the devin-ai-integration org app

</details>

<details><summary><b>lupinus#33</b> · Epic: adoption guide — Phase 2 (receipts for the near-Kits, and the template reconciled) · opened 2026-10-30 · closed 2026-11-04 · 2 of 2 work items closed</summary>

- ✅ [lupinus#8](https://github.com/lentago/lupinus/issues/8) Kit rows carry no receipt: mark them provisional or demote until a drill is recorded _(opened 2026-10-01, closed 2026-11-02)_
- ✅ [lupinus#9](https://github.com/lentago/lupinus/issues/9) Reconcile the single-file ADOPTION.md template with the INTAKE/DRY-RUN split the exemplar uses _(opened 2026-10-01, closed 2026-11-04)_

</details>

<details><summary><b>solidago#180</b> · Hardening backlog from tf-lint's first trivy run (ECR immutability, CI-role least-privilege, SNS encryption) · opened 2026-08-17 · closed 2026-11-02 · 1 of 3 work items closed</summary>

- ⬜ [solidago#224](https://github.com/lentago/solidago/issues/224) ECR tag immutability: deploys reference the image by digest, :latest retires, then IMMUTABLE flips (tf-lint AVD-AWS-0031) — 0/1 sub-issues closed _(opened 2026-10-30)_
  - ⬜ [shared-workflows#85](https://github.com/lentago/shared-workflows/issues/85) site-deploy: register a digest-pinned task-definition revision per deploy and stop pushing :latest _(opened 2026-10-30)_
- ✅ [solidago#225](https://github.com/lentago/solidago/issues/225) Split the Terraform CI role: read-only plan credentials on pull requests, write apply credentials on main (tf-lint AVD-AWS-0345) _(opened 2026-10-30, closed 2026-11-02)_

</details>

<details><summary><b>brasenia#12</b> · Second functional path: Cast-native rendering, then deprecate and turn down the Roku/HLS chain · opened 2026-08-14 · closed 2026-10-28 · checklist 1 of 6 done</summary>

- ⬜ 7 consecutive days unattended on the wall TV, zero human intervention
- ⬜ Survives ≥1 full power cycle of TV + Chromecast; watchdog re-launches the receiver in &lt; 2 min
- ⬜ Survives a Chromecast restart / OS update (forced reboot acceptable as proxy)
- ⬜ Pane switch decision-to-glass ≤ 5 s (expected ~instant; the HLS path measured 7–17 s)
- ⬜ Worst-case pane (heaviest HTML) renders without jank on the Chromecast SoC
- ✅ Internet-outage behavior tested and the regression explicitly signed off. Cast app launch requires Google's cloud; the LAN-self-contained…

</details>

<details><summary><b>.github#269</b> · Scrub "homelab" and kin: the on-prem half of the estate is "on-prem" · opened 2026-10-14 · closed 2026-10-14 · checklist 4 of 4 done</summary>

- ✅ [#270](https://github.com/lentago/.github/issues/270) — .github PR (canon, topics, generator, ADR-0008 amendment), merged 023aed3; apply succeeded, the four repos now carry self-hosted and…
- ✅ per-repo PRs (local), all merged 2026-10-14: [drosera#283](https://github.com/lentago/drosera/issues/283) (e7f52f6), [claytonia#148](https://github.com/lentago/claytonia/issues/148) (2e14a49), [kalmia#159](https://github.com/lentago/kalmia/issues/159) (d29e5af)…
- ✅ per-repo PRs (bullpen, dispatched 2026-10-14 18:42 UTC): [osmunda#17](https://github.com/lentago/osmunda/issues/17) (c4939ee), [solidago#216](https://github.com/lentago/solidago/issues/216) (53795b9), [epigaea#534](https://github.com/lentago/epigaea/issues/534)…
- ✅ tracking issues filed for the four identifier renames: [drosera#282](https://github.com/lentago/drosera/issues/282), [kalmia#158](https://github.com/lentago/kalmia/issues/158), [osmunda#16](https://github.com/lentago/osmunda/issues/16), [epigaea#533](https://github.com/lentago/epigaea/issues/533)

</details>

<details><summary><b>.github#257</b> · Adopt the six-promise map (ADR-0012) — rollout epic · opened 2026-10-12 · closed 2026-10-13 · checklist 7 of 7 done</summary>

- ✅ docs/voice.md canonical block and the ADR (this repo, PR linked below) — [#258](https://github.com/lentago/.github/issues/258), merged 2026-10-12
- ✅ [site-lentago-dev#99](https://github.com/lentago/site-lentago-dev/issues/99) — the Suite section becomes the map (six promises, three when-you-need, parts folded under each with mark, role…
- ✅ [lupinus#19](https://github.com/lentago/lupinus/issues/19) — stories: one spine, three rungs, one map; coverage matrix pivoted to promise rows — [lupinus#25](https://github.com/lentago/lupinus/issues/25), merged…
- ✅ lentago/lupinus — picker grouped by promise, each row keeping its need-shaped wording (filed as [lupinus#26](https://github.com/lentago/lupinus/issues/26) once [#19](https://github.com/lentago/.github/issues/19) landed) —…
- ✅ org profile (this repo): "The suite" table regrouped by promise with the roles from the ADR; "What we build" unchanged (the four advertised…
- ✅ brand/fleet.json (this repo): each part's tagline leads with its role from the ADR, banners regenerated and rolled out by PR to the product…
- ✅ lentago/lupinus guide/tiers.md — unchanged by design; the map links to it as the only place a tier is asserted (verify nothing restates a…

</details>

<details><summary><b>brasenia#26</b> · Phase 2: pane bus, compositor, and the first live panes (Cast-first) · opened 2026-10-07 · closed 2026-10-13 · checklist 11 of 11 done</summary>

- ✅ Bus on the share. web/viewport/{panes,focus,state}/ created 2026-10-07 and the folder's role recorded in the share's CLAUDE.md (it sits…
- ✅ Compositor ([#27](https://github.com/lentago/brasenia/issues/27), merged as [#30](https://github.com/lentago/brasenia/issues/30); compositor/ in this repo, Python stdlib): scan manifests, drop expired, rank by rubric, rotate ties, write…
- ✅ Pointer contract in docs/concept.md (written by [#27](https://github.com/lentago/brasenia/issues/27); the contract half of [#13](https://github.com/lentago/brasenia/issues/13)).
- ✅ Cast receiver Phase B ([#13](https://github.com/lentago/brasenia/issues/13), rescoped 2026-10-07; merged as [#29](https://github.com/lentago/brasenia/issues/29) and republished to pub.lan/cast the same day): poll the pointer, navigate on…
- ✅ Roku adapter follows the pointer: lunaria-frames reads current.json instead of the static extras list ([kalmia#142](https://github.com/lentago/kalmia/issues/142), merged as [kalmia#143](https://github.com/lentago/kalmia/issues/143) and…
- ✅ Focus pane, the claim: session-heartbeat.sh ([drosera#252](https://github.com/lentago/drosera/issues/252), merged as [drosera#254](https://github.com/lentago/drosera/issues/254); first beacon seen on the bus 2026-10-07 12:37Z)…
- ✅ Focus pane, the pane: a producer ([#28](https://github.com/lentago/brasenia/issues/28), merged as [#33](https://github.com/lentago/brasenia/issues/33); running on pub since 2026-10-07 13:09Z via [kalmia#141](https://github.com/lentago/kalmia/issues/141)) renders pane.html for each…
- ✅ pane command ([#34](https://github.com/lentago/brasenia/issues/34), merged as [#35](https://github.com/lentago/brasenia/issues/35): bin/pane claim|renew|release|ls; global ~/.claude/CLAUDE.md now points at docs/claiming-the-display.md…
- ✅ Rubric v1 in docs/concept.md ([#27](https://github.com/lentago/brasenia/issues/27)): add focus at 50 (above ambient 40, below activity 60 and attention 80) and a tie-break so a laptop…
- ✅ Change-pipeline pane (class: activity; [#36](https://github.com/lentago/brasenia/issues/36), merged as [#40](https://github.com/lentago/brasenia/issues/40), running on pub as brasenia-pipeline.service since 2026-10-08 00:13Z via…
- ✅ Docs: README roadmap and the placement ADR ([#37](https://github.com/lentago/brasenia/issues/37), merged as [#39](https://github.com/lentago/brasenia/issues/39): ADR-0008), docs/concept.md phases (done in [#30](https://github.com/lentago/brasenia/issues/30)). Runtime half: [kalmia#140](https://github.com/lentago/kalmia/issues/140)…

</details>

<details><summary><b>drosera#251</b> · Change pipeline: see every merge travel from push to live, keyed by commit SHA · opened 2026-10-07 · closed 2026-10-13 · 0 of 1 work items closed</summary>

- ⬜ [drosera#276](https://github.com/lentago/drosera/issues/276) Change pipeline producer on LXC 105: logs:read token and deploy _(opened 2026-10-13)_

</details>

<details><summary>Checklist — 9 of 10 done</summary>

- ✅ Feed. [betula#113](https://github.com/lentago/betula/issues/113), the GitHub Actions collector (merged as [betula#129](https://github.com/lentago/betula/issues/129), deployed on LXC 105 2026-10-07 11:17Z; first tick 839 runs / 1,088…
- ✅ ADR ([#253](https://github.com/lentago/drosera/issues/253), merged as [#256](https://github.com/lentago/drosera/issues/256)). docs/adr/0010-change-pipeline-keyed-by-sha.md: the six stages, the SHA as the join key, the live event contract…
- ✅ live emitter, alloy ([#253](https://github.com/lentago/drosera/issues/253), merged as [#256](https://github.com/lentago/drosera/issues/256); verified 2026-10-07 12:37Z: noop then applied for 834efe6 about 90 s after its merge)…
- ✅ live emitter, Firewalla. [betula#131](https://github.com/lentago/betula/issues/131), merged as [betula#132](https://github.com/lentago/betula/issues/132); verified 2026-10-07 12:40Z (noop events every 5 min carrying bdac96e)…
- ✅ live emitter, sites ([shared-workflows#70](https://github.com/lentago/shared-workflows/issues/70), released as v1.3.0; the three sites bumped 2026-10-08; probe [#267](https://github.com/lentago/drosera/issues/267) merged as [#268](https://github.com/lentago/drosera/issues/268) and deployed on…
- ✅ Dashboard ([#258](https://github.com/lentago/drosera/issues/258); merged as [#259](https://github.com/lentago/drosera/issues/259) with follow-ups [#260](https://github.com/lentago/drosera/issues/260) and [#261](https://github.com/lentago/drosera/issues/261), live at https://lentago.grafana.net/d/change-pipeline)…
- ✅ Per-repo stage strip ([#262](https://github.com/lentago/drosera/issues/262); plugin via [#263](https://github.com/lentago/drosera/issues/263), panel + feed via [#265](https://github.com/lentago/drosera/issues/265), live 2026-10-07). A collapsed "By repo" row with one Graphviz strip per…
- ✅ Stuck alert ([#270](https://github.com/lentago/drosera/issues/270), merged as [#271](https://github.com/lentago/drosera/issues/271) and applied 2026-10-08 00:22Z: rule group "Change pipeline", one rule for gitops/terraform surfaces at 10…
- ⬜ Hand-off to brasenia ([#266](https://github.com/lentago/drosera/issues/266), merged as [#269](https://github.com/lentago/drosera/issues/269); pane: [brasenia#36](https://github.com/lentago/brasenia/issues/36) merged as [brasenia#40](https://github.com/lentago/brasenia/issues/40), running on pub via [kalmia#149](https://github.com/lentago/kalmia/issues/149); route: [kalmia#147](https://github.com/lentago/kalmia/issues/147))…
- ✅ Docs ([#269](https://github.com/lentago/drosera/issues/269)). The README dashboard list; CLAUDE.md § Key conventions gains the new log\_source values; the EXPECTED array in…

</details>

<details><summary><b>lupinus#4</b> · Epic: adoption guide — Phase 1 (launch set: solidago + monarda) · opened 2026-08-21 · closed 2026-10-13 · 5 of 5 work items closed</summary>

- ✅ [lupinus#1](https://github.com/lentago/lupinus/issues/1) Kit CI: inline docs-check, drop the Claude workflows _(opened 2026-08-21, closed 2026-08-21)_
- ✅ [monarda#4](https://github.com/lentago/monarda/issues/4) Add ADOPTION.md — the kit's front door in the fleet's standard shape _(opened 2026-08-21, closed 2026-08-21)_
- ✅ [monarda#5](https://github.com/lentago/monarda/issues/5) Run the dry-run and record the first receipt _(opened 2026-08-21, closed 2026-10-12)_
- ✅ [site-lentago-dev#61](https://github.com/lentago/site-lentago-dev/issues/61) Add a 'Do it yourself' link to the adoption guide _(opened 2026-08-21, closed 2026-08-26)_
- ✅ [solidago#186](https://github.com/lentago/solidago/issues/186) Add ADOPTION.md — the adopter's front door, with BOOTSTRAP as its step reference _(opened 2026-08-21, closed 2026-08-21)_

</details>

<details><summary>Checklist — 2 of 3 done</summary>

- ✅ Kit CI — inline docs-check, no cross-org references ([#1](https://github.com/lentago/lupinus/issues/1))
- ✅ The guide, vault scaffold, and templates ([#3](https://github.com/lentago/lupinus/issues/3))
- ⬜ Upload the social-preview card (og.png from lentago/.github → brand/generated/lupinus/) via Settings → General → Social preview. GitHub…

</details>

<details><summary><b>.github#192</b> · Epic: reposition every reader-facing surface to the pro-bono practice, one reader, one voice (ADR-0008) · opened 2026-09-30 · closed 2026-10-04 · checklist 10 of 10 done</summary>

- ✅ asclepias — [asclepias#11](https://github.com/lentago/asclepias/issues/11) (ADR-0005, fork-first labs, guestbook, manual intros, epigaea links)
- ✅ lupinus — [lupinus#7](https://github.com/lentago/lupinus/issues/7) (ADR-0004, one voice, pro-bono statement in support)
- ✅ monarda — [monarda#9](https://github.com/lentago/monarda/issues/9)
- ✅ solidago — [solidago#194](https://github.com/lentago/solidago/issues/194)
- ✅ kalmia — [kalmia#130](https://github.com/lentago/kalmia/issues/130)
- ✅ drosera — [drosera#215](https://github.com/lentago/drosera/issues/215)
- ✅ osmunda — [osmunda#5](https://github.com/lentago/osmunda/issues/5)
- ✅ .github lock-in kit — [#193](https://github.com/lentago/.github/issues/193)
- ✅ [claytonia#122](https://github.com/lentago/claytonia/issues/122), [betula#111](https://github.com/lentago/betula/issues/111), [brasenia#20](https://github.com/lentago/brasenia/issues/20), [epigaea#521](https://github.com/lentago/epigaea/issues/521), music-curator#89, [shared-workflows#60](https://github.com/lentago/shared-workflows/issues/60), [repo-template#21](https://github.com/lentago/repo-template/issues/21)…
- ✅ mitchella — [mitchella#14](https://github.com/lentago/mitchella/issues/14)

</details>

---

## Where the last 30 days went

**466 PRs merged** across the fleet. Each is attributed once (an epic, or one loose bucket); a PR that serves two epics counts for both.

| Destination | PRs | Share |
|-------------|----:|------:|
| [.github#318](https://github.com/lentago/.github/issues/318) Security review 2026-11-02: fleet follow-through | 60 | 13% |
| [.github#304](https://github.com/lentago/.github/issues/304) External review 2026-11-01: fleet follow-through | 38 | 8% |
| [claytonia#117](https://github.com/lentago/claytonia/issues/117) Make never-merge a boundary: required check that blocks runner-App PRs without a human approval | 33 | 7% |
| [claytonia#47](https://github.com/lentago/claytonia/issues/47) Roadmap: platform-agnostic workers — Claude Code as one runtime behind the queue contract | 31 | 7% |
| [.github#285](https://github.com/lentago/.github/issues/285) Rename debt: the tier 3–4 renames still open across the fleet | 26 | 6% |
| [kalmia#367](https://github.com/lentago/kalmia/issues/367) Guest target profiles: a target configuration per guest class, derived from its purpose, with every guest codified against it | 14 | 3% |
| [uvularia#28](https://github.com/lentago/uvularia/issues/28) Template repositories: sync on merge (shipped 2026-10-06), drift, and their upkeep — epic | 13 | 3% |
| [.github#346](https://github.com/lentago/.github/issues/346) Auto-merge green Dependabot patch and minor updates fleet-wide | 11 | 2% |
| [betula#74](https://github.com/lentago/betula/issues/74) Roadmap: core/client split — Firewalla and solidago (AWS) as peer collector clients | 10 | 2% |
| [epigaea#548](https://github.com/lentago/epigaea/issues/548) Signage: cards, labels and sheets posted at the point of use | 9 | 2% |
| [.github#286](https://github.com/lentago/.github/issues/286) Fleet secrets handling (ADR-0011): the follow-through | 9 | 2% |
| [.github#134](https://github.com/lentago/.github/issues/134) Offerings roadmap — tracking epic (refreshed 2026-10-06) | 7 | 2% |
| [kalmia#406](https://github.com/lentago/kalmia/issues/406) Session launchers and the session host: finish the move to xubuntu-ws and close the standing gaps | 6 | 1% |
| [.github#390](https://github.com/lentago/.github/issues/390) Issue types by kind: every issue is a Bug, Feature, Risk or Debt | 5 | 1% |
| [epigaea#625](https://github.com/lentago/epigaea/issues/625) SMS awareness: a near-real-time two-way copy of the phone's messages | 5 | 1% |
| [drosera#330](https://github.com/lentago/drosera/issues/330) Get Grafana Cloud billable series back under the 90% cap alert | 5 | 1% |
| [brasenia#130](https://github.com/lentago/brasenia/issues/130) Phase 3: the fleet on the display, and what stays open after ADR-0020 | 5 | 1% |
| [solidago#180](https://github.com/lentago/solidago/issues/180) Hardening backlog from tf-lint's first trivy run (ECR immutability, CI-role least-privilege, SNS encryption) _(closed)_ | 5 | 1% |
| [kalmia#20](https://github.com/lentago/kalmia/issues/20) Roadmap: provisioning clients beyond Ansible-on-workstations — VMs and containers as peer targets | 3 | 1% |
| [mitchella#31](https://github.com/lentago/mitchella/issues/31) Roadmap to MVP: prove the desk, file on the user's behalf, run it unattended | 3 | 1% |
| [monarda#18](https://github.com/lentago/monarda/issues/18) Rung 2: the plain organization site, with a rescue import and editing without git — epic _(closed)_ | 3 | 1% |
| [lupinus#33](https://github.com/lentago/lupinus/issues/33) Epic: adoption guide — Phase 2 (receipts for the near-Kits, and the template reconciled) _(closed)_ | 3 | 1% |
| [kalmia#63](https://github.com/lentago/kalmia/issues/63) Complete the lunaria → brasenia rename through runtime _(closed)_ | 2 | 0% |
| [lupinus#40](https://github.com/lentago/lupinus/issues/40) Epic: adoption guide — Phase 3 (receipts for the four near-Kits) | 2 | 0% |
| [.github#276](https://github.com/lentago/.github/issues/276) Haiku replaces CodeRabbit as the fleet's PR reviewer | 1 | 0% |
| [drosera#131](https://github.com/lentago/drosera/issues/131) Roadmap: multi-client telemetry pane — on-prem and solidago (AWS) as peer sources | 1 | 0% |
| [.github#234](https://github.com/lentago/.github/issues/234) Enable Dependabot security updates fleet-wide (codified in terraform) _(closed)_ | 1 | 0% |
| **All epics** | **228** | **49%** |
| Loose — closes or cites an issue outside any epic | 115 | 25% |
| Loose — no issue reference at all | 29 | 6% |
| Dependabot | 59 | 13% |
| Fleet automation (report refreshes, template sync) | 35 | 8% |

### De-facto epics

Issues outside any epic that at least 4 merged PRs reference. Each is a campaign that ran on a single issue; if it is still open, it is a candidate for the `epic` label or a parent.

| Issue | PRs | Repos touched | State |
|-------|----:|--------------:|-------|
| [.github#380](https://github.com/lentago/.github/issues/380) Dependabot cooldown: let a release age before the sweeper can merge it | 19 | 19 | closed |
| [solidago#271](https://github.com/lentago/solidago/issues/271) cost: one NAT gateway, Container Insights off, Single-AZ RDS, and a budget that matches the bill | 6 | 1 | closed |
| [claytonia#242](https://github.com/lentago/claytonia/issues/242) Runner image: make and python3-venv are missing, so a project's setup hook and make targets can't run | 5 | 1 | closed |
| [epigaea#546](https://github.com/lentago/epigaea/issues/546) HA-side GitHub PAT returns 403 since the org transfer: version sync and context snapshot pipelines silent since 2026-06-24 | 4 | 1 | closed |
| [solidago#277](https://github.com/lentago/solidago/issues/277) cost: app service to one task on ARM64, Fargate Spot for the site tasks, WAF to two rule groups | 4 | 1 | closed |

### Loose work by repo

Where the merged work that no epic describes landed. A tall row is either a program that deserves an epic, or a repo whose convention is direct PRs.

| Repo | With an issue | No issue | Total |
|------|--------------:|---------:|------:|
| kalmia | 39 | 1 | **40** |
| epigaea | 14 | 21 | **35** |
| .github | 11 | 0 | **11** |
| solidago | 11 | 0 | **11** |
| claytonia | 11 | 0 | **11** |
| drosera | 4 | 1 | **5** |
| brasenia | 3 | 2 | **5** |
| monarda | 3 | 1 | **4** |
| site-lentago-dev | 3 | 0 | **3** |
| uvularia | 2 | 1 | **3** |
| shared-workflows | 3 | 0 | **3** |
| betula | 3 | 0 | **3** |
| site-icecreamtofightwith-com | 1 | 1 | **2** |
| lupinus | 2 | 0 | **2** |
| site-pondviewlane-com | 1 | 0 | **1** |
| repo-template | 1 | 0 | **1** |
| osmunda | 1 | 0 | **1** |
| mitchella | 1 | 0 | **1** |
| asclepias | 1 | 0 | **1** |
| uvularia-demo-site | 0 | 1 | **1** |

---

## Open issues outside any epic — 46

The backlog the epics do not describe, sorted by kind. Stand-alone work is normal. What to look for here is an untyped issue (nobody has triaged it), several issues about one thing (a program without a parent), or an issue an epic already names (it should be linked under it).

| Type | Open | Epics | Under an epic | Stand-alone |
|------|-----:|------:|--------------:|------------:|
| Bug | 28 | 0 | 14 | 14 |
| Feature | 98 | 15 | 73 | 10 |
| Risk | 33 | 3 | 26 | 4 |
| Debt | 56 | 6 | 32 | 18 |
| Untyped | 0 | 0 | 0 | 0 |

**Bug** — 14

- [.github#329](https://github.com/lentago/.github/issues/329) Census: surface a failed cloc run instead of skipping the repo; add --timeout 0 to the hand-run language-census recipe _(opened 2026-11-04)_
- [.github#201](https://github.com/lentago/.github/issues/201) terraform: adding a repo from repos.json — default labels (422), no first commit without a template, labels on first apply _(opened 2026-10-03)_
- [claytonia#237](https://github.com/lentago/claytonia/issues/237) Scheduled jobs: a per-job background-task ceiling; a run with no PR and no file is not a success _(opened 2026-11-13)_
- [drosera#295](https://github.com/lentago/drosera/issues/295) Map-keyed dynamic rule blocks rewrite every later rule when a new key sorts mid-list _(opened 2026-10-30)_
- [epigaea#621](https://github.com/lentago/epigaea/issues/621) gitops-sync: the pre-reload config check passes config Home Assistant refuses to load _(opened 2026-11-29)_
- [epigaea#544](https://github.com/lentago/epigaea/issues/544) Sonos entity ids inverted: media_player.office is the Basement Arc, media_player.office_office is the Office Playbar _(opened 2026-10-31)_
- [epigaea#542](https://github.com/lentago/epigaea/issues/542) Proxmox VE integration no longer creates button entities (113 restored orphans; #376 regressed) _(opened 2026-10-31)_
- [kalmia#325](https://github.com/lentago/kalmia/issues/325) pve3: the NVMe stops answering writes for seconds during a Home Assistant write burst, and the whole host stalls _(opened 2026-11-17)_
- [osmunda#27](https://github.com/lentago/osmunda/issues/27) n8n: music-curator's workflows fail on every run — Redis and their env were left in CT 113 _(opened 2026-11-04)_
- [shared-workflows#109](https://github.com/lentago/shared-workflows/issues/109) claude-review soft-fail notice drops the reported error text _(opened 2026-11-09)_
- [shared-workflows#57](https://github.com/lentago/shared-workflows/issues/57) Rapid successive merges cancel site deploys, and `:latest`-pinned task defs make the survivor non-deterministic _(opened 2026-08-30)_
- [solidago#276](https://github.com/lentago/solidago/issues/276) teardown: targets still use pre-#82 resource addresses and miss site_pondview _(opened 2026-11-05)_
- [uvularia#151](https://github.com/lentago/uvularia/issues/151) core/evaluate: a record published after the evaluation time can satisfy an obligation _(opened 2026-11-29)_
- [uvularia#150](https://github.com/lentago/uvularia/issues/150) Ask box answered during a live breach and did not surface the red obligation (receipt 2026-11-29) _(opened 2026-11-29)_

**Feature** — 10

- [claytonia#236](https://github.com/lentago/claytonia/issues/236) google-read: a daily check with a shipped log line; ADR-0010 operational note (published client, mint date) _(opened 2026-11-13)_
- [claytonia#181](https://github.com/lentago/claytonia/issues/181) Pre-run failures (failed checkout, refused runtime) post nothing on the job's issue _(opened 2026-11-02)_
- [claytonia#164](https://github.com/lentago/claytonia/issues/164) A failed cr-update is visible only in the worker's journal _(opened 2026-10-31)_
- [drosera#338](https://github.com/lentago/drosera/issues/338) Two alerts the 2026-11-29 backup failure showed are missing: thin pool past its refusal threshold, and a failed vzdump job _(opened 2026-11-29)_
- [drosera#329](https://github.com/lentago/drosera/issues/329) Alert when a worker's google-read check line is missing or non-zero for 24 hours _(opened 2026-11-13)_
- [drosera#199](https://github.com/lentago/drosera/issues/199) Error-budget monthly section in the fleet report _(opened 2026-08-16)_
- [epigaea#619](https://github.com/lentago/epigaea/issues/619) gitops-sync saved copies: notify, prune, and decide whether the context dump should capture UI-made scripts _(opened 2026-11-29)_
- [kalmia#309](https://github.com/lentago/kalmia/issues/309) minecraft-lan (LXC 125): three Bedrock instances, one per world slot _(opened 2026-11-12)_
- [shared-workflows#108](https://github.com/lentago/shared-workflows/issues/108) site-deploy: optional platforms input so a caller can build linux/arm64 (or multi-arch) images _(opened 2026-11-05)_
- [site-icecreamtofightwith-com#223](https://github.com/lentago/site-icecreamtofightwith-com/issues/223) deploy: build the app image for ARM64 (multi-arch) so solidago can run it on Graviton Fargate _(opened 2026-11-05)_

**Risk** — 4

- [.github#384](https://github.com/lentago/.github/issues/384) Local agent sessions act under the operator's login, so login-based holds cannot tell them apart _(opened 2026-11-30)_
- [kalmia#198](https://github.com/lentago/kalmia/issues/198) pe-publish: close the job guard's cancellation window with a publish the runner can't trigger alone _(opened 2026-10-29)_
- [site-pondviewlane-com#46](https://github.com/lentago/site-pondviewlane-com/issues/46) Flip Content-Security-Policy from Report-Only to enforcing _(opened 2026-08-16)_
- [uvularia-demo-records#22](https://github.com/lentago/uvularia-demo-records/issues/22) Obligation ma-corp-annual-report is red: the deadline passed _(opened 2026-11-02)_

**Debt** — 18

- [.github#368](https://github.com/lentago/.github/issues/368) voice.md: name the org profile's reader, and drop em-dashes from canonical blocks _(opened 2026-11-23)_
- [.github#343](https://github.com/lentago/.github/issues/343) Disclosure surfaces that name only Claude, after ADR-0015 (peer worker runtimes) _(opened 2026-11-13)_
- [drosera#319](https://github.com/lentago/drosera/issues/319) Pick up a betula token rotation without depending on a Terraform-touching merge _(opened 2026-11-04)_
- [epigaea#622](https://github.com/lentago/epigaea/issues/622) CLAUDE.md and README describe a review and merge process the repo no longer has _(opened 2026-11-29)_
- [epigaea#552](https://github.com/lentago/epigaea/issues/552) Retired RDM001 office remote still registered in ZHA _(opened 2026-10-31)_
- [epigaea#551](https://github.com/lentago/epigaea/issues/551) Meeting button ESPHome config is not in git _(opened 2026-10-31)_
- [kalmia#393](https://github.com/lentago/kalmia/issues/393) android-bench (CT 129) retired: two optional operator leftovers _(opened 2026-11-29)_
- [kalmia#14](https://github.com/lentago/kalmia/issues/14) Live-test the ubuntu_laptop profile on real ThinkPad hardware _(opened 2026-07-01)_
- [mitchella#37](https://github.com/lentago/mitchella/issues/37) StandingProvider tests: lapsed valid_until with no evaluated_at, and a stale no-data row _(opened 2026-11-29)_
- [monarda#65](https://github.com/lentago/monarda/issues/65) dependabot.yml: hold the two majors the kit cannot take (typescript 7, @types/node above the Node runtime) _(opened 2026-11-29)_
- [shared-workflows#115](https://github.com/lentago/shared-workflows/issues/115) PR-workflow rule 1: say what a fleet-wide change under one tracking issue does about Closes _(opened 2026-11-30)_
- [shared-workflows#104](https://github.com/lentago/shared-workflows/issues/104) Arming rule: does a head that differs from the reviewed commit only by a rebase onto main count as checked? _(opened 2026-11-04)_
- [shared-workflows#87](https://github.com/lentago/shared-workflows/issues/87) Add `timeout-minutes` to every reusable workflow job (8 of 9 have none) _(opened 2026-11-01)_
- [site-lentago-dev#131](https://github.com/lentago/site-lentago-dev/issues/131) CLAUDE.md still says CodeRabbit reviews and only Build is required _(opened 2026-11-29)_
- [solidago#290](https://github.com/lentago/solidago/issues/290) CI: nothing runs tests/ci/*.test.sh _(opened 2026-11-29)_
- [solidago#278](https://github.com/lentago/solidago/issues/278) docs/reference-notes.md: the resource-ID table predates the rebuild _(opened 2026-11-05)_
- [solidago#269](https://github.com/lentago/solidago/issues/269) Source the two Axiom ingest secrets from betula's state at their next planned rotation (betula#119) _(opened 2026-11-04)_
- [solidago#255](https://github.com/lentago/solidago/issues/255) docs: ADOPTION.md line references into environments/dev/main.tf have drifted again _(opened 2026-11-02)_

---

## Method

- **Epics:** `gh search issues --owner lentago --label epic` (open, plus closed within 90 days) ∪ every issue with sub-issues and no parent that is open or closed within those 90 days. A labelled open epic that sits under a parent renders there, not at top level; a closed one is taken at top level, since the closed listing carries no parent field this report reads.
- **Work items:** an epic's sub-issues and its checklist items. Each sub-issue shows the date it was opened and, once closed, the date it closed. A checklist item is the body's own text, shortened to 140 characters, with nesting shown 2 levels below a top-level box; it carries no date, because GitHub records none for a checkbox.
- **Sub-issues:** GitHub's native parent/child links, read through the REST `sub_issues` endpoint and followed 3 levels deep. They cross repos inside the org; one in a repo outside the public fleet is left out, so a count here can be lower than GitHub's own. Link one with `gh api -X POST repos/lentago/<repo>/issues/<epic>/sub_issues -F sub_issue_id=<child id>`.
- **Types:** each open issue's GitHub issue type, an org-level field with one value per issue. The fleet uses 4: Bug, Feature, Risk, Debt. An issue filed without one is untyped, shown as a dash, until someone triages it. A **Bug** behaves differently from what was intended, a **Feature** adds something that does not exist yet, a **Risk** reduces an exposure, and **Debt** is upkeep owed on something that works.
- **Last activity:** the newest of the day the epic was opened or closed, the day any sub-issue in its tree was opened or closed, and the day a PR attributed to it merged, unless the epic knows that PR only from a comment on it (⚠︎). It is not the issue's own last-updated time, which GitHub moves on any edit, setting a type or a label or linking a sub-issue included, so one housekeeping pass would make every epic look active. Comments are not counted, because the fleet's sessions comment under the operator's login and a housekeeping note cannot be told from a progress note. Merged PRs are seen for the 30-day window only, and a checklist tick carries no date, so an epic moved only by those reads older than it is.
- **Attribution:** a merged PR counts toward an epic when the epic's body or comments cite the PR, or when the PR's body references an issue in the epic's tree (or the epic itself). Otherwise it is loose: with an issue, or without one. Dependabot and the fleet's own bots are set aside.
- **Limits:** a citation is a citation — an epic that mentions a PR as an example counts it as work. An issue cannot have two parents, so a piece of work that serves two programs sits under one; the other may still cite it.
- **Regenerating:** `python3 metrics/generate-fleet-reports.py --out-dir . --epics-only` (needs `gh`, not `cloc`).

_Generated with Claude Code (Repo Claude)._

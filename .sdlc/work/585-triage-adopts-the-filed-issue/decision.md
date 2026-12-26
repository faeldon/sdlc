DECISION: ESCALATE

**Why:** The spec's requirements R1–R14 are built and tested. Round 3 has all five reviewers at PASS and the gate green. Two security findings from round 3 are still open, though, and neither is in `notes.md`. One is Medium and one is Low. I won't let either land unseen. The `closes:` and `filed` handling sits on sensitive paths and decides whether a landing needs a person.

I took the maintainer's live checks (spec Verification 1–4) as done. No unit test stands in for them, because each needs a real GitHub and a second account.

**Open items**
- security (round 3, Medium): a narrow gap in the `issue` landing signal. See the first look below.
- security (round 3, Low): in `view()`, a planted `<!-- sdlc:seed:<other> -->` can win while an adoption is stopped part way. See the second look below.
- Nits, all minor and below the filing bar: code F15 (two readers of the "takes a seed" condition), security F16 (`record_filed_issue()` is silent when `closes` can't read the register), test F17 (the `FILED_MARK` fallback has no test of its own), and the docs wrap nits F18–F21.

**Decisions to confirm**
- SETTLED: D1: Spec R2 sends any issue that can't be adopted to an issue of its own, "as today". Round 3's `adoptable()` refuses any issue carrying a register mark, which is the builder's default. The security review accepted that. The cost of a refusal is a separate issue, never lost text.
- SETTLED: D3: It only restates D1 and D2 as logged. D1 is settled above. D2 is a finding the person sees (Windows `\r\n`), and it is carried in `notes.md` as a seed below.
- D2 and D4 are `finding` lines. They need no line here.

- ESCALATED: look: factory.py: `record_filed_issue()` and scripts/sdlc.py: `_closes_report()` — the `issue` signal has one narrow gap left, which the security reviewer's round-3 Medium describes. It needs two things together:
  1. The filer closes their own issue between `/sdlc:intent` (or a gh outage at `start`) and the factory's `start`, so the ledger records nothing.
  2. The branch's intent then loses its `idea:` line, for example a builder steered by text in the filer's issue.

  Preflight then sets neither `filed` nor `filed_unread`, and the landing could approve itself. The reviewer's fix is to also record the number when `closes` reports `filed_unread` with the "isn't open in the register" reason. Accept it as built, file it in the register, or send it back for that fix.
  - RISK: medium: a filer's change could land with `Sdlc-Landed: by=auto` and no person looking.
- ESCALATED: look: scripts/register_github.py: `view()` (the `elif said:` fallback) — a planted seed marker in the body can win `setdefault` between `filed()`'s label and `post()`'s entry. The reviewer's fix is to ignore `said` on an issue with a pending `adopt:<id>:<N>` key in `REGISTER_SENDS`. The window is a stopped run, and the rerun posts the entry that settles it.
  - RISK: low: a stopped adoption could briefly read another seed's id for that issue.

**What the person should see at the landing**
- SHOWN: D2: keeping the filer's body byte for byte holds only off Windows. `_gh()` writes stdin in text mode, so a body already holding `\r\n` reaches GitHub as `\r\r\n` there. It is logged in `notes.md`.
- SHOWN: D4: a change opened by hand with `/sdlc:intent` and built by the factory records its own issue in the ledger only at `start` or its first agent run. The round-3 look above covers the remaining gap.
- SHOWN: `record_filed_issue()` runs `sdlc.py closes` on every `agent` call for a change that takes a member's seed, and each call reads from GitHub. This costs time only.

**For the person at ship**
- Look first at `scripts/register_github.py` (`holder()`, `adoptable()`, `filed_by_someone()`, `view()`), then `scripts/trackers/github.py` (`_kept()`, `sync()`, `archive()`, `_give_back()`). After those, look at `scripts/sdlc.py` (`_closes_report()`, `recorded_issues()`), `plugins/factory/scripts/factory.py` (`record_filed_issue()`) and `plugins/factory/scripts/landing.py` (`land_signals()`).
- No published interface beyond what the spec's *Contracts touched* names was changed. It names the new `issue()` tracker call, `mark(label=)` and `keep_from`, all in the spec.
- Maintainer steps, as the builder named them: run Verification 1–4 on a test repo with `[register] backend = "issues"`, a second account and a teammate's clone.
  - No second issue opens.
  - The teammate's triage doesn't offer the issue.
  - The body sits below `<!-- sdlc:filed -->` with the filer's title.
  - Landing closes it.

- IMPACT: minor — triage on the issues register now takes the filer's own issue as the seed's and the change's, where it used to open a second issue. Nothing a holder of the previous release already does stops working.

- UNDONE: `trackers/github.py`'s `_gh()` sends a body through text-mode stdin, which on Windows turns each `\n` into `\r\n`. A filer's body written in GitHub's web form already holds `\r\n`, so on a Windows machine `adopt()`'s splice and `sync()`'s kept text would reach GitHub as `\r\r\n`, not byte for byte (R7, R8). Before this change, no body the tracker sent held a filer's text. Sending stdin as bytes (`input=body.encode("utf-8")`, no `encoding=`) in `_gh()` would close it, for every body the tracker sends. → seed: Send the GitHub tracker's bodies as bytes so a filer's `\r\n` survives on Windows

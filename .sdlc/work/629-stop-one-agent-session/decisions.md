# Decisions

- [x] D1 (builder round 1, default): I read R10's "runs no subprocess" as: `stop` starts and signals no process of its own. Its git reads through `_git_call` (in `find_change` and `_slot_dir`) stay, and the R10 scan exempts them. Going ahead unless told otherwise. → settled by the approver: The spec's Design says `stop` never signals a process and reads no pid, and the R10 scan checks exactly that. `stop` makes only the git reads in `find_change` and `_slot_dir`, and the code and security reviews found no new kill path.
  - OPTION: exempt the git reads — `stop` still never touches a session's process; the scan has one named exemption
  - OPTION: no git read at all — R10 read word for word; `stop` would need its own way to find a change and its slot
  - WHY: R10 is about `stop` never reaching into a session; finding the change by git is reading, not running anything
  - REASON: spec
- [x] D2 (builder round 1, default): I raised `FACTORY_BUDGETS["build"]` from 31,500 to 31,700 for the `rerun` rule and the `stopped` pointers, rather than trimming other guarded prose in the skill. Going ahead unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: raise it by 200 — every pointer stays; the skill grows slightly
  - OPTION: trim other prose to fit — the budget holds; guarded text gets rewritten for an unrelated change
  - WHY: the extra text is one rule and two words in existing pointers, all this change needs
  - REASON: policy
- [x] D3 (approver round 1, look): `plugins/factory/scripts/factory.py: _session()`, `_end_child()` — an unbounded `communicate()` after a kill can hang the timeout backstop and keep the busy lock held. The person decides whether to accept it as built, file it in the register or send it back for a fix. → decided: fix: in `_session()` and `_end_child()`, give each `communicate()` after a `kill()` or `terminate()` a short timeout; on expiry close `proc.stdout` and `proc.stderr`, `wait()`, and keep what was read
  - RISK: medium: a stuck session never ends at the three-hour limit and its busy lock stays held.

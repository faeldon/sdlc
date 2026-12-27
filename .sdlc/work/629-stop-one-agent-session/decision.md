DECISION: ESCALATE

**Why:** The build meets R1–R16 by the reviewers' account. The code, test, docs and behaviour reviews are `PASS`, and the round gate is green. Two things need the person. D2 touches a policy value, so only they can settle it. The security review's one Medium finding is still open. The paid run, done by the maintainer at the landing, doesn't stand in for any test the repo could run. R1–R12 and R14 already have tests, including a real `factory.py agent` under a fake `claude`.

**Open items**
- security: Medium. `proc.communicate()` after `kill()` or `terminate()` has no timeout, so a child that still holds claude's pipes could hang the three-hour backstop with the busy lock held.
- security: Low. `person_stop()` and `cmd_rerun()` write with `write_text`, which follows a symlink. The other `runs/` records are written the same way.
- security: NIT. `_stopped_figures` evaluates `event.get("type")` before checking that `event` is a dict.
- docs: NIT. `AGENTS.md:340` should mention that `stop` and `rerun` are refused in an agent's session, as `tell` and `instruct` are.
- docs: NIT. One line in `words.md` runs past the file's wrap width.

**Decisions to confirm**
- SETTLED: D1: The spec's Design says `stop` never signals a process and reads no pid, and the R10 scan checks exactly that. `stop` makes only the git reads in `find_change` and `_slot_dir`, and the code and security reviews found no new kill path.
- ESCALATED: D2: Raising `FACTORY_BUDGETS["build"]` from 31,500 to 31,700 is a policy limit on the skill's guarded prose. Only the person decides whether the budget grows or other prose is trimmed.
  - OPTION: raise it by 200 — every pointer stays; the skill grows slightly
  - OPTION: trim other prose to fit — the budget holds; guarded text gets rewritten for an unrelated change
  - WHY: the extra text is one rule and two words in existing pointers, all this change needs

**Every other reason you escalate for**
- ESCALATED: look: `plugins/factory/scripts/factory.py: _session()`, `_end_child()` — an unbounded `communicate()` after a kill can hang the timeout backstop and keep the busy lock held. The person decides whether to accept it as built, file it in the register or send it back for a fix.
  - RISK: medium: a stuck session never ends at the three-hour limit and its busy lock stays held.

**What the person should see at the landing**
- SHOWN: `STOP_GRACE` was renamed to `SERVE_GRACE` for the `[ui]` serve code, so the new `STOP_GRACE` doesn't clash with it. The gate shows no breakage from it.
- SHOWN: `rerun *` is granted in the build skill's `allowed-tools`, as `fable *` is, so only the build question's yes stops the supervisor from spending a stop. `stop` itself has no grant, and `test_no_skill_grants_the_stop` pins that.
- SHOWN: `decided` is not in `TASK_STEP`, so a person's unspent stop doesn't gate `agent --task decided`. Every existing stop has the same gap.

**A check only the person runs**
- PERSON: Paid run, by the maintainer. Stop a real builder mid-session with `factory.py stop <NNN>`. Confirm `ended: true` within about 15 s, no orphan `claude` or Bash-tool child in `ps`, and a `"stopped": true` row in `runs/costs.jsonl`. Also see whether `claude -p` writes a `result` event after `SIGINT`: if it does, the row has a cost, and if not, the row has tokens only.
- PERSON: Run `factory.py accept 629` once. The reviewers read the two `checks.md` sections (R15, R16) and expect them to pass, but none ran them.

**For the person at ship**
- Look first at `_claude()`, `_end_child()` and `cmd_stop()` in `plugins/factory/scripts/factory.py`, then at `person_stop_problems` in `run_state.py`.
- The change touches no published interface the person hasn't approved. The busy lock's file still holds the pid alone, and the new files sit beside it under the same name scheme. The spec's *Contracts touched* names that contract.
- `autopilot.py` changed only to say that autopilot never spends a person's stop. That is the sensitive path.

- IMPACT: minor — a person can newly stop one agent session with `factory.py stop` and run it again with `rerun`. Nothing anyone already uses changes.

**Undone items:** none. `notes.md` doesn't exist, so there are no unticked items to dispose of.

**How to recover:** none named by the prompt.

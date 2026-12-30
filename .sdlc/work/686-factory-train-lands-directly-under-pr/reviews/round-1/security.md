VERDICT: PASS

## Notes

I found no Critical or High issue. The factory still runs no push, fetch or `gh` call of its own. Every write to the remote base goes through core's `_push_direct()`, behind the key `_direct_key()` gives. That key is tied to the change's commit and to the deploy and cleanup the yes named. Core reads the role again at each close, and GitHub's answer to the push still decides.

**Trust boundaries and STRIDE.**
- **The direct way: a spoofing or privilege risk.** Who may begin a direct train is checked three times:
  - `way_refusal()` requires `--by person`, a pull-request base, and a `LAND_SHOWN` record with `direct: true` that names every change.
  - pr-check must still offer the direct way after begin's pull.
  - Core's `--check` must offer it again at each close, and `--approved` must match.

  Autopilot hard-codes `--by autopilot` (`autopilot.py:126`), so the code refuses it.
- **The role reading: an information-disclosure or tampering risk.** `direct_reading()` is close's own reading, moved out of `_direct_offer()`. The key and `land` come from the remote's tip or the base branch through `_config_at()`, never from the change's config. pr-check runs it only when the base branch's committed `land` is `"pr"`. With the key unset it reads nothing.
- **Repudiation.** Each landing carries `Sdlc-LandedVia: way=direct` and `Sdlc-Landed: by=person`.
- **Partial state: a tampering or denial-of-service risk.** The `direct` mark is always cleared or passed on to close's own record (`_direct_closed()`, `_direct_resume()`, `_train_stop()`, `_train_eject()`). A lost race leaves the branch, the worktree and the local base where they were.

**Medium: an agent's session can begin a direct train.** `train.py:980` (`way_refusal()`) refuses `--way direct` for `--by auto` and `autopilot`. It doesn't refuse it inside an agent's session, though `land-check --asking` (`asking_refusal()`), `tell`, `instruct` and spike all do (`AGENT_SESSION_ENV`).
- **When it matters:** a person was shown the direct answer and said no or `leave one out`, so the `LAND_SHOWN` record still has `direct: true` and no train is under way. A misbehaving or prompt-injected agent session could then run `train --begin <ids> --by person --way direct`. That would push changes the person declined onto the remote's base, with no pull request.
- **Why it's Medium and not High:** it needs an agent session that can already run `factory.py`, and AGENTS.md calls these markers guards, not a boundary against a same-user process.
- **Fix:** add `if os.environ.get(factory.AGENT_SESSION_ENV): return "<…> is the person's yes, never an agent's"` at the top of `way_refusal()`, as `asking_refusal()` does. One line, with one more case in `test_way_direct_refuses_at_begin`.

**Low: `way_refusal()` doesn't check how old the record is.** It reads whatever `LAND_SHOWN` last recorded, with no check on the time it was asked. Each new `--asking` rewrites the record, so a stale `direct: true` lasts only until the next question. Comparing `record["asked"]` against a short window would narrow the case above. That's optional.

**Info: only the skill maps the answer to the flag.** Nothing in code links `yes, land directly` to `--way direct`: only the skill does that. This is the same as close's `yes, land it directly` by hand (682). It's acceptable because the role floor, core's key and GitHub's own permission still bound what can land, and the person did approve landing the batch.

**Info: unreachable fold case.** D5 is right that R9's fold case can't happen for a change that was never proposed: `_sort_fixups()` gives a `foreign` refusal instead, which also stops the train. Both ways stop it, so nothing is exposed.

**Done well:**
- `_direct_close()` stops, and never proposes instead, on every reading it can't trust.
- The `land = "local"` case and a proposed-by-hand case are passed to their own paths before anything is marked.
- `closed_on_base()` still requires one parent for a `way=direct` match.
- No new dependency, subprocess or `shell=True`, and no secret in any output.

- PREEXISTING: plugins/factory/scripts/train.py:858: `train --begin --by person` (with or without `--way`) isn't refused in an agent's session (`AGENT_SESSION_ENV`), though recording the question it follows is; a guard like `asking_refusal()`'s at begin would close it for every way.

**What I checked and ran:**
- I read the intent, the spec, `decisions.md` (D1–D5), the gate record (round 1, `Scope: round`, PASS) and the whole diff: `closing.py`, `landing.py`, `train.py`, `factory.py`, the land skill and its side files.
- I checked `by_refusal()`, `asking_refusal()`, `_approved()`, `_direct_key()` and core's key check (`closing.py:3956`), `closed_on_base()`, and where autopilot begins a train.
- I ran `pytest tests/test_land_direct_train.py -n 1`: 30 passed.

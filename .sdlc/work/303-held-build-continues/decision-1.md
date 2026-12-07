DECISION: ESCALATE

**Why**
The run stopped with the test reviewer's R2/R5 change still kept after two rounds. Open default D4 describes a safeguard the build doesn't have, and D5 decides whether an earlier yes can start a paid run after a later no. The gate passed and the code, security, behaviour, docs, UI and UX reviewers passed round 2.

**Open items**
- test: `tests/test_factory.py`, R2/R5. Most of the requested test now exists. What's missing is any assertion that `hold` accepts `start`'s `hold.run` on that non-default host, because the only `cmd_hold` call there expects a refusal.

**Decisions to confirm**
- SETTLED: D2: `plan.md` explains the `HOLD_WAIT` bound, the build skill reruns a still-waiting hold with no question or `fresh` and passes `timeout: 7200000`, and `test_hold_wait_returns_at_its_bound_still_waiting` covers the bound, so R7's other exits are unchanged.
- SETTLED: D3: spec R5 requires that `start` offer no new hold, `release_state()` does that, and round 2's `SEEN:` line keeps overlaps already present at the hold from counting as new (code and behaviour, round 2).
- ESCALATED: D4: the build doesn't follow the assumed default, since `_start_out()` offers the approving answer whenever there is a wait and never compares the checkout's run fields with the base branch's. On a worktree behind the base, you could approve a question naming one run and have another start with a matching digest. Only you can choose what the yes covers, and choosing the default as worded means another build.
- ESCALATED: D5: this is a policy and cost call. After a released hold stops and you answer no, the record still approves, so a later `/sdlc-factory:build` can start a paid run with no question once the cause clears.
- SETTLED: D6: the approved spec's R9 gives this wording word for word, `held_step()` and `REFERENCE.md` follow it, and the build skill still shows why and asks before anything starts (behaviour, round 2).

**Other reasons to look**
- ESCALATED: look: tests/test_factory.py: test_the_run_fields_are_the_run_start_names — its docstring says `hold` takes `start`'s digest, but nothing asserts it. The other successful approving holds the reviewers read run with no gate and no sensitive list, so `cmd_hold` could hash the wrong gate or list and those tests would apparently still pass.

## Reconsider the approach
Answer D4 first, then add the one missing assertion by hand, with no new model, requirement rewrite or change of approach.

- **What kept coming back:** the same test change. Round 2 added the test but left out its acceptance assertion.
- **The fix:** in that test, set a `[commands] check` on the host. Before the `sensitive` edit, call `cmd_hold(tree, "008", "288", "build", run)` and assert exit 0. Then check that the later refusal assertions still pass with the record in place.
- **The code:** `cmd_hold()` and `_start_out()` compute the digest from the same three inputs, so I read this as a gap in the test, not a fault in the code.
- **If D4 changes the build:** send it back once and include this assertion in that build.

**For the person at ship**
- **D4 first:** see `_run_fields()` and the `held_question()` call in `_start_out()` in `plugins/factory/scripts/factory.py`.
- **`SEEN:` timing:** `cmd_hold()` reads it when the hold runs, not when the question was asked. A same-code change that appears while the dialog is open is recorded as seen and won't block the release (code and security, round 2).
- **Beyond the spec:** the `SEEN:` line, the `HOLD_WAIT` bound and `hold.plain` are additions that `plan.md` records.
- **Approved interface:** the build skill's WAIT now approves a run that starts later. The spec's *Contracts touched* names this.
- **Sensitive path:** `landing.py` adds `released_by()` and `released` to the output. The security reviewer found it only reads, and `RUN_STEPS` is unchanged.
- **Smaller gap:** the land skill's Step 4 never names `released_problem`, so a failed read can look like nothing was released.
- **Your paid run:** the spec's Verification run is still yours. No agent session exercised the background wait or the no-question start. It needs a model session, so it doesn't stand in for a test the repo could run.

**Release impact**
- IMPACT: minor — a person can now approve a held build to start once what it waits on lands, and holds made earlier still ask.

**Undone items**
- UNDONE: A change that edits its own `.sdlc/factory.toml` gets a hold digest from the base branch's file (`_run_fields()`), not from the checkout's file its question was worded from. Both stay stable until the base branch changes, so a release still stops only on a base-branch change. Worth a line in `run_digest()`'s docstring if it ever matters. → dropped: D4 puts this question to the person, and `_run_fields()`'s docstring already says it reads the base branch's file alone
- UNDONE: `released_by()` runs `_start_out()` for each approving held change on every close. That is cheap for a few holds. A train closing many changes with many holds open would repeat it. → dropped: not worth doing at the number of holds expected, and no reviewer found a cost
- UNDONE: AGENTS.md's factory paragraph could name the approving hold beside autopilot as a second deferred approval. The spec leaves this open, so this change doesn't edit it. → dropped: nothing in that paragraph is now false, and the map changes only when it stops being true
- UNDONE: test: tests/test_factory.py: R2/R5 don't pin that `_run_fields()` reads the run the question names. The unit test hashes a hand-made dict, and every other expected digest is computed with `_run_fields()` itself, so dropping or hardcoding `mode`, `ui`, `models_at`, `max_runs` or `reviewers` there leaves the tests green; only `rounds` is exercised. Add a test on a host with non-default base-branch `factory.toml` values and a `[review] sensitive` list. It should assert `_run_fields(tree, tier)[k] == start_out[k]` for every `RUN_KEYS`, and that `start`'s `hold.run` is accepted by `hold` and differs once `sensitive` changes. → seed: Assert that hold accepts start's run digest on a host with a gate and a sensitive list

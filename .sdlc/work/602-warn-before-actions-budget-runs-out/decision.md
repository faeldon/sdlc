DECISION: READY

**Why:** All five reviewers return PASS in round 1. Every requirement R1–R17 has code and a test that would fail without it, and R15 is covered by a sound `checks.md` section. The billing read is GET-only, and the warning is built from fixed words and figures alone. A failed read, or any exception in the forecast code, changes neither the gate's exit nor its output. The builder's remaining steps (`budget --fresh` and a real gate) can only be run on a clone whose `gh` has `admin:org`. The fake-`gh` tests cover each of them, so none stands in for a test the repo could run.

**Open items:** None. Both reviewer nits, F1 and F2, are minor and F4 is a low-severity race on the minutes log. The docs nits F5 and F6 are layout only. The pre-existing `state['base']` issue is carried below.

**Decisions to confirm:**
- SETTLED: D1: R1 says the forecast returns the warning text "when the budget is already spent", and R3 gives that case its own wording ("is spent, so remote gates fall back here until <date>"). The spent case is the spec's, and `test_forecast_warns_only_within_the_days_before_the_reset` covers it.
- SETTLED: D2: R7 says a reply that isn't JSON or lacks the fields gives no warning. R8 puts one malformed entry per shape under test in `test_billing_readers_take_each_shape`. The security review confirmed the readers raise on a reply they can't place. A failed read leaves the gate unchanged, which is the intent's own rule.

**What the person should see at the landing:**
- SHOWN: D3, the builder made two read-only `gh api` GETs on this clone to capture a real reply shape, and kept only names-replaced fixtures — it is inside R6's read-only rule, and the real `date` is a timestamp that can repeat in a day.
- SHOWN: D4, the forecast already warns on this clone (about 1.3 days left), so remote gates may fall back here from around Dec 27 unless the budget is raised — it is the situation this change exists to show.
- SHOWN: the warning can land in a committed gate record's tail on a short run — it holds only days and a dollar amount, with no owner or mirror, and the spec accepts it.

**PERSON:**
- PERSON: after landing, on the clone whose `gh` has `admin:org`, run `uv run --quiet --group dev python tests/remote_gate.py budget --fresh`. Then run one real round gate and check that `sdlc.py status` shows the `⚠` line under `■ Machine` when `budget` said `warn: yes`. After the budget is raised, run `budget --fresh` and one gate, and the line should go. The maintainer runs this.

**For the person at ship:** Start with `tests/remote_gate.py` (`forecast()`, `budget_warning()`, `log_billed()`, `read_billing()`), then `_held_run()` and `_keep_remote_warning()` in `plugins/factory/scripts/factory.py`. No published interface is touched beyond what the spec's *Contracts touched* names. The new `SDLC-REMOTE-WARN:` signal line is documented in `docs/REFERENCE.md`, and the person approved it in the spec.

- IMPACT: minor — a host's remote can now print `SDLC-REMOTE-WARN:`, which the factory carries into the gate's JSON, `check` and `status`.

- UNDONE: pre-existing: plugins/factory/scripts/factory.py:14609: `_spike_drop_branch()` still takes `state['base']` from `state.json` and passes it to `git log` as `f"{state['base']}..{branch}"`. If someone edits a `base` to begin with `-`, for example `--output=<path>`, git reads it as an option and writes a file. R17 is guarding against exactly that kind of `state.json` edit, but this change doesn't touch the base. Fix: check `base` against a full hex object id before using it, or put `--end-of-options` before the range. → seed: Harden `_spike_drop_branch()` against a `state.json` `base` that begins with `-`

---
id: 602
slug: warn-before-actions-budget-runs-out
kind: spec
created: 2026-12-26
updated: 2026-12-26
---

# 602 — Warn before the remote gate's Actions budget runs out · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-26-20, 2026-12-26-21

**The forecast, in this repo's remote gate (`tests/remote_gate.py`)**

1. **R1.** A pure `forecast(billing, rows, now)` returns either None or the warning's text, and it reads nothing else. It returns None in each of these cases:
   - the budget lasts past the month's reset;
   - it runs out more than `WARN_DAYS` (3) days from `now`;
   - the burn rate is 0;
   - `billing` is None (no read, a failed read, or no Actions budget that stops usage).

   It returns the text when the budget runs out within `WARN_DAYS` and before the reset, or when the budget is already spent. Check: `test_forecast_warns_only_within_the_days_before_the_reset` in `tests/test_remote_gate.py`, parametrized over each case above. It fails if any case returns the other answer.
2. **R2.** The forecast's figures are worked out like this, with `PRICE = 0.006` dollars a billed minute (the Linux standard runner that `gate.yml` runs on):
   - **What's left:** the budget, less the month's net Actions amount from the usage report, less `PRICE` times the gates' own billed minutes logged since the start (00:00 UTC) of the report's newest day.
   - **The rate a day:** the larger of two figures: `PRICE` times the own billed minutes of the last 24 hours, and the report's Actions gross on its newest complete day (the newest date before its newest).
   - **Days left:** what's left over the rate.
   - **The raise:** the rate times the days to the reset, less what's left, rounded up to whole dollars. The reset is 00:00 UTC on the first of the next month.

   Check: `test_forecast_figures` pins a worked example. Budget 30, net 12, 1000 own minutes since the newest day began, 2000 in the last 24 hours, the report's newest complete day at 10, and `now` 2026-01-27T12:00Z. That gives 12 left at 12 a day: it runs out on 2026-01-28, and the raise is 42.
3. **R3.** The warning's wording is fixed. Only its figures change: days to one decimal, ISO dates and a whole-dollar amount. It is one of two lines:
   - `SDLC-REMOTE-WARN: the gate mirror's Actions budget runs out in about <d> days, on <date>, before the month resets on <date>: raising it by $<n> would carry it there`
   - `SDLC-REMOTE-WARN: the gate mirror's Actions budget is spent, so remote gates fall back here until <date>: raising it by $<n> would carry it there`

   Nothing from GitHub's replies reaches it: no owner, no mirror, no budget name. Check: `test_the_warning_is_fixed_words_and_figures` matches every warning `forecast()` gives against `WARN_SHAPE`. The fixtures name an owner and a mirror, and the test asserts that neither appears.
4. **R4.** Every run whose verdict `poll()` reads as completed appends one row, `{"at", "minutes"}`, to `BILLED_FILE` in the git common dir, whether the verdict is 0, 1 or 75.
   - `minutes` is the sum, over the run's jobs that have both `startedAt` and `completedAt`, of each job's span rounded up to a whole minute.
   - Rows older than 40 days are dropped when the file is written.
   - A failure leaves the file as it was, prints nothing and changes no exit.

   Check: `test_a_finished_run_logs_its_billed_minutes`, and `test_logging_minutes_never_changes_a_gate`, which makes the write raise.
5. **R5.** The billing read is made at most once a day. It reads `organizations/{owner}/settings/billing/budgets` and `organizations/{owner}/settings/billing/usage` for the current UTC year and month, where the owner comes from `git config gate.mirror`. The result is cached in `BILLING_FILE` in the git common dir, keyed by the owner and the UTC month, with a failed read cached as a failure. A cache under 24 hours old, for the same owner and month, makes no `gh` call, whether it holds figures or a failure. Each call carries `--hostname github.com` and `BILLING_TIMEOUT` (10 s). Check: `test_a_fresh_billing_cache_makes_no_call`, with a fake `gh` that counts its calls, run with a fresh figures cache, a fresh failure cache, a stale cache and a new month.
6. **R6.** The read never writes to GitHub. Every billing call is a `gh api` GET: no `--method`/`-X`, no `-f`/`-F`/`--field`/`--raw-field`, no `--input`. No other call names a billing path. Check: `test_the_billing_read_never_writes`, over the fake `gh`'s recorded argv, both from `run` and from `budget --fresh`.
7. **R7.** In each of the following cases the gate's output carries no `SDLC-REMOTE-WARN:` line, and its exit and every other line it prints are what they would be without the forecast:
   - `gh` exits non-zero (no `admin:org` token, a 403, a 404, or a 410 from the legacy endpoints);
   - a reply isn't JSON, or lacks the fields;
   - a call times out;
   - no Actions budget has `prevent_further_usage` on;
   - the forecast code raises anything.

   Check: `test_a_failed_billing_read_changes_nothing`, parametrized over those cases. It compares the output and exit against a run with no mirror owner billing at all.
8. **R8.** The readers accept the reply shapes GitHub's docs give. They are built from one real reply, captured with its names replaced (plan's first step, Verification):
   - a budget's product named as `budget_product_sku` or as `budget_product_skus`;
   - amounts as an int or a float;
   - `product` in any case;
   - usage items of other products ignored;
   - only budgets scoped to the organization counted, the smallest such Actions budget if there are several.

   Check: `test_billing_readers_take_each_shape`, parametrized over those shapes and one malformed entry each.
9. **R9.** `run`, in every mode, prints the warning, when there is one, once, as its first line, before the push. So a red run's last line is still its run number, and a 75 carries the warning too. Check: `test_run_prints_the_warning_first_on_every_exit`, for exits 0, 1 and 75 with a cache that warns.
10. **R10.** `remote_gate.py budget [--fresh]` prints, for the person, what's left, the rate a day, the run-out date, the reset date and whether a gate would warn. It reads through the cache rule of R5, and `--fresh` forces the read and rewrites the cache, so a raised budget clears the warning at once. It prints no owner or mirror. It exits 0 with figures, and 75 when it has none. `main()`'s usage names it. Check: `test_budget_prints_the_figures_and_fresh_rereads`, with the fake `gh`.

**The factory carries it (`plugins/factory/scripts/factory.py`)**

11. **R11.** `_held_run()` handles the warning for a remote's run (a `row` with `remote`, one that started):
   - **Reading it:** it reads the last `SDLC-REMOTE-WARN:` line of the run's output (`REMOTE_WARN_RE`), with C0 and C1 control characters dropped and the text cut to `run_records.WARNING_CUT` (300).
   - **Keeping it:** it writes `{"text", "remote", "at"}` to `run_records.REMOTE_WARNING` in the git common dir.
   - **Clearing it:** a run that ended within `GATE_TIMEOUT` with no such line removes the file. A run that timed out without one leaves the file alone.
   - **Failures:** an `OSError` is dropped.

   Any host's remote is read the same way, not only this repo's. Check: `test_a_remote_warning_is_kept_and_cleared` in `tests/test_factory_gate.py`, with an `echo` remote, as the `SDLC-REMOTE-CHECK:` tests use.
12. **R12.** The line is a signal alone. The same remote, with and without the line, gives the same verdict, the same `Exit:`, the same ledger row and the same record lines above the tail. Check: `test_a_remote_warning_never_changes_a_gate`, for a remote's exit of 0, 1 and a clean 75.
13. **R13.** `gate`'s JSON carries `remote_warning` with the text when its remote printed one. `check`'s `_remote_check()` prints one stderr line, `<change>: the remote gate warns: <text>`. Check: `test_gate_and_check_say_the_remote_warning`.

**`status` shows it (`scripts/run_records.py`, `scripts/sdlc.py`)**

14. **R14.** `run_records.read_remote_warning(text)` gives `{text, remote, at}`, or None for a file that won't read. `machine_use()` returns it as `remote_warning`. `status` prints the `■ Machine` section whenever it is set, even with no slot held, with a line `⚠  [commands] <remote> warns: <text> · <age> ago`. Nothing is printed when the file is missing or won't read. Status stays read-only. Check: `test_status_shows_the_remote_warning_with_its_age` and `test_read_remote_warning_refuses_bad_shapes`.
15. **R15.** The docs say all of this:
   - `docs/REFERENCE.md`, beside `SDLC-REMOTE-CHECK:`, says what a host's remote may print as `SDLC-REMOTE-WARN:` and where the person sees it;
   - the factory README says the same in its remote paragraph, and lists `REMOTE_WARNING` under *What sdlc reads and writes of the factory's*;
   - `docs/CONTRIBUTING.md`'s *The round gate off this machine* says how the forecast is read, that it needs `gh auth refresh -s admin:org`, and what `budget --fresh` does.

   Check: `checks.md` section `## The budget warning is documented`, a grep for `SDLC-REMOTE-WARN:` in all three files and for `admin:org` and `budget --fresh` in CONTRIBUTING.md.

**Nits taken in**

16. **R16.** (2026-12-26-20) When `branch-figures` gives no figures, `_spike_row()`'s `why` is fixed words and its exit, never what the command printed. This already holds at the base: `why if why in known else f"sdlc.py branch-figures failed (exit {code})"`. The change edits nothing here, and its landing retires the nit. Check: the existing `test_a_spike_row_why_is_fixed_words_and_the_exit` in `tests/test_factory_spike.py`.
17. **R17.** (2026-12-26-21) Every reader of a spike's branch and worktree builds them from the seed id, never from `state.json`. One helper, `_spike_names(seed)`, gives them from `SPIKE_BRANCH` and `SPIKE_TREE`. Its readers are:
   - `_spike_brief()`;
   - `_spike_begin()`'s `worktree add`;
   - `_spike_question()`'s preview;
   - `_spike_row()`'s `branch-figures`;
   - `_spike_drop_branch()`;
   - `_spike_end()`'s "from inside the checkout" check and its message to the person;
   - `cmd_spike()`'s state output.

   `state.json` still carries both keys, whose shape the existing test pins. Check: `test_a_spike_names_its_branch_and_worktree_from_its_id`. It rewrites `state.json` to name another branch and worktree, both of which exist. `--question`'s preview then names the spike's own, and `--end` deletes neither of them.

## Design

**Assumptions, checked in the code.**
- `tests/remote_gate.py` is this repo's own host command, `[commands] round_remote`, `land_remote` and `bisect_remote`. The plugin knows nothing of GitHub Actions.
- The helper already keeps state in the git common dir (`TIMES_FILE`, `times_file()`). It already reads every finished run's jobs with their times (`gh run view --json status,conclusion,jobs`, `check_seconds()`), and redacts the mirror from all it prints (`Gate.say()`). It redacts `owner/name`, never the bare owner, which is why the warning's text is fixed words (R3).
- In the factory, every remote run passes through `_held_run()`: from `_gate_step()` for a round, a landing and a bisect, and from `_remote_check()` for `factory.py check`. `REMOTE_CHECK_RE` is the precedent for reading a host's signal line from a remote's output.
- `status` already prints a factory note kept in the git common dir: `CLAUDE_SEEN`, read through `run_records.seen_note()` into `machine_use()["rules"]`. The new note follows that path.

**The forecast, in `tests/remote_gate.py`.** `run()` first calls `budget_warning(root, env)`, inside a `try` that turns any exception into None.
- **The owner:** read from `git config --get gate.mirror`. With no mirror, there is no warning.
- **The billing:** it reads `BILLING_FILE` and reads GitHub only when the cache is stale (R5). `read_billing()` turns the two replies into `{budget, net, through, day_gross}` or a failure. Its parts:
  - `budget_of()` picks the smallest org-scoped Actions budget whose `prevent_further_usage` is on.
  - `usage_of()` sums the month's Actions items' `netAmount`, and finds the newest date (`through`) and the gross of the newest complete day.
- **The burn:** `billed_rows()` reads `BILLED_FILE`.
- **The answer:** `forecast()`, the pure function of R1–R3, gives the text, which `run()` prints first through `Gate.say()`.

The forecast errs early in two ways, both on purpose:
- Own minutes on the report's newest day may be counted twice, since the report lags.
- While the month's net is still 0, the included compute isn't known, so `budget − net` treats it as spent. The forecast can then be early by at most the included compute.

Taking the larger rate covers a second clone running gates, which its own log can't see. `poll()` appends the run's billed minutes (`billed_minutes(run)`) before it acts on a completed verdict, 75 included (R4), beside `keep_times()`, under the same "measuring never changes a gate" rule. `main()` gains `budget [--fresh]` (R10).

**The factory carries it.** In `_held_run()`, beside the `overhead` it already reads for a remote's row, `remote_warning(output)` takes the last `SDLC-REMOTE-WARN:` text. `_keep_remote_warning(root, remote_key, text, code)` then writes or removes `run_records.REMOTE_WARNING` through `_record_write()` in `_slot_dir(root)` (R11). The result dict gains `warning`:
- `_gate_step()` puts it in `out["remote_warning"]`;
- `_remote_check()` prints it on stderr (R13).

Nothing reads the line for a verdict, and no record line is added (R12). The record's tail is the output as it was printed, so the line may sit there, as `SDLC-REMOTE-CHECK:` does. It holds fixed words and figures only (R3), and nothing the landing's leak scan refuses.

**`status` shows it.** `run_records.py` gains `REMOTE_WARNING = "sdlc-factory-remote-warning.json"`, `WARNING_CUT` and `read_remote_warning()`. `machine_use()` reads it as it reads `CLAUDE_SEEN`. `print_status()` treats it like `rules`: it shows the `■ Machine` section when it is set, then a `⚠` line with its age from `at`, so an old warning never reads as current (R14). It is cleared only by the next remote run that prints no warning, or, once the person raises the budget, by `remote_gate.py budget --fresh` followed by any gate.

**The spike's names (R17).** One helper, `_spike_names(seed) -> (worktree_rel, branch)`, returns `(f".claude/worktrees/{SPIKE_TREE.format(seed)}", SPIKE_BRANCH.format(seed))`. `_spike_begin()` writes the state from it, as today. Every reader listed in R17 calls it in place of `state["worktree"]` and `state["branch"]`. `_spike_listed()` already matches on `SPIKE_BRANCH.format(seed)`.

**Edge cases.**
- **No `admin:org` token:** `gh` exits 403, the failure is cached for the day, and no line is printed.
- **A budget that doesn't stop usage:** no cliff, no warning.
- **A new month:** the cache's month differs, so the next gate reads again.
- **A run we cancel (timeout or signal):** logs no minutes, which errs late. This is rare.
- **A remote the 575 rule keeps here:** runs no remote, so the note is left as it is.

## Contracts touched

- **Nothing about a project or a workspace** (`tests/test_nothing_local.py`). No mirror, owner or amount tied to them appears in code, tests or docs. Fixtures use neutral names, and the warning says "the gate mirror". The intent's own figures stay out of this spec.
- **Nothing committed names the mirror** (`remote_gate.py`'s docstring). The warning is built from fixed words and figures alone, never from a reply's text (R3), so it holds even though `say()` redacts only `owner/name`.
- **A host command's signal line is a signal alone**, as `SDLC-PROBE:` and `SDLC-REMOTE-CHECK:` are (AGENTS.md, *The factory*). The factory carries the text and decides nothing by it (R12). `_run_check()` is still the one place it runs a host's command.
- **`factory.py` never imports `sdlc.py`; a run's records are read in `run_records.py` alone.** The new file's name and reader live there. `factory.py` writes it and `sdlc.py` reads it, and the factory README's *What sdlc reads and writes of the factory's* lists it (R15), as `tests/test_modules.py` requires of a named record.
- **Writes with no WAIT.** `sdlc.py` writes nothing new, and `status` stays read-only. The factory's note is machine state in the git common dir, made inside a gate the person's yes started, like `CLAUDE_SEEN`. `remote_gate.py`'s cache and minutes log are this repo's own state, beside `TIMES_FILE`.
- **The fallback is unchanged.** Exit 75 and `REMOTE_FALLBACK_EXIT`'s handling aren't touched, and the forecast never changes an exit (R7, R12).
- **The scripts run on Windows** (`tests/test_windows.py`). Every new `write_text` passes `newline="\n"`, every `subprocess.run` names `encoding="utf-8"`, and nothing platform-only is imported at the top.
- **Checks only a person runs** (`.sdlc/SDLC.md`). The real billing read and a real remote gate are the person's, in Verification, never a requirement's check. Every requirement runs against a fake `gh`.
- **`[review] sensitive`** names `tests/remote_gate.py`, so this change gets the deep review.
- No invariant needs to change.

## Alternatives rejected

- **A refusal memory that skips the remote for the day after a billing refusal.** The person turned it down: the exit-75 fallback covers every cause alike, and a misread memory would cost a day of needless local gates.
- **Removing or cheapening what's underneath** (fewer shards, round gates local by default). That would cut spend but not warn before the cliff, and the intent wants the cliff seen coming. It's a separate decision about cost.
- **The burn rate from the factory's machine history** (the notes' recommendation). That history is the factory's private record. It holds the `remote-gate` step's seconds on this machine's clock (push, wait and poll), not the billed job minutes across four shards. A host command reading it would couple this repo's helper to the factory's record shape. The run's own jobs give the billed figure directly.
- **The usage report alone.** It lags the meter by hours, so the forecast would run late. The own-minutes log fills that gap.
- **A `gate.included` setting for the included compute.** It's another knob per clone. Treating the included compute as spent while net is 0 errs early by at most that amount, which is safe for a warning.
- **A check in the plugin or the factory that reads GitHub billing.** The plugin knows nothing of Actions, and this is one host's policy (*Push-backs at Stage 1*). The factory carries only a host-generic line.
- **`status` reading the helper's own cache.** `sdlc.py` would then know a file of one host's test helper.
- **A `Remote warning:` line in the committed gate record.** It would put the org's spend into public history for no reader. The gate's JSON and `status` reach the person.
- **The billing read in a background thread.** It's one bounded read a day (two calls at 10 s at most), so a thread and its interplay with the signal handlers isn't worth it.
- **A line in the build skill telling the supervisor to ask the person.** That's a prescription where a fact does the job: the gate's JSON and `status` already show it.
- **Changing a budget through the API.** The intent forbids it. Only GETs are made (R6).

## Verification

Run with no person present:

```bash
uv run --group dev pytest -q tests/test_remote_gate.py tests/test_factory_gate.py tests/test_factory_spike.py
uv run --group dev pytest -q -k "remote_warning or forecast or billing or billed or budget or spike_names"
./check.sh
```

Healthy output: every named test passes, and `./check.sh` ends green: ruff, the format check, pytest, and both `claude plugin validate --strict`. `uv run --quiet --script scripts/sdlc.py accept <change>` runs `## The budget warning is documented`, which exits 0.

The person's, on the clone whose `gh` has `admin:org`:

1. **Before the build:** capture one reply of each billing endpoint (`gh api --hostname github.com organizations/<owner>/settings/billing/budgets`, and `.../usage?year=<Y>&month=<M>`), with the owner and any names replaced. The builder writes R8's fixtures from it.
2. **After landing:** run `uv run --quiet --group dev python tests/remote_gate.py budget --fresh`. It prints what's left, the rate a day, the run-out and reset dates and `warn: yes|no`, and no owner or mirror.
3. One real round gate. When `budget` said `warn: yes`, its output begins with `SDLC-REMOTE-WARN: …`, and `sdlc.py status` shows `⚠  [commands] round_remote warns: … · <age> ago` under `■ Machine`. When it said no, neither appears.
4. After raising the budget: run `budget --fresh`, then one gate. The `status` line goes.


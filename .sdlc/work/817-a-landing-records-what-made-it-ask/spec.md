---
id: 817
slug: a-landing-records-what-made-it-ask
kind: spec
created: 2027-01-01
updated: 2027-01-01
---

# 817 — A landing records what made it ask, and drops the git reads it never uses · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: none.

What a landing records:

1. **R1.** `land-check --asking` records the signal kinds of each asked change in that change's `LAND_SHOWN` entry, as `kinds`, beside its `lines` and `checks_sha`. The kinds are the distinct ones its batch entry carried, in `SIGNAL_KINDS` order, and `[]` for a change with none. `read_shown()` still reads an entry with no `kinds`, or one whose `kinds` isn't a list of text, so `changed` and the preview come out the same for every record.
   Check: a test in `tests/test_land_question.py` asks a batch of two changes. One has a `finding` and a `checks` signal and one has none, and `kinds` reads back as `["finding", "checks"]` and `[]`. A second test writes one entry with no `kinds` and one with `kinds: 3`, and gets the same `changed` as with no `kinds` key at all.
2. **R2.** `train --begin --by person` sets `signals` on each member entry of the train state, from the kinds the change's `LAND_SHOWN` entry holds. It sets `signals: null` and `signals_unread` (one fixed why) in five cases:
   - the record is missing;
   - it won't read;
   - it has no entry for the change;
   - the entry has no `kinds`;
   - the entry names a word outside `SIGNAL_KINDS`.

   None of these refuses the begin.
   Check: a test in `tests/test_train.py` for each of the five, asserting the member entry and `state: begun`.
3. **R3.** `train --begin --by autopilot` takes `--signals <NNN>=<kind>[,<kind>…]` or `<NNN>=none`, and the option can be given more than once. It records each batch change's kinds as R2 does. A batch change it names no kinds for, or names with a malformed item, gets `signals: null` with its fixed why, never a refusal. `--signals` with any other `--by` is refused before anything moves, as `--impact` without `--by person` is (`_persons_impacts()`).
   Check: tests in `tests/test_train.py` for a good item, `none`, a missing change, an unknown word, and `--by person --signals` refused with nothing written.
4. **R4.** Autopilot's `land_batch()` passes `train --begin` one `--signals` item for each change in the batch. The kinds come from the `signal_kinds` that its own `land_checked()` read from `land-check`.
   Check: a test in `tests/test_autopilot.py` asserts the begin's argv carries each batch change's kinds, and `=none` for a change with no signal.
5. **R5.** `land_message()` writes `signals=<kind>,<kind>…`, `signals=none` or `signals=unknown` on the `Sdlc-Landed` line, after every field it already writes. `land --close` still writes `gate=` last. The value comes from the member entry, with two fixed cases:
   - `by=auto` is always `none`, a marshal's `joined=mid-train` change included;
   - a `by=person` or `by=autopilot` landing outside any train is `unknown`.

   With `unknown`, the body gains one line, `Landing signals unrecorded: <why>.`, where the why is one of the fixed constants. Only `SIGNAL_KINDS` words, `none` and `unknown` ever go in the field. No path, decision text or issue text ever goes on the line.
   Check: tests in `tests/test_land.py`, one for each of these landings:
   - `by=person` with two kinds;
   - `by=person` with none;
   - `by=auto`;
   - `by=autopilot`;
   - a joined change;
   - a rerun after a refused first commit, which writes the same line;
   - an unrecorded one, which gets `unknown` and the why line.

   Each test parses the line with `metrics.parse_trailers()` and asserts `gate=` is its last field after close.
6. **R6.** A relanded change that a person's train takes again (`_relanded_by_person()`) has its `signals=` rewritten from this train's member entry, in the same amend that rewrites `by=`. It is never rewritten where `by=` isn't.
   Check: a test in `tests/test_train_lifecycle.py` ejects a change that landed `by=auto`, lands it again in a person's train whose question showed `checks`, and reads `by=person … signals=checks`.
7. **R7.** A change that lands through a pull request carries the same field as a local landing. So does one that lands directly on a base that takes pull requests.
   Check: the pull-request landing test in `tests/test_land_pr.py` and the direct-train test in `tests/test_land_direct_train.py` each assert the change's commit carries `signals=`.

What the retrospective counts:

8. **R8.** `scripts/metrics.py` holds `LANDED_SIGNALS`, a copy of `landing.SIGNAL_KINDS`, and a pure reader, `landed_signals(landed)`. It returns:
   - the recorded kinds, as a list;
   - `[]` for `none`;
   - None (unrecorded) for a line without the field, for `unknown`, or for any word outside `LANDED_SIGNALS`.

   Check: a test in `tests/test_land_question.py` pins the copy to the factory's tuple, as `LANDED_GATES` is pinned to `GATE_KINDS`. A test in `tests/test_metrics.py` covers all five cases.
9. **R9.** The retrospective's pipeline figures gain `landing.signals`, counted over the window's factory landings (those whose `by=` is one of the three values). It holds:
   - `raised`: for each kind, how many changes it was recorded for;
   - `clearing`: the running count (the rules are below);
   - `none`, `unrecorded` and `n`.

   A landing from before this change counts as unrecorded, never as none.

   How `clearing` is worked out, over the recorded changes that raised at least one kind:
   - Start with no kind removed. At each step, remove the kind that leaves the most of those changes with nothing raised.
   - Each step records the kinds removed and `cleared`: the running total of those changes with nothing left. Changes recorded `none` are counted in `none`, never in `cleared`.
   - A tie goes to the kind earlier in `SIGNAL_KINDS`.
   - If no single kind would clear another change at a step, the step removes the pair of kinds that clears the most, ties going by `SIGNAL_KINDS` order of the first kind and then the second. The pair is recorded as one step with both kinds. This is how `open` and `assumed` are treated, since removing either alone clears nothing.
   - The count stops after `CLEARING_STEPS` (7) steps, or once every such change is cleared, or once neither a kind nor a pair clears any more.

   Check: tests in `tests/test_retro.py`, one for each of these cases:
   - a window with one change for each state: several kinds, one kind, none, no field, `unknown`; the test asserts `raised`, `none`, `unrecorded` and `n`;
   - a window built so that greedy order differs from `raised` order, asserting each step's kind and running total;
   - a tie, settled by `SIGNAL_KINDS` order;
   - changes that raise only `open` with `assumed`, which clear as one `open+assumed` step;
   - the stops: seven steps, all cleared, nothing more to clear.
10. **R10.** The report's `Pipeline:` text gains one line after `Landings gated:`:
    `- Landing signals: raised <kind> <n>, …; removed in turn, clearing <kind> <total>, <kind>+<kind> <total>, …; none <n>; unrecorded <n>; of <n>.`
    `raised` lists the kinds raised at least once, in `SIGNAL_KINDS` order. The line says `no signal recorded` when no kind was raised. A report whose figures are from before the field gets no line.
    Check: a test in `tests/test_retro.py` renders all three cases.

The git reads it drops:

11. **R11.** `parking.ready(root, paths=False)` asks git nothing about any change's paths, and its entries carry neither `paths` nor `overlaps`, so a later reader that expects them fails instead of finding them empty. `train --begin` calls it that way. `cmd_ready()`, `land-check`, `_take_adds()`, `_candidates_said()` and `landing_facts()` still get both keys.
    Check: a new test in `tests/test_train.py` counts `factory._changed_paths` calls during `train --begin` of two ready changes and finds none. `test_ready_lists_what_can_ship_in_the_order_to_ship_it` still passes.
12. **R12.** `_behind_base()` is given the `[land] behind` bound, read as `land_signals()` reads it. It asks git for the merge base, the diff and the change's paths only when `_behind_count()` reads at least that bound. Below the bound it returns the count with no shared paths. `land_signals()` reads the shared paths only at or past the bound, so the `behind` signal and its words stay the same.
    Check: a new test in `tests/test_land_base.py` puts a change 0 commits behind and then 3 commits behind, with a bound of 20. It asserts git was asked no `merge-base` and no `diff --name-only`, and that no `behind` signal was raised. `test_a_far_behind_change_signals_behind` still passes unchanged: no signal at 19, and at 25 a signal naming the count and a path both changed.
13. **R13.** `change_entry()` works out `land_parts()` once when no host probe ran for the change, reusing what `land_signals()` read. The answer is handed back through an optional argument, as `kinds` and `named` already are, and `land_signals()` keeps the pair it returns. `land_parts()` is read a second time only when `[land] probe` is set and `probe` is true. Either way the entry is the same as today's.
    Check: a new test in `tests/test_land_question.py` counts `land_parts` calls: 1 with no probe, 2 with one set.
14. **R14.** No signal is added, dropped, reworded or reordered, and `clear` means what it means today.
    Check: a new suite test in `tests/test_land_question.py` builds ready changes that between them raise `behind` (below and past the bound), `probe`, `finding`, `checks` and `open` with `assumed`. It compares each change's `signals`, `signal_kinds`, `excluded`, parts and `clear` against a reference built the way the base reads today: `land_parts()` read a second time, and the merge base, diff and paths always read. The test keeps that reference reading itself. Beside it, these already cover each signal's words and stay unchanged:
    - the existing tests in `tests/test_land_question.py`, `tests/test_land_base.py`, `tests/test_land.py` and `tests/test_land_checks.py`;
    - R8's pin, which fails on any reorder of `SIGNAL_KINDS`.
15. **R15.** The git-call bounds are set to what the suite measures once the change is in:
    - `TRAIN_GIT_BOUND` (`tests/test_train.py`) exactly, as its last entries were;
    - `READING_GIT_BOUND` and `STEP_GIT_BOUND` (`tests/test_train_gate.py`) to the measured figure plus their comments' margins, wherever the figure falls.

    Each comment gains a line naming the figure.
    Check: `test_the_step_memos_change_no_step` and `test_a_green_train_of_three_gates_once` fail if the dropped reads come back past the new bounds.
16. **R16.** The docs say what the field is and what the retrospective counts, in these places:
    - the trailer contract in `scripts/metrics.py`'s docstring, in its `Sdlc-Landed` paragraphs;
    - `docs/REFERENCE.md`, in *Metrics* and in the retrospective's figures;
    - `plugins/factory/README.md`, where `gate=` is described;
    - the `Sdlc-Landed` entry in `docs/FEATURES.md`.

    Check: `checks.md`, *The field is documented*, a search of those files alone: each names `signals=`, and none says `gate=` is anything but the last field. It names no base ref, and no `checks.md` section names `$SDLC_BASE`.

## Design

**What's taken as given, each checked in the code.**
- `land_signals()` already sorts each signal into a kind (`SIGNAL_KINDS`, `landing.py`), and `change_entry()` already returns the kinds as `signal_kinds`.
- Every landing goes through `train --begin`: the land skill's Step 3, and autopilot's `land_batch()`. `cmd_land()` is a step of a train.
- `_land_readiness()` runs `land_signals()` again at commit. But only `land --by auto` runs the probe there, no `behind` is passed, and by then accept and the skills' cases have run. So its reading isn't what the question showed.
- The `Sdlc-Landed` line is written in one place, `land_message()`. It is rewritten only by `_relanded_by_person()` (its `by=`) and by `_landed_gate()` (its last field, `gate=`).
- `parse_trailers()` reads any `k=v` field on that line into `landed`.
- The retrospective's pipeline lines are written in code (`_gated_text()`), so `templates/retro.md` is not edited.
- `land_signals()` uses `_behind_base()`'s shared paths only inside `if behind and behind[0] >= bound`.

**When the kinds are taken.** The kinds are those of the reading that decided whether the landing asked: `land-check`'s `signal_kinds` for each change in the batch. That reading reaches the commit by whichever way approved the landing:
- **By the person.** `land-check --asking` already writes `LAND_SHOWN` in the git common dir, the record `train --begin` already reads (`read_shown()`, for `cases_unseen()` and `checks_unshown()`). Each change's entry gains `kinds`, and begin copies them onto the member entry.
- **By autopilot.** Autopilot runs `land-check` without `--asking`, which is refused under autopilot, so nothing is recorded there. The loop already holds each change's `(kind, text)` pairs (`land_checked()`'s `kinds`) and passes the kinds alone to begin as `--signals`. `--by autopilot` is refused to every process but the loop's children (`autopilot_running()`).
- **By itself.** `by=auto` is `none` by the script's own rule: `_land_readiness()` refuses `land --by auto` while any signal stands, the probe's included. A change the marshal adds passes `addition_refusal()` only with no signal, and then meets the same refusal.

**Where they're written.** The kinds go in a field on the `Sdlc-Landed` line, `signals=`, after the fields the commit writes today and before the `gate=` that close adds last. They describe the same decision as `by=`, so they are written with it and rewritten only when it is: `_relanded_by_person()` gains a ` signals=\S*` substitution beside its `by=` one. The value is the distinct kinds, comma-joined in `SIGNAL_KINDS` order, or `none`, or `unknown`, as with `unreviewed=unknown`. With `unknown`, the commit body says why in fixed words, as `No snapshot of its last review.` does for `unreviewed=unknown`. The whys are constants:
- the question's record holds no reading of the change;
- autopilot's loop passed no reading of it;
- its reading names a kind the landing doesn't know;
- it landed outside a train.

**The member entry.** `_member_entry()` gains `signals` (a list, or None) and `signals_unread`, which begin sets from R2's or R3's source. `_land_commit()` already reads the member entry for `joined` (`train_names()`), and it reads `signals` the same way, for `land_message()`. A rerun of a refused commit reads the same entry, so it writes the same line.

**The retrospective.**
- `_pipeline()`'s landing part gains `signals`, built over the same `landings` that `_gated()` counts, from `landed_signals()`.
- `_clearing()` works out the running count over the recorded changes with at least one kind, as a greedy cover. At each step it removes the kind whose removal leaves the most such changes empty; a tie goes to `SIGNAL_KINDS` order.
- When no single kind clears another change at a step, the step tries pairs of the kinds still standing, in the same order. This is what lets `open` and `assumed` clear together: `land_signals()` counts an open default among the open decisions (`d["open"] and d["kind"] != "finding"`), so an assumed default always raises both.
- Nothing decides which kinds go together ahead of time. The pair step finds them from the window's own records, so a pair that always comes together today needs no table of its own.
- It stops after `CLEARING_STEPS` (7, the length of the person's worked example), once all are cleared, or once nothing more clears.
- `_signals_text()` writes the line, after `_gated_text()`.

**The reads dropped.**
- `parking.ready()` gains `paths: bool = True`. With `False` it skips `_changed_paths()` and leaves both keys out, and begin passes `False`. `_take_adds()` and `_candidates_said()` make their own `ready()` calls, with the default.
- `_behind_base(worktree, base, bound)` returns `(count, [])` right after `_behind_count()` when the count is below `bound`, and `(0, [])` when git can't tell, as today. `change_entry()` reads the bound as `land_signals()` does: `cfg["land"].get("behind", factory.DEFAULTS["land"]["behind"])`.
- `land_signals()` gains `parts: dict | None = None`, which it updates in place with its `land_parts()` answer. `change_entry()` passes one in and spreads it into the entry when no probe ran. When the probe ran, `change_entry()` calls `land_parts()` again, since the probe is given the change's checkout and may edit it (`run_probe()` empties the memo for that reason).
- Nothing else between the two readings writes. What `land_signals()` calls after `land_parts()` only reads: `resolution_signals()`, `unbuilt_signals()`, `unmade_edits()`, `base_deploy()`, `close_keys_set()`, `nit_findings()` and `autopilot_holds()`.

**Edge cases.**
- A `LAND_SHOWN` entry from before this change has no `kinds`, so its landing is unrecorded.
- An autopilot loop started before this change passes no `--signals`, so its landings are unrecorded. A loop newer than the `factory.py` it runs can't happen: both load from one plugin root, and `code_changed()` ends a run whose code changes under it.
- An excluded change never lands, and neither does a change that begin leaves out (cases unseen, checks unshown, a refused bring-up).
- A change ejected and then relanded by `auto` keeps its earlier line, as its `by=` does.

**Modules.** Each new function lives in the module that owns its job, and `tests/test_modules.py` gains a row where it asks for one:
- `landing.py`: the kinds in `write_shown()`, the field in `land_message()` and `_relanded_by_person()`, and the bound in `_behind_base()`;
- `train.py`: begin's reading of the kinds, and `--signals`;
- `parking.py`: `ready()`'s flag;
- `autopilot.py`: passing the kinds;
- `metrics.py`: the copy and the reader;
- `retro.py`: the figure, `_clearing()` and the line.

`factory.py`'s argparse gains `--signals` on `train`.

## Contracts touched

- **The metrics trailer contract** (`scripts/metrics.py`'s docstring; AGENTS.md *Metrics*: "extend them, never redefine"). This adds one field to `Sdlc-Landed`. `by=` keeps its three values, `joined=` stays right after it, and `gate=` stays last. A line without the field reads as unrecorded, never as none. No `Sdlc-*` line is added.
- **Writes before a WAIT, by a named exception.** `LAND_SHOWN` is already one, written only under `--asking`. This adds a key to it, not a new write, so `tests/test_modules.py`'s list stays as it is. `land-check` without `--asking` stays read-only.
- **Autopilot** (AGENTS.md *Autopilot*). Its calls stay its own: `by=autopilot` is unchanged, and `signals=` records autopilot's reading, never the person's. `--signals` is taken only beside `--by autopilot`.
- **The factory never imports `sdlc.py`, nor the reverse.** `metrics.LANDED_SIGNALS` is a copy, pinned by a test as `LANDED_GATES` is.
- **Nothing public names the agent, a project or a path** (`tests/test_nothing_local.py`). The field holds only `SIGNAL_KINDS` words, the why line is fixed text, and the tests' data uses neutral names.
- **No reading of the working tree is kept between checks** (`test_the_memo_never_keeps_a_working_tree_or_index_read`). The parts are reused only within one `change_entry()` call, and never after the probe, the one thing that may edit the tree between the two readings. The memo is untouched.
- **`[review] sensitive`** names `landing.py`, `train.py` and `autopilot.py`, so ship's review is the deep one. **`irreversible`** (`defaults/`, `templates/`) is not touched.
- **Windows** (`tests/test_windows.py`). No subprocess is added, and the one new write is a key in a file `write_shown()` already writes atomically.
- **No policy change is needed.**

## Alternatives rejected

- **The `alone` count** (how many changes a kind was the only one raised for). Over the 145 landed changes whose landing questions could be read, it is 12 for `shown` and 0 for every other kind, because most changes raise several. The running count tells them apart: `shown` 12, then `sensitive` 17, `person` 26, `undone` 34, `checks` 44, `finding` 55, `settled` 71.
- **Removing kinds in `raised` order.** The commonest kind isn't always the one that clears the most, since a kind raised mostly beside others clears little.
- **A fixed table of kinds that go together** (say, `open` with `assumed`). It would be a second list to keep beside `land_signals()`. The pair step finds such kinds from the records themselves.
- **Comparing with the base only when it hasn't moved.** The shared paths are read but never used anywhere below `[land] behind`, which is where most changes sit.
- **Taking the kinds at commit, from `_land_readiness()`'s reading.** By then the yes has run the checks and the cases, the probe runs only for `auto`, and `behind` isn't read. So it would miss the very kinds most likely to stop a batch.
- **A line of its own (`Sdlc-Signals:`).** It would be a new trailer name and a second line every reader must pair with `Sdlc-Landed`. The kinds belong to `by=`'s decision and must be rewritten with it.
- **Recording the signals' text, or a count for each kind.** The text names paths, decisions and issues, and the intent asks for the kinds alone.
- **Leaving autopilot's landings unrecorded.** Autopilot is the way that lands past its signals unattended, whose kinds the retrospective most needs.
- **`train --begin` working out the signals itself.** It would run every change's reading a second time, the host's probe included.
- **`land-check` writing a record for autopilot too.** That would make a read-only command write, and `LAND_SHOWN` means what the person was shown.
- **Removing or merging signals now.** The intent asks for the figures first (O3 comes later).
- **Keeping git's worktree answers for the length of a check** (turned down in the notes). In its first form, an edit another session made mid-check could land unnamed, and `tests/test_train.py` pins today's rule.
- **Reusing the parts after a probe.** It would show parts from before an edit the host's own command made.
- **Caching `parking.ready()`'s paths for later readers.** That is a store of answers in place of the reads, which the intent rules out.

## Verification

- `./check.sh` passes in full: ruff, the format check, `pytest --static`, the suite and both validates.
- The tests R1–R14 name, run alone while building:
  `uv run --group dev pytest -q tests/test_land_question.py tests/test_land.py tests/test_land_checks.py tests/test_train.py tests/test_train_lifecycle.py tests/test_land_pr.py tests/test_land_direct_train.py tests/test_autopilot.py tests/test_metrics.py tests/test_retro.py tests/test_land_base.py tests/test_factory_gate.py -n auto --dist worksteal`
  These existing tests must pass unchanged:
  - `test_ready_lists_what_can_ship_in_the_order_to_ship_it`
  - `test_a_far_behind_change_signals_behind`
  - `test_the_bring_up_reads_only_how_far_behind`
  - `test_the_memo_never_keeps_a_working_tree_or_index_read`
- R15's figures: run `test_the_step_memos_change_no_step` and `test_a_green_train_of_three_gates_once` with each bound set to 0 to read the counts, then set the bounds as R15 says. A healthy `TRAIN_GIT_BOUND` falls by about begin's path reads for each change.
- `checks.md`'s *The field is documented*, through `sdlc.py accept`.
- For the person, after the first real landing with this in:
  - `git log -1 --format=%B <the change's commit>` shows `Sdlc-Landed: by=person … signals=<kinds> gate=<kind>`;
  - the next `/sdlc:retro` shows the `Landing signals:` line, with every landing from before as unrecorded;
  - optionally, `uv run --quiet --script .sdlc/suite-cost.py processes`, after rebuilding the suite record by hand, shows the drop in processes.


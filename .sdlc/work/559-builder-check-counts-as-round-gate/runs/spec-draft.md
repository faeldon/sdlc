---
id: 559
slug: builder-check-counts-as-round-gate
kind: spec
created: 2026-12-24
updated: 2026-12-24
---

# 559 — A builder's green whole check counts as its round's gate · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Tests are in `tests/test_factory_gate.py` unless a requirement names another file.

R1. When its command ends, `factory.py check <NNN>` appends one row to the records ledger. The row
holds the change, the verdict, the exit, the command, the tree it ran on, how many paths outside the
change folders were untracked, its seconds, the `python` it found and when it ended. A test runs a
green and a red check and reads both rows. The same test asserts that neither row vouches for a
record (`vouched()`), nor shows in `person_rows()` or `recorded_closes()`.

R2. The row's verdict is `PASS` only by the gate's own rule: exit 0 within `GATE_TIMEOUT`, with
`_landing_hashes()` the same before and after. A parametrized test covers a non-zero exit, a
timeout and a green command that edits a tracked file. Each is `FAIL`, and after a report and a
snapshot `verdicts` still says `gate`.

R3. `check` keeps its output and its exit code, writes no gate record, and leaves the change's
folder as it was but for the machine's own rows. If the ledger can't be appended to, it says so in
one stderr line, returns the same code, and nothing counts. Tests: the existing
`test_check_runs_the_base_branchs_command_and_exits_with_its_code`, unchanged, and one with an
unwritable ledger.

R4. After a green `check`, a builder report and `snapshot --round <N>` with no edit between,
`build/round-<N>.gate.md` holds a new `PASS` attempt and `verdicts` says `review`, with no `gate`
run. The test's check command counts its runs, and fails if it ran twice. This replaces
`test_a_green_check_writes_nothing_and_never_clears_the_gate`, whose rule this change reverses. The
new test also asserts that `verdicts` says `gate` until the snapshot has run.

R5. The attempt has the gate's shape, with these differences:

- It has a line `From: check, <seconds>s, ended <UTC time>`.
- It has no `Seconds:` or `Waited:` line.
- Its output tail is one line saying the output went to the session that ran the check.

A test reads the attempt back through `read_gate_file()` and asserts `verdict`, `build`, `exit`,
`command`, `scope` (`full`), `worktree` and `untracked`.

R6. The attempt is vouched before it is written, and never added to a record the script didn't
write. A test asserts `vouched()` on the new record. It then repeats the run over a hand-written
`round-1.gate.md`, and asserts that file is unchanged and no attempt was taken.

R7. Any edit between the check and the snapshot makes the check count for nothing. A parametrized
test covers a tracked file edited, a tracked file deleted, a new untracked file, and an edit to the
change's own `plan.md`, `notes.md` and `checks.md`. Each leaves `verdicts` at `gate`. In the
change's folder only `build/`, `runs/` and `decisions.md` may differ, and a second test changes all
three and sees the attempt taken.

R8. A file that was untracked during the check and has been staged since makes the check count for
nothing, though the tree is the same. A test stages one with `git add` and sees `gate`.

R9. Only the newest run counts. A test asserts that a green check is not taken after a later red
check on the same tree, after a gate attempt on the round recorded since (red or green), or after it
was already taken once.

R10. A check counts only while its command is still the base branch's `[commands] check`. A test
changes that command on the base branch between the check and the snapshot, and sees `gate`.

R11. Where the base branch sets `round_check`, a green whole `check` still satisfies the round. The
attempt names `check`'s command, has no `Scope:` line, and `round_check` never runs. A test asserts
all three.

R12. No agent's words count. A test files a builder report that says the check passed and cites it
under `## Evidence`, with no ledger row, and sees `gate`.

R13. `snapshot` always writes its snapshot and exits as it does today. When the change has a check
row, its JSON gains `gate`: `{"taken": true, "attempt": k, "to": path}`, or `{"taken": false,
"why": …}`, naming the first paths that differ when an edit is the reason. A test reads both shapes
and asserts the key is absent with no check row.

R14. Only an unreviewed build round is touched. A test shows that `gate --land` and `gate --patch`
still run their command after a green check on the same tree, and that a snapshot of a round with a
review takes nothing. The patch case goes in `tests/test_patch_round.py`.

R15. The landing reads the attempt as it reads any green round attempt, with no edit to
`landing.py` or `train.py`. A test in `tests/test_train.py`, beside
`test_a_train_of_one_reuses_its_round_gate`, lands a lone change whose round gate came from a check
and sees that gate reused.

R16. Both record readers, `read_gate_file()` and `run_records.read_gate_attempts()`, give `source`:
`check` for such an attempt, else null. `test_both_gate_readers_read_the_command_and_tail_alike`
(`tests/test_modules.py`) gains the key and a sample record with the line.

R17. The retrospective's gate figures never count the check's time as a gate's.
`pipeline.gates.window.round` and `previous.round` gain `from_check`, how many attempts came from a
check, and the report's round-gate line names the count when it isn't 0. A test in
`tests/test_retro.py` compares a window with and without such an attempt: `seconds` and `wait` are
the same, and only `from_check` moves. A test in `tests/test_modules.py` asserts that `idle_waits()`
adds nothing for it.

R18. The builder's prompt and the docs say what a check now does. A `checks.md` section, *The docs
say a check can stand for the round's gate*, greps `plugins/factory/agents/builder.md`,
`plugins/factory/README.md` and `docs/REFERENCE.md` for `From: check`, and fails if the README or
`factory.py` still says `records nothing` or `recording nothing` of `check`.

## Design

### Two moments, one existing step

The attempt can't be written when the check passes. Its `Build:` is `build_hash()`, the round's
report and snapshot together, and neither exists yet. `verdicts` can't write it either, since
`loop_state()` writes nothing and `agent` builds prompts from the same reading. So:

1. **`cmd_check()` records what it ran**, as a ledger row.
2. **`cmd_snapshot()` takes it**, right after writing the snapshot. The build skill and autopilot
   already run `snapshot` after every builder report and before `verdicts`, so the loop gains no
   step and neither caller changes.

### The ledger row

`cmd_check()` reads the tree (`worktree_tree()`), the untracked count (`landing.untracked_outside()`
with every change folder exempt, as the gate counts it) and `_landing_hashes()` once it holds its
slot, and the hashes again after the run. It then appends one row through `_append_ledger()`:

`{"change", "check": "PASS"|"FAIL", "exit", "command", "tree", "untracked", "seconds", "python", "at"}`

The row has no `record` or `sha256`, so like the `closes` row it vouches for nothing. The ledger is
in the git common dir, so the row dirties no checkout, an agent's Edit and Write can't reach it, and
there is no new file to clean up. A check that never ran (a refusal, or a wait past `SLOT_WAIT`)
appends nothing. A check that is killed appends nothing either, and says nothing about the tree.

### Taking it

A new function in `factory.py`, called by `cmd_snapshot()`, takes the change's newest check row when
all of these hold:

- Round `n` is the newest build round, with no reply under `reviews/round-<n>/`.
- The row is `PASS`, and no ledger row vouching for one of this change's `build/round-*.gate.md`
  comes after it. Ledger order is the only clock. It keeps an older pass from overruling a newer red
  gate, and makes each check count once, since taking it vouches for a record too.
- Its command is `_base_check()` as it stands now.
- Its tree and `worktree_tree()` now differ, by `git diff-tree`, only under the change's own
  `build/` and `runs/` and in its `decisions.md`. A tree git can't read never matches.
- The untracked count is the same.
- The gate record is absent or vouched (`_unvouched_refusal()`).

It then writes the attempt. The code in `_gate_step()` that appends a section, vouches for the text
and writes the file moves into a helper both call, so the two can't drift. A gate's park is dropped,
as after any attempt that isn't busy.

The three exempt places are what the script writes between the check and the snapshot: the report,
its evidence record, the machine's and cost rows, and the person's words from `tell`. Without the
exemption no check could ever count. Everything else in the change's folder does count, so an edit
to `plan.md` or `notes.md` after the check means the gate runs.

The report itself is written after the check, so the check never read it. The landing already
accepts that: `reusable_gate()` lets the change's own folder differ, and `leak_lines()` scans the
folder at every landing gate.

### Figures

The check's run is already in `runs/machine-use.jsonl` and `runs/machine-waits.jsonl` under step
`check`, inside the builder's own agent time. `Seconds:` and `Waited:` lines would count it again,
in the retrospective's gate spread and in `Sdlc-Lead`'s `idle_gate`. A reused landing gate leaves
`Seconds:` out for the same reason. The `From:` line keeps the duration for a person to read. Its
pattern lives in `run_records.py` alone, and `factory.py` reads it from there.

### What the builder is told

`builder.md` keeps its advice that a whole run only for the report adds little. It gains the facts:
a green `check` with no edit after it is taken as the round's gate, and any edit after it, `plan.md`
and `notes.md` included, voids it, so a builder that wants one runs it last. *A red gate* stops
calling the builder's own run only "a check along the way". These are facts about the script, not a
new step.

### Docs to bring in line

- `plugins/factory/README.md`: *Gated by the script*, *Agents leave the whole suite to the gate*
  ("It records nothing, so it never stands in for the gate"), and *Mechanism*'s "records nothing
  (`check`)".
- `docs/REFERENCE.md`: the `pipeline` gate figures.
- `factory.py`: the docstrings of `cmd_check()`, `cmd_snapshot()`, `read_gate_file()` and the
  module, and `check`'s command description.
- The ledger's comment in `run_records.py`, which lists what its lines hold.

## Contracts touched

- **"A gate, build or accept record is a verdict only while the records ledger vouches for it."**
  Kept. The attempt is vouched before it is written, and the check's row is never read as a verdict
  on its own.
- **`_run_check()` is the one place a host's command runs.** Kept. Nothing new runs a command.
- **"No agent but the builder runs `checks.md`."** Untouched. `check` runs `[commands] check`,
  never the acceptance checks.
- **`run_records.py` parses a run's records alone.** Kept. The `From:` pattern is defined there, and
  `KEPT_APART` gains no pair.
- **`run_state.py` writes nothing.** Kept. The write is in `snapshot`.
- **Tier 2, "a change to what something a host already has means".** `check` was documented as
  proving nothing, and now it can. This is the change's purpose, so its docs change with it. Records
  already in history read as before.
- **The trust boundary: this one moves, and the person should know it.** A gate runs in the
  supervisor's environment. A check runs in the builder's session, so a variable the builder set for
  that command (a test runner's options, say) reaches the host's check. No agent's word is taken,
  and Edit and Write still can't forge anything. A shell command could already append to the ledger,
  which the factory README says it doesn't protect against. What is new is that an accidental
  setting could narrow a check that counts. The attempt's `From:` line shows where it came from.
  The first open question asks whether a landing may stand on it.

## Alternatives rejected

- **Remove `factory.py check` from the builder's prompt** (the subtraction). It ends the double run,
  but takes away the builder's one way to run the whole suite before it reports, which catches what
  its slices' tests miss.
- **Cap `check` at one run a round.** The gate still repeats that run.
- **Write the attempt when the check passes, and void it if the tree moves.** The build it would
  name doesn't exist yet, and every later edit would need something to notice it and rewrite a
  vouched record.
- **Write it from `verdicts`.** `loop_state()` is read-only, and several commands share its reading.
- **Keep the proof in a file in the change's folder.** The builder can edit there, or put back an
  older version the ledger once vouched for. It would also be committed with the change.
- **Exempt the change's whole folder from the comparison,** as the landing's reuse does. An edit to
  `checks.md` or `plan.md` after the check would then pass unseen, against the intent's constraint.
- **Record a failed check as a red attempt.** A builder running the suite midway expects failures,
  and two would spend the round's fixes. It would make running the check early costly, which is when
  it is most useful.
- **Run `round_check` anyway after a green `check`.** It repeats what `check` covers, and is the
  waste the intent names.
- **Copy the check's output tail into the attempt.** `check` streams its output, so keeping a copy
  means capturing it, for the tail of a green run that nobody needs to fix.
- **Take a check for a patch round too.** The intent names the build round's gate alone. A patch
  round names its build another way, so it would be a change of its own.

## Verification

- `uv run --group dev pytest -q tests/test_factory_gate.py tests/test_modules.py` passes, with the
  new tests in it.
- `uv run --group dev pytest -q -n auto --dist worksteal tests/test_train.py tests/test_patch_round.py tests/test_retro.py tests/test_autopilot.py`
  passes.
- `./check.sh` is green, `claude plugin validate --strict` included.
- The `checks.md` section of R18 exits 0.

For the person, after release: in the next factory change whose builder ran `check` last,
`build/round-<N>.gate.md` shows a `From: check` line, and the round went to review with no gate run.
The next retrospective's `from_check` says how often it happens.

### Boundaries

- **Always:** when anything about the check is in doubt, the round's gate runs as today.
- **Ask first:** any edit to `landing.py`, `train.py` or `closing.py`, or letting a check count for
  a patch or landing round.
- **Never:** read a builder's report to decide a verdict, count a check on a tree that moved, make
  the builder run the check, or change slot accounting for read-only commands, which is a separate
  change.


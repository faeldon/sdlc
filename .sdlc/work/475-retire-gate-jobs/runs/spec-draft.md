---
id: 475
slug: retire-gate-jobs
kind: spec
created: 2026-12-19
updated: 2026-12-19
---

# 475 — The factory stops reading `gate_jobs`, so the next release can be cut · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

R1. The factory reads no `gate_jobs`. `factory.load_config()` returns no top-level `gate_jobs`. Its
`machine` is `{"slots", "gate_jobs": 1, "gate_weight"}`, and the base branch's `gate_jobs = 3`,
`gate_jobs = 0`, `gate_jobs = "two"` or a checkout's own `gate_jobs = 8` changes none of the
three. With 12 usable cores and `gate_jobs = 3` on the base branch, the result is `{"slots": 12,
"gate_jobs": 1, "gate_weight": 9}`, where the old reader gave `3, 3`. `start`'s output has no
top-level `gate_jobs`. Check: `tests/test_machine.py::test_a_set_gate_jobs_changes_no_budget`,
which replaces `test_gate_jobs_is_deprecated_but_still_read`. It fails if any reader comes back.

R2. The hand gate reads its budget the same way. `sdlc._machine_at()` gives `gate_jobs` 1 for every
base-branch text, and its gate weight follows from `[machine] slots` alone. It still equals
`factory.load_config()`'s `machine` for each text. In
`tests/test_hand_gate.py::test_the_hand_gate_reads_the_machine_as_the_factory_does`, every
`gate_jobs` text gives `(12, 1, 9)`, and `gate_jobs = 2` with `slots = 20` gives `(20, 1, 15)`.
The test fails if either copy reads the key or if the two copies disagree.

R3. A host that still sets the key is told, once. When the base branch's `.sdlc/factory.toml` sets
a top-level `gate_jobs`, `factory.py config` gives exactly one warning about it. The warning starts
`gate_jobs is no longer read` and names `.sdlc/factory.toml on <base>`, the key's line as written,
`[machine] slots` as what sets the machine's budget, and `remove the line`. A `gate_jobs` set only
in this checkout's file gets the same one warning, naming this checkout's file. Neither case gives
`unknown key gate_jobs`, and an unset key gives no warning. Check:
`tests/test_machine.py::test_a_removed_gate_jobs_is_named_once`, which replaces
`test_gate_jobs_warning_names_the_file_and_line`. Its cases: base only, checkout only, both, line
2 under a comment, and unset.

R4. Setup's drift keeps reporting the key. Core's `FACTORY_KEYS["gate_jobs"]` stays exactly as it
is, so drift still proposes removing the one line, and reports it as `breaking` once the plugin's
version reaches its `until`. `tests/test_machine.py::test_factory_keys_match_the_factorys` is
rewritten: every `FACTORY_KEYS` key is in the factory's new `REMOVED_KEYS` with the same `now`,
and the reverse holds too, so a key the factory stops reading is never left out of drift. The
existing tests `test_a_deprecated_factory_key_is_reported`,
`test_a_retired_factory_key_is_breaking` and `test_a_deprecated_factory_key_keeps_setup_incomplete`
(`tests/test_setup_lifecycle.py`) pass unedited.

R5. The shim and its readers are gone. `.sdlc/deprecations.toml` holds no `gate-jobs` entry. No
script under `scripts/` or `plugins/factory/scripts/` defines or names `_gate_jobs()`,
`_gate_jobs_warning()`, `DEFAULTS["gate_jobs"]`, `DEPRECATED_KEYS` or `GATE_JOBS_DEFAULT`, or reads
`gate_jobs` from parsed TOML (`get("gate_jobs"`, `["gate_jobs"]` on a parsed file). `sdlc.py
release --check` names no `shim gate-jobs`. The tests `test_gate_jobs_is_deprecated_but_still_read`
and `test_gate_jobs_has_a_deprecation_entry` are gone. Check: `checks.md` section *The gate-jobs
shim is gone*: a grep of `.sdlc/deprecations.toml` and the scripts that exits 0 only when none of
these appear, then `release --check` with its output searched for `shim gate-jobs`.

R6. The docs describe the pool without the key and say it was removed. `plugins/factory/README.md`'s
sample `factory.toml` has no `gate_jobs` line. Its *One machine budget* bullets and
`plugins/factory/MACHINE.md`'s admission path describe one turn (a gate on its fixed weight holds
slot 0), not "the first `gate_jobs` slots". `docs/REFERENCE.md`'s *The machine's share*, *A
factory key on its way out* and the hand gate's paragraph, and the `AGENTS.md` map's line on what
the hand gate reads, no longer call the key deprecated or still read. Each place that names
`gate_jobs` says it is no longer read and that `[machine] slots` replaces it. Check: `checks.md`
section *No doc reads gate_jobs as live*: a grep of those five files that fails on
`gate_jobs.*(deprecated|still read|still bounds)`, `divided by .gate_jobs`, `first .gate_jobs.
slots`, `default .gate_jobs`, or a `gate_jobs =` line in a sample block.

R7. (Nit 2026-12-19-34.) A gate attempt that isn't busy leaves an agent's park. A build round's gate
attempt that isn't busy still removes a `PARKED: gate` record, or a `runs/parked.md` that won't
read. It now leaves a `PARKED: agent` record byte for byte. Check:
`tests/test_factory_park.py::test_a_gate_that_isnt_busy_leaves_an_agent_park`, which fails if
`_gate_step()` goes back to removing the file whatever its step.

Nits taken in: 2026-12-19-34

## Design

**What I took as given, each checked in the code.** The release refusal comes from
`shims_due()`, called by `_release_refusals()` (`scripts/sdlc.py`), which compares each shim's
`remove_in` with the version the release cuts. `plugin.json` is at `1.15.0`. Three readers take
`gate_jobs` from a `factory.toml`:

- `_gate_jobs()`, whose result `_machine()` passes to `machine_of()`;
- `_load_config()`'s check that this checkout's value differs from the base branch's;
- `_machine_at()` in `scripts/sdlc.py`.

Everything downstream of them gets the number through the `machine` dict (`machine["gate_jobs"]`),
never from the file. `factory_records.py` holds only the pure slot functions, which take
`gate_jobs` as an argument and read no config. `FACTORY_KEYS` and `_factory_drift()` read the base
branch's file on their own, and nothing in this change touches them.

**The slot code stays as it is (the intent's first open question).** `step_weight()`,
`gate_turns()`, `slot_range()`, `slot_pick()` and `take_plan()` keep their `gate_jobs` parameter,
in `factory.py` and in `factory_records.py`. `machine_of(slots, gate_jobs=1)` keeps its optional
second argument, so the many pure tests that pass `machine_of(10, 3)` or a hand-built machine dict
still exercise the slot code at any number of turns. What changes is that no config ever sets that
number: `_machine()` calls `machine_of(slots)`, and `_machine_at()` builds `{"slots": slots,
"gate_jobs": 1, "gate_weight": factory_records.step_weight("gate", slots, 1)}`. The `machine`
dict keeps its `gate_jobs` key, fixed at 1, so every caller (`_use_text()`, `machine_slots()`'s
plan, `step_weight()` at the agent, accept and gate call sites, and the hand gate's `take_plan()`
and `slot_pick()`) keeps working unchanged. `factory_records.py` is not edited, and its pinned
copies keep matching through `test_the_weight_copies_are_the_factorys`. Bug 2026-12-19-31 is about
to change the same slot-taking code, so this change stays out of its way.

**In `plugins/factory/scripts/factory.py`:**

- `DEFAULTS["gate_jobs"]` and its comment go, and so do `DEPRECATED_KEYS`, `_gate_jobs()`,
  `_gate_jobs_warning()`, `cfg["gate_jobs"]` and `_load_config()`'s checkout-differs check.
  `_machine(root)` loses its `gate_jobs` parameter.
- New: `REMOVED_KEYS = {"gate_jobs": {"now": "[machine] slots"}}`, the top-level keys the factory
  no longer reads, which `config` names. Its comment says core's `FACTORY_KEYS` holds each one too,
  for drift (R4).
- `_removed_warnings(root, data)` builds R3's warnings. For each key in `REMOVED_KEYS`, if
  `_base_factory(root)` sets it, the warning names the base branch's file and the line, found with
  `key_line()` on the text `_git_call(("show", f"{base}:..."))` returns, as `_gate_jobs_warning()`
  did. Otherwise, if this checkout's parsed `data` sets it, the warning names this checkout's file.
  Either way it is one warning: `gate_jobs is no longer read (<where>): [machine] slots sets the
  machine's budget, and a gate on its fixed weight takes the plugin's share of it; remove the
  line`.
- The base-branch half runs before `_load_config()`'s early return for a checkout with no file. The
  checkout half runs after the file parses.
- The `unknown key` list skips keys in `REMOVED_KEYS`, so no key is warned of twice.
- `key_line()` stays, with its pinned copy in core.
- The comment above the slot lock names (`# stay, under the names gate_jobs slots had`) and the
  docstrings of `machine_of()`, `step_weight()` and `gate_turns()` say the gates' turn count is
  fixed at one. The parameter stays only so the pure functions keep their shape.

**In `scripts/sdlc.py`:**

- `_machine_at()` no longer reads `gate_jobs`, as above.
- `GATE_JOBS_DEFAULT` goes, along with its mention in the comment above `SLOT_NAME` (that comment
  also names `DEFAULTS["gate_jobs"]` and `_gate_jobs()`).
- `test_the_slot_copies_are_the_factorys` drops its `GATE_JOBS_DEFAULT` line. The equality of the
  two machine readings stays pinned by R2's test.
- `FACTORY_KEYS` and its entry are unchanged. Only its comment changes: "Core's copy of the
  factory's `DEPRECATED_KEYS`" becomes "one entry per key the factory is dropping or has dropped
  (`DEPRECATED_KEYS` while it still reads one, `REMOVED_KEYS` after)". `DEPRECATED_KEYS` is named
  there as the place a future deprecation goes, not as a live name.

**`.sdlc/deprecations.toml`:** the `[[shim]] gate-jobs` block goes. The header comment stays.

**Tests that set the key through config to get more than one gate.** These cases can no longer
happen, so they go or are reshaped:

- `tests/test_factory_gate.py::test_two_gates_with_a_limit_of_one_run_one_after_the_other` keeps
  only `jobs = 1`.
- `tests/test_hand_gate.py::test_a_hand_gate_waits_for_a_factory_gates_slot` keeps only `jobs = 1`.
- `tests/test_factory_agent.py::test_gate_jobs_is_read_from_the_base_branch_and_checked` goes. R1
  and R3 cover what it did.
- `tests/test_factory_loop.py::test_config_defaults_and_its_warnings` loses the top-level
  `gate_jobs`.
- `tests/test_factory_ui.py` uses `factory.machine_of(1)["gate_jobs"]` in place of
  `factory.DEFAULTS["gate_jobs"]`.
- Tests that commit a harmless `gate_jobs = 1` or `gate_jobs = 2` line only to set up config
  (`tests/test_hand_gate.py`, the 889/1206/1228 sites; `tests/test_factory_gate.py`, the 1049 site)
  drop the line, so no test depends on a key that is no longer read.

The `key_line()` parametrised cases in `tests/test_machine.py` keep `gate_jobs` as their sample
key: they test a line scan, not a reader. Slot behaviour at more than one turn stays covered by
the pure tests on `machine_of(slots, jobs)`.

**The nit (R7).** In `_gate_step()`, the line `(folder / PARKED).unlink(missing_ok=True)` under
"An attempt that wasn't busy ends a build round's park" becomes `parking.drop_gate_park(folder)`.
That is a new twin of `drop_agent_park()` in `plugins/factory/scripts/parking.py`. It removes
`runs/parked.md` unless the file reads as `PARKED: agent`. A gate's park and a record that won't
read go as they do today. An agent park is left for `verdicts --record`, which already removes one
standing in front of a step that isn't its own as stale (`run_state._read_agent_park()`).
`parking.py`'s docstring says "a gate's park" where it says the next attempt that isn't busy
removes it. The function lives in `parking.py` by the same rule as `drop_agent_park()`, one of
the park's named entries (`tests/test_modules.py`).

**Mixed versions on one machine.** `SLOT_NAME`, the hold files and the gate queue's ticket shape
don't change, so a 1.15.0 process and one of this release share the same slots. A 1.15.0 process
under a host's `gate_jobs = 3` counts three turns while the new one counts one. While both run,
more fixed-weight gates can start than either alone would allow, never fewer, and it ends when the
older process does.

**Between this landing and the release.** `plugin.json` stays at `1.15.0`, so drift on this
repo's own tree would call a set `gate_jobs` "deprecated: 1.16.0 stops reading it" even though
the factory has stopped. This repo sets no `gate_jobs`, and hosts only see releases, which are
2.0.0 or later and so past `until`, where drift says `breaking`.

**Boundaries.**

- Always: no config is read for the turn count, and whatever remains reads only the base branch's
  file or warns about this checkout's.
- Asks first: nothing here needs a run-time question.
- Never:
  - touches another shim, `RETIRED_KEYS`, or `FACTORY_KEYS`' entry;
  - changes the slot functions' signatures or `factory_records.py`;
  - edits `.sdlc/DIRECTION.md` (the retrospective's document, which mentions `gate_jobs = 1` in a
    plan);
  - adds a config key.

## Contracts touched

- **Deprecation contract** (`AGENTS.md`, *Releasing*: a shim gets an entry in
  `.sdlc/deprecations.toml`; *Setup*: `breaking` is a renamed or dropped key, and `FACTORY_KEYS`
  outlives the factory's entry). This change completes the contract rather than bending it. The
  shim goes in the release that is past its `remove_in`, and `FACTORY_KEYS` keeps the key so drift
  reports it as `breaking` from that release on, as its comment has always said. The pin test
  changes its rule from "the factory's `DEPRECATED_KEYS` as it is" to "deprecated or removed, the
  same `now`". Its version clause ("keeps one the factory dropped only once its `until` has
  passed") goes. That clause could never hold: release refuses to cut the version that would make
  it true while the shim is still there. This is a test rule, not a policy edit, but the reviewer
  should see it.
- **A change can't give its own gate more room** (the base branch's config alone). Nothing reads
  the key at all now, and the warning reads the base branch's file first.
- **Pinned copies between `factory.py`, `factory_records.py` and `sdlc.py`.** The slot functions
  and `key_line()` are untouched. The machine reading's equality is pinned by R2's test, and
  `SLOT_NAME` and the poll constants by `test_the_slot_copies_are_the_factorys`.
- **`factory.py` never imports `sdlc.py`, and core reads only the factory's files.** Unchanged:
  `REMOVED_KEYS` is compared with `FACTORY_KEYS` only in a test.
- **The modules' line (`tests/test_modules.py`).** `drop_gate_park()` sits in `parking.py` beside
  its twin, and `factory.py` calls it as `parking.<name>`.
- **The scripts run on Windows.** No new subprocess, file write or import.
- **REVIEW.md, "A doc's claim the change made false."** R6 covers each doc that names the key,
  `AGENTS.md`'s map line among them. That line describes what the hand gate reads, which this
  change makes untrue.
- **REVIEW.md, "Two versions of the plugin's code in one run."** Covered under *Mixed versions*
  above: the lock names are the shared contract, and they don't change.

## Alternatives rejected

- **Take `gate_jobs` out of the slot functions and their pinned copies now.** This is the
  subtraction the intent weighs. It would remove a parameter that is always 1, but it would
  rewrite `step_weight()`, `gate_turns()`, `slot_range()`, `slot_pick()`, `take_plan()` and their
  `factory_records.py` copies, every call site, and about a dozen parametrised pure tests. That is
  the same code bug 2026-12-19-31 is about to change, and none of it moves the release. Better
  done once 31 has landed, as a change of its own.
- **Push `remove_in` out (to 2.1.0 or 3.0.0) and keep reading the key.** This only delays the
  removal. The shim's own test (D4 of the change that added it) requires removal within the same
  major, and the reason for the deprecation still stands.
- **Let the leftover line fall through to `unknown key gate_jobs`** (the intent's second open
  question). That check reads only this checkout's file, never the base branch's, and it doesn't
  say what replaces the key. A host that had tuned `gate_jobs = 3` would get a terse line about a
  key it set on purpose.
- **Drop `FACTORY_KEYS["gate_jobs"]` along with everything else, as the register entry suggests.**
  Drift would then go silent at the exact release where the key becomes `breaking`, and the
  setup-proposed removal the intent requires (Constraints) would be lost.
- **Mark the reader a "path kept for good" so release ignores it.** Every path kept for good reads
  what history holds. This one reads a live config key, which the deprecations file calls a shim.
- **Keep `DEPRECATED_KEYS` as an empty dict for the next deprecation.** It would have no reader
  once `_gate_jobs_warning()` goes, and the next deprecation will write its own warning anyway.
- **For the nit, remove the park only when it reads `PARKED: gate`.** That leaves an unreadable
  record in place forever, since nothing else removes it until `park --clear` on an unvouched
  file. Removing everything but an agent park keeps today's behaviour for every other record.

## Verification

- `./check.sh` runs ruff, the format check, the full suite and `claude plugin validate --strict`,
  and exits 0. Its pytest summary shows `passed` with no failures and more than zero collected.
- `uv run --group dev pytest -q tests/test_machine.py tests/test_hand_gate.py
  tests/test_factory_park.py tests/test_setup_lifecycle.py tests/test_factory_agent.py
  tests/test_factory_gate.py tests/test_factory_loop.py tests/test_factory_ui.py` runs the touched
  files alone, all green.
- `uv run --quiet --script scripts/sdlc.py release --check`, from the main checkout after landing,
  has no `shim gate-jobs` refusal. Other refusals (none expected) are the release's own business.
- `uv run --quiet --script plugins/factory/scripts/factory.py config`, in this repo, which sets no
  `gate_jobs`, shows no `gate_jobs` warning and `"machine": {..., "gate_jobs": 1, ...}`.
- `checks.md`'s two sections (R5, R6) exit 0 through `sdlc.py accept`.
- The person's, after the release: on a host whose base branch sets `gate_jobs`, `/sdlc:setup`
  shows the factory key as `breaking` and proposes removing the line. Run once by hand on a real
  host; it is not a requirement's check.


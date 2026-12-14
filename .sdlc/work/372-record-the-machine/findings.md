# Findings

> What a change's review found, one `## ` section a finding, committed with the change.
> `/sdlc:ship` writes it after every review, and the factory's `carry`, and its landing's rounds,
> write their agents' findings into it; `By:` names who raised one: `fresh` for ship's
> fresh-context reviewer, a factory role (`code`, `test`, …) for an agent, and no line on ship's
> own. A rerun keeps each id, marks one the diff no longer shows `fixed`, and never raises again
> one the person answered `wrong`, `intentional` or `minor`; an agent's `wrong` is its arbiter's,
> never the person's, and the same fault worded differently is one more. `sdlc.py` reads each
> heading and its `Evidence:`, `Class:`, `Disposition:`, `Reason:`, `By:` and `Fix:` lines, counts
> ship's own alone into the `Sdlc-Findings` trailer (its `agents=` says how many it left out),
> words ship's question from the ones proposed `fix`, and `ship` refuses while one is still `open`
> or `fix`. On a diff that touches a sensitive path, this note also says `Fresh review: ran`, or
> `Fresh review: skipped, <why>`. Each of ship's further passes that applies says the same on a
> line of its own: `Security review:`, `Behaviour check:`, `UI review:` and `UX review:`, and
> their findings' `By:` is `ship-security`, `ship-behaviour`, `ship-ui` or `ship-ux`, counted as
> ship's own (`passes=` says how many). A behaviour check that ran ends the file with an
> `## Evidence` section: each command on a `$ ` line, then the tail of its output.

Fresh review: skipped, the factory's rounds stand in

## F1. [important] [correctness] When no class ran in both windows, `moves` is empty, `followed` is False and `mix` comes out True.

scripts/retro.py:1502: When no class ran in both windows, `moves` is empty, `followed` is False and `mix` comes out True. That is what happens in the first retrospective after this lands, because every older `Close` commit is "unknown". I ran `_mix_notes` with a previous window of `{unknown: [100, 100]}` and a current one of `{aaaa1111: [100], unknown: [200, 200]}`. It printed "100% slower than the last window, from the machine mix: no class moved as much (none ran in both)". The slowdown there is entirely in the unknown group, so blaming the mix is a guess. When no class has a move in both windows (every value in `moves` is None, or `moves` is empty), don't set `mix` True. Have `_mix_text` say that no class ran in both windows, so it can't be told whether the machine mix made the move, and keep the shares. Add that case to `test_a_trend_from_the_machine_mix_is_named`.

Evidence: scripts/retro.py:1502
Class: code review, round 1
Disposition: fixed
By: code

## F2. [important] [correctness] R13 asks for a sub-line per group under each wait and use line, but no test would fail without them.

scripts/retro.py:2813: R13 asks for a sub-line per group under each wait and use line, but no test would fail without them. `_mixed()` writes no wait or use rows, and no test in `tests/test_retro.py` asserts the wait sub-lines, the use sub-lines (line 2833) or the "CPU s per run" text from `_per_run`. Extend `test_the_speed_text_names_classes_and_the_mix` with `runs/machine-waits.jsonl` and `runs/machine-use.jsonl` rows on two classes, and assert all three.

Evidence: scripts/retro.py:2813
Class: code review, round 1
Disposition: fixed
By: code

## F3. [nit] [correctness] each `use` group under `by_class` has `changes` but no `n`, unlike the pooled step, so a reader can't tell how many changes of that class could have run it

scripts/retro.py:1614: each `use` group under `by_class` has `changes` but no `n`, unlike the pooled step, so a reader can't tell how many changes of that class could have run it

Evidence: scripts/retro.py:1614
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F4. [nit] [correctness] a tie rounds down, so 24 GB and 16 GB machines with the same cores and arch share a class, as do 48 GB and 32 GB.

scripts/metrics.py:1750: a tie rounds down, so 24 GB and 16 GB machines with the same cores and arch share a class, as do 48 GB and 32 GB. This follows "nearest power of two", but neither the docstring nor REFERENCE says which way a tie goes

Evidence: scripts/metrics.py:1750
Class: code review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F5. [important] [correctness] R5's `cores` and `mem_gb` values have no test that would fail without them.

tests/test_sdlc.py:3655: R5's `cores` and `mem_gb` values have no test that would fail without them. A `machine_facts()` that always returns None for both passes (`is None or >= 1`), and the close tests stub the function. Stub `cpu_count` to 12 and `sysconf` to give 4096 × 4194304 with `platform` set to `linux`, then assert `cores == 12` and `mem_gb == 16`. On `os.name == "nt"`, also assert the real reading gives `mem_gb >= 1`, so the Windows job proves `GlobalMemoryStatusEx` works.

Evidence: tests/test_sdlc.py:3655
Class: test review, round 1
Disposition: fixed
By: test

## F6. [important] [correctness] R5's "starts no subprocess" assertion can't fail.

tests/test_sdlc.py:3653: R5's "starts no subprocess" assertion can't fail. The patched `run` and `Popen` raise `OSError`, which `machine_facts()` swallows into a None that the next assertions accept. Have the stubs record each call in a list, then assert the list is empty.

Evidence: tests/test_sdlc.py:3653
Class: test review, round 1
Disposition: fixed
By: test

## F7. [important] [correctness] R2 fixes the hash as SHA-256 of `cores=<n> mem=<bucket> arch=<word>`, but the tests only compare classes with each other.

tests/test_metrics.py:2790: R2 fixes the hash as SHA-256 of `cores=<n> mem=<bucket> arch=<word>`, but the tests only compare classes with each other. Another hash, or another input such as an added OS name or CPU model, would pass them all. Assert `machine_class(8, 15, "arm64") == hashlib.sha256(b"cores=8 mem=16 arch=arm64").hexdigest()[:8]`.

Evidence: tests/test_metrics.py:2790
Class: test review, round 1
Disposition: fixed
By: test

## F8. [important] [correctness] R12's "no note when both windows hold one group" has no test.

tests/test_retro.py:7178: R12's "no note when both windows hold one group" has no test. Removing the `len(now) < 2 and len(last) < 2` guard in `_mix_notes()`, or turning its `and` into `or`, passes all four cases. Add a case with one class in both windows, 40% slower, asserting `mix == []`. Add another with a mixed last window and a one-class current window, asserting one note.

Evidence: tests/test_retro.py:7178
Class: test review, round 1
Disposition: fixed
By: test

## F9. [important] [correctness] R13 asks for a sub-line per group under each wait and use line too, but the text test's window has no wait or use rows.

tests/test_retro.py:7197: R13 asks for a sub-line per group under each wait and use line too, but the text test's window has no wait or use rows. Deleting the `by_class` loops in `_machine_text()` and `_use_text()` passes it. Give the two-class window `machine-waits.jsonl` and `machine-use.jsonl` rows, and assert both kinds of sub-line.

Evidence: tests/test_retro.py:7197
Class: test review, round 1
Disposition: fixed
By: test

## F10. [nit] [correctness] R7's coverage words are asserted only on `summary["coverage"]`, and `re.sub` strips them from the lines, so assert the `Sdlc-Coverage` trailer line carries ` machine=partial`

tests/test_archive.py:3305: R7's coverage words are asserted only on `summary["coverage"]`, and `re.sub` strips them from the lines, so assert the `Sdlc-Coverage` trailer line carries ` machine=partial`

Evidence: tests/test_archive.py:3305
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F11. [nit] [correctness] only the `mix: true` wording of `_mix_text()` is asserted; the branch naming each class's own move is never rendered

tests/test_retro.py:7205: only the `mix: true` wording of `_mix_text()` is asserted; the branch naming each class's own move is never rendered

Evidence: tests/test_retro.py:7205
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F12. [nit] [correctness] no case has a class in only one window (listed in the shares, never given a move) or an unknown group (left out of `classes`), both of which the design names

tests/test_retro.py:7178: no case has a class in only one window (listed in the shares, never given a move) or an unknown group (left out of `classes`), both of which the design names

Evidence: tests/test_retro.py:7178
Class: test review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: test

## F13. [important] [context] it says `Sdlc-Runtime` "goes on the line after it".

docs/REFERENCE.md:2257: it says `Sdlc-Runtime` "goes on the line after it". The new `Sdlc-Machine` paragraph now sits directly above (line 2243), so "it" reads as the machine line, which that paragraph calls the last line measuring writes. In the code, `Sdlc-Runtime` follows `Sdlc-Lead` and comes before `Sdlc-Spec`, `Sdlc-Use` and `Sdlc-Machine` (`finish()` in `scripts/closing.py`). Edit: move the whole "The machine the change ran on…" paragraph (lines 2243-2255) below the "Where a Tier 2 spec failed…" paragraph, just before "Where a change started is recorded as `Sdlc-Base`". Also change line 2257 to "goes on the line after `Sdlc-Lead`".

Evidence: docs/REFERENCE.md:2257
Class: docs review, round 1
Disposition: fixed
By: docs

## F14. [important] [context] it says of `pipeline` that "a change built by hand is in no other figure" besides `factory` and `by_hand`.

docs/REFERENCE.md:1795: it says of `pipeline` that "a change built by hand is in no other figure" besides `factory` and `by_hand`. The new `classes` and `unknown` count every landed change in the window, hand-built ones included (`_classes(changes)` and the `unknown` sum in `_pipeline()`). Edit: write "a change built by hand is in no other figure but `classes` and `unknown`, which count every change". The `_pipeline()` docstring's "A change built by hand counts only in `by_hand`" needs the same exception.

Evidence: docs/REFERENCE.md:1795
Class: docs review, round 1
Disposition: fixed
By: docs

## F15. [nit] [context] "`mix` true and each window's shares" reads as if `shares` appear only when `mix` is true.

docs/REFERENCE.md:1811: "`mix` true and each window's shares" reads as if `shares` appear only when `mix` is true. `_mix_notes()` puts `shares` on every note; only the report text limits them to mix notes.

Evidence: docs/REFERENCE.md:1811
Class: docs review, round 1
Disposition: fixed
Reason: not raised again by a later round of its review
By: docs

## F16. [nit] [contract] `platform.machine()` on Windows can start `cmd /c ver` through `uname()` when `_wmi` is missing, which contradicts "never a subprocess"; read `PROCESSOR_ARCHITECTURE` on win32 instead

scripts/closing.py:589: `platform.machine()` on Windows can start `cmd /c ver` through `uname()` when `_wmi` is missing, which contradicts "never a subprocess"; read `PROCESSOR_ARCHITECTURE` on win32 instead

Evidence: scripts/closing.py:589
Class: security review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: security

## F17. [important] [context] the *Retrospectives* passage on `gates.mix` says that when no class moved as far the same way, `mix` is true, "a trend the machine mix made rather than the process".

docs/REFERENCE.md:1813: the *Retrospectives* passage on `gates.mix` says that when no class moved as far the same way, `mix` is true, "a trend the machine mix made rather than the process". That also reads as covering the case where no class ran in both windows. The rework made `_mix_notes()` set `mix` to null there, and the report says it can't be told whether the machine mix made the move. That is the case in the first retrospective after landing. Edit: replace the text from "and, when no class moved…" to "…rather than the process" with "and `mix`: true when no class moved as far the same way (a trend the machine mix made rather than the process), null when no class ran in both windows (whether the mix made it can't be told), else false. Every note carries each window's `shares`, which the report prints unless `mix` is false."

Evidence: docs/REFERENCE.md:1813
Class: docs review, round 2
Disposition: fixed
By: docs

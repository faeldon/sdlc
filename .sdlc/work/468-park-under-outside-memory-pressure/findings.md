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

## F1. [nit] [correctness] `_read_memory()` now calls a `ps` for every pressure reading, which includes every gate's wait poll, not only `agent`'s start.

plugins/factory/scripts/factory.py:6578: `_read_memory()` now calls a `ps` for every pressure reading, which includes every gate's wait poll, not only `agent`'s start. The spec limits this to pressure readings and it is bounded by `FIGURES_TIMEOUT`. A cheap guard would be to read the process list only once per wait

Evidence: plugins/factory/scripts/factory.py:6578
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F2. [nit] [correctness] `drop_agent_park()` runs before `_claude()` even when the session then fails to start, so a failed start loses its park.

plugins/factory/scripts/factory.py:12021: `drop_agent_park()` runs before `_claude()` even when the session then fails to start, so a failed start loses its park. The next `agent` call re-reads memory and re-parks, so this is harmless today

Evidence: plugins/factory/scripts/factory.py:12021
Class: code review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: code

## F3. [nit] [correctness] the second check's three long-phrase `grep -qF` lines break on a rewrap of the `factory.py` comments.

`.sdlc/work/468-park-under-outside-memory-pressure/checks.md`: the second check's three long-phrase `grep -qF` lines break on a rewrap of the `factory.py` comments. Grep a short token such as `outside the factory` per comment name instead

Evidence: .sdlc/work/468-park-under-outside-memory-pressure/checks.md
Class: test review, round 1
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: test

## F4. [important] [correctness] the culprit text sits in the Machine headline, which is `nowrap` (line 188-189) and about 300px wide.

scripts/board.html:1409: the culprit text sits in the Machine headline, which is `nowrap` (line 188-189) and about 300px wide. `mem 2.1× · memory held by fseventsd, 8.1 GB; the factory's own steps hold 0.2 GB` is far wider than the strip, in the same row as "Machine". It will overflow or clip, on the 1280px layout as much as the 390px one, and that is the one place the person sees the cause. Put it on its own wrapping line under the headline, or allow the headline to wrap.

Evidence: scripts/board.html:1409
Class: ux review, round 1
Disposition: fixed
By: ux

## F5. [important] [correctness] `culpritLine` doesn't check staleness.

scripts/board.html:1359: `culpritLine` doesn't check staleness. `machineLine` marks a reading older than `MACHINE_STALE_SECONDS` as `mem stale`, with no ratio. The culprit still prints beside it as if current, so the board could keep naming `fseventsd` long after the pressure ended. Return null when `stale`, matching the rest of the strip. In `sdlc.py`, `culprit_line()` (13867) has no age check either, so `status` has the same fault. Please check it.

Evidence: scripts/board.html:1359
Class: ux review, round 1
Disposition: fixed
By: ux

## F6. [important] [context] The paragraph about a gate parked on its own wait for the machine (`⏸ waited past the limit for the machine: slots;`) stops there.

docs/REFERENCE.md:972-973: The paragraph about a gate parked on its own wait for the machine (`⏸ waited past the limit for the machine: slots;`) stops there. The diff adds a third park line, from `park_line()`: an agent step parked under memory held outside the factory reads `memory held outside the factory; retry …, deadline …`, the same on the board's card. Add a sentence after "the same on the board's card": "An agent step that finds the machine short of memory because of a process outside the factory parks the same way and says `memory held outside the factory`, with the retry and deadline."

Evidence: docs/REFERENCE.md:972-973
Class: docs review, round 1
Disposition: fixed
By: docs

## F7. [important] [context] The `Machine:` paragraph says what `status` prints and how the board's strip reads, and it doesn't cover the new line.

docs/REFERENCE.md:1286: The `Machine:` paragraph says what `status` prints and how the board's strip reads, and it doesn't cover the new line. While the last reading says pressure and names the largest process outside the factory, `status` prints `memory held by <name>, <x> GB; the factory's own steps hold <y> GB` under `Machine`. It does this even when no step holds a slot, and the board's strip says the same. Add that after the `, stalled` / `, pressure` / `, critical` sentence. Point to the factory README's *Parked under memory held outside the factory* for the rule, and don't repeat it.

Evidence: docs/REFERENCE.md:1286
Class: docs review, round 1
Disposition: fixed
By: docs

## F8. [nit] [context] the memory-wait paragraph describes only waits for the factory's own pressure.

docs/REFERENCE.md:419: the memory-wait paragraph describes only waits for the factory's own pressure. A pointer to the factory README's new bullet would help.

Evidence: docs/REFERENCE.md:419
Class: docs review, round 1
Disposition: minor
Reason: raised again, reworded, by round 2 of its review, which it is filed from
By: docs

## F9. [nit] [correctness] the `.flag` class is renamed to `.reg-problem` and `.deploy-failed` in the CSS and in two callers.

scripts/board.html:234: the `.flag` class is renamed to `.reg-problem` and `.deploy-failed` in the CSS and in two callers. This isn't part of this change and the diff doesn't say why. It looks like a way past `test_a_card_says_what_it_needs_once`'s `class: "flag"` check, though that check only reads `card()`'s body. Revert it, or say why it's needed

Evidence: scripts/board.html:234
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F10. [nit] [correctness] `_read_memory()` runs `ps` on every pressure reading, including each wait poll of a gate.

plugins/factory/scripts/factory.py:6578: `_read_memory()` runs `ps` on every pressure reading, including each wait poll of a gate. Read the process list once per wait

Evidence: plugins/factory/scripts/factory.py:6578
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F11. [nit] [correctness] `drop_agent_park()` runs before `_claude()`, so a session that fails to start loses its park.

plugins/factory/scripts/factory.py:12021: `drop_agent_park()` runs before `_claude()`, so a session that fails to start loses its park. The next `agent` call re-reads memory and re-parks, so this is harmless today

Evidence: plugins/factory/scripts/factory.py:12021
Class: code review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: code

## F12. [nit] [context] the memory-wait paragraph describes only waits for the factory's own pressure.

docs/REFERENCE.md:419: the memory-wait paragraph describes only waits for the factory's own pressure. A pointer to the factory README's *Parked under memory held outside the factory* would help.

Evidence: docs/REFERENCE.md:419
Class: docs review, round 2
Disposition: minor
Reason: weighed low value: below the factory's filing bar
By: docs

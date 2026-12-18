# Ideas

Seeds, not a backlog. `/sdlc:intent` promotes one into a change.

## [2026-10-24-6] [idea] Landing changes through pull requests, for teams

Close lands a change by fast-forwarding `main` locally, and only publish pushes. A team that
reviews through pull requests would want ship to push the branch and open a PR (its body carrying
`Closes #N`), close to wait for the merge on GitHub and then fast-forward from the remote, and the
PR's review to stand alongside ship's. An opt-in way of landing, not a default, and an exception
to "only publish pushes" made on purpose. It builds on the issue closing when its `Close` commit
reaches the remote. Raised 2026-10-24.
Theme: landing
Priority: low

## [2026-11-21-33] [idea] Autopilot levels 2–4: releases, retrospectives, direction

Beyond building (level 1): level 2 plans and cuts releases and files new seeds from what the
retrospective finds; level 3 runs the retrospectives themselves; level 4 proposes direction from
strategy, which only the person holds today. Hypothetical for now: context for how level 1's run
record, budget and summary should be built so later levels can reuse them.
After: 2026-11-21-32
Theme: factory
Priority: low
Raised 2026-11-21.

## [2026-12-18-13] [nit] Widen the exposed-guard scan to prompts held under other names

Left undone by 443-sweep-prompt-assertions-and-two-nits, filed as a nit when it landed: `test_no_prompt_assertion_guards_a_word_a_slug_can_hold` reads only a prompt a test names `prompt`, `prompts` or `told`. `seen` and `sent` also hold prompts in a few tests, but name other things in `test_machine.py` and `test_push.py`. Today no `seen`/`sent` prompt guard holds a word a slug could hold.
See .sdlc/work/443-sweep-prompt-assertions-and-two-nits/notes.md in its commit.

Theme: tests
Paths: tests/test_prompt_paths.py
Cost: S
Value: low
Raised by: 443-sweep-prompt-assertions-and-two-nits

## [2026-12-18-15] [idea] Build-round gates skip the slow scratch-repo tests unless the round touches their code

Option B: build-round gates skip the slow scratch-repo tests unless the round touches their code. Set this repo's [commands] round_check to a small script that runs ./check.sh's steps but deselects the tmp_path tests of tests/test_train.py, tests/test_land.py and tests/test_retro.py, unless SDLC_CHANGED names one of their trigger paths (test_train/test_land: the test file itself, plugins/factory/scripts/landing.py, tests/in_process.py, tests/train_driver.py; test_retro: itself, scripts/retro.py). The landing gate keeps running the full ./check.sh, so nothing deferred is lost, only found later. Measured 2026-12-18 on main 24bd114d, 10 cores: the full suite takes 404 s and 402 s, with the skip set left out 247 s and 242 s (808 tests skipped), so about 160 s saved per round gate, roughly 4 minutes per change at ~1.45 rounds a change, and the cores freed for other gates and agents. Across the 42 changes since 399 it would have caused no late reds: the 3 reds in the skip set were the pre-420 git-maintenance flake, which 444 confirmed is gone. The trigger list lives in one place, with a test that fails when a skipped test file's code moves and its triggers aren't updated.
Theme: tests
Raised 2026-12-18.

## [2026-12-18-16] [bug] An empty serves: [] list reads as a problem and puts a building change under Needs you

An intent whose serves: line is an empty list (serves: []) is read as a problem ("serves: empty; name the outcomes…"), so vet reports it and the board and status put a change that is only building under Needs you. Agents drafting an intent by hand write [] to mean no outcome. serves: [] should read as a missing line (unlinked): no problem while building, and ship and close still ask for the outcome before landing. To see it: an intent with serves: [] in a repo with a product doc; sdlc.py vet and the board.

Severity: med
Paths: scripts/sdlc.py
Theme: intake
Origin: host

## [2026-12-18-17] [idea] Run a host's deploys after each landing, and stop a build for a person's deploy its slow gate needs

A host wants a landed change's deploys run from the main checkout after its close and before the next change's close, through a `[commands] land_deploy` command (with `{id}`): exit 0 goes on, an exit the host marks as "a person's step is owed" stops the train with that change landed and shows the command the person types, in the landing's report and on the board until done, and any other failure stops with its line, never retried. Today no such key exists (`sdlc.py config` warns it is unknown), so owed deploys are forgotten until something downstream fails. Second half: a builder's `- PERSON:` step that must run before the slow gate (a deploy whose tables `[commands] build` reads) only shows at the landing's question, so the change reaches READY and the train stops at `build` on the tip; such a step should stop the build at that point and ask the person instead.
Issue: #446
Theme: landing
Origin: host
Raised 2026-12-18.

## [2026-12-18-18] [idea] Board redesign: header, machine strip, attention band and collapsible cards

Rebuild scripts/board.html's layout to the agreed design; the board stays read-only, 127.0.0.1 only, every node built with textContent, and column()/needs_of()/stalled_of() unchanged (Stalled only moves on the page). Header: a filled Seeds button with its count leftmost (opens the register drawer), then the repo name small above "N open · base <branch>" and the live dot; on the right the state chips (Needs you, Stalled, Planned, Designing, Building, Ready, Landing, each with its count, linking to its place) and an icon-only light/dark switch (system by default, the choice remembered in localStorage) beside a collapse-all/expand-all switch. Under the header a compact Machine strip in one row: slots in use as a 10-cell meter by kind with memory (and CPU load when the reading has it), the gate queue as one-line rows (place, change, kind, cause, waited; detail on hover), and "Waiting on others" (held/overlap rows from waits_on). Then an attention band of Needs you and Stalled side by side, a labelled divider ("Workflow · N in flow"), then five columns: Planned, Designing, Building, Ready, Landing. Cards: id, mode and badges row with a per-card collapse chevron; title; the round label (B1 of 3, landing L1) before the step track; the running step's progress bar against its typical time with its timing line; "plan: N of M files touched"; review rounds as verdict chips; the amber machine-wait box; the needs/stalled box; a footer with the next command, the run's total time (a clock, counting up while it runs) and its cost. Collapsed cards show one line: the needs/live-step/first badge as a pill, with time and cost; a card's own toggle overrides the global one until the global one changes. The seeds drawer opens from the left: filter pills All / Ready to build / Needs a decision (status's two groups), the Next up seed boxed with its command and a copy button, then each theme's rows (id, kind pill, title, facts, command) with its "as one change" command, then the waiting seeds. The change drawer opens from the right: header with id, mode, decision, tier, stage, rounds, time and cost, the title and the needs line with its command; files grouped (the change's docs, build rounds and gates, the newest review round, earlier rounds folded, runs), each with a status dot and note (PASS, CHANGES, FAIL, ESCALATE, open/undone counts), and the selected file rendered as today. board.py adds what the page can't derive: each factory change's run start and end for the card clock, each file's status note, and each seed's ready/decide group.
Theme: board
Raised 2026-12-18.

## [2026-12-18-19] [idea] The machine reading carries the CPU load

A step admitted by measured fit waits while the cores in use plus its fit exceed the usable cores (366: the 1-minute load average, and on Linux CPU PSI some avg10 ≥ 50 as a veto), but sdlc-factory-machine-reading.json holds only memory pressure, so status and the board can say "cores busy" on a ticket without ever showing the load behind it. Have the factory write the load average, the usable cores and the PSI stall flag (when it reads one) into the reading beside pressure, extend factory_records.read_reading()'s pinned copy to read them, and show them in status's Machine line and the board's Machine strip as "cpu <load>/<cores>", with none shown where there is no reading (Windows, NO_CPU_READING).
Theme: factory
Raised 2026-12-18.

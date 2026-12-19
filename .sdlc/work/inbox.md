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

## [2026-12-19-7] [idea] One action row on a card that waits on the person

A card in scripts/board.html says what it wants from the person in up to four places: a red
`needs you:` line, a `flag` line ("the approver escalated it to you"), a `next:` line at the foot
holding next_action()'s full command, and a "▸ N problems" fold under the card. A badge at the
top adds "escalated: answered". The `next:` line is often hard to read and rarely read, and the
person asks Claude Code for the command anyway. All of these become one action row under the
title. It shows only while the card waits on the person (Needs you, Stalled, Ready, a stopped
landing) and never while the factory or a session works on the card. It has plain words and no
command, and it is coloured as the card's stripe: red under Needs you, orange for Stalled, blue
in Ready.

The row is a state icon and then one left-aligned block of words that wraps. The states are: flag
"Escalated · answer D2", flag-check "Escalated, answered · land it", wrench "Answers not built ·
build it first", stop "Landing stopped at the build · fix it, then land again", check "Approved ·
land it". The round that builds the answers is called "another build round". Any other need keeps
the row with needs_of()'s words and no icon. At the right end sits an approval-path badge. A
straight arrow means READY with nothing escalated and no answer left unbuilt; defaults the approver
carried to the landing's yes still count as the happy path. A detour arrow means an escalation,
open or answered, or answers not built. A stopped landing gets no badge. Hovering the row gives one
plain sentence on why. Clicking it opens the drawer at a new Yours section that replaces #d-needs's
`needs you:`/`next:` lines. That section holds the full description, the problems that used to fold
under the card, and next_action()'s exact command, with a copy icon right after it. The drawer's
head carries the same row and badge.

board.py computes the row once per card, as a `yours` field beside `next`, from what needs_of(),
answered(), `land_stop` and the run's reading already hold. The page and the drawer then read the
same field. next_action() stays as the drawer's command. The wrench state needs the
answers-not-built detection seed first, since no card field says the answers aren't built today.
Its icons use the SVG builder the attention-band seed adds, and the Copy handler, which listens
only on #d-doc today, has to reach the Yours section.
After: 2026-12-19-6, 2026-12-19-8
Theme: board
Raised 2026-12-19.

## [2026-12-19-12] [idea] The change drawer's head follows the card

The change drawer's head (board.html drawerMeta() and openDrawer()) still reads the way the card
did before the board review: the number, a coloured `factory` badge, the approver's word ("was
ESCALATE"), "T1", "stage: shipped", "1 round", the run's clock and "$2.04 API-equivalent · 9 min"
on one line, then the title and a bare "issue" link. Under them sit a red "needs you:" line and
"next:" with the raw command, shown for every change. The head should follow the card instead. Line
1 is the number, then neutral lowercase pills: `factory` (or `by hand`) and the card's column as
its word (`landing`, `needs you`), from the `column` board.py already sets, in place of "stage: …"
(the raw stage stays in the intent's frontmatter below). It drops the decision pill, the tier and
the round count: the size line carries the tier, and the rounds table below carries the rounds.
Line 2 is the title. Line 3 is the card's action row, the same node, shown only when the change
waits on the person. It replaces #d-needs's "needs you:" and "next:" lines, and their command and
Copy move to the drawer's Yours section, which the action-row seed builds. Line 4 is the card's
size line with its icons, then its foot: "opened 1d · run 16m · $2.04", plus "quiet 2d" when the
change is quiet, with the minutes and the API-equivalent words in the cost's hover.

On the right, beside Raw and in its style, the "issue" link becomes a button. It opens the issue in
a new tab as it does now, and shows the GitHub mark and "GitHub issue #N" when archive.target is
github. The number is the one _entry() builds the link from (the id as an int, so "#14", never
"#014"). Another tracker would get a generic link icon and "issue #N", never the GitHub mark, but no
tracker supplies a link today. `issue` is set only by _issue_base(), and only when ids_mode() is
github. The command tracker numbers nothing and links nothing before close. So the button shows only
when `issue` is set; the generic form is decided but waits for a tracker that gives the board a
link.

The change adds no reading of its own. The action row, the size line and the foot come from the
seeds that build them on the card, and the drawer renders them with the same functions, so the two
never disagree. test_the_change_drawer_groups_its_files in tests/test_board_browser.py looks for
"T1", "stage: build", "2 rounds" and "next:" in the head, so it changes along with the head.
After: 2026-12-19-9
Theme: board
Raised 2026-12-19.

## [2026-12-19-14] [nit] dur() has no unit above hours, so long waits read 751h 12m

Left undone by 455-board-reads-at-a-glance, filed as a nit when it landed: The page's `dur()` has no unit above hours, so a long wait reads `751h 12m` where `age()` would say `31d`. A Waiting on others row counting from a hold or an `opened:` stamp can be days old: it could read through `age()` past a day, the way the `created:` case already does. Left as it is: `dur()` is shared with the gate queue and the cards, and changing it is beyond what R7 asks.
See .sdlc/work/455-board-reads-at-a-glance/notes.md in its commit.

Theme: board
Paths: scripts/board.html
Cost: S
Value: low
Raised by: 455-board-reads-at-a-glance

## [2026-12-19-15] [bug] A gate that times out leaves its host command's children running

`_run_check()` in plugins/factory/scripts/factory.py runs the check with
`subprocess.run(timeout=GATE_TIMEOUT)`, which kills only the `sh -c` it started: uv, pytest and
every xdist worker survive, reparented to launchd, and keep their memory and CPU. It should start
the check in its own session and kill the whole process group on timeout, for every `_run_check`
caller that can time out. Seen: 456's landing gate timed out at 1800 s and left 8 pytest
processes (~2.6 GB) running 46 minutes later; stopping them took the macOS memory-pressure level
from 2 to 1. Each leaked run adds the pressure that makes the next gate wait, so it compounds.

Severity: high
Paths: plugins/factory/scripts/factory.py
Theme: factory

## [2026-12-19-16] [bug] test_measuring_never_changes_a_step hangs under memory pressure

`tests/test_machine.py::test_measuring_never_changes_a_step` calls `monkeypatch.undo()` halfway
through, which also undoes conftest's autouse `no_memory_reading` stub, so its second half (the
check step) reads the machine's real memory and sleeps in `machine_slots()`'s memory wait for up
to `SLOT_WAIT`, past the gate's 1800 s timeout. It should keep memory unread for the whole test
(re-stub after the undo, or scope its own patches with `monkeypatch.context()`). Seen: 456's
landing gate timed out at 99% with this test stuck at `time.sleep(MEMORY_POLL)` while
`kern.memorystatus_vm_pressure_level` read 2; the other 7,143 tests passed. It only hangs when
the machine is short of memory, so it looks like a flaky gate.

Severity: high
Paths: tests/test_machine.py
Introduced by: 360-measure-step-cores
Theme: tests

## [2026-12-19-17] [bug] The board's Machine strip says "mem ok" from a stale reading

`machineLine()` in scripts/board.html shows `mem ok`, `mem pressure` or `mem –` (and the `cpu`
figure beside it) from `st.machine.reading`, which `sdlc.py`'s `machine_use()` reads from the
factory's last `MACHINE_READING` file: a reading a heavy factory step took as it waited for slots,
never a live one. Between steps nothing refreshes it, so the label can be long out of date while
looking current; its age is only in the hover title ("read at …"). `status`'s Machine line reads
the same file for its `cpu` figure. It should not read as current when it isn't: show the
reading's age beside the label, or grey it out as stale past a few minutes, or read memory live
when the board serves `state.json`. Seen: during 456's first landing the board said "mem ok" from
a reading taken at 06:27:43Z while at 07:11Z `kern.memorystatus_vm_pressure_level` read 2
(warning) and a test sat stuck in the memory wait.

Severity: med
Paths: scripts/board.html, scripts/sdlc.py
Introduced by: 455-board-reads-at-a-glance
Theme: board

## [2026-12-19-18] [idea] A change holds for another only on depends_on, and a same-code overlap is a signal

Today `waits_on()` (plugins/factory/scripts/holding.py) puts the hold first for a `depends_on` wait and for an `edits` wait in the same code: a function or heading the new change's intent or spec names, whose span the open change's diff reaches. The landing train already absorbs overlaps routinely: about 61 changes carry a `runs/land-resolved` record and about 40 a resolver session, against 28 ever held, so proceeding and resolving at the landing is usually cheaper than waiting. The same-code test is also coarse, since the new change has no diff yet: a spec naming many functions, or two edits in different parts of one long function, reads as the same code. And `release_state()` voids an approved hold's yes on any new wait the yes didn't weigh, a file-only overlap included, which `start` itself would never hold for.

It should hold by default for `depends_on` alone, showing a same-code overlap as a signal under the question with `yes` first and the hold left to type, and void a released hold's yes only for a new `depends_on` wait. A hold still pays where one change builds on code the other adds, or where two changes give one function different meanings; the first is what `depends_on` says, the second the supervisor raises in words.
Theme: factory
Raised 2026-12-19.

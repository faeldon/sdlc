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

## [2026-12-19-3] [nit] `CLOSE_HIDDEN` leaves out category `Cc`.

Raised by the security review of 453-close-values-escape-hidden-characters-and-the-copy-test-tells-failure, round 1: plugins/factory/scripts/landing.py:957: `CLOSE_HIDDEN` leaves out category `Cc`. `json.dumps(..., ensure_ascii=False)` escapes only characters below U+0020, so DEL (U+007F) and the C1 controls (U+0080–U+009F) still reach the question raw. U+0085 (NEL) is a line break to Python's `str.splitlines()` (`"a\x85b".splitlines() == ['a', 'b']`), the same break the change closes for Zl and Zp. U+009B is an 8-bit CSI to terminals that act on C1 controls. The fix is to add `"Cc"` to `CLOSE_HIDDEN` and a `\x85` case to `test_a_close_value_escapes_hidden_characters`. A plain value still renders byte for byte, because `json.dumps` has already escaped every Cc below U+0020

Theme: robustness
Paths: plugins/factory/scripts/landing.py
Cost: S
Value: med
Raised by: 453-close-values-escape-hidden-characters-and-the-copy-test-tells-failure (contract)

## [2026-12-19-4] [nit] `start` records the Fable round as `newest_round() + 1` (in `cmd_fable`), but `fable_recorded()` looks up `run_first()`.

Raised by the code review of 454-factory-effort-by-rule-and-fable-on-the-persons-word, round 1: plugins/factory/scripts/factory.py:2540: `start` records the Fable round as `newest_round() + 1` (in `cmd_fable`), but `fable_recorded()` looks up `run_first()`. They differ when a build's next run has rounds and no restart. `FABLE: 3` is then written while the reader looks for `FABLE: 1`, and the builder stays off Fable after a question that said Fable. This looks unreachable today, because reask, upgrade and `stage: build` are all refused. Derive the record's round from `next_first()` when there is no restart, so the two can't diverge.

Theme: robustness
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: med
Raised by: 454-factory-effort-by-rule-and-fable-on-the-persons-word (correctness)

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

## [2026-12-19-8] [idea] Answers the build doesn't follow send a change to Needs you

A factory change at `test` whose person's answers depart from what was built shows in Ready as if it
could land. `sdlc.answered()` counts an ESCALATE as answered once `needs_of()` names nothing: every
ledger line ticked, every gate reason cleared, any Reconsider look acknowledged. It never asks
whether an answer is one the build made. `factory.py ask --answered` does, and says `next: rebuild`
when an answer isn't `KEPT_ANSWER`, or when a reviewer's or the approver's default was kept with no
later builder round saying `- BUILT:` for it (`unbuilt_defaults()`). But `column()` doesn't read
that, so the card sits in Ready under "escalated: answered". A READY is worse off. If the person
answers one of its carried defaults differently at decide, `column()` still says Ready, and
`land_signals()` in `landing.py` reads no unbuilt answers. Its ledger line is ticked, so neither
`open` nor `assumed` fires, and with no other signal the batch reads clear and its WAIT approves
itself.

The decision: Ready holds only changes that can land as they stand. `factory_records.reading()` gains an
`unbuilt` list, read by a pinned copy of ask's rule (`BUILT_RE` and `unbuilt_defaults()` copied
under `factory.py`'s names). `needs_of()` names it at `test` for an ESCALATE and a READY alike, so
`column()` sends the change to Needs you and `answered()` turns false. `status` prints that need the
same way, since it calls the same functions. The card's row reads "Answers not built · build it
first", its hover names the lines, and its way on is another build round (`/sdlc-factory:build
NNN`). `restart` refuses a READY, so for a READY that way is `/sdlc:ship NNN` by hand until another
build round can run at stage test (the landing-never-edits-code seed). `land_signals()` gains an
`unbuilt` signal (a new kind in `SIGNAL_KINDS`, which autopilot's risk budget weighs), so a plain
yes is never given blind.

One record is missing. A kept default's half of the rule already reads from disk. A changed
answer's half doesn't: `ask` knows which ids were "just answered" only because decide passes
them, and the ledger records no round for an answer. The simplest fix is for the builder to write
`- BUILT: D<n>` for every answer a round builds, not only for other roles' defaults. Then one
test covers both halves: an answer departing from the default, or a kept non-builder default,
with no builder round past its raised round saying `BUILT`. The spec decides how a run from
before that rule reads.
Theme: factory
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

## [2026-12-19-13] [idea] Another build round at stage test, so the landing never edits code

Today the landing still edits code after the approver has decided. A `yes, with a change` sends the
person's words to the builder inside the train (`land-fix --ask`, `agent --task land-fix`, `land-fix
--commit`, `cmd_land_fix()` in plugins/factory/scripts/landing.py). The fix is gated at the train's
tip and read by every reviewer in a `land-<n>` round (`land_verdict()`). When a landing review keeps
a change, the change is ejected and its next landing offers the kept lines as the fix
(`kept_at_landing()`, one try by `_fix_tried()`). A put-back carries the fix in
`runs/land-fix-carried` (`LAND_FIX_CARRIED`, `carried_fix()`). Before the landing, though, there is
no light way to build an answer. `decided_after_decision()` refuses to resume the builder once
`decision.md` exists, and `tell` refuses at stage test. `ask --answered` can only say `rebuild`,
which means a whole new run through `restart` for an ESCALATE, or `/sdlc:ship` by hand for a READY.

Move that work into the build, as a Tier 2 change of its own. Add another build round at stage test,
started only from the person's words: an answer the build doesn't follow, a landing review's kept
change, or a quick direction. The round is the builder, then the gate on `[commands] round_check`
(`_round_command()`), then a review only where one is needed: a diff that touches `[review]
sensitive` (`risk_paths()`), or one past a size the base branch sets. The approver's decision is
kept as it stands, with no new approve step. The round's record says which answers it built, so `ask
--answered` and the board's "Answers not built · build it first" row see them as built. Like any fix
asked by the person, it is never autopilot's.

The landing then never edits code. These retire: the fix half of `yes, with a change` (another
impact stays), `land-fix`, the carried fix, the `kept` offer, `fix` in `LAND_STEPS`, the board's
`LAND_AT` and `LAND_LABEL['fix']`, `land-fix` in factory.py's `LAND_TASK_STEP`, and the `fixed` and
`kept` kinds in landing.py's `SIGNAL_KINDS`. A change whose landing review keeps something is
ejected back to another build round. A landing round's full review exists only for a conflict
resolution (`runs/land-resolved`), and a clean rebase keeps its behaviour check. The trade-off is
one more step before landing, and a per-change `round_check` gate in place of the shared tip gate.
Theme: landing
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

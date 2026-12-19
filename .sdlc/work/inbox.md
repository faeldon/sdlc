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

## [2026-12-19-5] [idea] Board header and Machine strip that say what they mean at a glance

The Seeds button counts only seeds that no change is working on and that can start now. Today
`register()` in `scripts/board.py` sums `next_up()`'s theme counts. Those already leave out the
ideas and bugs an open change builds, but they still count every open nit, including the ones an
open change takes in (`_nit_claims()`, or a ref on its `idea:`/`fixes:` line). They also count every
idea still waiting on an `After:` seed. `next_up()` already holds both sets (`taken_ids`, and the
`waiting` states), so it returns the count without them beside `themes`, and the board shows that.
`status`'s Themes line and the register drawer keep listing every open entry. The header's subtitle
drops "base <branch>" and reads only the open count.

The pool's sentence in the Machine strip goes. Beside the Machine heading go "cpu 11.7/10" (load
over usable cores, in the wait colour when over) and "mem ok" or "mem pressure". The reading's time
goes only in their tooltip, and a reading with no CPU figures shows none. Under the slot meter go a
thin CPU-load bar, filled to load over cores and capped at full, and a legend of the kinds holding
slots, each count in its meter colour: "gate 6" in `--slot-gate`, "agent 1" in `--slot-agent`, and
accept and ui-agent the same way when present. "N of M slots in use" goes, since the meter shows it.
The fit/weight split moves to the meter's tooltip. The meter is `aria-hidden` today because the
sentence named it, so it gets an aria-label with the used and total slots. All of this comes from
`st.machine` as `machine_use()` already gives it.

Each gate queue row is one line, "1. 453 agent · cores busy · waited 7s". It shows the change's
number, not its folder name. The folder name, with `.rows .row`'s `overflow-wrap: anywhere`, breaks
words mid-row today. The folder name joins the row's tooltip, the cause is cut off with an ellipsis,
and the wait stays right-aligned. Each Waiting on others row ends with how long it has waited,
right-aligned the same way. For a held change that comes from the hold's `SINCE:` in `runs/held.md`.
For a change waiting only on its `depends_on:`, it comes from the `opened:` stamp `new` writes on
its intent, else its `created:` date, in days. Neither reaches the card today:
`factory_records.held()` reads only the `HELD:` line and needs a pinned copy of `holding.py`'s
`held_record()` reading of `SINCE:`, and `_entry()` carries neither stamp (the card-body seed adds
`opened` to it as well; whichever lands first adds it).
Theme: board
Raised 2026-12-19.

## [2026-12-19-6] [idea] Board attention band as one gallery, and card colour as a left stripe only

The board's attention band (`scripts/board.html`: `ATTENTION`, `columnOrder()`, the `.attention`
grid) shows Needs you and Stalled as two columns side by side, 3fr to 1fr. Each column says "nothing
waiting here" when it is empty, so an empty band still takes a strip of the page. It becomes one
section headed "Needs you N · Stalled N", with one gallery of cards (the auto-fill grid
`.col.needs-you .cards` already uses). The owed deploys and Needs you cards come first, then the
Stalled ones, and each card's stripe tells which is which. With both empty, the section shrinks to
that heading on one slim, muted line. It keeps `id="col-needs-you"`, and both header links jump to
it. The header's counts, the status line and the `Workflow · N in flow` divider stay as they are.

A card's colour becomes one rule: a 3px left stripe set by its `card ${c.column}` class, never a
fill. The stripe is red under Needs you, orange under Stalled and blue in Ready. In Landing it is
the gate slots' teal-green (`--slot-gate`) instead of `--land`, though a landing waits on no one.
`.card.ready` loses its `--ready-bg` fill, and `deployCard()`'s owed deploy, which has no stripe
today, takes the red. A stopped landing needs no case of its own. `column()` in `sdlc.py` puts
whatever `needs_of()` names under Needs you before it checks `in_flight`, and "landing stopped at"
is one of those names, so the card stays red there.

Landing's subtitle in `COLUMNS` becomes "being shipped, or committed", one line like the others. An
empty column shows a muted stroke icon of a dashed card outline instead of "nothing waiting here".
The icon has `role="img"`, `aria-label="empty"` and no emoji. The page has no SVG yet, and `h()`
makes HTML elements only, so this needs a small `createElementNS` builder beside it. The builder
sets each attribute one at a time and parses no markup, and every later board seed's icons use it.
No data changes, because `board.py` already gives every card its `column`, `stage` and `decision`.
The tests that pin today's words change with them: `test_needs_you_and_stalled_lead_at_every_width`,
`test_an_empty_column_says_so`, and the Landing subtitle in
`test_the_page_says_shipping_only_from_the_marker`. So do the board paragraph in REFERENCE.md and
FEATURES.md's `Landing` and `attention band` lines.
Theme: board
Raised 2026-12-19.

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

## [2026-12-19-9] [idea] Board cards say size, rounds and time at a glance

A factory card's body repeats itself and needs explaining. In `scripts/board.html`'s `card()`, the
meta line's tier and document list becomes a size line of four 12px stroke icons, each aria-labelled
and spelled out on hover: tier (layers), requirements (checklist: `metrics.requirements()` of a Tier
2's spec.md, a Tier 1's Outcome bullets), review depth (shield: runs/step.md's `DEPTH:`, which
board.py's `_progress()` reads with `read_step()` and then drops) and the builder's model (chip: the
newest builder row of runs/costs.jsonl, its effort on hover; before the builder runs it reads "–",
since `models_at` lives only in `start`'s output). The icons are stroked in the text colour, light
and dark, and drawn with the attention-band seed's SVG builder. A part not known yet reads "–",
neutral. "touched" leaves the card; the foot reads "opened 3d · run 1h 12m · $2.04", plus "· quiet
2d" only past `sdlc.QUIET_HOURS`; a change built by hand shows "opened 3d", and quiet when quiet.
The clock's hover says what `run_span()` times ("factory run: first agent to the approver's decision
(landing not counted). Last touched 12m ago"). `money()` loses "API-equivalent" and the minutes,
both moving to the cost's hover. `_entry()` gains the intent's `opened:` stamp, else `created:`. The
estimate reads "16s · ~14s typical", its basis (the median of N Tier T changes among the last
`WINDOW` closed) in its hover. Splitting `typical_times()` by depth is a later change.
`progressRow()`'s track and `roundRow()`'s chips merge into one block with a row per round: "B1
build ✓ gate ✓ reviews 5/5 ✓ arbitrate ✓ rework ✓". The current round comes last with its live step
highlighted, landing rounds follow as L rows, and the decision gets its own line ("→ now:
approving"). The hover on reviews names each reviewer and verdict. The chips leave the card for a
new drawer table, rounds down and reviewers across; today the drawer has only file notes. For this,
`card_reading()` must also read each round's gate record and the landing's reviews/land-<n>/.
`machineWait()`'s box becomes one orange line under the track, "[hourglass] #1 · 3 slots · [chip]
5m", with the cause as its icon and the whole wait in its hover. `_mark_machine_waits()` copies the
ticket's `weight`, which it drops today. The `decisionWord()` pill leaves every card, the READY chip
in Ready included, and decision.md's note in the drawer keeps the word.
After: 2026-12-19-6
Theme: board
Raised 2026-12-19.

## [2026-12-19-10] [idea] Typical step times split by review depth

A card's typical step time is keyed only by step and tier. `typical_times()` in `scripts/board.py`
takes each step's median over the newest `WINDOW` (20) closed factory changes that
`history_samples()` reads, at the card's tier, and shows it once `MIN_CHANGES` (3) of them have the
step. A light run (fewer reviewers and rounds) and a full one go into the same median, so the
review, arbitrate and land-review estimates are too long for one and too short for the other. Review
depth is already on record: `runs/step.md` carries `DEPTH: light|full` from `step_text()`, and
`read_step()` in `scripts/factory_records.py` reads it. A run never lightens, so the last record a
closed change leaves holds its deepest depth, as the retrospective's `pipeline_counts()` already
reads it.

`history_samples()` would also read `runs/step.md` at the `Close` commit's parent, beside
`costs.jsonl` and `intent.md`, and key each sample by step, tier and depth. `typical_times()` would
then build both tables, `<step>/<tier>/<depth>` and the `<step>/<tier>` it builds today. The card
uses the depth key when that depth has 3 or more changes for the step, and otherwise falls back to
step and tier. A closed change with no `DEPTH:` line (older runs) counts only toward the
step-and-tier key, never as light. A running build card takes its depth from the `rec["depth"]` that
board.py's `_progress()` already reads. A landing card reads the same `runs/step.md`, since a
landing reviews at the run's depth. A card with no depth yet (the first build, before any verdicts
reading) uses the tier key. The progress dict says which basis it used, so the hover that the
display change adds can name it, for example "median of 5 Tier 1 light-review changes, last 20
closed".

This is a separate, later change from the one that rewords the line to "16s · ~14s typical" and
moves the basis into its hover, and it builds on that one. It changes which median is shown, not how
it is shown. It adds no model or size split.
After: 2026-12-19-9
Theme: board
Raised 2026-12-19.

## [2026-12-19-11] [idea] Register drawer rows led by their kind, with blue commands, copy icons and theme counts

In the register drawer, seedRow() in scripts/board.html prints each entry as id, a small grey
`.kind` pill, then the title, so a bug, an idea and a nit look the same at a glance. Instead the
kind leads the row as a tinted pill with a 12px line icon: a bug icon in rose, reading "bug · high"
with the entry's severity; a lightbulb in violet for an idea; a sparkle in slate-teal for a nit.
These hues stay apart from the state colours (--stop red, --stall orange, --accent blue, and the
--land teal, which the nit's teal must not be mistaken for), so a kind never reads as a state. The
id after it goes muted. The meta line drops its "severity X", since the pill now carries it.

Each entry's command is shown in blue (--accent), with a copy icon straight after it at the
command's size and in the same blue. The Next up box gets the same, so the drawer has one Copy
control everywhere: aria-label "Copy command", one handler on #d-doc, and the same "Copied" and
"Copy failed" feedback. Today that handler writes the words into the button's textContent, which
would wipe out an icon, so the feedback moves to the button's label/title or a polite live region
and the icon stays. The command line stays left-aligned. Each theme's h4 carries how many of its
seeds the filter in force shows, muted and to the right of the name, as .col-head .count does for
the columns: the theme's shown.length in seedsView(), recounted when a filter pill is pressed.

board.py register() already passes kind, severity and command on every ready row. The one data gap
is the Waiting section: _next_themes() in scripts/sdlc.py builds those rows without severity, so a
waiting bug's pill could only say "bug". Waiting rows have no command, so they get no copy icon. The
icons use the SVG builder the attention-band seed adds, which never parses a string of HTML.
tests/test_board_browser.py checks that the Copy button's text reads "Copy", so those checks move to
the aria-label and the feedback.
After: 2026-12-19-6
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
After: 2026-12-19-7, 2026-12-19-9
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

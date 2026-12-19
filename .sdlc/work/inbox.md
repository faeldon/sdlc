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

## [2026-12-19-20] [idea] An owed deploy lists the person's steps, and its card opens on them

A landed change whose deploy needs the person reads on the board as one sentence on a card that can't be opened, and a host step that is the person's reads "deploy failed" unless its last stdout line is `SDLC-OWED: <command>`, which holds one command when the real way on is often several (an attended setup, an admin deploy with a statement run by hand, `sdlc.py deployed <NNN>`, then ending the landing train stopped on it). The deploy contract should take several `SDLC-OWED:` lines, in order, as the owed steps, and keep the tail of the deploy's output beside its exit. The board's deploy card should open a drawer like a change's: the state in plain words (your steps, or failed), each owed step as a command to copy, the command that ran with its exit and the output's tail, and the way on (`sdlc.py deployed <NNN>`, then `/sdlc-factory:land` when a train stopped on it). A failed card should say how a host marks a step as the person's, so an exit the host means as "your turn" stops reading as a fault. `status` should say the same steps. Found using the plugin in another repo, where a deploy that handed the person four steps showed as failed with no way to open it.
Theme: board
Origin: host
Raised 2026-12-19.

## [2026-12-19-21] [bug] The Machine strip's CPU bar stops short of the slot meter on a machine with more than ten slots

The CPU-load bar under the Machine strip's slot meter has a fixed `max-width: 286px` (`.cpu-bar` in `scripts/board.html`), wide enough for about ten slots, while the meter's cells each grow up to 28px, so on a machine with 18 slots the meter is about 538px wide and the bar stops near its middle; its full width no longer lines up with the last slot, so the load reads as smaller than it is. The bar should be exactly as wide as the meter, its cap set from the slot count the meter draws (`m.slots`), and a test should pin that the two end together at 10 and at 18 slots. Seen on a board with `cpu 50.6/18`.

Severity: low
Paths: scripts/board.html
Introduced by: 455-board-reads-at-a-glance
Theme: board

## [2026-12-19-22] [idea] Read memory as CPU is read: what is wanted over what the machine has, with a unit and a ratio

The Machine strip shows CPU as demand, `cpu <load>/<cores>`, the runnable threads over the cores, which passes the cores when work waits (43.4/10), but memory only as `mem ok` or `mem pressure`, a yes-or-no from the kernel's level; neither has a unit, and a used-over-total memory figure would never pass its total, since the machine compresses and swaps the excess, so it would hide the overflow the CPU figure shows. Both should read the same way, as what is wanted over what the machine has, where memory wanted is memory in use plus what was pushed out of it (macOS wired, anonymous and the compressor's stored pages from `vm_stat`, plus swap used; Linux `MemTotal − MemAvailable` plus swap used; Windows the commit charge) and has is physical memory. The strip stays one compact line: the heading on the left and the two ratios right-aligned to the slot meter's right edge, `cpu 4.3× · mem 1.1×`, each muted under 1× and in the wait colour past it, memory's stronger at the kernel's critical level, the age shown only once the reading is stale; each figure's hover gives its units and parts (`42.7 threads runnable on 10 cores`, `36.0 GB wanted of 32: 16.5 in use, 19.3 compressed into 10.5, 0.2 swapped`) and when it was read. Under the meter, one thin bar, as wide as the meter and full at 1×, filled to the higher of the two ratios and coloured by the resource that binds, its hover naming it; the meter is what the factory handed out, the bar what the machine carries. The wait rule stays the kernel's pressure level, never a ratio of ours. A later step could record each step's peak memory in the machine history beside its measured cores, so the board can say what each running gate or agent holds.
Theme: board
Raised 2026-12-19.

## [2026-12-19-24] [idea] An approver's ESCALATE carries only choices: information moves to the landing's yes, and each actionable look shows its risk and offers what to do

Across the last 80 factory changes the approver escalated 14, 5 of them for looks alone, and every one of the 16 looks was answered `seen` and changed nothing, yet they were not alike: six only informed (a question's wording, a reading's source, a test that leans on the session), three were open findings (security Mediums, a code review's Important) that `seen` filed nowhere, so one is still a loose follow-up, three were departures from the spec that the person accepted without being offered "accept as built", two were person-only checks and two were "reconsider the approach". The person types `seen` for each in `/sdlc-factory:decide`, and nothing on a look says how risky it is or what they could do about it. An ESCALATE should mean a choice to make, never something to read: a look that only informs is no reason to escalate, and the approver lists it under the READY's things shown at landing, which the landing's question shows and its yes counts as seen, as defaults carried to the landing are confirmed today; a look that needs action says what breaks if it is wrong and how bad (the finding's severity), and offers choices instead of `seen`: accept as built, file it as a bug or seed so it can't be lost, or send it back with a fix; a person-only check is a person's step, and reconsidering the approach is a restart's choice, neither a look. What stays escalated is unchanged: an open Critical or High finding, a destructive operation, a secret, or a published interface the person hasn't approved, each now with its options.
Theme: factory
Raised 2026-12-19.

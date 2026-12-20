
Open questions:

- **Resolved: two strings or one structure?** Two strings and a list. `question` is the short form, `details` is today's text without its answers, and `typed` holds the answers left out of the dialog. The skill's parse ("the text before its parentheses as the question") stays as it is, and the details stay the text the golden tests already pin (R1).
- **Resolved: which answer does `show the details` displace?** `no` first, where the dialog has one, since a dismissed dialog and a typed `no` are already a no. On a Tier 2 seed it is `change the tier`, the rarest. A held question's overflow goes to `typed` as today (R5). Your call if you'd rather a Tier 2 seed keep `change the tier` in the dialog and type `edit the intent` or `revise a requirement` instead.
- **Resolved: chat or preview?** Chat. The details are printed whole and the same dialog is asked again (R8). A preview would put the long text back in the dialog, cut at 40 lines, and can't be reached where previews don't show.
- **Resolved: what decides "needs the eye"?** The facts each command already computes (`waits_on`, `hold`, `fable`, `reask`, `restart`, `nits_beyond`, `worktree_setup`, `land-check`'s `signals`, `gated` and `cases`), set per form in R4. There is no list kept by hand.
- **Left for you: does every WAIT move now?** This spec moves `start --for build` (every form, seeds and holds included) and `land-check`. `spec_question()` is already one sentence. `ship_question()` and the core skills' inline questions follow in a later change. That leaves part of the intent's Outcome and Affected for later: "each question offers `show the details`", and `ship_question()` and the inline questions named in Affected. Bringing ship in now would add `sdlc.py`'s `preflight --question`, the ship skill's WAIT and its goldens to this change, roughly half as much again. Say if you want ship in this one. Otherwise I'd suggest filing the rest as a seed once this lands.
- **Disagreement, intent over notes:** the notes' example puts the run's steps (`≤3 rounds, ./check.sh on each build`) in the short form. The intent says what is the same on every run is left out, so they are only in `details`. The short form names the gate only when there is none.
- **Design notes, all decisions accounted for:**
  - "the script still words both": R1, R2 and Contracts
  - "the long form stays, as the details": R1
  - "`show the details` writes nothing and asks again": R6 and R8
  - "what needs the eye goes in the short form": R4
  - the notes' three turned-down options: Alternatives rejected
  - the example's `change something` answer: not taken, see Alternatives rejected
- **Policy edit:** R9 adds one clause to `AGENTS.md`'s skills invariant. Your yes on this spec approves it.
- **Nits:** the prompt offered none and none are taken, so the Requirements have no `Nits taken in:` line.
- **Unread:** the notes quote the person mentioning "this screenshot". No screenshot is in the seed folder, so I didn't read it.

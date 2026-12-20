
I took in no nits: the prompt offered none and the intent names none, so the Requirements section
has no `Nits taken in:` line. The notes name no image or file I couldn't read.

**Questions I answered**

1. **Where the person's own words go.** On an indented line, `  - CLARIFIED FROM: <their words>`,
   straight under the direction line, or last in a `D` line's indented lines. Every reader that
   exists today reads only the top line: `DIRECTION_RE`, `LEDGER_RE`, `sub_lines()`,
   `ledger_risk()`, and the garbled check in `factory_records.open_ledger()`. So nothing in the
   intent's list of readers changes (R5). A new tag would have touched every regex and test that
   names `(person, direction)`.
2. **Offered every time or only when needed?** Only when the words lean on what the builder can't
   see: a rendering shown in chat, an earlier `R<n>` changed without naming it, a "this" nothing
   points to. The notes support this ("make a direction clear and self-contained before asking,
   rather than passing loose words through"). If you want it every time, that's one more dialog for
   each direction, even ones that already stand alone.
3. **Blocking and default answers recorded with `Edit`?** Yes, with the same sub-line, for typed
   answers only. An answer the script matches by its words is never clarified: `done`, `not
   needed`, `upgrade to Tier 2`, `move R<n> to Verification`, or a chosen option. For `add a
   requirement:`, only the requirement after those words may be clarified, so the spec gets the
   approved wording. The code backs this: `read_ledger()` reads `answer` from the line alone.
4. **`instruct`: which text is `words`?** The approved text is `words`, so `--list`, the hook,
   `start`, `status` and the board all show it with no change. The person's words go in a new
   optional key, `clarified_from`. It stays optional so rows written before this change still read
   (R6, R7).
5. **How each design note was handled.**
   - "The approval stays theirs" is the constraint R1 to R3 and R10 enforce.
   - The note's example of a good clarification (it says what the result looks like, why, and what
     it replaces) is the shape R10 asks for.
   - The three options the notes turned down (dropping the rule, asking the person to reword,
     recording only the clarified text) are under Alternatives rejected.
   - I found no disagreement between the notes and the intent.

**Questions left for you**

1. **`/sdlc-factory:decide` at `stage: test`.** It also records answers "as they gave them", and
   it isn't covered. The intent's Affected list names only the build skill. Including it would
   give findings and defaults answered after handback the same clarified form: one more skill's
   prose and its checks. Leaving it out means an answer given at `stage: test` is still recorded
   only in your exact words.
2. **The revise, restart and patch words** (`(person, revise)`, `(person, restart)`,
   `(person, patch)`) aren't covered either. Covering them would mean the same sub-line under
   those lines, and `tell`-like handling where a skill writes them by `Edit`. Leaving them out
   keeps them as your exact words.
3. **A direction that mixes the two.** In the discussion behind this change, one direction was an
   approved draft with your later spoken words added to it verbatim. Under this design a clarified
   line is wholly the approved text. Words you add afterwards become either a fresh approved text
   or a direction of their own. Say if you want a mixed line supported instead.
4. **The board's page doesn't show `clarified_from`.** The board's `/state.json` carries it and
   `status` prints it. Showing it on the page would be one more span in `instructionsBand()`,
   checked through `checks.md`. Say if you want it in this change.
5. **Overlap with 494.** The intent says 494 adds a supervisor-drafted short name to `instruct`'s
   rows. That isn't in this checkout. Both changes edit `read_instructions()`, `instruction_state()`
   and the pinned `INSTRUCTION_TEXTS`, which is shared files rather than a clash. The one question
   of meaning: whether 494's short name should also count as approved as shown. This spec leaves
   it as 494 defines it.

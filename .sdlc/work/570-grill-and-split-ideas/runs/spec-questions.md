
Questions I resolved:

- **Whether the split needs new mechanism.** It doesn't. `next-entry --count` writes nothing
  (`cli_next_entry()`). `inbox-commit` files several entries in one `File <id>, <id>` commit and
  reports a notes path for each (`_inbox_commit()`, pinned by
  `test_inbox_commit_names_where_the_notes_go`). Neither checks `After:` ids, so a sibling's id
  works. R10 pins that.
- **Open question 4: does the `After:` chain follow landing order, and does the question show
  it?** `After:` means "waits on". Status holds a seed as `waiting` until its `After:` seed
  leaves the register. So a split puts an `After:` line only where one seed has to wait for
  another, not in a chain for display (R8). The WAIT's preview shows every entry with its
  `After:` line, so the order is visible there and the question text doesn't need to say it.
- **Does the Explore lookup need a grant?** Yes. `/sdlc:idea` has no `Agent` today, so R5 adds
  `Agent(Explore)`. `./check.sh` runs `claude plugin validate --strict` and so confirms it is
  accepted. If it isn't, the fallback is plain `Agent`, with the prose still naming Explore
  alone. That fallback lets any agent type run without a prompt, so I'd want your word first.
- **Where the offer sits, and whether it is a dialog.** It sits at the end of Step 1, before any
  id is taken. It is plain text, so the WAIT stays the only dialog that approves anything.
- **Nits.** None were offered, and none are taken in.
- **Design notes.** The prompt named none, so none were read.

Questions left for you:

1. **Open question 1, what "ambiguous or complex" means.** I've written it as the model's
   judgement against R2's three named signs, plus "not already discussed". The script can't see
   ambiguity. Fewer signs means fewer offers but more ideas filed thin. More signs, or a looser
   reading, means more stops at filing.
2. **Open question 2, the round cap.** I recommend three rounds, then an offer to file what is
   settled, with the rest kept open in the notes (R3). A lower cap leaves more open decisions for
   the spec-writer to guess. No cap trusts the person to say "file now".
3. **Open question 3, naming the method's source.** I recommend `grill.md` describes the method
   in the plugin's own words and `NOTICE` credits the idea with no text used (R14), as it already
   credits the factory's loop. Naming the source inside `grill.md` would put a third party's name
   in a skill every grilling reads. Copying its text would need its license in `NOTICE`, and the
   committed entry says nothing of its license. If you'd rather not credit it at all, R14 drops
   its `NOTICE` half.
4. **The offer's wording.** I've used `Grill it before filing? (yes / file it as told)`. The new
   eval case matches on it, so if you change the wording, the case changes with it.

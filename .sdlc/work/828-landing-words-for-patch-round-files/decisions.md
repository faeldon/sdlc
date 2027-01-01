# Decisions

- [x] D1 (builder round 2, default): Fix C3 with the words alone, with no refusal or question when a round opens? Going ahead with the words unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: words alone — keeps the intent's "adds no refusal" and `cmd_patch`'s rule that it refuses nothing for edits no round made (780); a person who ignores the words still loses nothing, the landing refuses again with the same way out
  - OPTION: `cmd_patch` refuses to open while a `before` path is there, naming the words — makes the trap impossible; adds a refusal the intent rules out and changes 780's contract for opening a round
  - WHY: the intent's Adds or removes says "It adds no refusal", and the reviewer offered "the words, or the opening" as fixes
  - REASON: spec
- [x] D2 (behaviour round 2, finding): A round that opens with such a file there still records it in `UNTRACKED:` and does not refuse or ask. A person who ignores the new words and removes the file inside that round still gets `land` refusing "there before patch round N opened". The rework handles this with wording and a test (`test_a_file_there_before_a_round_removed_inside_the_next_is_refused_again`). It does not add a guard. → decided: seen at landing

# Decisions

- [x] D1 (builder round 1, default): Treat "cite a variable as it ran" in the brief as the fix for what 288 and 293 actually hit, and leave variable expansion unmatched by the check. Going ahead with that unless told otherwise. → settled by the approver: The intent's outcomes make only the `<path-to-clone>` difference newly match, and say every other refusal reads as it does today, so the check shouldn't expand variables. The behaviour brief (`reviewer-behaviour.md:96-99`) now says to cite a variable as it ran, and the code reviewer agreed with the default in both rounds.
  - OPTION: brief only — the reviewer cites what it ran; the check stays exact and can't be fooled by a guessed value
  - OPTION: also expand simple `VAR=value;` assignments in the record before matching — catches 288's shape, but a new parser for shell variables, and a citation could match a value the shell never used
  - WHY: the intent asks that a citation never borrow another command's run, and expanding variables is guesswork about what the shell did

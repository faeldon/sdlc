# Decisions

- [x] D1 (builder round 1, default): Read `set -o pipefail` as making every stage's exit tell (the intent's open question). Going ahead with reading it unless told otherwise. → settled by the approver: The intent's Outcome names `set -o pipefail` as one of the two ways to cite a piped command, and the refusal wording follows it. The code reviewer and the behaviour reviewer both confirmed `_pipefail()` follows it, and `test_a_piped_part_says_how_to_cite_it` pins both directions.
  - OPTION: read pipefail — a builder that piped can still cite the command and pass; one more rule for the check to read
  - OPTION: "run it unpiped" as the only way — one rule; a correct piped run still costs a mend
  - WHY: the intent's Outcome lists pipefail as one of the two ways to cite, and the refusal names it

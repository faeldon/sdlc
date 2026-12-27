# Evidence: reviews/patch-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: f724bb6c-76dd-409c-bc35-0185b987ea08
Task: patch-review

### Call 1

Command:
    git log --oneline -3 && git status --short | head && cat .sdlc/work/642-evidence-informs-never-stops/build/patch-1.md; git diff c47ddaab99377a7cca90bf6b452c22d539b17a07 --stat | tail -5; grep -n "citation judge is gone" -A12 .sdlc/work/642-evidence-informs-never-stops/checks.md
Exit: 0
Output:
    $ ! grep -rn -E 'CITED_RED_RUN = "a red run"|def citations_digest\(cited\)|stage exits recorded for the evidence check' plugins/factory/scripts scripts docs/FEATURES.md
    ```
     .../runs/land-times.jsonl                          |   1 +
     .../runs/machine-use.jsonl                         |  11 ++
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/session-start.jsonl                       |   1 +
     12 files changed, 30 insertions(+), 254 deletions(-)
    45:## The citation judge is gone
    46-
    47-R12: only defining one of the judge's names again, or regrowing `evidence.py`, could fail it.
    48-
    49-```sh
    50-! git grep -n -E '^(def (cited_commands|citations_digest|never_ran_findings|_never_ran_shape|_expected_run|_found|_wrong|_inside_run|_unread_run|replaced_digest|never_ran_line)\(|(CITED_[A-Z_]+|SHAPE_[A-Z_]+|READ_NOT_RUN|EVIDENCE_NO_SECT
    51-! git grep -n -E '^(def (cited_commands|citations_digest|never_ran_findings|_never_ran_shape|replaced_digest|never_ran_line)\(|(CITED_NEVER_RAN|CITED_RED_RUN|CITED_PART_RUN|CITED_NO_EXIT|CITED_REFUSED|CITED_HOOK_REFUSED|READ_NOT_RUN|EVID
    52-! grep -n -E 'evidence\.(CITED_|READ_NOT_RUN|EVIDENCE_NO_SECTION|EVIDENCE_CITES_NOTHING)' plugins/factory/scripts/factory.py || exit 1
    53-test "$(wc -l < plugins/factory/scripts/evidence.py)" -le 1200
    54-```
    55-
    56-## The docs drop the citation judge
    57-

### Call 2

Command:
    grep -rn -E "^(def (cited_commands|citations_digest|never_ran_findings|_never_ran_shape|replaced_digest|never_ran_line)\(|CITED_(NEVER_RAN|RED_RUN|PART_RUN|NO_EXIT|REFUSED|HOOK_REFUSED)|READ_NOT_RUN|EVIDENCE_NO_SECTION|EVIDENCE_CITES_NOTHING)" scripts | head; echo ---; grep -rn -E "^(def (cited_commands|citations_digest|never_ran_findings|_never_ran_shape|_expected_run|_found|_wrong|_inside_run|_unread_run|replaced_digest|never_ran_line)\(|(CITED_[A-Z_]+|SHAPE_[A-Z_]+|READ_NOT_RUN|EVIDENCE_NO_SECTION|EVIDENCE_CITES_NOTHING)[ :])" plugins/factory/scripts | head; echo ---; grep -n -E 'evidence\.(CITED_|READ_NOT_RUN|EVIDENCE_NO_SECTION|EVIDENCE_CITES_NOTHING)' plugins/factory/scripts/factory.py; wc -l plugins/factory/scripts/evidence.py
Exit: 0
Output:
    ---
    ---
         870 plugins/factory/scripts/evidence.py


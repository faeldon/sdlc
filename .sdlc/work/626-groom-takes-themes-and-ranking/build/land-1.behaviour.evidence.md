# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1e60c299-6d13-4150-834a-43ad805faea4
Task: land-review

### Call 1

Command:
    ls .sdlc/work/626-groom-takes-themes-and-ranking .sdlc/work/626-groom-takes-themes-and-ranking/build; cat .sdlc/work/626-groom-takes-themes-and-ranking/intent.md; cat .sdlc/work/626-groom-takes-themes-and-ranking/checks.md; git diff 122c3d3000015ddb6df217aa41781cabac012bf7...HEAD --stat
Exit: 0
Output:
     .../runs/reviewer-test.sessions                    |    1 +
     .../runs/session-start.jsonl                       |    8 +
     .../runs/spec-draft.md                             |  305 ++++
     .../runs/spec-questions.md                         |   42 +
     .../runs/spec-writer.sessions                      |    1 +
     .../runs/step.md                                   |    6 +
     .../626-groom-takes-themes-and-ranking/spec.md     |  305 ++++
     README.md                                          |    3 +-
     docs/FEATURES.md                                   |    2 +-
     docs/PROCESS.md                                    |    4 +-
     docs/REFERENCE.md                                  |   16 +-
     scripts/sdlc.py                                    |   73 +-
     skills/bug/SKILL.md                                |    5 +-
     skills/idea/SKILL.md                               |   85 +-
     skills/idea/groom.md                               |   44 +-
     skills/status/SKILL.md                             |    5 +-
     tests/test_groom.py                                |  142 +-
     tests/test_next_up.py                              |   27 +-
     tests/test_skills.py                               |   33 +-
     54 files changed, 3738 insertions(+), 145 deletions(-)

### Call 2

Command:
    head -20 .sdlc/work/626-*/build/round-1.gate.md; grep -n "^## \|^- \*\*R" .sdlc/work/626-*/spec.md | head -50; cat .sdlc/work/626-*/reviews/round-1/behaviour.md
Exit: 0
Output:
    16:## Requirements
    122:## Design
    221:## Contracts touched
    252:## Alternatives rejected
    266:- **Rank with a plain-text question before the WAIT**, as the grilling's offer works. Every groom
    284:## Verification
    VERDICT: PASS

    ## Notes
    I read each check in `checks.md` and ran none of them. The phrase checks below come from separate greps of my own that match the same patterns, and I ran them against the files as they stand.
    - **`## The groom proposes themes`**: I expect it to pass. `groom.md` holds `themeless` and the `id kind action theme why` header. It also holds the "A theme for each `themeless` id" sentence. `SKILL.md`'s `--groom` text has `Set <id> Theme
    - **`## The groom never proposes a priority`**: I expect it to pass. `groom.md` holds `unranked`, the header `id title milestone cost value age priority`, the sentence "The groom never proposes a priority: the cell stays empty." and the sen
    - **`## The themes pass is gone`**: I expect it to pass. There is no `--themes` under `skills`, `docs`, `README.md` or `scripts`. `idea --themes` is absent from `REFERENCE.md`, `README.md` and `sdlc.py`. There is no `THEMELESS` in `sdlc.py`
    - **`## The docs name the groom for themes`**: I expect it to pass. All five docs hold "a theme for every idea and bug with none". `REFERENCE.md` also has the "rank at `edit a row`; it never ranks one itself" phrase and the "any line of a b
    - **Gate:** `build/round-1.gate.md` is PASS. I did not rerun it.

    ## Evidence
    - **Tests:** I ran `tests/test_groom.py`, which passed all 20 tests. I also ran the tests matching `idea_groom_asks_one_question`, `status_counts_the_themeless` and `next_up`, and all 59 passed.
    - **End-to-end:** I ran `sdlc.py groom` against this repo, read-only. It returned JSON with `seeds` (7), `shared`, `themeless` (1), `themes` (2), `unranked` (2) and `open_milestones` (2). That is the shape R2 and R3 describe.
    - **Prose rules:** The `skills/idea/SKILL.md` and `groom.md` rules are model-followed prose. I confirmed the wording is there. Whether a model follows it isn't something I could run.

### Call 3

Command:
    uv run --quiet --group dev pytest tests/test_groom.py -q -n 2 2>&1 | tail -3; grep -rn -e '--themes' skills docs README.md scripts | head; grep -c THEMELESS scripts/sdlc.py; for f in docs/REFERENCE.md skills/status/SKILL.md skills/bug/SKILL.md README.md docs/PROCESS.md; do tr -s '[:space:]' ' ' < $f | grep -cF 'a theme for every idea and bug with none'; done; grep -qF 'The groom never proposes a priority: the cell stays empty.' <(tr -s '[:space:]' ' ' < skills/idea/groom.md) && echo ok; uv run --quiet --script scripts/sdlc.py groom 2>&1 | head -c 600
Exit: 0
Output:
        "date": "2026-12-27"
      },
      "due": {
        "due": true,
        "why": "15 changes landed since the last groom, and 2 open seeds cite code that moved",
        "count": 15,
        "moved": [
          "2026-12-27-17",
          "2026-12-27-20"
        ]
      },
      "factory": true,
      "seeds": [
        {
          "id": "2026-12-27-11",
          "kind": "idea",
          "title": "Probe whether `claude --bg` can keep the stream-json output and what it costs",
          "age_days": 0,
          "baseline": {
            "sha": "ac13948a0fac4814b25c4ba099f43a3f9c96beb7",


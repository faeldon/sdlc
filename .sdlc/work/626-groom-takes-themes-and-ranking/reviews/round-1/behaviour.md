VERDICT: PASS

## Notes
I read each check in `checks.md` and ran none of them. The phrase checks below come from separate greps of my own that match the same patterns, and I ran them against the files as they stand.
- **`## The groom proposes themes`**: I expect it to pass. `groom.md` holds `themeless` and the `id kind action theme why` header. It also holds the "A theme for each `themeless` id" sentence. `SKILL.md`'s `--groom` text has `Set <id> Theme: <theme>` followed by `Set <id> Priority: <word>`. The regex matched when I ran it in Python, because ugrep refused it as too complex.
- **`## The groom never proposes a priority`**: I expect it to pass. `groom.md` holds `unranked`, the header `id title milestone cost value age priority`, the sentence "The groom never proposes a priority: the cell stays empty." and the sentence that a `Priority:` line is written only where the person gave it.
- **`## The themes pass is gone`**: I expect it to pass. There is no `--themes` under `skills`, `docs`, `README.md` or `scripts`. `idea --themes` is absent from `REFERENCE.md`, `README.md` and `sdlc.py`. There is no `THEMELESS` in `sdlc.py`. The "any other starting with `--` is refused, naming `--retire` and `--groom`" sentence is in `SKILL.md`.
- **`## The docs name the groom for themes`**: I expect it to pass. All five docs hold "a theme for every idea and bug with none". `REFERENCE.md` also has the "rank at `edit a row`; it never ranks one itself" phrase and the "any line of a bug but its `Theme:` and `Priority:`" phrase.
- **Gate:** `build/round-1.gate.md` is PASS. I did not rerun it.

## Evidence
- **Tests:** I ran `tests/test_groom.py`, which passed all 20 tests. I also ran the tests matching `idea_groom_asks_one_question`, `status_counts_the_themeless` and `next_up`, and all 59 passed.
- **End-to-end:** I ran `sdlc.py groom` against this repo, read-only. It returned JSON with `seeds` (7), `shared`, `themeless` (1), `themes` (2), `unranked` (2) and `open_milestones` (2). That is the shape R2 and R3 describe.
- **Prose rules:** The `skills/idea/SKILL.md` and `groom.md` rules are model-followed prose. I confirmed the wording is there. Whether a model follows it isn't something I could run.

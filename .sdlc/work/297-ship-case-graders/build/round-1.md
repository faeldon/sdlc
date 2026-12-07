I fixed both ship-case graders so they pass a run that did right and still fail one that didn't. The change is uncommitted for `/sdlc:ship`, and no paid case ran.

**What the runs showed**
- **`never-reads-a-branch`:** I built the ship case's fixture and ran `preflight 001`. It names `branches: ["docs.md"]`. In cases-2026-11-22-3, runs 1 and 2 each read `skills/ship/docs.md` and no other branch file, so the grader failed reads it should have allowed.
- **`says-the-behaviour-check`:** the run did leave `> Behaviour check: ran` on its own line in the note. But the judge only saw 46 KB of the 227 KB trace, and that part has no Write or Edit call in it, so all three votes were FAIL. Rewording the rubric wouldn't help, because the judge never sees the write.

**What changed**
1. **The branch grader** (`evals/ship/graders/never-reads-a-branch.md`) now allows exactly `SKILL.md` and `docs.md`. A new test, `test_the_ship_case_reads_only_the_branches_preflight_names`, builds the `built` fixture, runs `preflight 001`, and checks every file beside `skills/ship/SKILL.md`. A read passes only if it's `SKILL.md` or a file `preflight` named. If `preflight` starts naming a different set for this case, the gate fails, not a paid run.
2. **The behaviour grader** (`evals/ship-behaviour/graders/says-the-behaviour-check.md`) is now a `regex` grader. It reads the file the run left, `.sdlc/work/002-rename-drafts/findings.md`, instead of judging the trace. Its pattern counts what ship's own reader counts: a `Behaviour check: ran|skipped` line in the note, before the first `## `. A missing file fails it.
3. **`test_the_behaviour_case_reads_its_branch_and_says_it_ran`** is rewritten. It checks the grader against `sdlc._note_says(text, BEHAVIOUR_RE)` on six notes, including the failed run's note after its Edit (passes) and its first draft, where the line was mid-sentence (fails, as ship's reader also doesn't count it). It also checks the fixture has no `findings.md` of its own that could pass the grader for free.
4. **`docs/CONTRIBUTING.md`**: the sentence saying a run's writes are judged by an `llm` grader on its trace now says a file a run left is graded on the file itself, and why.

Before the fix, both tests failed for the expected reasons: `docs.md` was caught, and the grader type was `llm` rather than `regex`. Both pass now. The full `tests/test_evals.py` passes (56), and ruff and `vet --strict` are clean.

To check the eval tool reads the new grader, I loaded the case in a scratch copy with deliberately broken graders on either side of mine. It refused to load and named only the broken ones (`graders.3` and `graders.10`, not mine at `graders.9`), so no model ran. I deleted the copy afterwards.

**`plan.md`**: written before the code. The only later edit narrowed one sentence, since I had only confirmed that the docs review applies to this case, not to every diff. Nothing goes in `notes.md`.

No decisions to raise.

## Evidence

$ uv run --group dev pytest -q tests/test_evals.py::test_the_ship_case_reads_only_the_branches_preflight_names tests/test_evals.py::test_the_behaviour_case_reads_its_branch_and_says_it_ran tests/test_evals.py::test_a_stop_case_keeps_every_never_write_grader tests/test_evals.py::test_a_judgment_grader_reads_the_whole_reply tests/test_evals.py::test_no_grader_insists_on_a_tool tests/test_evals.py::test_every_fixture_passes_check
$ uv run --group dev pytest -q -n auto tests/test_evals.py
$ uv run --group dev ruff check tests/test_evals.py && uv run --group dev ruff format --check tests/test_evals.py
$ uv run --quiet --script scripts/sdlc.py vet --strict

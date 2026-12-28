I built the change. A failed build session that filed no report is now resumed once by the next `agent <NNN> --task build` for the same round, and asked to give its round report again. The full `check` passed after my last edit.

**Slices built**
- **Recording the failure.** A new record, `runs/failed-builds`, keeps `<session> <round>` when a build session fails. A session the person stopped is not recorded there. When the next build resumes that session it adds `<session> <round> resumed`. The record is vouched as a whole file like `session-start.jsonl`, so a hand-written line resumes nothing. `failed_build()` reads it and `mark_failed_build()` writes it. If the failure can't be recorded, the next build starts fresh, as it does today. If the resume can't be recorded, the build is refused before any session runs, so it can never resume twice.
- **The resume choice.** `report_again()` asks three things: is the last session in `runs/builder.sessions` a failure from this round, is `build/round-<N>.md` still missing, and has that session not been resumed yet. If all hold, `_task_prompt()` sends the new `report-again` part and `cmd_agent()` resumes the session (`resumed ... or again`). A resumed session keeps the model and effort it started on. A first build, a restart, an upgrade and every other task start as before. The reply is filed as `build/round-<N>.md` like any build's.
- **The prompt.** The new part in `prompts/build.md` says the session ended before its report was filed and asks for the report again from the worktree as it stands. It is declared in `PROMPT_PARTS`. Because it is chosen inside `_task()`, it still ends with the check line, the person's directions and the approved versions.
- **Docs.** `plugins/factory/README.md` now says what a failed session does and what the one way on is, and lists `runs/failed-builds`. `cmd_agent()`'s docstring says the same.

**Tests added**
- `test_a_failed_build_resumes_its_session_once_for_the_report`: a build fails; the next build passes `--resume` with that session's id and a prompt saying its session ended before its report was filed; that resume fails too; the next build gets a fresh `--session-id` and files `round-1.md`.
- `test_a_failed_build_s_resume_files_its_clean_reply`: after one failure, the resumed session's clean reply is filed as `build/round-1.md`.
- A recorded prompt copy for the new part, `build-report-again`, in `tests/test_prompts.py` and `tests/prompts/build-report-again.txt`. `test_every_prompt_part_is_rendered` needs one for every part.

**Proving the tests can fail (from the intent's Outcome)**
- **The resume:** I removed `or again` from the resume choice. The first test failed on "the failed session is resumed", because it got `--session-id`. Restored, green.
- **Once a round:** I replaced the `resumed` check in `failed_build()` with `if False:`. The first test failed on "resumed once a round". Restored, green.
- **Clean reply filed:** covered by the second test's filed-report assertion.
- **Every other task starts as before:** covered by the agent, loop and stop tests below, all unchanged and passing.
- I did both breaks before moving the prompt choice from `cmd_agent()` into `_task_prompt()`. The resume itself didn't change in that move, and the tests were green after it.

No `plan.md` and no `notes.md`. I ran the slow gate in the foreground through the `check` command; I didn't leave anything running in the background.

- BUILT: none
- UNTESTABLE: none

## Evidence

- `uv run --group dev pytest -q tests/test_factory_agent.py -k "failed_build"`: 2 failed before the code, on the expected assertion (a fresh session id where the failed one was expected). Green after, and red again under each break above.
- `uv run --group dev pytest -q -n 4 tests/test_factory_agent.py tests/test_factory_loop.py tests/test_factory_stop.py tests/test_factory_docs.py`: 479 passed.
- `uv run --group dev pytest -q -n 4 tests/test_prompts.py tests/test_factory_agent.py tests/test_modules.py`: 492 passed and 1 failed, `test_every_prompt_part_is_rendered`, because the new part had no case. I added the case and recorded it with `SDLC_RECORD_PROMPTS=1`; then `tests/test_prompts.py` gave 114 passed.
- `uv run --group dev ruff check` / `ruff format --check` on `plugins/factory/scripts/factory.py` and `tests/test_factory_agent.py`: clean, after rewrapping one docstring line that ran too long.
- Docs search: `git grep -n "restart-words\|stopped-by-person.md" -- '*.md'` and `git grep -n "fable.md\|FABLE_RECORD\b" -- '*.py'`. Only the factory README restates the run files and prompt parts, and it is updated.
- `factory.py check 643`, run last: green, ending in "✔ Validation passed". `check.sh` is `set -euo pipefail`, so it stops at the first red step. The remote gate fell back to this machine because the gate mirror's Actions budget is spent.

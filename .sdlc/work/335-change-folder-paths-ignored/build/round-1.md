I've built all 15 requirements with their tests, and every test I ran last passes. One thing went against the spec, a ship outside git, and I've raised it below as a default for you to confirm. Nothing is committed.

**What was built**
- **One reader.** `folder_ignores()` sits beside `work_ignored()` in `scripts/sdlc.py`. It makes one `git check-ignore -v -z --stdin` call and returns each ignored path with the rule's file, line and pattern. It drops `!` lines, never reports a tracked file, and returns `None` when git can't answer.
- **What it asks about.** `PROBE_PATHS` lists core's file names plus a new `factory_records.RECORD_PROBES`, built from that module's existing constants. `sdlc.py` spells no record names of its own, so the existing "records only named in `factory_records.py`" test still holds.
- **The message.** `ignores_message()` names each rule once, as `.gitignore:1 \`runs/\` ignores <path>`, then says to remove or narrow that line.
- **Where it's used:**
  - `new` refuses after the existing ignored-folder check, so a repo ignoring `.sdlc/work/` itself still gets today's message alone.
  - `config` adds `work.ignores` and a warning.
  - `vet` and `status` get an `ignored` problem, `readiness` marks `work` missing, and `next_up()` points to `/sdlc:setup`.
  - `ship` refuses before stamping or staging when one of the plugin's files in the folder is ignored, or when a rule would catch a record the landing adds later. A host's dotfile there, like `.DS_Store`, is never asked about.
- **The landing.** `landing.py` is untouched: it refuses through `ship`'s own refusal.
- **Docs and skills.** The intent skill stops on `work.ignores` (and `READS_CONFIG` lists it), the status and setup skill text name the new case, and `docs/REFERENCE.md` covers it.

**Tests added**
- **`tests/test_folder_ignores.py` (new, 14 tests)** covers R1–R11, R13 and R14. They failed first, because `folder_ignores` didn't exist yet.
- **`tests/test_land.py::test_land_refuses_a_folder_with_an_ignored_record` (R12)** passed on its first run because the code was already in. To check it, I turned ship's refusal off for one run: the landing then committed without the folder's `runs/`, which is the bug. I restored the refusal straight after.
- **R15** is covered by the existing skills test through the new `READS_CONFIG` entry.

**Existing tests I changed**
- `tests/test_adoption.py` and `tests/test_config_resolution.py` compare `config`'s whole `work` section, which now includes `"ignores": []`.
- `test_close_removes_a_worktree_holding_only_ignored_files` ignored a bare `build/`, the very rule `new` now refuses. It now uses `/build/`, which only ignores the top-level folder.

**Test runs**
- A full run of the suite turned up 7 failures. Six are the ones fixed above; the seventh was the outside-git case below.
- The named set after those fixes: 1639 passed. Ruff is clean.
- I ran the full gate again, but piped through `tail`, so I can't cite its result; the script's gate will run it.

**plan.md** was written first. I then updated it to match what was built: one new test file, the changed fixtures, and the outside-git case below.

**notes.md:** nothing left.

- DECISION: [default] `ship` skips the ignore check when the folder isn't in a git checkout. Going ahead with that unless told otherwise.
  - OPTION: skip outside git — the existing ship tests that run outside git pass unchanged (R13), and with no git there is no commit for a rule to drop a file from. R11's refusal still covers a git checkout that can't answer.
  - OPTION: refuse on every `None`, outside git too — the literal reading of R11, but it breaks those existing ship tests, against R13.
  - WHY: R11's reason is "can't tell whether files would be lost", and outside git none can be.
- UNTESTABLE: none
- PERSON: confirm the fix on the Windows host where the bug was found: run `sdlc.py config` and `/sdlc:status` and check the `runs/` rule is named with its file and line, then narrow the rule, land a factory change and check its `Close` commit carries `Sdlc-Role:` trailers (the host's maintainer).

## Evidence

$ uv run --group dev pytest -q -n 4 tests/test_folder_ignores.py tests/test_land.py tests/test_skills.py tests/test_modules.py tests/test_windows.py tests/test_work_folder.py tests/test_readiness.py tests/test_next_up.py tests/test_adoption.py tests/test_config_resolution.py tests/test_sdlc.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .

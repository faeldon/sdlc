VERDICT: PASS

## Notes

I found no doc line that the diff makes false, and nothing a reader needs that is missing. No nits.

**Done well:**
- `docs/REFERENCE.md` (*Landing through a pull request*) covers all three things R18 asks for: the quoted references, the advice to delete merged branches, and setup offering `pr-check`. It also says what stays as it was, namely `intent.md` and commit messages, and describes the new refusal for a dropped change that merged.
- `docs/CONTRIBUTING.md` (*Writing a tracker*) documents `defused(text)` and `delete_branch`. It keeps the "first two are required" rule accurate, since `defused` is optional in `closing.py`.
- I checked these statements against the `scripts/closing.py` and `scripts/trackers/github.py` diff and they match. That includes the `merged branches deleted` advice line, which never fails `pr-check`.

**One thing I couldn't settle:** `docs/REFERENCE.md:385` says a quoted reference "closes nothing". No offline check can prove how GitHub reads it, particularly the markdown-link form in the open decision D2. The throwaway-repo check in the spec's Verification section would settle it. If GitHub does follow the link, that sentence needs changing along with the code.

**What I read:**
- The intent, spec, plan and `decisions.md`.
- `git status`, `git diff --stat`, and the diff of `docs/`, `scripts/` and `skills/`. I didn't read the test diffs.
- `AGENTS.md`, from the copy loaded into my session.
- `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`: the sections on landing and the tracker, plus greps for the affected terms across all four docs, not each file end to end.
- A `wc -l` showing `skills/setup/SKILL.md` is at 150 lines.

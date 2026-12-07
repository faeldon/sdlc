VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/agents/arbiter.md:53: "since the landing reviews the diff again either way" is false. `skills/land/SKILL.md` says "The factory's review rounds stand in for ship's review", and the landing starts reviewers only for cases such as a resolved conflict or a landing fix. The arbiter uses this sentence to decide how to lean when in doubt, so it must not promise a second review. Drop the `since …` clause, or say that only a change shipped by hand (`/sdlc:ship`) gets its diff reviewed again.
- CHANGE: [correctness] plugins/factory/agents/approver.md:13: "the landing shows it with its own review before a person approves the commit" is false for the landing. It has no review of its own, and a clear batch approves itself (`by=auto`). Reword to something like: "and the landing shows it at its question (`/sdlc:ship`, for a change shipped by hand, shows it with its own review)", without saying that a person always approves the commit.

## Notes

- NIT: plugins/factory/agents/approver.md:3: the reworded `description` still reads "in the change's worktree,. It recommends only", with a stray `,` before the full stop {docs S low}
- NIT: plugins/factory/agents/reviewer-behaviour.md:55: "after a person has seen each one" does not always hold for the landing now named here. A check changed since the yes can run unattended once the approver and the read-only list clear it, and `reviewer-test.md:52` says the same thing {docs S low}

**Done well**
- The rewrap is clean. Against `HEAD`, all three files have the same words, fences, tables, frontmatter, list and heading markers and quote depth. No prose line is over 100 columns (there were 53, 19 and 25).
- The new registry test compares CONTRIBUTING's list with `OWN_SCRIPT_CMDS` exactly, order included.
- The two `test_skills.py` edits only drop the `>` markers, so what they assert is unchanged.

**What I ran**
- `tests/test_registry.py::test_contributing_names_every_own_script_command`: passed.
- A comparison script of my own over the three rewrapped files. I wrote it to `/tmp/rv304.py`, outside the repo.
- `git diff`, `git status` and greps of the agents and the land skill.

The gate record shows PASS on attempt 2. Attempt 1 failed with 1 failed, 4872 passed and 30 skipped; I did not see attempt 2's test count in the output I read. I did not run the gate or the acceptance checks.

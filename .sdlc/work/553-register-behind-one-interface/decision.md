DECISION: READY

**Why:** Round 2 is all `VERDICT: PASS`, and the gate record (`./check.sh --round`) shows exit 0. Every change kept from round 1 was made. The tests and docs for R1–R23 are in place and read as correct. The security review found nothing above Nit, and the behaviour review ran the 69 register-edit tests, which passed. What is left is minor and written down in `notes.md`. I found no open Critical or High finding, no disagreement between a reviewer and the builder, and no departure from the spec.

**Open items** (all nits, none blocking):
- scripts/sdlc.py:12495: `register.read(home, "HEAD")` is outside the `try` that handles `UnicodeDecodeError`, so a non-UTF-8 committed register gives a traceback instead of a refusal (security).
- skills/bug/SKILL.md:37: `entries` runs in a `&&` chain with other commands, so its output can push theirs out of the preview (code).
- docs/REFERENCE.md:1080: "two operations on one id" is refused, but several `Set` lines on different keys are accepted (docs).
- Two test nits (test): there is no test for `write()` refusing, and the "edit file only after the yes" test reads only `SKILL.md`.

**Decisions to confirm:** none. D1 and D2 are `finding` lines, notes for the person. Neither is a blocking decision or a default.

**What the person should see at the landing**
- SHOWN: `retro-commit` now holds `_main_lock()` while it runs the host's `retro.indicators` — D1; another session's filing or close waits that long. R15 asks for it.
- SHOWN: `plugins/factory/scripts/train.py` `drop_entries()` still edits `inbox.md` itself, and R12's test covers only `scripts/` — D2; the factory would need edits for a second backend. The spec lists this as out of scope.
- SHOWN: `inbox-commit` by id from a worktree is gone; without `--from` it refuses and says to pass one. `/sdlc:idea --themes` now works from a worktree.
- SHOWN: `tests/test_register_edits.py` passes 69 tests and the round gate is green. The reviewers ran no check of the R20–R23 `checks.md` sections, only read them.

**A check only the person runs**
- PERSON: run `sdlc.py run-cases` for the idea skill (paid) and check its graders still see the question asked and nothing written before the yes. The maintainer runs it. The spec's own Verification names it, so the offline tests don't replace it.
- PERSON: file one idea from a change's worktree in a session started with `claude --plugin-dir` on this checkout. Check the commit is `File <id>` on the base branch, both checkouts are clean and there is no new permission prompt. The maintainer runs it.
- PERSON: compare the four skills' token counts in the next retrospective (O7). The spec names it.

**For the person at ship**
- Look first at `scripts/register_file.py` and `register_of()`, `cmd_inbox_commit()` and `retro-commit` in `scripts/sdlc.py`, and the new `entries` command.
- `register_file.py` is added to `[review] sensitive` in `.sdlc/config.toml` (R22).
- No published interface changes beyond what the spec's *Contracts touched* names. That section says no invariant has to change, and the one new grant is the read-only `sdlc.py entries *`.

- IMPACT: minor — `inbox-commit --from`, `retro-commit --from`, `entries` and `work.edits` are new. The by-id form from a worktree is retired, and the skills that used it are updated.

- UNDONE: Three more places say ship takes a seed's or a bug's entry out of the register, when close does, in its `Close` commit: `guide/process.md` (*Seeds*, "`sdlc.py ship` deletes the entry its `idea:` names"), `templates/inbox.md` ("that change's commit deletes the entry") and `skills/idea/SKILL.md` with the refusals `inbox-commit` prints ("its change removes it at ship"). R23 names three files and none of these; the guide needs `sdlc.py record`, and `templates/` is `[review] irreversible`. → seed: Correct "ship deletes the entry" to close in guide/process.md, templates/inbox.md and the idea skill's refusals
- UNDONE: `skills/idea/SKILL.md` Step 4 still names a retag in its preview ("for a retag, the heading and lines as they become"), though only `/sdlc:bug` retags: the words can go. → nit: skills/idea/SKILL.md: Drop the retag wording from Step 4's preview {skills S low}
- UNDONE: pre-existing: docs/REFERENCE.md:1230: it says ship deletes each nit taken in, but close does that in the `Close` commit. → nit: docs/REFERENCE.md: Say close, not ship, deletes each nit taken in (line 1230) {docs S low}
- UNDONE: pre-existing: [context] docs/REFERENCE.md:1230: it says a change's `idea:` seeds and taken-in nits are deleted by ship ("and ship deletes each"). Close deletes them, in the `Close` commit. `notes.md`'s unticked line lists other places with the same error but not this one. → dropped: the same line and fault as the item above; its nit covers it.

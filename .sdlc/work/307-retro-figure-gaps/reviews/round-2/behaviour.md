VERDICT: PASS

## Notes

**checks.md:** the change folder has none, so there is no acceptance check to predict.

**Kept changes, both made.**
- **Nested definitions (R16):** `_exits()` in `scripts/retro.py` now returns False for a statement that is itself a definition. The rebuild's report says `KINDS_SCANNED` has the new `after_def` read, and `tests/test_surface.py`'s scan test is among those I ran.
- **Hand spec wording:** `docs/REFERENCE.md` and `scripts/metrics.py`'s docstring now separate a hand spec the factory never built from one it built. Whether the factory-built one should get drift is D1 in `decisions.md`, an open default, so I haven't raised it again.

**End to end, run again after the rework.** In a scratch repo, with this worktree's script, I took a Tier 2 change that fixes a grouped bug through `new`, `mark-spec`, `ship`, `close` and `retro`.
- `mark-spec` wrote the same blob id as `git hash-object` and kept `id: 001`.
- After a requirement was added past the mark, close wrote `Sdlc-Spec: requirements=3 model=hand drift=1 drift_reqs=1 drift_ids=R3`.
- `retro` read the bug as `shipped` by `001-reopen-drafts` under M1.
- I wrote the scratch change's files by hand and did not run the `/sdlc:spec` skill. My first attempt stopped at `ship` because my `findings.md` lacked a `Docs review:` line, which was an error in my setup.

**This repo's history.** I ran `retro --report` in a scratch clone with a cut-down config, so no host retro command or tracker ran.
- The *Autonomy* section has `Autopilot's calls overturned: 0 of 0 (rate —); stood 0, unread 0.`
- The surface line says 18 keys are read on every run and 24 only on a branch, the same counts as round 1.

**Covered by named tests only:** the counting of stood, overturned and unread calls (R11, R12) and a hand spec's drift read from history (R10). The 44 selected tests passed. The whole suite's result is `build/round-2.gate.md`, which reads PASS.

**Not run:** the paid `run-cases` for the `spec` skill's case, which is the person's to run.

## Evidence

$ S=$(mktemp -d) && echo "$S" && python3 -I -c 'import sys; p=open(sys.argv[1]).read().replace("skipped, no command\\n","skipped, no command\\n> Docs review: skipped, scratch\\n"); open(sys.argv[2],"w").write(p)' <tmp>/tmp.rwqmpBhyyo/e2e.sh "$S/e2e.sh" && bash "$S/e2e.sh" "$PWD" "$S"
$ S=$(mktemp -d) && git clone -q "$PWD" "$S/clone" && git -C "$S/clone" checkout -q -B main && printf '[commands]\ncheck = "./check.sh"\n[docs]\npolicy = "AGENTS.md"\n[release]\nversion_files = ["pyproject.toml"]\n' > "$S/clone/.sdlc/config.toml" && W="$PWD" && (cd "$S/clone" && uv run --quiet --script "$W/scripts/sdlc.py" retro --report > "$S/report.md") && grep -nE "Autopilot's calls|every run" "$S/report.md"
$ uv run --group dev pytest -q -n 4 tests/test_retro.py tests/test_surface.py tests/test_archive.py tests/test_sdlc.py tests/test_skills.py tests/test_modules.py -k "fixed or titled_group or grouped_seed or seed_named_by_id or mark_spec or marks_the_spec or hand_spec or autonomy or autopilot_note or scan or reader_of_it or every_key_has_a_reader or read_on or when_they_are_read"

VERDICT: PASS

## Notes

**checks.md:** the change folder has none, so there is no acceptance check to predict.

**Round 3's rework (D1).** A spec marked with `mark-spec` and then built by the factory now gets its drift figures. In a scratch repo, with this worktree's script, I ran a Tier 2 change that has a `decision.md` and fixes a grouped bug through `new`, `mark-spec`, `ship`, `close` and `retro`:
- **Mark:** `mark-spec` wrote the same blob id as `git hash-object` and kept `id: 001`.
- **Close:** after R2 was edited past the mark, close wrote `Sdlc-Spec: requirements=2 model=hand drift=2 drift_reqs=1 drift_ids=R2`, followed by the run's `untestable`, `escalations` and `restarts` fields.
- **History path:** I amended the scratch `Close` commit to remove its `Sdlc-Spec` line. `retro --metrics` then gave the same fields with `source: history`.
- **Fixed bug:** the grouped bug read `shipped` by `001-reopen-drafts` under M1.
- **Autopilot's calls:** with one call of each kind, `retro` gave 1 overturned, 1 stood and 1 unread, rate 0.5. The report printed the matching line.

I wrote the scratch change's files, including the factory's records, by hand. Neither the `/sdlc:spec` skill nor a factory run produced them.

**This repo's history.** `retro --report` in a scratch clone with a cut-down config, so no host retro command or tracker ran:
- The autopilot line reads `0 of 0 (rate —)`.
- The surface line says 18 keys are read on every run and 24 only on a branch, the same counts as round 2.

**Tests.** The 47 selected tests passed. The whole suite's result is `build/round-3.gate.md`, which reads PASS.

**Not run:** the paid `run-cases` for the `spec` skill's case, which is the person's to run.

## Evidence

$ S=$(mktemp -d) && sed 's/sd retro > /sd retro --metrics > /' <tmp>/tmp.jDf0OYPSgk/e2e.sh > "$S/e2e.sh" && bash "$S/e2e.sh" "$PWD" "$S"
$ S=$(mktemp -d) && git clone -q "$PWD" "$S/clone" && git -C "$S/clone" checkout -q -B main && cp scripts/*.py "$S/clone/scripts/" && printf '[commands]\ncheck = "./check.sh"\n[docs]\npolicy = "AGENTS.md"\n[release]\nversion_files = ["pyproject.toml"]\n' > "$S/clone/.sdlc/config.toml" && W="$PWD" && (cd "$S/clone" && uv run --quiet --script "$W/scripts/sdlc.py" retro --report > "$S/report.md") && grep -nE "Autopilot's calls|every run" "$S/report.md"
$ uv run --group dev pytest -q -n 4 tests/test_retro.py tests/test_surface.py tests/test_archive.py tests/test_sdlc.py tests/test_skills.py tests/test_modules.py -k "fixed or titled_group or grouped_seed or seed_named_by_id or mark_spec or marks_the_spec or hand_spec or spec_line or autonomy or autopilot_note or scan or reader_of_it or every_key_has_a_reader or read_on or when_they_are_read"

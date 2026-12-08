VERDICT: PASS

- DECISION: [blocking] A kept change whose first landing approved itself (`by=auto`) does not land after its fix: `land --close` refuses with "landed by=auto, and a fix was made while landing: the gate is the person's", although the person answered the rerun `yes, with a change`. Should the person's rerun clear that? This is the builder's open D1, now reproduced. Recommend recording the rerun as the person's.
  - OPTION: the rerun records `Sdlc-Landed: by=person` when its train is the person's — the record says who approved and the change lands; needs the spec's "never change `Sdlc-Landed:`" relaxed to allow this one value
  - OPTION: close reads the current train's `by=person` over the commit's `by=auto` — the change lands with the commit message untouched; the history and the retrospective still count it as auto-landed
  - OPTION: leave it, as D1 assumes — no code change and 181 R9 holds as written; a self-approved kept change costs a fix round and then a stop at close for the person to finish by hand
  - WHY: the intent says a kept change costs one fix round, and a landing that approved itself reaches the review that can keep a change, so leaving it misses that outcome there

## Notes

- **The spec's end-to-end path works when the first train is the person's.** The change is ejected with the R5 reason. `land-check` then shows the kept lines, the offer and the `kept` signal. The fix runs, the tip is gated, a new round is reviewed, and the change lands with the `Fixed while landing` paragraph. This is what `test_a_kept_change_lands_through_a_fix_at_its_next_landing` drives, using stand-ins for the builder and reviewers.
- **It stops when the first train approved itself.** I copied that test into a scratch directory, changed only the first train's `person` to `auto` (and added a print line), and it failed at `close` with the refusal above. The code matches the Design's sentence that `land --close` still refuses such a fix. It does not match the intent's outcome, or the "change lands" step of the spec's person checks, in this case. I did not run the `by=autopilot` case, or what finishing by hand takes after the refusal.
- **`checks.md`:** the change has none, so there is nothing to predict.
- **Whole suite:** not rerun. `build/round-1.gate.md` records `./check.sh` passing on this build.
- **Not run:** the spec's three person checks, which need paid agent sessions.

## Evidence

$ cd <path-to-clone> && uv run --group dev pytest -q -p no:cacheprovider -n 4 tests/test_land.py::test_kept_at_landing_reads_the_newest_answered_round tests/test_land.py::test_a_fix_after_a_kept_round_counts_as_tried tests/test_land.py::test_land_check_signals_or_excludes_a_kept_change tests/test_land.py::test_land_shown_offers_the_kept_lines tests/test_land.py::test_a_kept_landing_round_points_back_to_the_factory tests/test_land.py::test_only_a_kept_change_goes_back_to_the_factory tests/test_land.py::test_a_landing_fix_is_said_in_the_commit tests/test_land.py::test_a_fix_already_made_is_still_a_signal tests/test_train.py::test_a_kept_change_lands_through_a_fix_at_its_next_landing tests/test_train.py::test_a_kept_landing_change_ejects_only_its_change tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes tests/test_autopilot.py::test_every_signal_has_a_kind tests/test_skills.py::test_land_sends_a_kept_change_back_to_its_builder tests/test_skills.py::test_the_land_skill_passes_a_fixs_id_never_its_words tests/test_skills.py::test_land_runs_the_train_unattended
$ PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -p no:cacheprovider --tb=line --rootdir <tmp>/tmp.dpdJgsOyko -c pyproject.toml <tmp>/tmp.dpdJgsOyko/test_probe_auto.py::test_a_kept_change_lands_through_a_fix_at_its_next_landing

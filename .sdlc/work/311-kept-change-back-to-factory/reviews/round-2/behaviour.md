VERDICT: PASS

## Notes

- **The end-to-end path works, including the case round 1 stopped on (D2).** The spec's person checks need paid agent sessions, so I drove the same path with the test stand-ins for the builder and reviewers.
  - A first train that approved itself landed `001-aa` and `003-cc`, and ejected `002-bb` with the R5 reason.
  - `land-check` showed the kept line and the offer, and did not read the batch as clear.
  - The person's rerun made the fix, gated it, reviewed it and landed it.
  - The commit carries `Fixed while landing (land-2): …` above `Sdlc-Landed: by=person`.
- **A change stacked on the relanded one also lands.** The rework rewrites the relanded commit at close, so I put a new change, `004-dd`, on top of `002-bb` in the second train. Both closed in order, with nothing ejected.
- **Named tests:** the 13 I ran all passed.
- **`checks.md`:** the change has none, so there is nothing to predict.
- **Whole suite:** not rerun. `build/round-2.gate.md` records `./check.sh` passing on this build.
- **Not run:** the spec's three person checks, and a first train begun by autopilot.
- **The probe's form:** `pytest` sits on the heredoc's first line so that the cited command ends at `EOF`. The earlier form had it after `EOF`, and the script could not match that citation.

## Evidence

$ uv run --group dev pytest -q -p no:cacheprovider -n 4 tests/test_land.py::test_kept_at_landing_reads_the_newest_answered_round tests/test_land.py::test_a_fix_after_a_kept_round_counts_as_tried tests/test_land.py::test_land_check_signals_or_excludes_a_kept_change tests/test_land.py::test_land_shown_offers_the_kept_lines tests/test_land.py::test_a_kept_landing_round_points_back_to_the_factory tests/test_land.py::test_only_a_kept_change_goes_back_to_the_factory tests/test_land.py::test_a_landing_fix_is_said_in_the_commit tests/test_land.py::test_a_fix_already_made_is_still_a_signal tests/test_train.py::test_a_kept_change_lands_through_a_fix_at_its_next_landing tests/test_train.py::test_a_kept_landing_change_ejects_only_its_change tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes tests/test_autopilot.py::test_every_signal_has_a_kind tests/test_skills.py::test_land_sends_a_kept_change_back_to_its_builder
$ S=$(mktemp -d) && cat > $S/test_probe_stack3.py <<'EOF' && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -p no:cacheprovider --rootdir $S -c pyproject.toml $S/test_probe_stack3.py::test_probe_relanded_with_a_change_stacked_on_it
import sys

from test_train import _begin, _folder, _git, _keeping, _ready, _run, _three, drive_train, factory


def say(capsys, *a):
    with capsys.disabled():
        print(*a, file=sys.stderr)


def test_probe_relanded_with_a_change_stacked_on_it(tmp_path, capsys):
    root, trees = _three(tmp_path, check="true")
    two, folder = trees[1].name, _folder(trees[1])
    _begin(root, capsys, "auto")
    review, arbitrate = _keeping(two)
    first = drive_train(factory, root, capsys, review=review, arbitrate=arbitrate)[-1]
    say(capsys, "FIRST landed", first["landed"], "ejected", first["ejected"])
    four = _ready(root, "dd", {"dd.txt": "dd\n"})
    code, checked = _run(capsys, factory.landing.cmd_land_check, root, ["002", "004"])
    say(capsys, "SHOWN", checked["shown"])
    say(capsys, "CLEAR", checked["clear"], [c["signals"] for c in checked["batch"]])
    offer = checked["batch"][0]["kept"]["offer"]
    (folder / "decisions.md").write_text(
        f"# Decisions\n\n- [x] R1 (person, fix): {offer}\n", encoding="utf-8"
    )
    code, out = _run(
        capsys, factory.landing.cmd_train, root, begin=["2", "4"], by="person", fix=["2=R1"]
    )
    say(capsys, "BEGIN", code, out)

    def fix(tree):
        (tree / "bb.txt").write_text("bb, and more\n", encoding="utf-8")

    readings = drive_train(factory, root, capsys, fix=fix)
    say(capsys, "STEPS", [(r.get("next"), r.get("change")) for r in readings])
    say(capsys, "LANDED", readings[-1]["landed"], "EJECTED", readings[-1]["ejected"])
    say(capsys, _git(root, "log", "--first-parent", "--format=%s", "main"))
    for line in _git(root, "log", "--format=%H %s", "main").splitlines():
        sha, subject = line.split(" ", 1)
        if subject in (f"Close {two}", f"Close {four.name}"):
            say(capsys, "BEFORE", subject)
            say(capsys, _git(root, "log", "-1", "--format=%B", sha + "^"))
EOF

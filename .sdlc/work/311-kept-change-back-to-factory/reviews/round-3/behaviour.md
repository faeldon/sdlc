VERDICT: PASS

## Notes

- **End-to-end path:** it does what the spec says. The spec's person checks need paid agent sessions, so I drove the same path with the test stand-ins for the builder and reviewers.
  - A first train that approved itself landed `001-aa` and `003-cc`, and ejected `002-bb` with the R5 reason.
  - `land-check` showed the kept line and the offer, and did not read the batch as clear.
  - The person's rerun made the fix and landed `002-bb`, then `004-dd` stacked on it, with nothing ejected.
  - `002-bb`'s commit carries `Fixed while landing (land-2): …` above `Sdlc-Landed: by=person`.
- **Round 2's code change was made:** with `stray.txt` staged in a relanded change's worktree, `land --close` exited 1 with `uncommitted outside the change's folder: stray.txt`, and the file stayed staged. After I removed it in the scratch repo, the same close succeeded with `Sdlc-Landed: by=person`.
- **Round 2's test change was made:** `test_only_the_persons_train_records_a_relanded_landing_as_theirs` covers all three guard cases and the `by=autopilot impact=… proposed=…` rewrite, and it passes. I did not remove a guard to watch it fail, since I edit no file.
- **Named tests:** the 15 I ran all passed.
- **`checks.md`:** the change has none, so there is nothing to predict.
- **Whole suite:** not rerun. `build/round-3.gate.md` records `./check.sh` passing on this build.
- **Not run:** the spec's three person checks, and a first train begun by autopilot.

## Evidence

$ uv run --group dev pytest -q -p no:cacheprovider -n 4 tests/test_train.py::test_only_the_persons_train_records_a_relanded_landing_as_theirs tests/test_train.py::test_a_relanded_close_never_commits_a_staged_stray tests/test_train.py::test_a_kept_change_lands_through_a_fix_at_its_next_landing tests/test_train.py::test_a_kept_landing_change_ejects_only_its_change tests/test_train.py::test_train_run_stops_at_a_kept_change_and_resumes tests/test_land.py::test_kept_at_landing_reads_the_newest_answered_round tests/test_land.py::test_a_fix_after_a_kept_round_counts_as_tried tests/test_land.py::test_land_check_signals_or_excludes_a_kept_change tests/test_land.py::test_land_shown_offers_the_kept_lines tests/test_land.py::test_a_kept_landing_round_points_back_to_the_factory tests/test_land.py::test_only_a_kept_change_goes_back_to_the_factory tests/test_land.py::test_a_landing_fix_is_said_in_the_commit tests/test_land.py::test_a_fix_already_made_is_still_a_signal tests/test_autopilot.py::test_every_signal_has_a_kind tests/test_skills.py::test_land_sends_a_kept_change_back_to_its_builder
$ S=$(mktemp -d) && cat > $S/test_probe.py <<'EOF' && PYTHONDONTWRITEBYTECODE=1 PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -p no:cacheprovider --rootdir $S -c pyproject.toml $S/test_probe.py
import sys

from test_train import _begin, _folder, _git, _keeping, _ready, _repo, _run, _three, drive_train, factory


def say(capsys, *a):
    with capsys.disabled():
        print(*a, file=sys.stderr)


def test_two_trains(tmp_path, capsys):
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
    assert code == 0, out

    def fix(tree):
        (tree / "bb.txt").write_text("bb, and more\n", encoding="utf-8")

    last = drive_train(factory, root, capsys, fix=fix)[-1]
    say(capsys, "LANDED", last["landed"], "EJECTED", last["ejected"])
    assert last["landed"] == [two, four.name], last
    for line in _git(root, "log", "--format=%H %s", "main").splitlines():
        sha, subject = line.split(" ", 1)
        if subject in (f"Close {two}", f"Close {four.name}"):
            say(capsys, "BEFORE", subject)
            say(capsys, _git(root, "log", "-1", "--format=%B", sha + "^"))


def test_stray_then_clean(tmp_path, capsys):
    root = _repo(tmp_path, check="true")
    tree = _ready(root, "aa", {"aa.txt": "aa\n"})
    _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
    _begin(root, capsys, "person", "001")
    (tree / "stray.txt").write_text("unreviewed\n", encoding="utf-8")
    _git(tree, "add", "stray.txt")
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    say(capsys, "STRAY", code, out)
    say(capsys, "STATUS", _git(tree, "status", "--short"))
    _git(tree, "rm", "-q", "-f", "stray.txt")
    code, out = _run(capsys, factory.landing.cmd_land_close, tree, "001")
    say(capsys, "CLEAN", code, out)
    say(capsys, _git(root, "log", "-3", "--format=%s%n%b", "main"))
EOF

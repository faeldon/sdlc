# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c2190868-655e-4fb3-8d39-8e9220248f3a
Task: land-review

### Call 1

Command:
    ls .sdlc/work/593-release-paths-round-trip .sdlc/work/593-release-paths-round-trip/build; cat .sdlc/work/593-release-paths-round-trip/intent.md; git diff --stat 7cb077bde81a917e88294ce8f469cfd1e0906a2a...HEAD
Exit: 0
Output:
     .../runs/builder.sessions                          |   1 +
     .../593-release-paths-round-trip/runs/costs.jsonl  |   7 +
     .../work/593-release-paths-round-trip/runs/held.md |   5 +
     .../593-release-paths-round-trip/runs/land-step.md |   6 +
     .../runs/machine-use.jsonl                         |  74 ++
     .../runs/machine-waits.jsonl                       |  26 +
     .../work/593-release-paths-round-trip/runs/owed.md |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-security.sessions                |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   7 +
     .../work/593-release-paths-round-trip/runs/step.md |   6 +
     scripts/closing.py                                 |   5 +-
     scripts/sdlc.py                                    |  63 +-
     tests/test_release.py                              |  79 ++
     tests/test_release_pull_request.py                 |  47 ++
     38 files changed, 1800 insertions(+), 24 deletions(-)

### Call 2

Command:
    cat .sdlc/work/593-release-paths-round-trip/build/round-1.gate.md; ls .sdlc/work/593-release-paths-round-trip/checks.md; git diff 7cb077bde81a917e88294ce8f469cfd1e0906a2a...HEAD -- scripts tests/test_release.py | head -300; cat .sdlc/work/593-release-paths-round-trip/decisions.md
Exit: 0
Output:
    +    ]
    +    assert _git(root, "rev-parse", "HEAD") == head and _git(root, "tag", "-l", "v0.4.3") == ""
    +    assert _git(root, "diff", "--cached", "--name-only", "HEAD") == ""
    +    if where == "disk":  # held in the index alone, it has no text to check out
    +        assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""
    +        assert (root / ODD).read_text(encoding="utf-8") == "old\n"
    +
    +
     def test_reference_names_the_changelog_marker_and_the_notes_push() -> None:
         text = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
         for needed in (
    # Decisions

    - [x] D1 (builder round 1, default): The intent's open question: does the commit message or changelog list file names? Neither does; the subject and notes come from the changes' titles. So only the JSON report shows a name, written as JSON'
      - OPTION: JSON's `\udcXX` escape — valid JSON that reads back as the exact name, so a reader can hand it back to git; less familiar to read than git's form
      - OPTION: git's `core.quotePath` quoting — familiar from `git status`; the printed name no longer equals the name in the report's lists, which feed later steps
      - WHY: the report's `files` and `untracked` are data that gets read back, so the escape has to round-trip
      - REASON: spec
    - [x] D2 (behaviour round 1, finding): The intent's open question is answered. Neither the commit message nor the changelog lists file names, so only the JSON report shows one. It writes a non-UTF-8 byte as a `\udcXX` escape rather than git
    - [x] D3 (security round 1, finding): The intent's outcome says every path list a release hands back to git "round-trips byte for byte". That holds for a name that isn't UTF-8, but not for one that contains pathspec glob characters. Git rea

### Call 3

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_release.py -k "isn_t_utf_8" tests/test_release_pull_request.py 2>&1 | tail -15; git diff 7cb077bde81a917e88294ce8f469cfd1e0906a2a...HEAD -- tests/test_release_pull_request.py | head -80
Exit: 0
Stages: 0 0
Output:
    +) -> None:
    +    """593: R4's stray, named with bytes that aren't UTF-8: read before the release and again from
    +    what `git add -A` staged, the two names match, so it is refused, never proposed. Skipped where
    +    the filesystem refuses the name."""
    +    sweep = 'after_bump = "echo new > lock.txt && git add -A"\n'
    +    root = _repo(tmp_path, _config(more=LOG + sweep))
    +    try:
    +        (root / rel.ODD).write_text("my own\n", encoding="utf-8")
    +    except OSError as e:
    +        pytest.skip(f"this filesystem refuses a name that isn't UTF-8: {e}")
    +    before = _refs(remote)
    +    out = _refused(root, capsys, rel.ODD, "before the release")
    +    assert (root / rel.ODD).read_text(encoding="utf-8") == "my own\n"
    +    assert _git(root, "status", "--porcelain", "--untracked-files=no") == ""
    +    assert _refs(remote) == before and _record(root) is None and out["done"]
    +
    +
     def _set_config(root: Path, text: str) -> None:
         (root / ".sdlc" / "config.toml").write_text(text, encoding="utf-8")
         _git(root, "commit", "-q", "-am", "Another setting")


# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 9326c177-680e-4eaf-b70c-6bd957282d9d
Task: land-review

### Call 1

Command:
    W=.sdlc/work/794-setup-names-the-repo-it-changes-on-github && cat $W/intent.md; ls $W $W/build; cat $W/checks.md; cat $W/build/land-1.md | head -40; git diff --stat 8c755b21eeae69c2f9fdcdf67104a096ed01bf92...HEAD
Exit: 0
Output:
     .../runs/session-start.jsonl                       |   16 +
     .../runs/spec-draft.md                             |  149 +++
     .../runs/spec-questions.md                         |   18 +
     .../runs/spec-writer.sessions                      |    1 +
     .../runs/step.md                                   |    6 +
     .../runs/trial-reply.md                            |    5 +
     .../runs/trial.diff                                |  498 ++++++++
     .../runs/trial.md                                  |    5 +
     .../spec.md                                        |  149 +++
     docs/CONTRIBUTING.md                               |   13 +-
     docs/FEATURES.md                                   |    2 +-
     docs/REFERENCE.md                                  |    8 +-
     scripts/land_change.py                             |   35 +-
     scripts/sdlc.py                                    |   45 +-
     scripts/trackers/github.py                         |   29 +-
     skills/setup/drafts.md                             |   25 +-
     tests/fake_gh.py                                   |    9 +-
     tests/test_pull_request.py                         |   72 +-
     tests/test_pull_review.py                          |   10 +
     72 files changed, 3751 insertions(+), 64 deletions(-)

### Call 2

Command:
    cat .sdlc/work/794-setup-names-the-repo-it-changes-on-github/build/land-1.gate.md | head -20; git diff 8c755b21eeae69c2f9fdcdf67104a096ed01bf92...HEAD -- skills docs scripts | head -400; grep -n "allow_auto_merge\|allow-auto-merge" tests/*.py | head -20
Exit: 0
Stages: 0 0
Output:
    tests/fake_gh.py:368:        if st.get("patch") != "ignored" and "allow_auto_merge=true" in args:
    tests/fake_gh.py:370:        done(out=json.dumps({"allow_auto_merge": st.get("allows", {}).get("autoMergeAllowed")}))
    tests/test_feature_map.py:466:def test_allow_auto_merge_is_on_the_feature_map() -> None:
    tests/test_feature_map.py:469:    assert "allow-auto-merge" in entries
    tests/test_feature_map.py:470:    assert "/sdlc:setup" in entries["allow-auto-merge"]
    tests/test_pull_request.py:3743:    code = sdlc.cmd_allow_auto_merge(root, repo)
    tests/test_pull_request.py:3747:PATCH = ["api", "-X", "PATCH", f"repos/{REPO_NAME}", "-F", "allow_auto_merge=true"]
    tests/test_pull_request.py:3754:def test_allow_auto_merge_turns_the_setting_on_with_one_call(tmp_path, fake, remote, capsys):
    tests/test_pull_request.py:3764:    assert "allow-auto-merge" in sdlc.COMMANDS
    tests/test_pull_request.py:3767:def test_allow_auto_merge_already_on_writes_nothing(tmp_path, fake, remote, capsys) -> None:
    tests/test_pull_request.py:3775:def test_allow_auto_merge_refuses(tmp_path, fake, remote, capsys, monkeypatch, case) -> None:
    tests/test_pull_request.py:3797:def test_allow_auto_merge_needs_the_repo_named(fake) -> None:
    tests/test_pull_request.py:3801:        sdlc._parser("", True).parse_args(["allow-auto-merge"])
    tests/test_pull_request.py:3802:    args = sdlc._parser("", True).parse_args(["allow-auto-merge", "--repo", REPO_NAME])
    tests/test_pull_request.py:3807:def test_allow_auto_merge_refuses_a_name_not_owner_slash_repo(
    tests/test_pull_request.py:3821:def test_allow_auto_merge_refuses_another_repo_than_the_one_named(
    tests/test_skills.py:1057:# What may never run `allow-auto-merge` (782 R9): every skill but setup, the hook, close, the
    tests/test_skills.py:1070:    """782 R9: `allow-auto-merge` writes on GitHub, so it is in neither `READ_ONLY` nor
    tests/test_skills.py:1072:    the tracker's `allow_auto_merge()`."""
    tests/test_skills.py:1073:    name = "allow-auto-merge"

### Call 3

Command:
    grep -n "whole" skills/setup/drafts.md; grep -n "auto_merge.preview\|allow_auto_merge(timeout)" skills/setup/drafts.md docs/*.md; wc -l skills/setup/SKILL.md; SDLC_CPUS=2 uv run --group dev pytest -q -k "allow_auto_merge or pr_defaults" tests/test_pull_request.py tests/test_pull_review.py -p no:cacheprovider 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    18:  (`added`, `refreshed`, `removed`), and `proposed`, the whole doc with them taken and every
    45:the reset loses, shown as the whole doc against the template. A repo set up before 1.5.0 holds a
    46:whole copy of the guide there, which the skills read twice; its reset is how it gets back to
    137:- **Scans** (`commands.scan`): what looks for drift across the whole repo. `/sdlc:health`
    266:  never `"attribution": false`, which older Claude Code rejects along with the whole file. Say
    skills/setup/drafts.md:296:- **Step 4:** `offer` goes into `<commit>`, and `auto_merge.preview`, word for word, into the yes
         150 skills/setup/SKILL.md
    ................                                                         [100%]
    16 passed, 729 deselected in 3.50s


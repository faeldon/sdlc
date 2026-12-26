# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 175b4bab-357c-4895-be20-cb1caef54921
Task: patch

### Call 1

Command:
    cat .sdlc/work/590-retro-reads-the-issue-register/decisions.md; ls .sdlc/work/590-retro-reads-the-issue-register/build/; sed -n "$(grep -n '^def issue_drop' scripts/sdlc.py | cut -d: -f1),+75p" scripts/sdlc.py
Exit: 0
Output:
            elif inside and out:
                break
        return " ".join(out)


    def render_issue(
        home: Path, folder: Path, rec: dict, branch: str | None, sha: str | None
    ) -> tuple[str, str, list[str]] | str:
        """(marker, body, comments): the change as its issue shows it, from the issue template, a
        dropped change's `drop_line()` right after its marker. The
        artifacts stay in the body, in order, while it fits; the rest become one comment each, headed
        with a marker of their own so a rerun can tell what it posted. Why not, when one alone is too
        long for any of them."""
        name = folder.name
        marker = f"<!-- sdlc:{name} -->"
        files = sorted(folder.glob("*.md"), key=lambda p: (ARTIFACT_ORDER.get(p.name, 9), p.name))
        texts = {p.name: p.read_text(encoding="utf-8") for p in files}
        dropped = drop_line(rec, texts.get("intent.md", ""))
        lead = f"{marker}\n{dropped}" if dropped else marker
        blocks = [(n, _artifact_block(n, t)) for n, t in texts.items()]

### Call 2

Command:
    cat .sdlc/work/590-retro-reads-the-issue-register/build/patch-1.ask.md; grep -n "^TRUSTED\|authorAssociation\|\"association\"" scripts/register_github.py scripts/sdlc.py scripts/trackers/github.py | head; grep -n "DROPPED_FIELDS\|def dropped_issues" -A22 scripts/trackers/github.py | sed -n 1,40p
Exit: 0
Output:
    911-        except OSError as e:
    912-            return None, f"gh issue list failed: {e}"
    913-        if out.returncode != 0:
    914-            return None, out.stderr.strip() or "gh issue list failed"
    915-        try:
    916-            items = json.loads(out.stdout or "[]")
    917-        except json.JSONDecodeError:
    918-            return None, "gh issue list didn't parse"
    919-        return [i for i in items if isinstance(i, dict)], None
    920-
    921-    def register_history(self, since: str | None) -> tuple[list[dict] | None, str | None]:
    922-        """Every issue comment in the repo updated at `since` or after (an ISO time; every one
    923-        with None), what the register's history is read from (590): its `issue` number, `id`,
    924-        `author`, `association`, `body`, `created` and `updated`; (comments, None), or (None,
    925-        why). One paginated read, its pages decoded one JSON array after another, whatever `gh`
    926-        prints between them."""
    927-        path = "repos/{owner}/{repo}/issues/comments?per_page=100"
    928-        if since:
    929-            path += f"&since={quote(since, safe=':-')}"
    930-        try:

### Call 3

Command:
    sed -n 835,860p scripts/trackers/github.py; grep -n "register_github\.TRUSTED\|^register_github\|register_github =" scripts/sdlc.py | head; grep -n "issue_drop\|dropped_issues" tests/*.py | head
Exit: 0
Output:
            for c in issue.get("comments") or []:
                m = cls.ISSUE_COMMENT_RE.search(c.get("url") or "")
                comments.append({
                    "id": int(m.group(1)) if m else None, "url": c.get("url"),
                    "author": (c.get("author") or {}).get("login"),
                    "association": c.get("authorAssociation") or "NONE",
                    "body": c.get("body") or "", "created": c.get("createdAt") or "",
                })  # fmt: skip
            return {
                "number": issue.get("number"), "url": issue.get("url"),
                "state": issue.get("state"), "title": issue.get("title") or "",
                "body": issue.get("body") or "", "labels": sorted(cls._names(issue)),
                "comments": comments,
            }  # fmt: skip

    11366:register_github = _load_register_github()
    tests/test_archive.py:3600:    `issue_drop()` reads it back, with the reason under its intent's `Dropped`."""
    tests/test_archive.py:3616:    rec = sdlc.issue_drop(issue)
    tests/test_archive.py:3622:    assert (sdlc.issue_drop(old)["dropped_at"], sdlc.issue_drop(old)["proposed"]) == ("unknown", [])
    tests/test_retro.py:9198:def test_an_issue_drop_reaches_every_reader(tmp_path: Path, gh) -> None:

### Call 4

Command:
    sed -n 3575,3625p tests/test_archive.py; grep -n "^def _dropped_issue" -A30 tests/test_retro.py
Exit: 0
Output:
    9145-    body = (
    9146-        f"<!-- sdlc:{name} -->\n{line}\n| Tier | Stage |\n\n<details>\n<summary><b>intent.md"
    9147-        "</b> — Problem · Dropped</summary>\n\n#### Problem\n\nX.\n\n#### Dropped\n\nNobody "
    9148-        "wanted it.\n\nMore.\n\n</details>\n"
    9149-    )
    9150-    return h.issue(n, name.split("-", 1)[1], ["sdlc", "tier: 2", "stage: dropped"], [], body,
    9151-                   "CLOSED", reason, h.at(created), h.at(closed))  # fmt: skip
    9152-
    9153-
    9154-def _pr_drops(tmp_path: Path) -> Path:
    9155-    """Changes landing through pull requests from 2026-11-01, a retrospective that day proposing
    9156-    I2, then 002 dropped with a `Drop` commit and 001 through its pull request (its issue alone),
    9157-    004 reworking 001; on GitHub, 002's issue too, an issue closed as completed, and one with no
    9158-    change's marker."""
    9159-    import issue_history as h
    9160-
    9161-    root = h.repo(tmp_path, h.ON_FILE.replace("push = []\n", 'push = []\nland = "pr"\n'))
    9162-    (root / ".sdlc" / "DIRECTION.md").write_text(
    9163-        "# Direction\n\n## Proposed intents\n\n- I2. Print drafts\n", encoding="utf-8"
    9164-    )

### Call 5

Command:
    grep -n "register_github\.[A-Z_]\+\b" scripts/sdlc.py scripts/retro.py | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    grep -n "register_github\." scripts/sdlc.py scripts/retro.py | head
Exit: 0
Output:
    scripts/sdlc.py:2909:        for detail in register_github.problems(root):
    scripts/sdlc.py:3053:    on_github = register_github.ids_used(home, day) if register_of(home) is register_github else []
    scripts/sdlc.py:3226:            number, issue, err = register_github.adopt(home, seed, slug, tier, used)
    scripts/sdlc.py:3238:            left = register_github.give_back(home, number)
    scripts/sdlc.py:9658:    if seed and (found := register_github.seed_of(home, int(m.group(1)))):
    scripts/sdlc.py:9659:        change["seed_body"] = register_github.seed_body(*found)
    scripts/sdlc.py:11355:    """`scripts/register_github.py`, the register kept as GitHub issues (558), bound like closing:
    scripts/sdlc.py:11358:        "sdlc_register_github", PLUGIN_DIR / "scripts" / "register_github.py"
    scripts/sdlc.py:12791:        return register_github.notes_of(home, ident)
    scripts/sdlc.py:13120:    _, why = register_github.write(home, plan)

### Call 7

Command:
    grep -n "^def _github\b\|^def _github(" -A6 tests/test_archive.py | head; grep -n "def shaped" -A25 tests/conftest.py | head -40
Exit: 0
Output:
    412-        out["parent"] = {"number": i["parent"]} if i.get("parent") else None
    413-    if "subIssues" in out:
    414-        kids = [{"number": x["number"]} for x in st["issues"] if x.get("parent") == i["number"]]
    415-        out["subIssues"] = {"nodes": kids, "totalCount": len(kids)}
    416-    if "comments" in out:
    417-        out["comments"] = i.get("comments") or []
    418-    if "stateReason" in out:
    419-        # As GitHub words why an issue closed (590).
    420-        out["stateReason"] = {"not planned": "NOT_PLANNED", "completed": "COMPLETED"}.get(
    421-            i.get("reason"), i.get("stateReason"))
    422-    return out
    423-
    424-
    425-def pr_fails(what):
    426-    # FAKE_GH_FAIL_PR names the pull request call that fails, as the network or GitHub would.
    427-    if what in os.environ.get("FAKE_GH_FAIL_PR", "").split(","):
    428-        print("boom", file=sys.stderr)
    429-        return True
    430-    return False
    431-

### Call 8

Command:
    cat >> tests/test_archive.py <<'EOF'


    def _intent_comment(name: str, reason: str, assoc: str, who: str) -> dict:
        """A comment holding change `name`'s `intent.md` block, its `Dropped` reason `reason`, as
        `gh issue list --json comments` gives one."""
        body = (
            f"<!-- sdlc:{name}:intent.md -->\n<details>\n<summary><b>intent.md</b></summary>\n\n"
            f"#### Dropped\n\n{reason}\n\n</details>\n"
        )
        return {"body": body, "authorAssociation": assoc, "author": {"login": who},
                "createdAt": "2026-11-04T10:00:00Z"}  # fmt: skip


    def test_a_drop_s_reason_is_read_from_a_member_s_comment_alone(tmp_path, gh) -> None:
        """590 patch R1: the tracker hands each comment of a dropped change's issue over with its
        `association` and no login, and `issue_drop()` reads the reason only from a comment by an
        `OWNER`, `MEMBER` or `COLLABORATOR`: anyone else's, though it copies the marker, is never
        read."""
        import issue_history as h

        root = _repo(tmp_path)
        _git(root, "remote", "add", "origin", "https://github.com/o/r.git")
        name = "001-reopen-drafts"
        body = f"<!-- sdlc:{name} -->\n<!-- sdlc:dropped reached=build proposed=- -->\n| Tier |\n"
        h.seed(tmp_path, [h.issue(
            1, "Reopen drafts", ["sdlc", "tier: 1", "stage: dropped"], [
                _intent_comment(name, "Anyone's reason.", "NONE", "drive-by"),
                _intent_comment(name, "The drafts it reopens are gone.", "MEMBER", "zq-member"),
            ], body, "CLOSED", "not planned", h.at("2026-11-01"), h.at("2026-11-04"))])  # fmt: skip
        (issue,), why = _github(root).dropped_issues()
        assert why is None
        assert [set(c) for c in issue["comments"]] == [{"association", "body"}] * 2
        assert [c["association"] for c in issue["comments"]] == ["NONE", "MEMBER"]
        assert sdlc.issue_drop(issue)["reason"] == "The drafts it reopens are gone."
        untrusted = {**issue, "comments": issue["comments"][:1]}
        assert sdlc.issue_drop(untrusted)["reason"] == ""
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_archive.py::test_a_drop_s_reason_is_read_from_a_member_s_comment_alone 2>&1 | grep -E "^E  +|Error|passed|failed" | head -5
Exit: 0
Output:
            CalledProcessError. The CalledProcessError object will have the return code
                    raise ValueError('stdin and input arguments may not both be used.')
                    raise ValueError('stdout and stderr arguments may not be used '
    >               raise CalledProcessError(retcode, process.args,
    E               subprocess.CalledProcessError: Command '['git', '-C', '<tmp>/pytest-of-<user>/pytest-610/test_a_drop_s_reason_is_read_f0/repo', '-c', 'user.name=t', '-c', 'user.email=t@t

### Call 9

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_archive.py::test_a_drop_s_reason_is_read_from_a_member_s_comment_alone 2>&1 | grep -E "^E  +|passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: assert [{'author', '... 'createdAt'}] == [{'associatio...ion', 'body'}]
    E
    E         At index 0 diff: {'createdAt', 'authorAssociation', 'author', 'body'} != {'association', 'body'}
    E         Use -v to get more diff
    1 failed in 0.55s

### Call 10

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_archive.py::test_a_drop_s_reason_is_read_from_a_member_s_comment_alone 2>&1 | grep -E "^E  +|passed|failed" | head -5
Exit: 0
Output:
    E       assert "Anyone's reason." == 'The drafts i...ens are gone.'
    E
    E         - The drafts it reopens are gone.
    E         + Anyone's reason.
    1 failed in 0.27s

### Call 11

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_archive.py::test_a_drop_s_reason_is_read_from_a_member_s_comment_alone 2>&1 | grep -E "^E  +|passed|failed" | head -5
Exit: 0
Output:
    1 passed in 0.28s

### Call 12

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_archive.py::test_a_drop_s_reason_is_read_from_a_member_s_comment_alone 2>&1 | grep -E "^E  +|passed|failed" | head -3
Exit: 0
Output:
    E       assert "Anyone's reason." == 'The drafts i...ens are gone.'
    E
    E         - The drafts it reopens are gone.

### Call 13

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_archive.py::test_a_drop_s_reason_is_read_from_a_member_s_comment_alone tests/test_archive.py::test_a_dropped_change_s_issue_carries_the_drop_line tests/test_retro.py::test_drops_through_a_pull_request_are_read_from_issues tests/test_retro.py::test_an_issue_drop_reaches_every_reader tests/test_retro.py::test_drops_unmeasured_only_when_unread tests/test_retro.py::test_retro_on_issues_reads_once_and_names_nobody tests/test_record_pull_request.py::test_a_reworks_line_may_name_a_kept_drop
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed in 7.93s

### Call 14

Command:
    grep -n "stage the change reached and the direction doc" -A3 docs/REFERENCE.md
Exit: 0
Output:
    529:stage the change reached and the direction doc's intents it proposed, which the retrospective reads
    530-back with the issue's tier label, its dates and the reason, counting such a drop as it counts one
    531-with a commit (*Retrospectives*, Where the register was). While GitHub can't be read, it lists
    532-them under `unmeasured`.

### Call 15

Command:
    uv run --group dev ruff check scripts tests
Exit: 0
Output:
    All checks passed!

### Call 16

Command:
    uv run --group dev ruff format --check scripts tests
Exit: 0
Output:
    226 files already formatted

### Call 17

Command:
    uv run --quiet --script scripts/sdlc.py accept 590
Exit: 0
Output:
      "checks": [
        {
          "name": "The docs name the issue register's history",
          "command": "ref=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) && agents=$(tr -s '[:space:]' ' ' < AGENTS.md) && printf '%s' \"$ref\" | grep -qF '**Where the register was.**' && printf '%s' \"$ref\" | grep -qF 'window splits into spans'
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "849677a9052fbd121ef86b20a1fe3df87c8e65b9",
      "problems": [],
      "warnings": []
    }

### Call 18

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 590
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/590-retro-reads-the-issue-register/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed


# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ea106827-b229-448f-8fc1-bbd8b3253f91
Task: rework

### Call 1

Command:
    git diff scripts/trackers/github.py | grep -n "AttributeError" ; grep -n "except (ValueError, KeyError, TypeError" scripts/trackers/github.py; git show HEAD:scripts/trackers/github.py | grep -n "except (ValueError, KeyError, TypeError"
Exit: 0
Stages: 0 0
Output:
    79:-        except (ValueError, KeyError, TypeError, AttributeError):
    503:        except (ValueError, KeyError, TypeError):
    788:        except (ValueError, KeyError, TypeError):
    919:        except (ValueError, KeyError, TypeError):
    500:        except (ValueError, KeyError, TypeError):
    783:        except (ValueError, KeyError, TypeError, AttributeError):
    914:        except (ValueError, KeyError, TypeError):

### Call 2

Command:
    sed -n 758,795p scripts/trackers/github.py; grep -rn "\.pull(" tests/*.py | head -5
Exit: 0
Stages: 0 0
Output:
                    "repo": repo, "number": number, "url": url, "title": pr.get("title") or "",
                    # GitHub shows a deleted account as `ghost`.
                    "author": (pr.get("author") or {}).get("login") or "ghost",
                    "body": pr.get("body") or "", "state": pr["state"].lower(), "base": base,
                    "head": pr["headRefOid"], "draft": bool(pr.get("isDraft")),
                    "auto_merge": bool(pr.get("autoMergeRequest")),
                }  # fmt: skip
            except (ValueError, KeyError, TypeError):
                said = seen.stderr.strip() or "gh pr view gave no pull request"
                return {"why": f"couldn't read pull request {ref}: {said}"}
            remote = self._remote_of(repo)
            if not remote:
                return {"why": f"no remote of this checkout points at {repo}"}
            if into:
                specs = (f"+refs/pull/{number}/head:{into[0]}", f"+refs/heads/{base}:{into[1]}")
    tests/test_pull_review.py:207:    sha = host.pull({"src/drafts.py": EDITED, "src/gone.py": None, "src/new name.py": "new\n"})
    tests/test_pull_review.py:229:    host.pull({"src/drafts.py": EDITED})
    tests/test_pull_review.py:238:    host.pull({"src/drafts.py": EDITED, "src/latin.txt": "x\n"})
    tests/test_pull_review.py:248:    host.pull({"src/new.py": "x\n"})
    tests/test_pull_review.py:281:    host.pull({"src/drafts.py": EDITED})

### Call 3

Command:
    grep -n "def test.*pull.*\(unread\|can_t\|why\|malformed\)\|def _tracker\|\.pull(\"" tests/test_pull_review.py tests/test_pull_request.py | head; grep -n "\"pr\", \"view\"\|args\[:2\] == \[\"pr\", \"view\"\]" tests/fake_gh.py | head
Exit: 0
Stages: 1 0
Output:
    tests/test_pull_review.py:376:def _tracker(host: Host):
    tests/test_pull_review.py:596:def test_a_pull_request_can_t_lighten_its_own_review(host) -> None:
    tests/test_pull_request.py:346:def _tracker(home: Path):

### Call 4

Command:
    sed -n 370,420p tests/test_pull_review.py; grep -n "pr_shape\|def pr(" tests/fake_gh.py tests/conftest.py | head
Exit: 0
Stages: 0 0
Output:
            ("/srv/github-work:o/r.git", (False, False)),
        ],
    )
    def test_an_ssh_alias_is_the_host_ssh_says_it_is(host, ssh, url, ours) -> None:
        """An alias whose `ssh -G` hostname is github.com or ssh.github.com is GitHub's to both
        readers; one naming another host, one `ssh` can't read and a URL ssh never sees aren't."""
        host.pull({"src/drafts.py": EDITED})
        _git(host.root, "remote", "set-url", "origin", url)
        assert _readings(host) == ours


    @pytest.mark.parametrize("url", ["git@github.com:o/r.git", "git@github-work:o/r.git"])
    def test_a_partial_clone_s_remote_is_read(host, ssh, url) -> None:
        """`git remote -v` ends a partial clone's fetch line with its filter, `[blob:none]`."""
        host.pull({"src/drafts.py": EDITED})
        _git(host.root, "remote", "set-url", "origin", url)
    tests/fake_gh.py:294:    def pr_shape(p):
    tests/fake_gh.py:356:            if "expectedHeadOid" in asked and pr_shape(one)["headRefOid"] not in (None, wanted):
    tests/fake_gh.py:594:            done(out=json.dumps([pr_shape(p) for p in found]))
    tests/fake_gh.py:617:            done(out=json.dumps(pr_shape(one)))

### Call 5

Command:
    sed -n 290,300p tests/fake_gh.py; sed -n 600,620p tests/fake_gh.py; grep -n "^URL\|def host\b\|class Host\|def pull(self" tests/test_pull_review.py | head; grep -n "def test_a_deleted_author\|ghost" tests/test_pull_review.py | head -3
Exit: 0
Stages: 1 0
Output:
                    "title": args[args.index("--title") + 1], "body": read_stdin(),
                    "headRefOid": None, "mergeCommit": None, "latestReviews": [], "comments": [],
                    "statusCheckRollup": [], "mergeable": "MERGEABLE", "autoMergeRequest": None,
                })  # fmt: skip
                done(out=url)
            one = next((p for p in prs if args[2] in (str(p["number"]), p["url"])), None) or next(
                (p for p in reversed(prs) if p["headRefName"] == args[2]), None
            )
            if one is None:
                warn("no pull requests found")
                done(1)
            if args[1] == "view":
                done(out=json.dumps(pr_shape(one)))
            if args[1] == "edit":
                one["body"] = read_stdin()
                one["title"] = args[args.index("--title") + 1]
    55:URL = f"https://github.com/o/r/pull/{NUMBER}"
    75:class Host:
    123:    def pull(self, files: dict[str, str | None], branch: str = "fix-drafts", **more) -> str:
    198:def host(tmp_path, gh, monkeypatch, capsys) -> Host:

### Call 6

Command:
    sed -n 75,200p tests/test_pull_review.py | grep -n "author\|def \|fake.pr\|\*\*more" | head -20; grep -n "def test.*read\|_tracker(host).pull" tests/test_pull_review.py | head
Exit: 0
Stages: 0 0
Output:
    58:            "isDraft": False, "autoMergeRequest": None, "reviews": [], **more,
    63:    def run(
    76:    def read(self) -> dict:
    81:    def draft(self, text: str) -> None:
    85:    def render(self, text: str | None = None) -> dict:
    93:    def post(self, key: str) -> tuple[int, dict]:
    96:    def sent(self) -> list[dict]:
    100:    def writes(self) -> list[list[str]]:
    110:    def standing(self) -> dict:
    124:def host(tmp_path, gh, monkeypatch, capsys) -> Host:
    205:def test_a_pull_request_is_read_into_its_workspace(host) -> None:
    246:def test_a_file_that_isn_t_utf_8_is_read(host) -> None:
    382:    seen, away = _tracker(host).pull(URL), _tracker(host).unavailable()
    417:def test_a_partial_clone_s_remote_is_read(host, ssh, url) -> None:
    449:def test_a_host_that_reads_as_an_option_is_never_given_to_ssh(host, ssh) -> None:
    457:def test_with_no_ssh_to_ask_a_remote_is_read_as_written(host, ssh, how) -> None:
    480:def test_a_draft_pull_request_is_read_and_said_to_be_one(host) -> None:
    500:def test_a_head_pushed_while_it_is_read_is_refused(host) -> None:
    512:def test_reading_moves_nothing_the_person_works_in(host) -> None:
    609:def test_the_docs_reviewer_is_told_what_to_read(host) -> None:

### Call 7

Command:
    sed -n 480,500p tests/test_pull_review.py
Exit: 0
Output:
        """R1: it is reviewed like any other."""
        host.pull({"src/drafts.py": EDITED})
        assert host.read()["is_draft"] is False
        host.set(isDraft=True)
        out = host.read()
        assert out["is_draft"] is True and out["passes"] == ["fresh", "docs"]
        assert host.render(DRAFT)["proposed"] == "request changes"


    def test_the_person_s_own_pull_request_is_refused(host) -> None:
        """R4: ship reviewed it; a teammate's change, on a `NNN-slug` branch, is read like any other."""
        host.pull({"src/drafts.py": EDITED}, branch="041-reopen-drafts", author={"login": "Me"})
        code, out = host.run(str(NUMBER))
        assert code == 1 and "/sdlc:ship" in out["refusals"][0], out
        assert not host.work.exists()
        host.set(author={"login": "alice"})
        assert host.read()["author"] == "alice"


    def test_a_head_pushed_while_it_is_read_is_refused(host) -> None:

### Call 8

Command:
    uv run --group dev pytest -q tests/test_pull_review.py -k "shape_it_can_t_be" 2>&1 | grep -E "^E  |Error|passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E           AttributeError: 'str' object has no attribute 'get'
    scripts/trackers/github.py:783: AttributeError
    E           AttributeError: 'NoneType' object has no attribute 'lower'
    scripts/trackers/github.py:784: AttributeError
    2 failed, 153 deselected in 0.56s

### Call 9

Command:
    uv run --group dev pytest -q tests/test_pull_review.py -k "shape_it_can_t_be" 2>&1 | tail -1; git diff scripts/trackers/github.py | grep -c "AttributeError"; sed -n 280,292p skills/setup/drafts.md
Exit: 0
Output:
    2 passed, 153 deselected in 0.47s
    0
    ## The auto-merge clause

    With a `direct` line drafted and `pr_defaults`' `auto_merge.offer` not null:

    - **Step 4:** `offer` goes into `<commit>`, and `auto_merge.preview`, word for word, into the yes
      options' `preview`. "Leave one out" of the `direct` line drops the clause with it.
    - **Step 5:** turn it on in `<repo>`, `pr_defaults`' `auto_merge.repo`, after `setup-commit`. The
      write runs whenever the chosen yes carried `offer`, whether or not `setup-commit` ran, so it
      still runs when Step 4's `--check` refused and the yes approved no commit. A refusal leaves the
      files, and any commit, as they are, and Step 6 says its `why`:

      ```bash
      uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py allow-auto-merge --repo <repo>

### Call 10

Command:
    uv run --quiet --script scripts/sdlc.py accept 794 2>&1 | tail -6 && uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests | tail -1 && uv run --group dev pytest -q tests/test_pull_review.py tests/test_skills.py -k "pull or setup or auto_merge" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
      "passed": true,
      "timed_out": false,
      "base": "82fb52554867e4737b0a93d22aec9fa9e03df00a",
      "problems": [],
      "warnings": []
    }
    All checks passed!
    263 files already formatted
    225 passed, 699 deselected in 48.91s

### Call 11

Command:
    uv run --quiet --script scripts/sdlc.py accept 794 2>&1 | grep -E '^  "passed"|problems|warnings' && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 794 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
      "passed": true,
      "problems": [],
      "warnings": []
    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    794-setup-names-the-repo-it-changes-on-github: the remote gate warns: the gate mirror's Actions budget runs out in about 0.6 days, on 2026-12-31, before the month resets on 2027-01-01: raising it by $5 would carry it there


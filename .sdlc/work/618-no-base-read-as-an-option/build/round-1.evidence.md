# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 20208bf1-d2f6-4d78-aea8-ba3f66d8788f
Task: build

### Call 1

Command:
    ls .sdlc/work/618-no-base-read-as-an-option && cat .sdlc/work/618-no-base-read-as-an-option/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Open questions

    - Whether an invalid `git.base` falls back to detection or stays refused. Recommended: refused, so
      a typo is never silently replaced by `main`.

    ## Approach

    In `_resolve_trunk()`, refuse a given base that starts with `-` or that
    `git check-ref-format --branch <base>` rejects, returning no trunk with a source that says why, so
    `trunk_refusal()` names `git.base` and the reason, and `config` lists it as a problem. In the
    factory, have `_spike_state()` treat a `base` that isn't a full hex object id
    (`re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", base)`) as unreadable state, which the spike's
    commands already refuse or start afresh from; check both callers keep that path. Tests beside the
    existing ones in `tests/test_config_resolution.py` and `tests/test_factory_spike.py`, each in a
    scratch repo asserting the `--output` file never appears.
    ?? .sdlc/work/618-no-base-read-as-an-option/
    ac13948a Update 2026-12-26-45, 2026-12-26-49; Groom register
    dfb879ab Retire 2026-12-27-1
    9ae08689 Close 613-comments-only-where-code-cant-say

### Call 2

Command:
    sed -n 800,900p scripts/sdlc.py && grep -n "_resolve_trunk\|_TRUNKS" scripts/*.py plugins/factory/scripts/*.py | head -50
Exit: 0
Stages: 0 0
Output:
                found.update(layout="answers", guide=guide)
            return found
        if key == "review":
            return {
                "path": guide,
                "exists": True,
                "source": "plugin",
                "layout": "answers",
                "guide": None,
            }
        found = {"path": rel, "exists": False, "source": "host"}
    scripts/sdlc.py:417:    # Unset, it is `main` when there is one, else the branch `origin/HEAD` names (`_resolve_trunk`).
    scripts/sdlc.py:813:    decided. The base branch is resolved here too, for the same reason (`_resolve_trunk`), and
    scripts/sdlc.py:818:    cfg["git"]["base"], cfg["git"]["base_source"] = _resolve_trunk(root, cfg["git"]["base"])
    scripts/sdlc.py:825:def _resolve_trunk(root: Path, given: str | None) -> tuple[str | None, str]:
    scripts/sdlc.py:835:    if key in _TRUNKS:
    scripts/sdlc.py:836:        return _TRUNKS[key], "detected"
    scripts/sdlc.py:838:        _TRUNKS[key] = DEFAULT_TRUNK
    scripts/sdlc.py:844:        _TRUNKS[key] = name
    scripts/sdlc.py:849:_TRUNKS: dict[Path, str] = {}

### Call 3

Command:
    grep -n "trunk_refusal\|base_source" scripts/*.py plugins/factory/scripts/*.py | head -60; grep -n "def config_problems\|def _config_problems\|problems.append\|\"problems\"" scripts/sdlc.py | head -30
Exit: 0
Stages: 0 0
Output:
    2197:        out["problems"].append(f"{CHECKS} can't be read: {e}")
    2200:        out["problems"].append(f"{CHECKS} is still the template: fill it or delete it")
    2221:        out["problems"].append(f"{CHECKS}: a fenced block is never closed")
    2227:                out["problems"].append(f"{CHECKS}: an `sh` block above the first `## ` check")
    2241:            out["problems"] += [f"{CHECKS}: ## {name}: {w}" for w in wrong]
    2334:                 "evidence": [], "problems": []}  # fmt: skip
    2340:        out["problems"].append(f"{FINDINGS} can't be read: {e}")
    2343:        out["problems"].append(f"{FINDINGS} is still the template: fill it or delete it")
    2345:    out["entries"], out["problems"] = _findings_from_text(text)
    2353:        out["problems"].append(
    2444:            problems.append(f"{FINDINGS}: {heading!r} isn't `## F<n>. [rank] [pass] title`")
    2675:        problems.append(f"{name}: {e['date']!r} isn't a date")
    2677:        problems.append(f"{name} has no `Theme:` line")
    2679:        problems.append(f"{name} has no `Raised by: NNN-slug (pass)` line")
    2681:        problems.append(f"{name} has no `Paths:` line")
    2684:        problems.append(f"{name}: Cost must be one of {'|'.join(NIT_COSTS)}, got {got!r}")
    2687:        problems.append(f"{name}: Value must be one of {'|'.join(NIT_VALUES)}, got {got!r}")
    2760:            problems.append(f"{e['id']}: a nit has no Priority: its Cost: and Value: rank it")
    2763:            problems.append(f"{e['id']}: Priority must be one of {words}, got {got!r}")
    2922:            problems.append({"dir": where, "kind": "frontmatter", "detail": err})

### Call 4

Command:
    sed -n 995,1045p scripts/sdlc.py; sed -n 10380,10405p scripts/sdlc.py; sed -n 17545,17560p scripts/sdlc.py; sed -n 6115,6128p scripts/sdlc.py; sed -n 5490,5500p scripts/closing.py; sed -n 5678,5686p scripts/retro.py; sed -n 7870,7877p scripts/retro.py
Exit: 0
Output:
        part = _part_closed(main, trunk) if not based else []
        open_ = [sdlc.deploy_line(name, entry, running=sdlc.deploy_running(main, name))
                 for name, entry in sorted(sdlc.deploy_record(main).items())]  # fmt: skip
        """What the retrospective counts: everything since the last one, from history. Read-only."""
        today = today or date.today()
        trunk = cfg["git"]["base"]
        f = report_figures(home, cfg, today, surface=True)
        since, changes, dropped, bases = f["since"], f["changes"], f["dropped"], f["bases"]
        problems: list[str] = [] if trunk else [sdlc.trunk_refusal(home, trunk)]
        kind = _kind(cfg)
        for rec in changes:
            problems += rec.pop("problems")
        """Every row of `tune`, by key, and the `overall` ones (561 R3 to R6): picked from `pipe`
        (`_pipeline()`'s, with no window before), `metrics_summary()` and `lead_view()`, never worked
        out again, but the hand gate's, read from each change's own record. A figure of the history's
        is unmeasured with the one reason when there is no base branch or no closed change."""
        trunk = cfg["git"]["base"]
        gone = None if changes else sdlc.trunk_refusal(home, trunk) or "no change has closed here yet"

        def row(figure: str, value: object, n: int | None, of: str, why: str) -> dict:

### Call 5

Command:
    grep -n "^def load_config\|^def cmd_config\|^def config_report\|_resolve_docs(" scripts/sdlc.py; sed -n 960,994p scripts/sdlc.py
Exit: 0
Output:
    def cmd_config(root: Path) -> int:
        """The resolved settings as JSON, for every skill's Step 0. Writes nothing; exit 1 only when
        `.sdlc/config.toml` exists and won't parse, because then nothing it says can be trusted."""
        cfg, warnings, parsed = load_config(root)
        docs: dict[str, object] = {"explore": cfg["docs"]["explore"]}
        for key in DOC_FILES:
            rel = cfg["docs"][key]
            docs[key] = doc_path(root, key, rel) if rel else None
        docs["read_before_design"] = [
            doc_path(root, "read_before_design", rel) for rel in cfg["docs"]["read_before_design"]
        ]
        # Not warned about: the defaults name two places a CLAUDE.md can be, and a repo has one.
        docs["context"] = [doc_path(root, "context", rel) for rel in cfg["docs"]["context"]]
        # Folders and globs, given as written: none is a file to say is missing.
        docs["reviewed"] = list(cfg["docs"]["reviewed"])
        # Not the direction doc, which the first retrospective writes, nor the project, product,
        # health and insights docs, which are off while they don't exist.
        optional = ("direction", "project", "product", "health", "insights")

### Call 6

Command:
    grep -n "def test\|_resolve_trunk\|trunk_refusal\|^import\|^from\|^def \|^SDLC\|load_module\|^sdlc" tests/test_config_resolution.py | head -60
Exit: 0
Stages: 0 0
Output:
    500:def test_the_plugin_intent_keeps_the_sections_hosts_mirror():
    522:def _git(root: Path, *args: str) -> str:
    531:def _repo_on(root: Path, branch: str) -> Path:
    538:def _with_origin(tmp_path: Path, branch: str) -> Path:
    545:def test_the_base_is_main_when_there_is_one(tmp_path: Path, capsys):
    555:def test_with_no_main_the_base_is_the_branch_origin_head_names(tmp_path: Path, capsys):
    565:def test_with_no_main_and_no_origin_the_base_is_unset(tmp_path: Path, capsys):
    569:    assert "no base branch" in sdlc.trunk_refusal(root, None)
    573:def test_status_reports_a_missing_base_and_vet_doesnt(tmp_path: Path, capsys, monkeypatch):
    589:def test_the_configured_base_wins_over_one_detected(tmp_path: Path, capsys):
    596:    assert sdlc.trunk_refusal(root, "trunk") is None
    597:    assert "'gone' doesn't exist here" in sdlc.trunk_refusal(root, "gone")
    600:def test_a_base_that_isnt_a_string_is_a_warning(tmp_path: Path, capsys):
    609:def test_a_process_doc_is_answers_read_after_the_guide(tmp_path: Path, capsys):
    622:def test_git_attribution_is_unset_until_the_host_answers(tmp_path: Path, capsys, line, want):
    629:def test_git_attribution_must_be_true_or_false(tmp_path: Path, capsys):
    646:def test_git_push_defaults_to_both_steps_only_with_github(tmp_path: Path, config, want):
    653:def test_git_push_names_only_close_and_release(tmp_path: Path):
    663:def test_a_hosts_cases_table_is_read_with_no_warning(tmp_path: Path, capsys):
    682:def test_a_half_set_cases_table_warns_and_is_unset(tmp_path: Path, table):

### Call 7

Command:
    sed -n 15,36p tests/test_config_resolution.py; sed -n 520,608p tests/test_config_resolution.py
Exit: 0
Output:
    def test_the_configured_base_wins_over_one_detected(tmp_path: Path, capsys):
        root = _repo_on(tmp_path, "main")
        _git(root, "branch", "trunk")
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "config.toml").write_text('[git]\nbase = "trunk"\n', encoding="utf-8")
        _, out = _config(root, capsys)
        assert out["git"] == {"base": "trunk", "base_source": "config", "attribution": None, **GIT_REST}
        assert sdlc.trunk_refusal(root, "trunk") is None
        assert "'gone' doesn't exist here" in sdlc.trunk_refusal(root, "gone")


    def test_a_base_that_isnt_a_string_is_a_warning(tmp_path: Path, capsys):
        root = _repo_on(tmp_path, "main")
        (root / ".sdlc").mkdir(exist_ok=True)
        (root / ".sdlc" / "config.toml").write_text("[git]\nbase = 1\n", encoding="utf-8")
        _, out = _config(root, capsys)
        assert "git.base must be a string" in out["warnings"]
        assert out["git"]["base"] == "main"

### Call 8

Command:
    cd /tmp && rm -rf t618 && mkdir t618 && cd t618 && git init -q -b main && git -c user.name=t -c user.email=t@t commit -q --allow-empty -m init && mkdir .sdlc && printf '[git]\nbase = "--output=/tmp/t618/pwned"\n' > .sdlc/config.toml && for c in status "vet --strict" config "release --plan" retro; do uv run --quiet --script <path-to-clone>/.claude/worktrees/618-no-base-read-as-an-option/scripts/sdlc.py $c >/dev/null 2>&1; echo "$c $? $(ls pwned 2>/dev/null)"; rm -f pwned; done
Exit: 0
Output:
    status 0 pwned
    vet --strict 2
    config 0
    release --plan 2
    retro 0 pwned
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/618-no-base-read-as-an-option

### Call 9

Command:
    grep -n "def _spike_state\|def _spike_names\|def _spike_begin\|def _spike_drop_branch\|_spike_state(" plugins/factory/scripts/factory.py
Exit: 0
Output:
    14589:def _spike_names(seed: str) -> tuple[str, str]:
    14601:def _spike_state(main: Path, seed: str) -> dict | None:
    14686:def _spike_begin(root: Path, main: Path, seed: str) -> int:
    14691:    state = _spike_state(main, seed) if not out["refusals"] else None
    14737:    state, tree = _spike_state(main, seed), _spike_listed(main, seed)
    14788:    state, tree = _spike_state(main, seed), _spike_listed(main, seed)
    14910:def _spike_drop_branch(main: Path, seed: str, state: dict) -> list[str]:
    14940:    state = _spike_state(main, seed)
    15044:    state = _spike_state(main, seed)

### Call 10

Command:
    sed -n 14585,14625p plugins/factory/scripts/factory.py; sed -n 14686,14800p plugins/factory/scripts/factory.py; sed -n 14905,14960p plugins/factory/scripts/factory.py; sed -n 15040,15050p plugins/factory/scripts/factory.py
Exit: 0
Output:
            digest = hashlib.sha256(raw.read_bytes() if raw.is_file() else b"").hexdigest()
            if not shown.is_file() or shown.read_text(encoding="utf-8").strip() != digest:
                why = (f"{raw.relative_to(main).as_posix()} isn't what the question showed: ask "
                       f"again with spike {seed} --question")  # fmt: skip
                return emit({**out, "refusals": [why]}, 1)
            state = _spike_answer(main, seed, state, discard)
        ending = state["ending"]
        out["answer"] = ending["answer"]
        if ending["answer"] != ("discard" if discard else "keep"):
        if mode == "question":
            return _spike_question(main, seed)
        if mode == "end":
            return _spike_end(root, main, seed, discard)
        state = _spike_state(main, seed)
        out = {"seed": seed, "state": "none", "refusals": []}
        if state is not None:
            ending = state.get("ending") or {}
            worktree, branch = _spike_names(seed)
            out.update(
                state="ending" if ending else "open", worktree=(main / worktree).as_posix(),

### Call 11

Command:
    grep -n "^def \|^    def \|R17\|state.json\|SPIKE_STATE" tests/test_factory_spike.py | head -80
Exit: 0
Stages: 0 0
Output:
    514:def test_spike_end_keeps_a_branch_with_a_commit(tmp_path, capsys) -> None:
    528:    assert (_folder(root) / "state.json").is_file()
    539:def test_spike_end_on_a_seed_no_longer_open(tmp_path, capsys) -> None:
    549:    assert not (_folder(root) / "state.json").exists()
    553:def test_a_spike_row_holds_only_names_and_numbers(tmp_path, capsys, monkeypatch) -> None:
    569:    def sdlc_figures(args, cwd, **kw):
    589:def _no_path(why: str, tmp_path: Path) -> None:
    605:def test_a_spike_row_why_is_fixed_words_and_the_exit(tmp_path, capsys, monkeypatch, said) -> None:
    615:    def sdlc_failing(args, cwd, **kw):
    629:def test_the_spike_writes_only_its_findings_unasked() -> None:
    645:def test_the_spike_starts_no_session() -> None:
    657:def test_spike_runs_only_git_and_sdlc(tmp_path, capsys, monkeypatch) -> None:
    664:    def run(argv, *args, **kwargs):
    690:def test_spike_runs_through_the_cli(tmp_path) -> None:
    700:def test_spike_marks_reads_a_spikes_own_section() -> None:
    714:# ---------------------------------------------------------------- 602 R17: names from the id
    718:def test_a_spike_names_its_branch_and_worktree_from_its_id(tmp_path, capsys) -> None:
    719:    """602 R17 (nit 2026-12-26-21): every reader builds the spike's branch and worktree from its
    720:    id, never from `state.json`: with the state naming another branch and worktree, both real,
    726:    path = _folder(root) / "state.json"

### Call 12

Command:
    sed -n 1,140p tests/test_factory_spike.py; sed -n 420,540p tests/test_factory_spike.py; sed -n 710,800p tests/test_factory_spike.py
Exit: 0
Output:
        the state, the brief and the question's preview name the spike's own, and `--end` removes
        the spike's own and deletes neither of the others."""
        root, _ = _begun(tmp_path, capsys)
        other_tree = root / ".claude" / "worktrees" / "elsewhere"
        _git(root, "worktree", "add", "-q", "-b", "other-branch", str(other_tree))
        path = _folder(root) / "state.json"
        state = json.loads(path.read_text(encoding="utf-8"))
        state.update(worktree=".claude/worktrees/elsewhere", branch="other-branch")
        path.write_text(json.dumps(state), encoding="utf-8")
        code, out = _spike(capsys, root)
        assert (out["worktree"], out["branch"]) == (_tree(root).as_posix(), BRANCH), out
        code, out = _spike(capsys, root, "begin")
        assert code == 0 and (out["worktree"], out["branch"]) == (_tree(root).as_posix(), BRANCH), out
        asked = _asked(capsys, root)
        removes = f"Removes: .claude/worktrees/spike-{IDEA} and branch {BRANCH}"
        assert removes in asked["preview"].splitlines(), asked["preview"]
        code, out = _run(capsys, factory.cmd_spike, other_tree, IDEA, "end", False)
        assert code == 0 and out["refusals"] == [], out
        _cleaned(root)
        assert other_tree.is_dir() and _git(root, "branch", "--list", "other-branch"), "kept"

### Call 13

Command:
    grep -rn "state.json\|SPIKE_STATE\|\[\"base\"\]\|\['base'\]" plugins/factory/scripts/*.py scripts/*.py | grep -i spike | head; grep -n "^import re\|^HEX\|fullmatch(r\"\[0-9a-f\]" plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:13619:        for i in ids if (spike_folder(main, i) / SPIKE_STATE).is_file()
    plugins/factory/scripts/factory.py:14504:# `run_records.SPIKES/<id>/` of the main checkout, which ignores itself: `state.json`, the session's
    plugins/factory/scripts/factory.py:14508:SPIKE_STATE = "state.json"
    plugins/factory/scripts/factory.py:14602:    """The spike's `state.json`, or None with none (or none that reads as an object)."""
    plugins/factory/scripts/factory.py:14604:        data = json.loads((spike_folder(main, seed) / SPIKE_STATE).read_text(encoding="utf-8"))
    plugins/factory/scripts/factory.py:14611:    _write_atomic(spike_folder(main, seed) / SPIKE_STATE, json.dumps(state, indent=2) + "\n")
    plugins/factory/scripts/factory.py:14779:    note = SPIKE_NOTE.format(day=day, short=state["base"][:7])
    plugins/factory/scripts/factory.py:14926:    for name in (SPIKE_FINDINGS, SPIKE_SHOWN, SPIKE_STATE):
    plugins/factory/scripts/factory.py:15008:        if folder.is_dir() and not (folder / SPIKE_STATE).is_file():
    130:import re

### Call 14

Command:
    grep -n "^def _git(" -A22 scripts/sdlc.py; grep -n "def cmd_status" scripts/sdlc.py; grep -n '"dir"\].*detail\|p\["dir"\]' scripts/sdlc.py | head -5
Exit: 0
Stages: 1 0
Output:
    1241-    as one, and any `write` empties the memo before it runs; with none open, git runs every
    1242-    time, and on any thread but the main one nothing is served from it or kept in it."""
    1243-    memo = _GIT_MEMO if _main_thread() else None
    1244-    cls = _git_class(args) if _GIT_MEMO is not None else "pass"
    1245-    key = (str(root), args)
    1246-    if cls == "keep" and memo is not None and key in memo:
    1247-        return memo[key]
    1248-    if cls == "write" and _GIT_MEMO is not None:
    1249-        _GIT_MEMO.clear()
    1250-    try:
    1251-        out = subprocess.run(
    1252-            ["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", check=True,
    1253-            env=git_env(),
    1254-        )  # fmt: skip
    1255-        answer = out.stdout.strip()
    1256-    except (subprocess.CalledProcessError, FileNotFoundError):
    1257-        answer = None
    1258-    if cls == "keep" and memo is not None:
    1259-        memo[key] = answer
    1260-    return answer

### Call 15

Command:
    grep -n "def _git_class" -A30 scripts/sdlc.py; grep -n "GIT_KEEP\|GIT_READS\|_KEEP_COMMANDS" scripts/sdlc.py | head
Exit: 0
Stages: 1 0
Output:
    1175-            return "write"
    1176-        args = args[2:]
    1177-    if not args:
    1178-        return "write"
    1179-    verb, rest = args[0], args[1:]
    1180-    if verb in ("show", "rev-parse", "cat-file") and any(a.startswith(":") for a in rest):
    1181-        return "pass"  # `:<path>` and `:<n>:<path>` name the index's entry
    1182-    if verb in _GIT_KEPT:
    1183-        return "keep"
    1184-    if verb in _GIT_PASSED:
    1185-        return "pass"
    1186-    if verb == "diff":
    1187-        named = rest[: rest.index("--")] if "--" in rest else rest
    1188-        revisions = [a for a in named if not a.startswith("-")]
    1189-        two = len(revisions) == 2 and not any(".." in r for r in revisions)
    1190-        return "keep" if two and "--cached" not in named else "pass"
    1191-    if (verb, *rest) in (("branch", "--show-current"), ("worktree", "list", "--porcelain")):
    1192-        return "keep"
    1193-    if verb == "tag":
    1194-        return "keep" if _tag_lists(rest) else "write"

### Call 16

Command:
    grep -n "^_GIT_KEPT\|^_GIT_PASSED" -A6 scripts/sdlc.py plugins/factory/scripts/factory.py; grep -n "_git_class\|_GIT_KEPT" tests/test_factory_eval.py | head
Exit: 0
Stages: 0 0
Output:
    scripts/sdlc.py-1117-# What a `tag` that only lists may carry, and the flags a kept `grep` may: copies of
    scripts/sdlc.py-1118-# `factory.py`'s (438).
    scripts/sdlc.py-1119-_TAG_LISTING = frozenset({"--list", "-l", "--contains", "--merged", "--no-merged", "--points-at"})
    scripts/sdlc.py-1120-_TAG_VALUED = frozenset({"--contains", "--merged", "--no-merged", "--points-at"})
    scripts/sdlc.py-1121-_TAG_SHAPING = ("--sort=", "--format=")
    scripts/sdlc.py-1122-_GREP_FLAGS = frozenset({"-I", "-c", "--count", "-l", "--name-only", "-n", "-h", "-H", "-i", "-w",
    plugins/factory/scripts/factory.py:638:_GIT_KEPT = frozenset(
    plugins/factory/scripts/factory.py-639-    {"rev-parse", "show", "log", "merge-base", "rev-list", "cat-file", "ls-tree", "for-each-ref"}
    plugins/factory/scripts/factory.py-640-)
    plugins/factory/scripts/factory.py:641:_GIT_PASSED = frozenset({"status", "ls-files", "check-ignore"})
    plugins/factory/scripts/factory.py-642-# What a `tag` that only lists may carry (438): the flags that put it in list mode, those of them
    plugins/factory/scripts/factory.py-643-# that take a commit (as the next argument or after `=`), and those it reads beside them.
    plugins/factory/scripts/factory.py-644-_TAG_LISTING = frozenset({"--list", "-l", "--contains", "--merged", "--no-merged", "--points-at"})
    plugins/factory/scripts/factory.py-645-_TAG_VALUED = frozenset({"--contains", "--merged", "--no-merged", "--points-at"})
    plugins/factory/scripts/factory.py-646-_TAG_SHAPING = ("--sort=", "--format=")
    plugins/factory/scripts/factory.py-647-# The flags a kept `grep` may carry, none taking a value but `-e`'s pattern (438); another flag
    206:def test_git_class_of_each_ref_read(args: tuple[str, ...], cls: str) -> None:
    209:    assert factory._git_class(args) == cls
    247:def test_core_s_git_class_is_the_factory_s(args: tuple[str, ...]) -> None:
    249:    assert sdlc._git_class(args) == factory._git_class(args)

### Call 17

Command:
    uv run --group dev pytest -q tests/test_config_resolution.py -k "misread or checked_once" 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            def counted(where, *args):
                calls.append(args)
                return real(where, *args)

            monkeypatch.setattr(sdlc, "_git", counted)
    >       monkeypatch.setattr(sdlc, "_BASE_NAMES", {})
    E       AttributeError: <module 'sdlc_config_under_test' from '<path-to-clone>/.claude/worktrees/618-no-base-read-as-an-option/scripts/sdlc.py'> has no attribute '_BASE_NAMES'

    tests/test_config_resolution.py:645: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_config_resolution.py::test_a_base_git_would_misread_is_refused[--output=OUT-begins with '-']
    FAILED tests/test_config_resolution.py::test_a_base_git_would_misread_is_refused[bad..name-isn't a branch name git accepts]
    FAILED tests/test_config_resolution.py::test_a_base_git_would_misread_is_refused[@{-1}-isn't a branch name git accepts]
    FAILED tests/test_config_resolution.py::test_a_base_name_is_checked_once - At...
    4 failed, 53 deselected in 0.47s

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    old = '''    cached per checkout, since `load_config` runs many times in one command; `unset` never is, as
        the branch can still be made."""
        if given:
            return given, "config"
    '''
    new = '''    cached per checkout, since `load_config` runs many times in one command; `unset` never is, as
        the branch can still be made. A `git.base` git would read as an option, or that isn't a branch
        name, is (None, `refused: <why>`), never the one detected, so a typo never quietly becomes
        `main` (618)."""
        if given:
            if why := _base_name_refusal(given):
                return None, f"{BASE_REFUSED}{why}"
            return given, "config"
    '''
    assert old in s
    s = s.replace(old, new)
    old = '''_TRUNKS: dict[Path, str] = {}
    '''
    new = '''_TRUNKS: dict[Path, str] = {}

    BASE_REFUSED = "refused: "


    def _base_name_refusal(name: str) -> str | None:
        """Why git can't be handed `name` as the base branch, or None: a leading `-` makes it an
        option to every git call that takes the base positionally, and `check-ref-format --branch`
        must give the name back unchanged (it expands `@{-1}`). Asked once per name: the answer
        doesn't depend on the repo."""
        if name not in _BASE_NAMES:
            if name.startswith("-"):
                _BASE_NAMES[name] = f"{name!r} begins with '-', which git would read as an option"
            elif _git(Path.cwd(), "check-ref-format", "--branch", name) != name:
                _BASE_NAMES[name] = f"{name!r} isn't a branch name git accepts (check-ref-format)"
            else:
                _BASE_NAMES[name] = None
        return _BASE_NAMES[name]


    _BASE_NAMES: dict[str, str | None] = {}
    '''
    assert old in s
    s = s.replace(old, new)
    old = '''    if not trunk:
            return f"no base branch: there is no main and origin/HEAD names none; set {TRUNK_KEY}"
    '''
    new = '''    if not trunk and source.startswith(BASE_REFUSED):
            return f"git.base {source.removeprefix(BASE_REFUSED)}; set {TRUNK_KEY} to a branch's name"
        if not trunk:
            return f"no base branch: there is no main and origin/HEAD names none; set {TRUNK_KEY}"
    '''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 19

Command:
    grep -n "_base_name_refusal\|Path.cwd(), \"check-ref" scripts/sdlc.py
Exit: 0
Output:
    835:        if why := _base_name_refusal(given):
    858:def _base_name_refusal(name: str) -> str | None:
    866:        elif _git(Path.cwd(), "check-ref-format", "--branch", name) != name:

### Call 20

Command:
    grep -n "trunk_refusal(home, None)\|trunk_refusal(home, trunk))\|trunk_refusal(home, trunk)\]\|trunk_refusal(home, trunk) or\|trunk_refusal(main, trunk)$\|refusal := trunk_refusal(home, trunk)" scripts/*.py; sed -n 5480,5490p scripts/closing.py | grep -n "trunk\|cfg"
Exit: 0
Stages: 0 0
Output:
    scripts/closing.py:5497:    based = sdlc.trunk_refusal(main, trunk)
    scripts/retro.py:5683:    problems: list[str] = [] if trunk else [sdlc.trunk_refusal(home, trunk)]
    scripts/retro.py:7875:    gone = None if changes else sdlc.trunk_refusal(home, trunk) or "no change has closed here yet"
    scripts/sdlc.py:1056:        warnings.append(f"git.base: {trunk_refusal(home, None)}")
    scripts/sdlc.py:6149:    if refusal := trunk_refusal(home, trunk):
    scripts/sdlc.py:10417:            out["problems"].append(trunk_refusal(home, trunk))
    scripts/sdlc.py:10426:    shared = ([trunk_refusal(home, trunk)] if not trunk else []) + unit_problems(cfg)
    scripts/sdlc.py:17582:        a["problems"].append({"dir": "git.base", "detail": trunk_refusal(home, None)})
    7:    cfg, _, _ = sdlc.load_config(main)
    8:    trunk, remote, target = cfg["git"]["base"], cfg["release"]["remote"], cfg["archive"]["target"]
    9:    found = sdlc.tracker(main, cfg)

### Call 21

Command:
    sed -n 1053,1057p scripts/sdlc.py; sed -n 6144,6150p scripts/sdlc.py; sed -n 10395,10400p scripts/sdlc.py; sed -n 17572,17583p scripts/sdlc.py; sed -n 7860,7876p scripts/retro.py | grep -n "cfg"
Exit: 0
Stages: 0 0
Output:
            "tag": None,
            "since": None,
            "changes": [],
            "open": [],
            "problems": [],
            "missing": None,
        a["factory"] = factory_enabled(home)[0]
        a["train"] = train_of(home)
        a["on_remote"] = remote_changes(home, load_config(home)[0])
        # Unconfigured, status shows only a count, so the intents behind it aren't read.
        cfg = load_config(home)[0]
        a["trunk"] = cfg["git"]["base"]
        # A problem here, not in `analyze()`: every change refuses to start without a base branch,
        # but `vet --strict` refuses on any problem, and a repo whose `main` has no commit yet has
        # none to name.
        if not a["trunk"]:
            a["problems"].append({"dir": "git.base", "detail": trunk_refusal(home, None)})
        # And a red CI on its tip, read through the tracker at most once in `CI_EVERY`.
    9:    home: Path, cfg: dict, changes: list[dict], pipe: dict
    15:    trunk = cfg["git"]["base"]

### Call 22

Command:
    sed -n 10385,10432p scripts/sdlc.py
Exit: 0
Output:
        reg = deprecations(home, cfg)
        units = named_units(cfg)
        if not units:
            head = _unit_head(home, cfg, release_units(cfg)[0])
            out.update(head)
            if not trunk:
                out["problems"].append(trunk_refusal(home, trunk))
            out["changes"] = _landed(home, out["since"], trunk, read)
            for rec in out["changes"]:
                out["problems"] += rec.pop("problems")
            out["open"] = open_ids
            out["problems"] += reg["problems"]
            _unit_plan(out, out["changes"], rel, reg["shims"])
            return out

        shared = ([trunk_refusal(home, trunk)] if not trunk else []) + unit_problems(cfg)
        shared += reg["problems"]
        heads = [_unit_head(home, cfg, u) | {"name": u["name"], "paths": u["paths"]} for u in units]
        sinces = [h["since"] for h in heads]
        # One walk, from the oldest boundary: the tag every other unit's tag follows. A unit with no

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py"); s = p.read_text()
    for old, new in [
     ('            out["problems"].append(trunk_refusal(home, trunk))\n',
      '            out["problems"].append(trunk_refusal(home, trunk, cfg["git"]["base_source"]))\n'),
     ('    shared = ([trunk_refusal(home, trunk)] if not trunk else []) + unit_problems(cfg)\n',
      '    based = [trunk_refusal(home, trunk, cfg["git"]["base_source"])] if not trunk else []\n    shared = based + unit_problems(cfg)\n'),
    ]:
        assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    p = Path("scripts/retro.py"); s = p.read_text()
    for old, new in [
     ('    problems: list[str] = [] if trunk else [sdlc.trunk_refusal(home, trunk)]\n',
      '    problems: list[str] = [] if trunk else [sdlc.trunk_refusal(home, trunk, cfg["git"]["base_source"])]\n'),
     ('    gone = None if changes else sdlc.trunk_refusal(home, trunk) or "no change has closed here yet"\n',
      '    based = sdlc.trunk_refusal(home, trunk, cfg["git"]["base_source"])\n    gone = None if changes else based or "no change has closed here yet"\n'),
    ]:
        assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s)
    p = Path("scripts/closing.py"); s = p.read_text()
    old = '    based = sdlc.trunk_refusal(main, trunk)\n'
    assert s.count(old) == 1
    s = s.replace(old, '    based = sdlc.trunk_refusal(main, trunk, cfg["git"]["base_source"])\n')
    p.write_text(s)
    EOF
    uv run --group dev ruff format scripts/retro.py scripts/sdlc.py scripts/closing.py && uv run --group dev pytest -q tests/test_config_resolution.py 2>&1 | tail -8
Exit: 0
Stages: 0 0
Output:
    1 file reformatted, 2 files left unchanged
    .........................................................                [100%]
    57 passed in 12.74s
    [This command modified 3 files you've previously read: scripts/closing.py, scripts/sdlc.py, scripts/retro.py. Call Read before editing.]

### Call 24

Command:
    git diff --stat && git diff scripts/retro.py scripts/closing.py
Exit: 0
Output:
         trunk = cfg["git"]["base"]
         f = report_figures(home, cfg, today, surface=True)
         since, changes, dropped, bases = f["since"], f["changes"], f["dropped"], f["bases"]
    -    problems: list[str] = [] if trunk else [sdlc.trunk_refusal(home, trunk)]
    +    problems: list[str] = (
    +        [] if trunk else [sdlc.trunk_refusal(home, trunk, cfg["git"]["base_source"])]
    +    )
         kind = _kind(cfg)
         for rec in changes:
             problems += rec.pop("problems")
    @@ -7872,7 +7874,8 @@ def _tune_figures(
         out again, but the hand gate's, read from each change's own record. A figure of the history's
         is unmeasured with the one reason when there is no base branch or no closed change."""
         trunk = cfg["git"]["base"]
    -    gone = None if changes else sdlc.trunk_refusal(home, trunk) or "no change has closed here yet"
    +    based = sdlc.trunk_refusal(home, trunk, cfg["git"]["base_source"])
    +    gone = None if changes else based or "no change has closed here yet"

         def row(figure: str, value: object, n: int | None, of: str, why: str) -> dict:
             return _tune_row(figure, value, n, of, gone or why)

### Call 25

Command:
    cat >> tests/test_factory_spike.py <<'EOF'


    # ---------------------------------------------------------------- 618: a base git can't misread


    def _based(root: Path, base: str) -> None:
        path = _folder(root) / "state.json"
        state = json.loads(path.read_text(encoding="utf-8"))
        path.write_text(json.dumps({**state, "base": base}), encoding="utf-8")


    @needs_uv
    def test_a_spike_state_whose_base_isnt_an_object_id_reads_as_none(tmp_path, capsys) -> None:
        """618 (2026-12-26-49): a `base` that isn't a full hex object id is no state, so no git call
        is handed it; the id `--begin` wrote reads as it did."""
        root, _ = _begun(tmp_path, capsys)
        tip = _git(root, "rev-parse", "main")
        assert factory._spike_state(root, IDEA)["base"] == tip
        for base in ("--output=x", tip[:7], tip.upper(), f"{tip}\n", "main", ""):
            _based(root, base)
            assert factory._spike_state(root, IDEA) is None, base


    @needs_uv
    def test_a_spike_resumes_on_its_tip_not_an_edited_base(tmp_path, capsys) -> None:
        """618: with its checkout gone and `base` edited to an option, `--begin` starts afresh on the
        base branch's tip and never hands git the option."""
        root, _ = _begun(tmp_path, capsys)
        _git(root, "worktree", "remove", "--force", str(_tree(root)))
        _git(root, "branch", "-D", BRANCH)
        written = tmp_path / "written"
        _based(root, f"--output={written.as_posix()}")
        code, out = _spike(capsys, root, "begin")
        assert code == 0 and out["refusals"] == [], out
        assert _git(_tree(root), "rev-parse", "HEAD") == _git(root, "rev-parse", "main")
        state = json.loads((_folder(root) / "state.json").read_text(encoding="utf-8"))
        assert state["base"] == _git(root, "rev-parse", "main")
        assert not written.exists()


    @needs_uv
    def test_a_spike_end_never_hands_git_an_edited_base(tmp_path, capsys) -> None:
        """618: a branch holding a commit makes `--end` list it with `git log <base>..<branch>`; with
        `base` edited to `--output=<path>` the end is refused and that file is never written."""
        root, _ = _begun(tmp_path, capsys)
        tree = _tree(root)
        (tree / "kept.txt").write_text("a commit\n", encoding="utf-8")
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "-m", "a commit")
        _asked(capsys, root)
        written = tmp_path / "written"
        # git appends `..<branch>` to the option's value, so the file it would write is under here.
        (tmp_path / f"written..{BRANCH.split('/')[0]}").mkdir()
        _based(root, f"--output={written.as_posix()}")
        code, out = _spike(capsys, root, "end")
        assert code == 1 and out["refusals"], out
        assert not (tmp_path / f"written..{BRANCH}").exists()
        assert _git(root, "rev-parse", "--verify", "-q", BRANCH)
    EOF
    uv run --group dev pytest -q tests/test_factory_spike.py -k "618 or object_id or edited_base" 2>&1 | tail -8
Exit: 0
Stages: 1 0
Output:
    E       assert (1 == 1 and [])

    tests/test_factory_spike.py:796: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_spike.py::test_a_spike_state_whose_base_isnt_an_object_id_reads_as_none
    FAILED tests/test_factory_spike.py::test_a_spike_resumes_on_its_tip_not_an_edited_base
    FAILED tests/test_factory_spike.py::test_a_spike_end_never_hands_git_an_edited_base
    3 failed, 42 deselected in 1.67s

### Call 26

Command:
    uv run --group dev pytest -q tests/test_factory_spike.py -k "object_id or edited_base" 2>&1 | grep -E "^E |FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: --output=x
    E           assert {'seed': '2026-12-04-34', 'worktree': '.claude/worktrees/spike-2026-12-04-34', 'branch': 'sdlc-spike/2026-12-04-34', 'base': '--output=x', ...} is None
    E            +  where {'seed': '2026-12-04-34', 'worktree': '.claude/worktrees/spike-2026-12-04-34', 'branch': 'sdlc-spike/2026-12-04-34', 'base': '--output=x', ...} = <function _spike_state at 0x10741f560>(PosixPath('/private/var/folders/7
    E            +    where <function _spike_state at 0x10741f560> = factory._spike_state
    E       AssertionError: {'seed': '2026-12-04-34', 'refusals': ['git worktree add refused /private/var/folders/77/7hp7dyv131s3j_278136t8cr0000g...519/test_a_spike_resumes_on_its_ti0/host/.claude/worktrees/spike-2026-12-04-34: remove what sta
    E       assert (1 == 0)
    E       AssertionError: assert not True
    E        +  where True = exists()
    E        +    where exists = (PosixPath('<tmp>/pytest-of-<user>/pytest-1519/test_a_spike_end_never_hands_g0') / 'written..sdlc-spike/2026-12-04-34').exists
    FAILED tests/test_factory_spike.py::test_a_spike_state_whose_base_isnt_an_object_id_reads_as_none
    FAILED tests/test_factory_spike.py::test_a_spike_resumes_on_its_tip_not_an_edited_base
    FAILED tests/test_factory_spike.py::test_a_spike_end_never_hands_git_an_edited_base
    3 failed, 42 deselected in 1.68s

### Call 27

Command:
    uv run --group dev pytest -q tests/test_factory_spike.py -n 4 2>&1 | tail -4
Exit: 0
Stages: 0 0
Output:
    bringing up nodes...

    .............................................                            [100%]
    45 passed in 6.37s

### Call 28

Command:
    uv run --group dev pytest -q tests/test_config_resolution.py -k "misread" 2>&1 | grep -E "^E  |passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: git.base '--output=<tmp>/pytest-of-<user>/pytest-1522/test_a_base_git_would_misread_0/written' isn't a branch name git accepts (check-ref-format); set [git] base
    E       assert (True and "begins with '-'" in "git.base '--output=<tmp>/pytest-of-<user>/pytest-1522/test_a_ba..._0/written' isn't a branch name git accepts (check-ref-format); set [git]
    E        +  where True = <built-in method startswith of str object at 0x10ace09b0>("git.base '--output=<tmp>/pytest-of-<user>/pytest-1522/test_a_base_git_would_misread_0/written'")
    E        +    where <built-in method startswith of str object at 0x10ace09b0> = "git.base '--output=<tmp>/pytest-of-<user>/pytest-1522/test_a_ba..._0/written' isn't a branch name git acc
    1 failed, 2 passed, 54 deselected in 0.40s

### Call 29

Command:
    uv run --group dev pytest -q tests/test_config_resolution.py -k "misread" 2>&1 | grep -E "^E   *assert|FAILED|passed|failed" | head -6
Exit: 0
Stages: 0 0 0
Output:
    3 passed, 54 deselected in 0.54s

### Call 30

Command:
    uv run --group dev pytest -q tests/test_config_resolution.py -k "misread" 2>&1 | grep -E "^E   *assert|FAILED|passed|failed" | head -6
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_config_resolution.py::test_a_base_git_would_misread_is_refused[@{-1}-isn't a branch name git accepts]
    1 failed, 2 passed, 54 deselected in 0.29s

### Call 31

Command:
    uv run --group dev pytest -q tests/test_config_resolution.py -k "misread" 2>&1 | grep -E "^E  " | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert '@{-1}' is None

### Call 32

Command:
    uv run --group dev pytest -q tests/test_config_resolution.py -k "misread or checked_once" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [('check-ref-...ch', 'trunk')] == [('check-ref-...ch', 'trunk')]
    E
    E         Left contains 2 more items, first extra item: ('check-ref-format', '--branch', 'trunk')
    E         Use -v to get more diff

### Call 33

Command:
    uv run --group dev pytest -q tests/test_factory_spike.py -k "object_id or edited_base" 2>&1 | grep -E "^E   *(assert|Assert)|FAILED|passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E           AssertionError: --output=x
    E           assert {'seed': '2026-12-04-34', 'worktree': '.claude/worktrees/spike-2026-12-04-34', 'branch': 'sdlc-spike/2026-12-04-34', 'base': '--output=x', ...} is None
    E       AssertionError: {'seed': '2026-12-04-34', 'refusals': ['git worktree add refused /private/var/folders/77/7hp7dyv131s3j_278136t8cr0000g...527/test_a_spike_resumes_on_its_ti0/host/.claude/worktrees/spike-2026-12-04-34: remove what sta
    E       assert (1 == 0)
    E       AssertionError: assert not True
    FAILED tests/test_factory_spike.py::test_a_spike_state_whose_base_isnt_an_object_id_reads_as_none
    FAILED tests/test_factory_spike.py::test_a_spike_resumes_on_its_tip_not_an_edited_base
    FAILED tests/test_factory_spike.py::test_a_spike_end_never_hands_git_an_edited_base

### Call 34

Command:
    uv run --group dev pytest -q -n 4 tests/test_config_resolution.py tests/test_factory_spike.py 2>&1 | tail -2; git grep -n "git.base\b\|\[git\] base" -- docs/REFERENCE.md README.md | head -20
Exit: 0
Stages: 0 0
Output:
    ..............................                                           [100%]
    102 passed in 7.22s
    README.md:99:`origin/HEAD` names) and writes it as `[git] base` when it isn't `main`; wherever these docs
    docs/REFERENCE.md:313:### The base branch: `[git] base`
    docs/REFERENCE.md:320:`git.base` set is the base branch. Unset, it is worked out, in this order:
    docs/REFERENCE.md:329:call. `config` prints the answer as `git.base`, with `git.base_source` saying which way it came:
    docs/REFERENCE.md:2221:remote-tracking ref (`<release.remote>/<git.base>`) names, is read through the tracker: one
    docs/REFERENCE.md:2735:(`load_config()` included, so `git.base` and `git.push` are read by every command that loads the

### Call 35

Command:
    sed -n 313,340p docs/REFERENCE.md; sed -n 410,420p scripts/sdlc.py; git grep -n "base_source" -- docs README.md plugins/factory/README.md skills | head
Exit: 0
Stages: 0 0
Output:
    the agent (the harness's `Co-Authored-By:` line and "Generated with" footer; the commits
    `sdlc.py` makes carry only `Sdlc-*` trailers either way). It has no default:

    - **Unset:** nothing is written, and `/sdlc:setup` asks, on a first setup or a later one, proposing
      no answer. `readiness` reports `attribution: missing`, not chosen.
    - **`false`:** setup merges `"attribution": {"commit": "", "pr": "", "sessionUrl": false}` into
            # `build_when` says, a fresh-context reviewer, and the paths named in its question.
            "sensitive": [],
            # Paths a revert doesn't undo (data, a published artifact, what setup copies into hosts),
            # for which ship's commit says how to recover. Both: `dir/` prefixes or fnmatch globs.
            "irreversible": [],
        },
        # The branch every change starts from and lands on, which release tags and publish pushes.
        # Unset, it is `main` when there is one, else the branch `origin/HEAD` names (`_resolve_trunk`).
        "git": {
            "base": None,
            # Whether a session's commits and pull requests name the agent. Unset, setup asks and
    docs/REFERENCE.md:329:call. `config` prints the answer as `git.base`, with `git.base_source` saying which way it came:
    skills/setup/drafts.md:117:- **The base branch** (`git.base`), only when `config` gives it as null (`git.base_source` is
    skills/setup/drafts.md:145:  isn't `main`: the branch Step 2 was given, or the one `config` detected (`git.base_source` is

### Call 36

Command:
    sed -n 112,150p skills/setup/drafts.md
Exit: 0
Output:
    Propose an answer for each from what Step 1 found; the human corrects rather than composes.

    ## Step 3 — Draft everything

    Each item `readiness` reported as `missing` or `warn` gets a draft. Show new files in full and every
    edit to an existing file as a diff. A doc drafted from a default keeps the `>` note under its
    title: it says what the plugin reads from the doc, which whoever edits it later needs.

    - **`.gitignore`**: a `.claude/worktrees/` line, where each change's worktree lives. Never `.sdlc/work/`:
      a change's artifacts are committed with it, and `readiness` reports an ignored `.sdlc/work/`. A
      rule `readiness` names for ignoring part of a change's folder (a bare `runs/` or `build/`) is
      the host's to narrow, to the folder it was meant for: propose that edit, never a `!` line.
    - **`.sdlc/config.toml`**: only the keys that differ from their defaults, each with a comment
      saying why. Include `[archive] target`, either way. Include `[git] base` when the base branch
      isn't `main`: the branch Step 2 was given, or the one `config` detected (`git.base_source` is
      `detected` and `git.base` isn't `main`), so a later change to `origin/HEAD` never moves it.
      Include `[git] attribution` when Step 2 asked: `true` for on, `false` for off. Include
      `[review] sensitive` and `[review] irreversible` when Step 2's answer named any, and
      `[retro] indicators` when Step 2's answer gave a command.
    - **The process doc** (`docs.process`, `.sdlc/SDLC.md` by default): start from `defaults.process`,

### Call 37

Command:
    git grep -n '"unset"' -- scripts plugins/factory/scripts | head; git grep -n "base_source\"\] ==\|base_source\") ==" -- scripts plugins skills | head
Exit: 0
Stages: 1 0
Output:
    plugins/factory/scripts/landing.py:1325:CLOSE_UNSET = "unset"
    scripts/register_github.py:1288:            severity = (entry["fields"].get("Severity") or "unset").replace(" ", "-")
    scripts/retro.py:325:        return {"state": "unset", "commands": []}
    scripts/retro.py:688:                kind, reason = "bug", str(bugs[i].get("reason") or "unset")
    scripts/retro.py:691:                reason = reasons.get(i, "unset")
    scripts/retro.py:5771:        "impacts": dict(Counter(c["impact"] or "unset" for c in changes)),
    scripts/retro.py:6098:            triaged[str(f.get("verdict") or "unset")] += 1
    scripts/retro.py:6117:            reported.setdefault(b["id"], b["severity"] or "unset")
    scripts/retro.py:6120:            reported.setdefault(f["id"], f.get("severity") or "unset")
    scripts/retro.py:6326:        counts = Counter(r if isinstance(r, str) else r.get("severity") or "unset" for r in rows)

### Call 38

Command:
    git grep -n "state.json" -- plugins/factory/README.md plugins/factory/skills/spike docs | head
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:1728:card (`yours` on `/state.json`, which `status --json` never carries), and the card and its drawer
    docs/REFERENCE.md:1910:its exact text. It writes nothing, answers only `GET` for the page, `/state.json`,
    docs/REFERENCE.md:1914:board's `/state.json` names its repo by a hash of the main checkout's path, never the path);
    plugins/factory/README.md:1512:  state.json                    the spike: its seed, worktree, branch, base commit and started,

### Call 39

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 618 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
    remote-gate-time 2.862 tests/test_metrics.py
    remote-gate-time 4.310 tests/test_nits.py
    remote-gate-time 34.188 tests/test_proposal_lifecycle.py
    remote-gate-time 3.868 tests/test_push.py
    remote-gate-time 28.814 tests/test_register_move.py
    remote-gate-time 15.222 tests/test_round_gate.py
    remote-gate-time 23.489 tests/test_sdlc.py
    remote-gate-time 5.487 tests/test_setup_lifecycle.py
    remote-gate-time 0.848 tests/test_short_questions.py
    remote-gate-time 2.900 tests/test_stalled.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_land.py::test_every_module_cache_is_reset_or_named - AssertionError: reset it in in_process.RESET, or name why not in EXEMPT
    Remote gate red (red at gate (1): pytest): run 52019935824
    618-no-base-read-as-an-option: the remote gate warns: the gate mirror's Actions budget runs out in about 1.3 days, on 2026-12-28, before the month resets on 2027-01-01: raising it by $54 would carry it there

### Call 40

Command:
    grep -n "def test_every_module_cache_is_reset_or_named" -A30 tests/test_land.py | head -40; grep -rn "_TRUNKS" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    245-    # 385 R7, R9: each script's per-process constants.
    246-    seeded = [(sdlc, "_COMMON_DIRS"), (factory, "_COMMON_DIRS"), (factory, "_MAIN_CHECKOUTS")]
    247-    for module, name in seeded:
    248-        getattr(module, name)[Path("/nowhere")] = Path("/elsewhere")
    249-    # 388 R6: the base branch's `factory.toml`, kept by commit.
    250-    factory._BASE_FILES[(Path("/nowhere"), "0" * 40, "f")] = "mode = 'auto'"
    251-    seeded.append((factory, "_BASE_FILES"))
    252-    in_process.sdlc_stand_in(factory, sdlc)(["config"], ROOT)
    253-    assert sdlc._TRUNKS.get(Path("/nowhere")) is None and ("x",) not in sdlc.retro._READERS
    254-    kept = [
    255-        name
    256-        for module, name in seeded
    257-        if any(
    258-            Path("/nowhere") in (k if isinstance(k, tuple) else (k,)) for k in getattr(module, name)
    259-        )
    tests/in_process.py:51:    ("sdlc", "_TRUNKS"),
    tests/test_checkout.py:229:    sdlc._TRUNKS.clear()  # detected once a process, and this case may just have renamed it
    tests/test_land.py:243:    sdlc._TRUNKS[Path("/nowhere")] = "main"
    tests/test_land.py:253:    assert sdlc._TRUNKS.get(Path("/nowhere")) is None and ("x",) not in sdlc.retro._READERS
    tests/test_tune.py:243:    sdlc._TRUNKS.clear()

### Call 41

Command:
    sed -n 30,100p tests/in_process.py
Exit: 0
Output:
    }

    _DEPTH = [0]
    _REAL_POPEN = subprocess.Popen
    SCRIPTS = frozenset({"sdlc.py", "factory.py"})


    class InProcessRefused(AssertionError):
        """An in-process call met state a real child would never share: the test fails, naming it."""


    def inside() -> bool:
        """Whether an in-process call is under way: `git_calls()` counts none of its git calls."""
        return _DEPTH[0] > 0


    def _script_argv(args) -> bool:
        """Whether `args` starts `sdlc.py` or `factory.py`, or runs `uv` with `--script`. Git's own
        argv may name either file as a path it reads, so git is never one."""
        argv = [args] if isinstance(args, (str, bytes, os.PathLike)) else list(args)

### Call 42

Command:
    uv run --group dev pytest -q tests/test_land.py::test_every_module_cache_is_reset_or_named 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    .                                                                        [100%]
    1 passed in 1.51s

### Call 43

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 618 2>&1 | tail -6
Exit: 0
Stages: 0 0
Output:
    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    618-no-base-read-as-an-option: the remote gate warns: the gate mirror's Actions budget runs out in about 1.2 days, on 2026-12-28, before the month resets on 2027-01-01: raising it by $54 would carry it there

## Run 2

Session: 20208bf1-d2f6-4d78-aea8-ba3f66d8788f
Task: mend
Replaced: 6f0d17ce9930719a

### Call 1

Command:
    uv run --group dev pytest -q -n 4 tests/test_config_resolution.py tests/test_factory_spike.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 70%]
    ..............................                                           [100%]
    102 passed in 7.01s

### Call 2

Command:
    uv run --group dev pytest -q tests/test_land.py::test_every_module_cache_is_reset_or_named
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 1.07s

### Call 3

Command:
    git grep -n "git.base\b\|\[git\] base" -- docs/REFERENCE.md README.md
Exit: 0
Output:
    README.md:99:`origin/HEAD` names) and writes it as `[git] base` when it isn't `main`; wherever these docs
    docs/REFERENCE.md:313:### The base branch: `[git] base`
    docs/REFERENCE.md:320:`git.base` set is the base branch. Unset, it is worked out, in this order:
    docs/REFERENCE.md:329:call. `config` prints the answer as `git.base`, with `git.base_source` saying which way it came:
    docs/REFERENCE.md:2224:remote-tracking ref (`<release.remote>/<git.base>`) names, is read through the tracker: one
    docs/REFERENCE.md:2738:(`load_config()` included, so `git.base` and `git.push` are read by every command that loads the

### Call 4

Command:
    git grep -n "state.json" -- plugins/factory/README.md plugins/factory/skills/spike docs
Exit: 0
Output:
    docs/REFERENCE.md:1728:card (`yours` on `/state.json`, which `status --json` never carries), and the card and its drawer
    docs/REFERENCE.md:1910:its exact text. It writes nothing, answers only `GET` for the page, `/state.json`,
    docs/REFERENCE.md:1914:board's `/state.json` names its repo by a hash of the main checkout's path, never the path);
    plugins/factory/README.md:1512:  state.json                    the spike: its seed, worktree, branch, base commit and started,

### Call 5

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 618 >/tmp/618-check.log 2>&1; echo "exit $?"
Exit: 0
Output:
    exit 0

### Call 6

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 618 > /tmp/618-check.log 2>&1
Exit: 0
Output:
    (Bash completed with no output)


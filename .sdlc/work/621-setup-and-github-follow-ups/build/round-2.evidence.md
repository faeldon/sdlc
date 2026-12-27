# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 363bc618-dba6-4459-aa81-941fb504cdf2
Task: rework

### Call 1

Command:
    cat .sdlc/work/621-setup-and-github-follow-ups/reviews/round-1/verified.md | grep -n "KEPT\|DROPPED" ; grep -n "def test_a_base_branch_setup_must_ask_for_is_missing" -B14 -A12 tests/test_readiness.py
Exit: 0
Output:
    411-    _git(root, "branch", "-m", "main", "trunk")
    412-    sdlc._TRUNKS.clear()  # one command's cache of the branch it detected
    413-
    414-
    415-@pytest.mark.parametrize(
    416-    "spoil, said", [(_refused_base, "read as an option"), (_no_base, "no main")]
    417-)
    418:def test_a_base_branch_setup_must_ask_for_is_missing(spoil, said, tmp_path, capsys) -> None:
    419-    """621: a refused `[git] base`, or none to detect, is missing and required, with why, so
    420-    setup runs and asks for it; a set-up repo's base is ok."""
    421-    root = _set_up(tmp_path, capsys)
    422-    assert _by_name(root, capsys)["git.base"]["status"] == "ok"
    423-    spoil(root)
    424-    out = _readiness(root, capsys)
    425-    item = next(i for i in out["items"] if i["name"] == "git.base")
    426-    assert item["status"] == "missing" and item["required"] and said in item["detail"], item
    427-    assert out["complete"] is False and out["ready"] is False
    428-
    429-
    430-def test_setup_asks_for_a_base_branch_unset_or_refused() -> None:

### Call 2

Command:
    uv run --group dev pytest -q tests/test_readiness.py -k "isn_t_here or no_commits" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'name': 'git.base', 'status': 'missing', 'detail': "base branch 'nowhere' doesn't exist here (git.base, config); set [git] base in .sdlc/config.toml", 'required': True}
    E       assert ('missing' == 'ok'
    E
    E         - ok
    E         + missing)
    E       AssertionError: {'ready': False, 'complete': False, 'unset': ['commands.build', 'commands.scan'], 'proposal': None, ...}
    E       assert ('missing' == 'ok'
    E

### Call 3

Command:
    sed -n 15613,15622p scripts/sdlc.py
Exit: 0
Output:
                required=not parsed,
            )
        # The base branch setup asks for when there is none to use (621): refused, or none found.
        if ignored is None:
            item("git.base", "n/a", "not a git repo")
        elif refused := trunk_refusal(home, cfg["git"]["base"], cfg["git"]["base_source"]):
            item("git.base", "missing", refused, required=True)
        else:
            item("git.base", "ok", f"{cfg['git']['base']} ({cfg['git']['base_source']})", required=True)
        for key in ("process", "review", "policy"):

### Call 4

Command:
    uv run --group dev pytest -q tests/test_readiness.py
Exit: 0
Output:
    .........................................                                [100%]
    41 passed in 5.46s

### Call 5

Command:
    grep -n "land_facts(base" -A7 docs/CONTRIBUTING.md
Exit: 0
Output:
    604:- `land_facts(base, since, timeout, enough=2)`: the evidence setup's landing question shows, read
    605-  and never set, each call within `timeout` seconds: `{requires_pr, protected, organisation,
    606-  authors, capped, why}`, `requires_pr` whether a pull request is the only way onto `base`,
    607-  `authors` the distinct people with commits on `base` since `since` (an ISO time), read until the
    608-  window ends or `enough` are seen, `capped` when a bound on the reads stopped it short of both,
    609-  and `why` the reason under each fact's name that couldn't be read, which is then None. A `base` the host doesn't have yet has none and needs no pull request. Only `pr-check
    610-  --setup` calls it; a tracker without it gives every fact as None.
    611-

### Call 6

Command:
    uv run --group dev pytest -q tests/test_register_github.py -k "spaced_words" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert 2 == 1
    E        +  where 2 = len([{'body': '<!-- sdlc:verdict -->\nTriaged: verdict=duplicate ref=#2\n\nFiled  twice,\tsadly.\n', 'author': {'login': '... {'login': 'me'}, 'createdAt': '2026-10-26T00:0102', 'url': 'https://github.com/o/r/issues/11
    1 failed, 73 deselected in 0.31s

### Call 7

Command:
    sed -n 1182,1192p scripts/register_github.py
Exit: 0
Output:
    def post_verdict(home: Path, number: int, verdict: str, ref: str, why: str):
        """Record triage's verdict on issue `number` as its comment, once: (its URL, why not)."""
        home = sdlc.main_root(home)
        body = verdict_comment(verdict, ref, why)
        # The newest verdict is this one, never merely an older one there (621).
        this = {"verdict": verdict, "ref": ref, "why": " ".join(why.split())}
        try:
            return _post_once(home, f"verdict:{number}:{_digest(body)}", number, body,
                              lambda: verdicts(home).get(number) == this)  # fmt: skip
        except OSError as e:
            return None, str(e)

### Call 8

Command:
    python3 - <<'EOF'
    p='scripts/register_github.py'
    s=open(p).read()
    a='''    # The newest verdict is this one, never merely an older one there (621).
        this = {"verdict": verdict, "ref": ref, "why": " ".join(why.split())}
        try:
            return _post_once(home, f"verdict:{number}:{_digest(body)}", number, body,
                              lambda: verdicts(home).get(number) == this)  # fmt: skip'''
    b='''    # The newest verdict is this one, never merely an older one there (621), its why compared
        # by words, as `verdicts()` keeps spaces inside a line.
        words = lambda said: " ".join(said.split())  # noqa: E731
        this = (verdict, ref, words(why))

        def there() -> bool:
            newest = verdicts(home).get(number)
            return bool(newest) and (newest["verdict"], newest["ref"], words(newest["why"])) == this

        try:
            return _post_once(home, f"verdict:{number}:{_digest(body)}", number, body, there)'''
    assert a in s; s=s.replace(a,b); open(p,'w',newline="\n").write(s)
    EOF
    uv run --group dev pytest -q tests/test_register_github.py -k "older or stopped or spaced"
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed, 67 deselected in 11.23s

### Call 9

Command:
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests
Exit: 0
Output:
    All checks passed!
    229 files already formatted

### Call 10

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 621
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/621-setup-and-github-follow-ups/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    621-setup-and-github-follow-ups: the remote gate warns: the gate mirror's Actions budget runs out in about 1.0 days, on 2026-12-28, before the month resets on 2027-01-01: raising it by $55 would carry it there


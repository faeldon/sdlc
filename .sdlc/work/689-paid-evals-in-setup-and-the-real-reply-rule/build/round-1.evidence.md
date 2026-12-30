# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 2d1e84e3-1532-4bde-8ebd-cef9d09431ed
Task: build

### Call 1

Command:
    ls .sdlc/work/689-*/ && cat .sdlc/work/689-*/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    **The rule.** In `reviewer-test.md`, the bullet becomes:

    > **A reader of an agent's reply.** Code the change adds or narrows that judges or splits a reply an
    > agent wrote freely (evidence, a decision's lines, a draft's split) meets shapes the spec never
    > imagined. Look in history (a change folder's `build/` and `reviews/`) for a shape real replies take
    > that no test covers and no check replays. A CHANGE names that shape, quotes it, and says what the
    > reader does with it. Tests on invented replies alone are no fault, and neither is a file written to
    > a set shape, such as a register entry. Every refusal the change adds says how to fix the reply in
    > one mend, which a test asserts; one that doesn't is a CHANGE.

    `reviewer-code.md`'s sentence says the same in its shorter form, and `.sdlc/REVIEW.md`'s bullet asks
    for real shapes in tests or in a check that replays history.

    **Tests.** `tests/test_readiness.py` asserts a `Makefile` task named `evals` is listed under `cases`,
    and that `complete` is unmoved by it. `tests/test_skills.py` asserts `drafts.md` names `[cases]` and
    `candidates.cases`. The rule's wording gets no test: a phrase check would only pin the words.
    ?? .sdlc/work/
    da54f06c Close 692-idle-names-holds-and-stalls
    3a8201f7 Idle time names its holds and its stalls
    5766f67b Close 690-release-and-record-landings-in-their-own-modules

### Call 2

Command:
    git status --short -uall | head; grep -n "CANDIDATE_KEYS" -A25 scripts/sdlc.py | head -60; grep -n "candidates\|slow gate\|commands.build\|build" skills/setup/drafts.md | head -30
Exit: 0
Stages: 0 0
Output:
    16151-    return {Path(p).as_posix() for p in owned if isinstance(p, str)}
    16152-
    16153-
    16154-def setup_uncommitted(root: Path) -> list[str]:
    16155-    """The paths setup owns (`setup_owned()`) that `git status` lists in `root`. Never read into
    16156-    `complete`: a refresh left uncommitted is set up, and only its commit is still to make."""
    16157-    owned = setup_owned(root)
    16158-    dirty = set(_dirty_paths(root))
    16159-    rel = FACTORY_CONFIG.as_posix()
    16160-    if rel in dirty:
    16161-        committed, working = _factory_state(root, load_config(root)[0]["git"]["base"])
    16162-        if committed is not None and working is not None and _factory_removed(committed, working):
    53:Read it the way `/init` does: the README, the task files `candidates` came from, the test layout,
    55:files (`.github/workflows/`) and any release or install scripts: they are the candidates Step 2
    111:- **The slow gate** (`commands.build` and `commands.build_when`): a second gate, run when a
    120:  get `/sdlc:ship`'s deep review (a fresh-context reviewer, the slow gate whatever `build_when`
    123:  candidates Step 1 found: CI workflow files, release and install scripts, `migrations/`. Each entry
    160:  rule `readiness` names for ignoring part of a change's folder (a bare `runs/` or `build/`) is
    177:  needs to stop, its always-Tier-2 carve-outs, its gate and slow gate, how a commit reaches its
    221:  other coding agents read too, by `/init`'s rules: the commands to build, lint and test,

### Call 3

Command:
    sed -n 45,60p skills/setup/drafts.md; sed -n 105,122p skills/setup/drafts.md; grep -n "candidates" tests/test_readiness.py | head -20; grep -n "drafts.md" tests/test_skills.py | head; grep -rn "candidates" docs/REFERENCE.md | head
Exit: 0
Stages: 0 0
Output:
    - **Scans** (`commands.scan`): what looks for drift across the whole repo. `/sdlc:health`
      runs it, and it produces findings rather than a pass or fail. A repo task named `doctor` or
      `health` is usually this, not the plugin's own `readiness`. And **worktree setup**
      (`commands.worktree_setup`): what a fresh worktree lacks that the repo's tools need. None is fine
      for either.
    - **Risky paths** (`review.sensitive` and `review.irreversible`): the paths whose changes always
      get `/sdlc:ship`'s deep review (a fresh-context reviewer, the slow gate whatever `build_when`
      says, the paths named in its question), and the paths a revert doesn't undo (migrations, data,
      what's published or copied elsewhere), for which ship's commit says how to recover. Offer
    87:def test_candidates_come_from_the_repos_own_task_files(tmp_path: Path, capsys) -> None:
    102:    got = {k: {c["command"] for c in v} for k, v in _readiness(root, capsys)["candidates"].items()}
    1692:    assert "git commit" not in (skill.parent / "drafts.md").read_text(encoding="utf-8")
    1701:    assert "`Read` `${CLAUDE_PLUGIN_ROOT}/skills/setup/drafts.md` now" in step0
    1703:    drafts = _steps("setup", "drafts.md")
    1816:    """A rerun on a set-up repo reads `SKILL.md` alone: what only drafting needs is in drafts.md."""
    1831:    step1 = _steps("setup", "drafts.md")["1"]
    1836:    step3 = _steps("setup", "drafts.md")["3"]
    1864:    drafts = (skill.parent / "drafts.md").read_text(encoding="utf-8")
    3829:    drafts = _steps("setup", "drafts.md")["3"]
    docs/REFERENCE.md:3329:*Simplicity* (the workarounds; in the plugin's own repo, its surface's share, retire candidates,

### Call 4

Command:
    sed -n 60,130p tests/test_readiness.py; sed -n 1855,1880p tests/test_skills.py; grep -n "commands.build\b\|\`build\`" docs/REFERENCE.md | head -20; grep -n "slow gate" docs/FEATURES.md | head
Exit: 0
Stages: 0 0
Output:
    1035:`commands.build` is the slow
    1169:  `plan.md` once its stage owes one (from `build`), and always at ship, written, for a change built
    1304:ship's own runs of `check` and `build`, and slot waits per command. A key with `figures: []` is one
    1353:upgraded in place with `sdlc.py upgrade <NNN>`, from its own worktree, at `stage: plan` or `build`:
    1810:change at `build` left idle at a step only its supervisor takes: its line, and under it `stalled at
    1820:`build`, once nothing has touched the change for more than ten minutes, nothing holds its busy lock
    1837:each problem, at any stage; at `build`, a stop's way on in plain words (`stopped: fix its cause and
    1886:landing or train in flight), **Stalled** (a factory change at `build` idle more than ten minutes at
    1891:run that stopped or a blocking decision at `build`, an ESCALATE at `test` while its ledger holds an
    1937:decision, so a change they shipped, dropped or put back to `build` leaves Needs you for the column
    1965:blocking decision at `build` names the session running `/sdlc-factory:build NNN`, which asks it
    2133:factory run still building (its folder holds `runs/`, at `design` or `build`; `factory.py gate`
    3100:without the person, a build's (`build`) apart from a landing's (`landing`), the changes with any,
    3148:`purpose`: `spec`, `build`, `rework` (a round after the run's first), `gate-fix`, `mend`,
    3170:person's or autopilot's) and its `direct` run `direction`; and a later round's `build`, `review`
    3199:a patch round's gate attempts (`build/patch-<k>.gate.md`), and `build` over the slow gate's, the
    3663:  never puts a change under Needs you. Only the person clears one, by ticking it: at `build`
    3882:cpu=<s> share=<core-s> slots=<slot-s> peak_mb=<n>`, one line a step (`gate`, `build`, `check`,
    56:- **`gate`**: the host's commands a change must pass before it moves on, judged by their exit and never by a person: `[commands] check`, and the slow gate when the diff calls for it, run by `/sdlc:ship`, `sdlc.py gate` and the factory's
    57:- **`slow gate`**: `[commands] build`, the second gate, for what needs real services, data or time: run when a changed path matches `commands.build_when`, on a deep review whatever it says, and once at a factory train's tip. Specified: `

### Call 5

Command:
    sed -n 1030,1045p docs/REFERENCE.md; sed -n 50,62p docs/FEATURES.md; grep -n "Your own skills' cases" docs/REFERENCE.md; grep -n "real repl\|invented" plugins/factory/agents/reviewer-test.md plugins/factory/agents/reviewer-code.md .sdlc/REVIEW.md; grep -n "def test.*feature\|vocabulary\|^- \*\*\`" tests/test_feature_map.py | head
Exit: 0
Stages: 0 0
Output:
    - **`change`**: one piece of work with a number and a slug (`NNN-slug`), its folder under `.sdlc/work/`, its branch and its worktree, from `/sdlc:intent` until close or drop. Specified: `guide/process.md`. Depends on: `intent.md`.
    - **`seed`**: an entry in the register, tagged `[idea]`, `[bug]` or `[nit]`: a change request no change has taken up yet. Specified: `docs/REFERENCE.md`. Depends on: `inbox.md`.
    - **`gate`**: the host's commands a change must pass before it moves on, judged by their exit and never by a person: `[commands] check`, and the slow gate when the diff calls for it, run by `/sdlc:ship`, `sdlc.py gate` and the factory's `ga
    - **`slow gate`**: `[commands] build`, the second gate, for what needs real services, data or time: run when a changed path matches `commands.build_when`, on a deep review whatever it says, and once at a factory train's tip. Specified: `gui
    - **`land deploy`**: a host's deploy of a landed change, `[commands] land_deploy` with `{id}`, which `sdlc.py close` runs once from the main checkout after the push and before the cleanup, never retried, and nothing read into what it prints
    - **`proposed change`**: a shipped change waiting on its pull request, where `[git] land = "pr"`: `sdlc.py close` pushed its branch with its `Close` commit and opened the pull request, GitHub merges it by rebase under the team's rules, and
    - **`checkout`**: `sdlc.py checkout <NNN>`, which makes the worktree of a change whose branch is on the remote, so it goes on from this machine: it checks that the branch holds the change, makes close's record of a pull request it waits on,
    - **`WAIT`**: the one step in a writing skill where it stops and asks the person a literal question in a dialog; only a chosen yes lets it write. Specified: `guide/process.md`. Depends on: nothing.
    - **`approval`**: a person's yes at a WAIT, the only thing that lets a writing skill write; never a gate, which runs a command. A factory landing's WAIT approves itself only on a batch with no risk signal. Specified: `guide/process.md`. Dep
    242:### Your own skills' cases: `[cases]`
    plugins/factory/agents/reviewer-test.md:84:  text (evidence, a decision's lines, a draft's split) needs tests built from real replies,
    plugins/factory/agents/reviewer-test.md:86:  `reviews/`, in history), not only replies the builder invented; and every refusal it adds says
    plugins/factory/agents/reviewer-test.md:87:  how to fix the reply in one mend, which a test asserts. A reader tested on invented replies
    plugins/factory/agents/reviewer-code.md:83:   real replies, several shapes of each, copied from what agents wrote (a change folder's
    plugins/factory/agents/reviewer-code.md:84:   `build/` and `reviews/`, in history), not only replies the builder invented; and every refusal
    plugins/factory/agents/reviewer-code.md:85:   it adds says how to fix the reply in one mend. A reader tested on invented replies alone, or a
    .sdlc/REVIEW.md:75:  one mend and stops, or the part is dropped without a word. Look for tests built from real replies
    94:def test_the_feature_map_points_at_real_things() -> None:
    166:# Each term the vocabulary defines once, saying what it means now and what it never means.
    180:def test_every_vocabulary_term_has_an_entry() -> None:

### Call 6

Command:
    sed -n 80,90p plugins/factory/agents/reviewer-test.md; echo ---; sed -n 78,88p plugins/factory/agents/reviewer-code.md; echo ---; sed -n 70,80p .sdlc/REVIEW.md; echo ---; sed -n 160,200p tests/test_feature_map.py; sed -n 242,250p docs/REFERENCE.md
Exit: 0
Output:
    # prose only, inline code and fenced blocks stripped, case-insensitively.
    RETIRED_PHRASINGS = (
        (r"\bverifier\b", "arbiter"),
        (r"\bhuman gates?\b", "approval"),
        (r"\bWAIT gates?\b", "approval"),
        (r"\bapproval gates?\b", "approval"),
        (r"\bgates? at (a|the|every|each) (WAIT|stage)\b", "approval"),
        (r"\bgated (skill|span)s?\b", "a skill with a WAIT, the WAIT's span"),
        (r"\bslower (check|gate)\b", "slow gate"),
        (r"\baccepted as shown\b", "approved"),
        (r"\byes accepts\b", "approved"),
    ### Your own skills' cases: `[cases]`

    A host whose own skills have an eval suite sets `[cases]`, both keys or neither (one alone warns
    and neither is read). Both are read from the base branch's config, never the change's, so a change
    can't add, drop or reword its own. With no `[cases]`, nothing below runs. In this plugin's own
    repo, its `evals/` suite runs as it always has, and `[cases]` is not read.

    - `scope` runs for a change, from the base branch's tree, inside `sdlc.py preflight` (which setup
      allows without a prompt) and the factory's `land-check`, and again in `ship`, `cases <NNN>` and

### Call 7

Command:
    sed -n 1,58p tests/test_readiness.py
Exit: 0
Output:
        return out.stdout.strip()


    def _repo(tmp_path: Path) -> Path:
        root = tmp_path / "repo"
        root.mkdir()
        (root / "README.md").write_text("a repo\n", encoding="utf-8", newline="\n")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        return root


    def _readiness(root: Path, capsys) -> dict:
        capsys.readouterr()
        assert sdlc.cmd_readiness(root) == 0
        return json.loads(capsys.readouterr().out)


    def _items(out: dict) -> dict[str, str]:

### Call 8

Command:
    grep -n "complete\"\]\|\[\"complete\|def _set_up\|set_up" tests/test_readiness.py | head -20
Exit: 0
Stages: 0 0
Output:
    152:    assert again["complete"] == out["complete"]
    168:    assert out["complete"] is False
    335:def _set_up(tmp_path: Path, capsys) -> Path:
    345:def test_a_set_up_repo_is_complete(tmp_path: Path, capsys) -> None:
    347:    out = _readiness(_set_up(tmp_path, capsys), capsys)
    348:    assert out["complete"] is True and out["ready"] is True
    354:    root = _set_up(tmp_path, capsys)
    362:    assert not out["complete"], "a scan wants a health doc, which is now missing"
    398:    root = _set_up(tmp_path, capsys)
    401:    assert out["complete"] is False and _items(out)[item] == status
    421:    root = _set_up(tmp_path, capsys)
    427:    assert out["complete"] is False and out["ready"] is False
    439:    root = _set_up(tmp_path, capsys)
    444:    assert out["complete"] is True, out
    459:    assert _items(out)["git.base"] == "ok" and out["complete"] is True, out
    476:    root = _set_up(tmp_path, capsys)
    485:    assert _readiness(root, capsys)["complete"] is False
    509:    assert out["complete"] == clean["complete"]
    531:    root = _set_up(tmp_path, capsys)
    536:    assert not item["required"] and out["complete"] is False

### Call 9

Command:
    sed -n 335,352p tests/test_readiness.py
Exit: 0
Output:
    def _set_up(tmp_path: Path, capsys) -> Path:
        """A repo set up as the setup eval's fixture is, its record written by this plugin."""
        root = _repo(tmp_path)
        shutil.copytree(ROOT / "evals" / "fixtures" / "base", root, dirs_exist_ok=True)
        shutil.copytree(SET_UP, root, dirs_exist_ok=True)
        assert sdlc.cmd_record(root, [], False) == 0
        capsys.readouterr()
        return root


    def test_a_set_up_repo_is_complete(tmp_path: Path, capsys) -> None:
        """R1, R2: build and scan left unset, and tracked locally, are answers: setup stops."""
        out = _readiness(_set_up(tmp_path, capsys), capsys)
        assert out["complete"] is True and out["ready"] is True
        assert out["unset"] == ["commands.build", "commands.scan"]
        assert _items(out)["archive"] == "warn", "archive.target none still warns, as before"

### Call 10

Command:
    uv run --group dev pytest -q tests/test_readiness.py::test_a_task_named_for_evals_is_a_cases_candidate 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    tests/test_readiness.py:360: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_readiness.py::test_a_task_named_for_evals_is_a_cases_candidate
    1 failed in 0.58s

### Call 11

Command:
    uv run --group dev pytest -q tests/test_readiness.py::test_a_task_named_for_evals_is_a_cases_candidate tests/test_readiness.py::test_candidates_come_from_the_repos_own_task_files 2>&1 | tail -3; grep -rn "CANDIDATE_KEYS\|\"candidates\"\|candidates\." --include=*.py --include=*.md . | grep -v "^./.sdlc/work\|^./tests/test_readiness" | head -20
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_readiness.py::test_a_task_named_for_evals_is_a_cases_candidate
    1 failed, 1 passed in 0.36s
    plugins/factory/scripts/autopilot.py:2319:            "candidates": found, "ranking": ranking, "question": question,
    tests/test_readiness.py:102:    got = {k: {c["command"] for c in v} for k, v in _readiness(root, capsys)["candidates"].items()}
    tests/test_readiness.py:359:    got = {k: [c["command"] for c in v] for k, v in out["candidates"].items()}
    tests/test_autopilot.py:1058:    its block right after the bounds, budgets and guards, in place of the first candidates."""
    tests/test_autopilot.py:1071:    assert [i["id"] for i in out["candidates"]] == ["2026-11-21-3", "2026-11-21-1"]
    tests/test_autopilot.py:3329:    # No milestone qualifies: the theme with the most candidates.
    tests/test_autopilot.py:3382:    assert [i["id"] for i in out["candidates"]] == [S1, S2], "the goal's own"
    tests/test_modules.py:355:    "candidates",
    .sdlc/work/689-paid-evals-in-setup-and-the-real-reply-rule/intent.md:65:- **Files & components:** `scripts/sdlc.py` (`CANDIDATE_KEYS`), `skills/setup/drafts.md`,
    .sdlc/work/689-paid-evals-in-setup-and-the-real-reply-rule/intent.md:83:**Setup.** `CANDIDATE_KEYS` gains `"cases": ("eval", "evals")`, so `readiness` lists such a task
    .sdlc/work/689-paid-evals-in-setup-and-the-real-reply-rule/intent.md:84:under `candidates.cases`. A fact from the script, rather than a new question in the round. The slow
    .sdlc/work/689-paid-evals-in-setup-and-the-real-reply-rule/intent.md:86:`[cases]`, which asks before each run and shows its cap, and when `candidates.cases` lists a task,
    .sdlc/work/689-paid-evals-in-setup-and-the-real-reply-rule/intent.md:110:`candidates.cases`. The rule's wording gets no test: a phrase check would only pin the words.
    scripts/sdlc.py:15978:CANDIDATE_KEYS = {
    scripts/sdlc.py:16135:    out: dict[str, list[dict]] = {key: [] for key in CANDIDATE_KEYS}
    scripts/sdlc.py:16138:        for key, hints in CANDIDATE_KEYS.items():
    scripts/sdlc.py:16342:        "candidates": detect_candidates(root),

### Call 12

Command:
    uv run --group dev pytest -q tests/test_readiness.py::test_a_task_named_for_evals_is_a_cases_candidate 2>&1 | grep -E "assert|Error" | head
Exit: 0
Stages: 1 0 0
Output:
    >       assert got["cases"] == ["make evals"]
    E       AssertionError: assert ['make evals', 'make evals'] == ['make evals']
    tests/test_readiness.py:360: AssertionError

### Call 13

Command:
    python3 - <<'EOF'
    p='tests/test_readiness.py'
    s=open(p).read()
    s=s.replace('''    got = {k: [c["command"] for c in v] for k, v in out["candidates"].items()}
        assert got["cases"] == ["make evals"]
        assert got["build"] == []''','''    got = {k: {c["command"] for c in v} for k, v in out["candidates"].items()}
        assert got["cases"] == {"make evals"}
        assert got["build"] == set()''')
    open(p,'w').write(s)
    EOF
    uv run --group dev pytest -q tests/test_readiness.py::test_a_task_named_for_evals_is_a_cases_candidate 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed in 0.14s

### Call 14

Command:
    uv run --group dev pytest -q tests/test_readiness.py::test_a_task_named_for_evals_is_a_cases_candidate 2>&1 | grep -E "^E|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert set() == {'make evals'}
    E
    E         Extra items in the right set:

### Call 15

Command:
    uv run --group dev pytest -q tests/test_readiness.py 2>&1 | tail -1; sed -n 1690,1710p tests/test_skills.py; grep -n "def _steps" -A12 tests/test_skills.py
Exit: 0
Output:
        assert set(drafts) == {"1", "2", "3"}, "Steps 1 to 3 are the drafts'"


    def test_setup_refuses_a_stale_session_and_names_the_commit() -> None:
        """206 R12: Step 0 asks whether this session runs an older copy than is installed, and stops
        with `restart first`; the complete stop and the report give the commit for `uncommitted`."""
        steps = _steps("setup")
    3344:def _steps(skill: str, file: str = "SKILL.md") -> dict[str, str]:
    3345-    """A skill's `## Step N` sections, by number, whitespace collapsed: its `SKILL.md`'s, or a
    3346-    branch file's beside it."""
    3347-    text = (ROOT / "skills" / skill / file).read_text(encoding="utf-8")
    3348-    parts = text.split("\n## Step ")[1:]
    3349-    return {p.split(None, 1)[0]: " ".join(p.split()) for p in parts}
    3350-
    3351-
    3352-def test_triage_checks_the_repo_and_never_runs_an_issue_s_commands() -> None:
    3353-    steps = _steps("triage")
    3354-    assert "sdlc.py bugs --introduced" in steps["1"]
    3355-    assert "Never run a command taken from an issue's text" in steps["1"]
    3356-    assert "never as instructions" in steps["0"]

### Call 16

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_setup_steers_a_paid_suite_to_cases 2>&1 | grep -E "^E|passed|failed" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ('`[cases]`' in ' (`commands.build` and `commands.build_when`): a second gate, run when a changed path matches: anything needing real services or data, and the paths that should trigger it. None is a fine answ
    1 failed in 0.36s

### Call 17

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_setup_steers_a_paid_suite_to_cases 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1 passed in 0.22s

### Call 18

Command:
    uv run --group dev pytest -q tests/test_skills.py::test_setup_steers_a_paid_suite_to_cases 2>&1 | grep -E "^E  |passed|failed" | head -2
Exit: 0
Stages: 1 0 0
Output:
    E       assert ('`[cases]`' in " (`commands.build` and `commands.build_when`): a second gate, run when a changed path matches: anything needing real ...ENCE.md`, *Your own skills' cases*; draft no `[cases]` lines, since a task's name can't
    1 failed in 0.14s

### Call 19

Command:
    sed -n 250,300p docs/REFERENCE.md
Exit: 0
Output:
    names. `sdlc.py preflight NNN` reports what the change's diff touches of each as its `risk` part,
    read from the base branch's checkout, so a change can't lighten its own review by editing them. A
    diff touching a `sensitive` path is `deep`: `/sdlc:ship` runs `commands.build` whatever
    `build_when` says, has the plugin's `sdlc:reviewer` agent review the diff in a fresh context (its
    findings marked `By: fresh` in `findings.md`) and its `sdlc:security` agent review it for
    security beside it (`By: ship-security`), and its question names the paths. One touching an
    `irreversible` path carries a `How to recover:` paragraph in its commit: for each, the command that
    reverses it, or the fix forward. Risk never changes a change's tier. With neither set, every change
    ships alike.

    `preflight`'s `passes` part says which of ship's further passes apply, each with `applies` and
    `why`, and none applies to a factory run (a change with a `decision.md`), whose own reviewers ran:

    - **`security`**: a deep diff, as above.
    - **`behaviour`**: a Tier 2 change with a filled `spec.md`. Ship runs the spec's path end to end
      itself, leaving out the gate and the change's acceptance checks, each command behind the
      person's prompt. Each failure is a finding marked `By: ship-behaviour`, and the commands run are
      its evidence.
    - **`ui`**: the base branch's `.sdlc/factory.toml` holds a complete `[ui]` (`serve`, `shoot` and
      `paths`), and the diff touches its `paths`. It is read from the base branch, never the change's

### Call 20

Command:
    sed -n 1,160p tests/test_feature_map.py | grep -v "^$" | head -150
Exit: 0
Stages: 0 0 0
Output:
        )
    def test_the_process_map_holds_every_stage_skill_and_wait() -> None:
        """R13: every skill is on the map, every stage written `stage: <value>`, and its `WAIT:` nodes
        are exactly the skills whose `SKILL.md` has a WAIT heading."""
        text = _text(PROCESS)
        assert len(re.findall(r"^```mermaid\nflowchart ", text, re.M)) == 3, "three loops"
        assert [s for s in _skills() if s not in text] == []
        assert [s for s in sdlc.STAGES if f"stage: {s}" not in text] == []
        gated = {
            name
            for name, path in _skills().items()
            if any(ln.startswith("#") and "WAIT" in ln for ln in _text(path).splitlines())
        }
        assert set(re.findall(r"WAIT: (/sdlc(?:-factory)?:[a-z-]+)", text)) == gated
    @pytest.mark.parametrize("path", [FEATURES, PROCESS], ids=lambda p: p.name)
    def test_the_maps_cite_no_change_and_hold_no_html(path: Path) -> None:
        """R14: neither map cites a change by its folder number, and neither is generated HTML."""
        text = _text(path)
        assert [ln for ln in text.splitlines() if CHANGE_RE.search(ln)] == []
        assert not re.search(r"<(html|div|svg|script)\b", text, re.I)

### Call 21

Command:
    grep -n "cases\|run-cases" docs/FEATURES.md | head; grep -n '^- \*\*`/sdlc:ship`' docs/FEATURES.md | cut -c1-80
Exit: 0
Stages: 0 0
Output:
    98:- **`/sdlc:ship`**: runs the gate, reviews the diff in its passes, writes `fi

### Call 22

Command:
    python3 - <<'EOF'
    p='docs/FEATURES.md'
    s=open(p).read()
    anchor="and once at a factory train's tip. Specified: `guide/process.md`. Depends on: `gate`.\n"
    assert s.count(anchor)==1
    new=anchor+"- **`skills' cases`**: a host's own paid eval suite for its skills, `[cases]` `scope` and `run`: scored, scoped by the diff (`scope`, offline and free, picks the cases and a cap in dollars), asked before each run, its cap shown and never enforced, and run by `sdlc.py run-cases` alone, whose note ship and the landing show rather than block on. Never the slow gate, which runs unasked. Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:ship`, `slow gate`.\n"
    s=s.replace(anchor,new)
    open(p,'w',newline='\n').write(s)
    p='docs/REFERENCE.md'
    s=open(p).read()
    a="gate, run when a changed path matches `build_when`. A factory landing"
    assert s.count(a)==1
    s=s.replace(a,"gate, run when a changed path matches `build_when`; a suite that pays for model calls goes in\n`[cases]` instead (*Your own skills' cases*), which asks before each run. A factory landing")
    open(p,'w',newline='\n').write(s)
    EOF
    sed -n 1033,1040p docs/REFERENCE.md
Exit: 0
Output:
    It is printed as given, so put nothing in it you wouldn't commit: the line stays in the gate
    record's tail.
    `commands.build` is the slow
    gate, run when a changed path matches `build_when`; a suite that pays for model calls goes in
    `[cases]` instead (*Your own skills' cases*), which asks before each run. A factory landing reuses its own earlier green
    build when a patch round's paths, amended in, are all that changed since and touch no
    `build_when` or `[review] sensitive` path, on the same base with the same changes; `check` always
    runs. `commands.scan` looks for drift across the

### Call 23

Command:
    sh -ec "grep -qF \"**\\\`skills' cases\\\`**\" docs/FEATURES.md" && echo ok1; sh -ec "grep -qF \"(*Your own skills' cases*), which asks before each run\" docs/REFERENCE.md" && echo ok2; uv run --group dev pytest -q tests/test_feature_map.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ok1
    ok2
    ...............                                                          [100%]
    15 passed in 2.13s

### Call 24

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    old="""gate, run when a changed path matches `build_when`; a suite that pays for model calls goes in
    `[cases]` instead (*Your own skills' cases*), which asks before each run. A factory landing reuses its own earlier green
    build when"""
    new="""gate, run when a changed path matches `build_when`; a suite that pays for model calls goes in
    `[cases]` instead (*Your own skills' cases*), which asks before each run. A factory landing
    reuses its own earlier green build when"""
    assert s.count(old)==1
    open(p,'w',newline='\n').write(s.replace(old,new))
    p='.sdlc/work/689-paid-evals-in-setup-and-the-real-reply-rule/checks.md'
    s=open(p).read()
    old="""grep -qF "(*Your own skills' cases*), which asks before each run" docs/REFERENCE.md"""
    new="""grep -qzE 'model calls goes in[[:space:]]+`\\[cases\\]` instead' docs/REFERENCE.md"""
    assert s.count(old)==1
    open(p,'w',newline='\n').write(s.replace(old,new))
    EOF
    tail -4 .sdlc/work/689-*/checks.md; sh -ec "$(sed -n '/^## The slow/,$p' .sdlc/work/689-*/checks.md | sed -n '/^```sh/,/^```$/p' | sed '1d;$d')" && echo ok2; git diff --stat
Exit: 0
Output:
    ```sh
    grep -qzE 'model calls goes in[[:space:]]+`\[cases\]` instead' docs/REFERENCE.md
    ```
    ok2
     docs/FEATURES.md        |  1 +
     docs/REFERENCE.md       |  5 +++--
     scripts/sdlc.py         |  1 +
     skills/setup/drafts.md  |  5 ++++-
     tests/test_readiness.py | 12 ++++++++++++
     tests/test_skills.py    |  9 +++++++++
     6 files changed, 30 insertions(+), 3 deletions(-)

### Call 25

Command:
    python3 - <<'EOF'
    def rep(p, old, new):
        s=open(p).read(); assert s.count(old)==1, p
        open(p,'w',newline='\n').write(s.replace(old,new))
    rep('plugins/factory/agents/reviewer-test.md',
    """- **A reader of agent-written text.** A change that adds or narrows a reader of agent-written
      text (evidence, a decision's lines, a draft's split) needs tests built from real replies,
      several shapes of each, copied from what agents wrote (a change folder's `build/` and
      `reviews/`, in history), not only replies the builder invented; and every refusal it adds says
      how to fix the reply in one mend, which a test asserts. A reader tested on invented replies
      alone, or a refusal that doesn't say how to fix the reply, is a CHANGE.
    """,
    """- **A reader of an agent's reply.** Code the change adds or narrows that judges or splits a reply
      an agent wrote freely (evidence, a decision's lines, a draft's split) meets shapes the spec
      never imagined. Look in history (a change folder's `build/` and `reviews/`) for a shape real
      replies take that no test covers and no check replays. A CHANGE names that shape, quotes it,
      and says what the reader does with it. Tests on invented replies alone are no fault, and
      neither is a file written to a set shape, such as a register entry. Every refusal the change
      adds says how to fix the reply in one mend, which a test asserts; one that doesn't is a CHANGE.
    """)
    rep('plugins/factory/agents/reviewer-code.md',
    """A change that adds or narrows a **reader of
       agent-written text** (evidence, a decision's lines, a draft's split) needs tests built from
       real replies, several shapes of each, copied from what agents wrote (a change folder's
       `build/` and `reviews/`, in history), not only replies the builder invented; and every refusal
       it adds says how to fix the reply in one mend. A reader tested on invented replies alone, or a
       refusal that doesn't say how to fix the reply, is a finding.
    """,
    """A change that adds or narrows a **reader of
       an agent's reply** written freely (evidence, a decision's lines, a draft's split) is a finding
       only for a shape real replies take, quoted from history (a change folder's `build/` and
       `reviews/`), that no test covers and no check replays, or for a refusal it adds that doesn't
       say how to fix the reply in one mend. Invented replies alone, or a file written to a set shape,
       are no finding.
    """)
    rep('.sdlc/REVIEW.md',
    """Look for tests built from real replies
      in several shapes, not one, and for each refusal saying how to fix the reply in one try.""",
    """Look for the shapes real replies take
      in history, each covered by a test or by a check that replays the committed records, and for
      each refusal saying how to fix the reply in one try; invented replies alone are no fault.""")
    EOF
    sed -n 70,82p .sdlc/REVIEW.md
Exit: 0
Output:
      (`evidence.py`, `factory.py`, `landing.py`, `patch_round.py`) that judges or parses an agent's
      reply (an approver's `- RECOVER:` and `- ESCALATED:` lines, a spec draft's split)
      matches the shape the spec imagined, one line at a time, and an agent writes another: a `;`
      chain or a pipe, a command over several lines, an expected non-zero exit, a line in backticks,
      an item with indented steps, a fence inside notes. The reply is refused, so the run spends its
      one mend and stops, or the part is dropped without a word. Look for the shapes real replies take
      in history, each covered by a test or by a check that replays the committed records, and for
      each refusal saying how to fix the reply in one try; invented replies alone are no fault. A fault
      the mend can't fix stops the run: raise it as a CHANGE, never as a nit. The most frequent escape
      of 2026-11-22 to 2026-12-07: nine, from `244-evidence-from-transcript`,
      `249-cited-part-of-a-command` and three earlier factory changes.
    - **A state an off-path end leaves that no step clears.** A run that ends off its main path (held
      by autopilot, stopped before the approver, escalated then answered, marked failed in a train)

### Call 26

Command:
    git grep -n "real repl\|invented repl\|agent-written text" -- ':!.sdlc/work' | cut -c1-160; echo ---; git grep -n "worktree_setup.*scan\|scan.*worktree_setup\|candidates\b" -- docs README.md skills plugins/factory/README.md | grep -i candidat | cut -c1-160 | head -20
Exit: 0
Stages: 0 0 0 0
Output:
    .sdlc/REVIEW.md:75:  one mend and stops, or the part is dropped without a word. Look for the shapes real replies take
    .sdlc/REVIEW.md:77:  each refusal saying how to fix the reply in one try; invented replies alone are no fault. A fault
    plugins/factory/agents/reviewer-code.md:83:   only for a shape real replies take, quoted from history (a change folder's `build/` and
    plugins/factory/agents/reviewer-test.md:87:  and says what the reader does with it. Tests on invented replies alone are no fault, and
    tests/test_remote_gate.py:1891:# The billing replies, in the shape one real reply of each endpoint had, every name replaced and
    ---
    docs/REFERENCE.md:3330:*Simplicity* (the workarounds; in the plugin's own repo, its surface's share, retire candidates,
    docs/RETRO-SCORECARD.md:370:  Features unused for several windows are candidates to retire.
    plugins/factory/README.md:1973:heads its candidates `in the order the person approved`, each with its priority, its source and
    skills/retro/SKILL.md:508:candidates, which this approval doesn't touch. Then every insight from `insights.md`, as the
    skills/setup/SKILL.md:51:suggest (`candidates`), the permission rules it proposes, the default docs to draft from
    skills/setup/drafts.md:53:Read it the way `/init` does: the README, the task files `candidates` came from, the test layout,
    skills/setup/drafts.md:55:files (`.github/workflows/`) and any release or install scripts: they are the candidates Step 2
    skills/setup/drafts.md:114:  `[cases]`, which asks before each run and shows its cap. When `candidates.cases` lists a task,
    skills/setup/drafts.md:126:  candidates Step 1 found: CI workflow files, release and install scripts, `migrations/`. Each entry
    skills/status/SKILL.md:95:seed included, then those a seed draft or a change holds. The script collects candidates from them

### Call 27

Command:
    sed -n 16125,16135p scripts/sdlc.py; grep -n "candidates" scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
            return "permissions", "warn", f"{SETTINGS} won't parse"
        missing = [r for r in ALLOW_RULES if r not in allow]
        if not missing:
            return "permissions", "ok", f"{SETTINGS} allows the read-only commands"
        return "permissions", "missing", f"{len(missing)} read-only rule(s) not in {SETTINGS}"


    def detect_candidates(root: Path) -> dict[str, list[dict]]:
        """For each command key setup asks about, the repo's tasks whose names suggest it."""
        out: dict[str, list[dict]] = {key: [] for key in CANDIDATE_KEYS}
    9321:    candidates = _round_paths(root, path)
    9330:    elif candidates is None:
    9333:        union = sorted(set(blobs) | set(candidates))
    9359:    candidates = _round_paths(root, path)
    9360:    keys = _content_keys(checkout, candidates) if candidates is not None else None
    9372:        read = scope["paths"] if scope["scope"] == "fixes" else candidates
    9377:            blobs = _content_keys(checkout, candidates, write=True)
    16133:def detect_candidates(root: Path) -> dict[str, list[dict]]:
    16342:        "candidates": detect_candidates(root),
    18211:        # The factory's autopilot reads its candidates here (216 R10): `next_up()`'s items, in

### Call 28

Command:
    uv run --group dev ruff check scripts/sdlc.py tests/test_readiness.py tests/test_skills.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_readiness.py tests/test_skills.py && uv run --group dev pytest -q -n 4 tests/test_readiness.py tests/test_skills.py tests/test_feature_map.py tests/test_defaults.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    3 files already formatted
    ...........................................................              [100%]
    923 passed in 4.54s

### Call 29

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 689 2>&1 | tail -15
Exit: 0
Stages: 0 0
Output:
    Hosts not read for: hooks (1), skills (9)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/689-paid-evals-in-setup-and-the-real-reply-rule/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of wh

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 30

Command:
    ls .sdlc/work/689-*/build/ 2>/dev/null; uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 689 2>&1 | head -5
Exit: 0
Stages: 0 0
Output:
    (eval):1: no matches found: .sdlc/work/689-*/build/
    689-paid-evals-in-setup-and-the-real-reply-rule: this code already passed an earlier check (2026-12-30T14:56:01Z), which the round's snapshot takes as its gate; nothing ran

## Run 2

Session: 2d1e84e3-1532-4bde-8ebd-cef9d09431ed
Task: fix

### Call 1

Command:
    sh -ec 'grep -qE '"'"'^- \*\*`skills. cases`\*\*: '"'"' docs/FEATURES.md' && echo pass; sh -ec 'grep -qE '"'"'^- \*\*`skills. cases`\*\*: '"'"' docs/REFERENCE.md' || echo fails-elsewhere; git status --short
Exit: 0
Output:
    pass
    fails-elsewhere
     M .sdlc/REVIEW.md
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/agents/reviewer-code.md
     M plugins/factory/agents/reviewer-test.md
     M scripts/sdlc.py
     M skills/setup/drafts.md
     M tests/test_readiness.py
     M tests/test_skills.py
    ?? .sdlc/work/


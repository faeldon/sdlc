# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 45a8e6c6-d64a-45d9-812d-38c91975c9e5
Task: build

### Call 1

Command:
    ls .sdlc/work/460-hold-only-on-depends-on && cat .sdlc/work/460-hold-only-on-depends-on/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    Run with no person present:

        uv run --group dev pytest -q tests/test_holding.py tests/test_modules.py
        ./check.sh

    Healthy output: all pass, ruff and the formatter clean, and `claude plugin validate --strict` passes. In `tests/test_holding.py` these must run and pass:
    - the rewritten R1, R2, R6 and R9 tests;
    - the new `test_a_same_code_overlap_asks_yes_first_and_says_so`;
    - `RELEASE_CASES` with `new edits wait`, `new same-code wait` and `new depends_on wait`.

    The `checks.md` section *The hold rule where it is read* exits 0 when run through `factory.py accept` (or `precheck`, since each line is a `grep -qF`).

    The person's, never a requirement's check:
    - If the factory build skill has eval cases that cover holds, run them with `sdlc.py run-cases`. It is a paid run.
    - Optionally, run `/sdlc-factory:build` on a change whose intent names a function another open change edits. The question should offer `yes` first and say "in the same code as …", and typing `yes, build once <n> land` should still hold it.

    ?? .sdlc/work/460-hold-only-on-depends-on/
    bd9fe1fe File 2026-12-19-18
    b587fb9b File 2026-12-19-17
    7ab5f3ff Close 456-answers-built-before-landing

### Call 2

Command:
    wc -l plugins/factory/scripts/holding.py tests/test_holding.py && grep -n "hold\b\|\"hold\"\|same code\|def \|SEEN" plugins/factory/scripts/holding.py | head -120
Exit: 0
Output:
    655:def hold_release(root: Path, ident: str) -> int:
    656:    """`hold --release` (303 R6): spend an approving hold on the one run it approved, adding
    665:        why = f"{factory.HELD.as_posix()} approves no run: a plain hold asks again at start"
    670:        stamp = spend_hold(root, folder)
    679:def _pause(seconds: float) -> None:
    680:    """Sleep `seconds`: `hold --wait`'s one pause, which the tests stand in for; the memo is
    686:def hold_wait(root: Path, ident: str) -> int:
    687:    """`hold --wait` (303 R7): read `dep_states()` for the record's ids every `HOLD_POLL` seconds
    723:def cmd_hold(
    734:    With `approves` (303 R3), the hold's answer approved the run `start` showed: the record adds
    736:    starts) and `RUN:`, `run`, which must be `run_digest()` of the run as it stands, and `SEEN:`,
    737:    the other open changes it overlaps (`waits_on()`, each wait's `hold` false) that the question
    741:    hold whose `release_state()` says it starts, adding `RELEASED:`, vouched, and refuses
    746:            {"refusals": ["a hold is the person's answer: never under autopilot"]}, 1
    765:            f"a hold is for {allowed}, before any builder; {folder.name} is tier {tier} at "
    774:            f"--approves spec is for a Tier 2 at stage: plan, whose spec is drafted once the hold "
    780:            "stage: plan (write-spec, then stage design, then hold)"
    820:        # only a wait whose `hold` is false, so a same-code change opened while the question
    825:        seen = [factory.DIR_RE.match(w["change"]).group(1) for w in shown if not w["hold"]
    836:            body += f"SEEN: {', '.join(seen)}\n" if seen else ""

### Call 3

Command:
    sed -n 1,120p plugins/factory/scripts/holding.py
Exit: 0
Output:
        the hold sets `depends_on:` and, once they have all closed, starts this run (or only the
        spec-writer, whose draft is still asked) with no second question, stopping to ask instead when
        `fresh` can't bring it up to date, the base branch's factory config or gate changed, or a wait
        was dropped (and, for a seed, that it still opens the change); it names any other wait as an
        overlap the landing train absorbs, then asks `question` as it was, its answers after the
        hold's and `yes` first, cut to four. With `spec_on_release` (a Tier 2 seed with no spec draft,
        294 R9) the hold opens the change with no spec, and its answers are the hold's, `draft the
        spec now`, `edit the intent` and `change the tier`, with no plain `yes`. With none that holds
        (302 R9), `first` is false: the question names each overlap, says the train absorbs it and
        that `answer`, typed, holds instead, then asks `question` with its answers as they were, `yes`
        first, and `answer` only on `typed`."""
        body, _, answers = question.rpartition(" (")
        holding = [w for w in waits if w.get("hold", True)] or (waits if spec_on_release else [])
        first = bool(holding)
        held_on = holding or waits
        on = [factory.DIR_RE.match(w["change"]).group(1) for w in held_on]
        approves = "spec" if spec_on_release else "build"
        verb = "draft the spec" if spec_on_release else "build"
        answer = f"yes, {verb} once {factory._listed(on)} land"
        plain_hold = f"hold until {factory._listed(on)} land, then ask me"

### Call 4

Command:
    sed -n 120,170p plugins/factory/scripts/holding.py && sed -n 400,620p plugins/factory/scripts/holding.py && sed -n 800,848p plugins/factory/scripts/holding.py
Exit: 0
Output:
        body = None
        if now is None or (
            now["on"], now["approves"], now["run"], now["seen"], now["released"]
        ) != want:  # fmt: skip
            body = f"HELD: {', '.join(ids)}\nSINCE: {factory._stamp_of(factory._clock())}\n"
            if approves:
                body += f"APPROVES: {approves}\nRUN: {run}\n"
                body += f"SEEN: {', '.join(seen)}\n" if seen else ""
                try:
                    factory._vouch(root, folder, record, body)
                except OSError as e:
                    why = f"couldn't vouch for {factory.HELD.as_posix()}, so wrote nothing: {e}"
                    return factory.emit({**out, "refusals": [why]}, 1)
        if held_text != text:
            intent.write_text(held_text, encoding="utf-8", newline="\n")
        if body is not None:
            record.parent.mkdir(parents=True, exist_ok=True)
            record.write_text(body, encoding="utf-8", newline="\n")
        out.update(depends_on=ids, held=record.relative_to(root).as_posix(), approves=approves)
        return factory.emit(out)

### Call 5

Command:
    grep -n "^def \|^RELEASE_CASES\|^@pytest" tests/test_holding.py
Exit: 0
Output:
    1134:def _wait_on(capsys, tree: Path) -> tuple[int, dict]:
    1138:def test_hold_wait_returns_when_the_last_wait_closes(tmp_path, capsys, monkeypatch) -> None:
    1159:def test_hold_wait_returns_when_the_folder_goes(tmp_path, capsys, monkeypatch) -> None:
    1172:def test_hold_wait_returns_when_the_change_moves_on(tmp_path, capsys, monkeypatch) -> None:
    1187:def test_hold_wait_returns_at_its_bound_still_waiting(tmp_path, capsys, monkeypatch) -> None:
    1204:def _flat(rel: str) -> str:
    1208:@pytest.mark.portable
    1209:def test_the_build_skill_starts_a_released_hold_without_asking() -> None:
    1219:@pytest.mark.portable
    1220:def test_the_land_skill_reports_released_holds() -> None:
    1228:@pytest.mark.portable
    1229:def test_the_docs_name_the_approving_hold() -> None:
    1246:def test_seen_names_only_what_the_train_absorbs(tmp_path, capsys) -> None:
    1269:def test_a_mixed_wait_releases_once_the_holding_change_closes(tmp_path, capsys) -> None:
    1316:def test_the_run_fields_are_the_run_start_names(tmp_path, capsys) -> None:
    1347:def test_a_round_check_on_the_base_is_the_same_run_from_start_to_release(tmp_path, capsys) -> None:
    1372:def test_a_hold_past_where_it_stands_never_releases(tmp_path, capsys) -> None:
    1394:@pytest.mark.portable
    1395:def test_the_build_skill_waits_out_a_hold_in_the_open() -> None:
    1408:def test_an_approving_hold_on_fable_releases_its_run(tmp_path, capsys, as_the_person) -> None:

### Call 6

Command:
    sed -n 1,100p tests/test_holding.py && sed -n 420,590p tests/test_holding.py
Exit: 0
Output:
        assert len(lines) == 2 and lines[0] == "HELD: 288", lines
        assert factory.holding.held_approves(folder) is None


    def test_a_hold_from_before_asks_again(tmp_path, capsys) -> None:
        """303 R4: a record in 291's two-line form approves nothing: `start` gives `released: null`
        and the question it gives today, while the wait is open and once it has closed."""
        tree = _held_tree(tmp_path)
        folder = tree / ".sdlc" / "work" / "008-reopen-drafts"
        _write(folder / "runs" / "held.md", "HELD: 288\nSINCE: 2026-12-07T05:00:00Z\n")
        out = _waits(capsys, tree)
        assert out["released"] is None and out["hold"]["on"] == ["288"], out
        assert out["question"].startswith("008-reopen-drafts waits on 288-open-one"), out["question"]
        _close(tmp_path / "host", "288-open-one")
        out = _waits(capsys, tree)
        assert out["released"] is None and out["hold"] is None, out
        assert out["question"] == factory.build_question(out, None, [])


    # ---------------------------------------------------------------- 302: a hold by overlap's degree

### Call 7

Command:
    sed -n 590,1040p tests/test_holding.py
Exit: 0
Output:
        elif case == "released":
            code, out = _run(capsys, factory.holding.cmd_hold, tree, "008", None, None, None, True)
            assert code == 0, out
        out = _waits(capsys, tree)
        state = out["released"]
        if case == "all closed":
            assert state == {"approves": "build", "on": ["288"], "since": state["since"],
                             "starts": True, "why": []}, state  # fmt: skip
            assert out["hold"] is None
        elif case == "released":
            assert state is None, state
        else:
            assert state is not None and state["starts"] is False, state
            assert RELEASE_CASES[case] in " | ".join(state["why"]), state["why"]
        if case == "still waiting":
            assert out["hold"] and out["hold"]["on"] == ["290"], out["hold"]


    def test_a_release_is_spent_once(tmp_path, capsys) -> None:
        """303 R6: `hold --release` refuses while the hold still waits, writing nothing; once it can

### Call 8

Command:
    sed -n 1040,1320p tests/test_holding.py
Exit: 75
Output:
    460-hold-only-on-depends-on: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 9

Command:
    git grep -n "same code\|didn't weigh\|new wait" -- ':!tests' ':!.sdlc/work' | grep -v "^plugins/factory/scripts/holding.py"
Exit: 0
Output:
    plugins/factory/README.md:49:lines it changes, and whether it is the same code (a function, symbol or section the intent or
    plugins/factory/README.md:52:`depends_on:` wait or one in the same code (the rule is `waits_on()`'s docstring). A smaller
    plugins/factory/README.md:69:it waited on was dropped, or when a new wait has appeared; `start` spends the yes before that
    plugins/factory/agents/autopilot-planner.md:51:  WAVE seeds, and no WAVE seed and a change in flight, should touch the same code, so the wave
    plugins/factory/agents/resolver.md:45:  the same code, combine them so each still does what its spec says. Where they truly can't both
    plugins/factory/agents/resolver.md:69:For each file: what you took from each side and why; where both sides changed the same code, how
    plugins/factory/prompts/autopilot.md:10:You are autopilot's planner, while the person is away. Read ${brief}: the run's goal, its level (the highest tier it opens), the room it has, its candidates in rank order, already narrowed to the goal
    plugins/factory/scripts/factory.py:2428:# them as a new wait.
    plugins/factory/skills/build/SKILL.md:208:`edits` wait in the same code (a symbol the intent or spec names whose lines the open change
    plugins/factory/skills/build/SKILL.md:217:hold first; with `hold.first` false (no wait in the same code) the landing train absorbs the
    plugins/factory/skills/build/SKILL.md:224:has closed and nothing changed since the yes: the record is the script's, unspent, no new wait,
    plugins/factory/skills/build/SKILL.md:575:`hold.first` true (a `depends_on:` wait, or one in the same code), its first answer is

### Call 10

Command:
    sed -n 40,75p plugins/factory/README.md && echo ---- && grep -n "held.md" plugins/factory/README.md && echo ---- && sed -n 198,232p plugins/factory/skills/build/SKILL.md && echo ---- && sed -n 568,585p plugins/factory/skills/build/SKILL.md && echo ---- && sed -n 2420,2432p plugins/factory/scripts/factory.py
Exit: 0
Output:
    me`), typed, holds without approving the run: the next `/sdlc-factory:build NNN` asks again. An answer in `hold.typed` is left out of the dialog, and is still taken when
    typed in Other. `hold.answer`, when offered, is a yes option and carries the same preview as
    `yes`. A seed's `hold_only` question
    has no plain `yes`: its answers are `hold.answer`, `draft the spec now`, `edit the intent` and
    `change the tier`, and `hold.answer`, its one yes, carries `start`'s `preview`.

    ----
    HELD_RE = re.compile(r"^HELD: (.+?)\s*$")
    # An approving hold (303): what its yes approves, the digest of the run it approved
    # (`run_digest()`), and when `hold --release` spent it. `factory_records.py` copies the first and
    # the last, pinned. Its `SINCE:` line reads with the step record's `SINCE_RE`, bound below.
    APPROVES_RE = re.compile(r"^APPROVES: (build|spec)\s*$")
    RUN_RE = re.compile(r"^RUN: ([0-9a-f]{64})\s*$")
    RELEASED_RE = re.compile(r"^RELEASED: (\S+)\s*$")
    # The other open changes the yes saw as overlaps the train absorbs (302 R9): a release never reads
    # them as a new wait.
    SEEN_RE = re.compile(r"^SEEN: (.+?)\s*$")
    # How often `hold --wait` reads what the hold waits on, and the most it waits in one call (under
    # the two hours a background command may run): past it, it prints the reading, still waiting.
    HOLD_POLL = 30

### Call 11

Command:
    sed -n 962,975p plugins/factory/README.md && grep -n "def _start_out\|def cmd_start\|release_state\|only_waiting" plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
                                    deadline and the attempts: a busy host's park, vouched as a gate
                                    record is, removed by the next attempt that isn't busy
      runs/held.md                  HELD: the changes a hold waits on, then SINCE: when; for a hold
                                    whose yes approved the run, APPROVES: build or spec, RUN: its
                                    digest and SEEN: the overlaps the yes was told the train absorbs,
                                    vouched, and RELEASED: once hold --release spent it,
                                    or start did before a stop's question (never for a hold
                                    that only still waits);
                                    written by hold, read by start, the landing, status and the board
                                    at plan or design
      build/land-<n>.untracked      the untracked paths outside the folder as a fix at landing
                                    opened round land-<n>, so the fix's own new files are told from
    2482:# The words `holding.release_state()` opens a `why` with when an approving hold's changes are still
    2487:def only_waiting(why: list[str]) -> bool:
    2488:    """Whether an approving hold's `why` (`holding.release_state()`) says only that it still
    2494:def cmd_start(root: Path, ident: str, purpose: str, model: str | None = None) -> int:
    2500:    reason is that it still waits on its changes (`only_waiting()`) is left unspent, so
    2506:    asks = released and not released["starts"] and not only_waiting(released["why"])
    2523:def _start_out(
    2661:            out["released"] = holding.release_state(root, folder, out)

### Call 12

Command:
    uv run --group dev pytest -q -n 4 tests/test_holding.py -k "carries_its_overlap or offered_only_for_depends_on or read_against_the_fork or diff_config_changes or unread_path_holds or shown_with_its_measure"
Exit: 1
Output:
            [wait] = _wait(tmp_path / "other", capsys, SAME, EDIT_OTHER)
            assert wait["hold"] is False, wait
            [wait] = _wait(tmp_path / "rewrap", capsys, NAMES_SECTION, REWRAP)
            assert wait["hold"] is False, wait
            [wait] = _wait(tmp_path / "same", capsys, SAME, EDIT_NAMED)
    >       assert _touched(wait) == (["named_fn"], False), wait
    E       AssertionError: {'change': '288-open-one', 'why': 'edits src/run_state.py', 'overlap': [{'path': 'src/run_state.py', 'added': 1, 'removed': 1, 'lines': 6, ...}], 'hold': True}
    E       assert (['named_fn'], True) == (['named_fn'], False)
    E
    E         At index 1 diff: True != False
    E         Use -v to get more diff

    tests/test_holding.py:814: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_holding.py::test_an_edits_wait_carries_its_overlap - Assert...
    FAILED tests/test_holding.py::test_a_users_diff_config_changes_no_hunk - Asse...
    FAILED tests/test_holding.py::test_the_diff_is_read_against_the_fork_in_its_old_lines
    FAILED tests/test_holding.py::test_an_unread_path_holds_and_a_deleted_one_is_measured
    FAILED tests/test_holding.py::test_a_hold_is_offered_only_for_depends_on - As...
    5 failed, 1 passed in 3.12s

### Call 13

Command:
    uv run --group dev pytest -q -n 4 tests/test_holding.py -k "carries_its_overlap or offered_only_for_depends_on or read_against_the_fork or diff_config_changes or unread_path_holds or shown_with_its_measure"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 4.77s

### Call 14

Command:
    grep -n "^APPROVES\|^def _answers" -A4 tests/test_holding.py && sed -n 206,228p tests/test_holding.py && grep -n "def _listed" -A8 plugins/factory/scripts/factory.py
Exit: 0
Output:
    def test_a_held_question_approves_the_run(tmp_path, capsys) -> None:
    2116:def _listed(names: list[str]) -> str:
    2117-    """`a`, `a and b`, `a, b and c`; `no reviewer` for none, which the config allows."""
    2118-    if not names:
    2119-        return "no reviewer"
    2120-    return names[0] if len(names) == 1 else f"{', '.join(names[:-1])} and {names[-1]}"
    2121-
    2122-
    2123-# The most lines a WAIT's dialog preview shows before it is cut (210).
    2124-PREVIEW_LINES = 40
    --
    13861:def _listed_value(ids: list[str]) -> str:
    13862-    """A frontmatter value as intent writes it: `[a, b]`."""
    13863-    return f"[{', '.join(ids)}]"
    13864-
    13865-
    13866-@memo_call
    13867-def cmd_open_seed(root: Path, seed: str) -> int:
    13868-    """After the person's yes, open seed group `seed` (its lead) as the change its drafts
    13869-    describe: refused, running nothing, under a live autopilot run (`autopilot_running()`), and,

### Call 15

Command:
    uv run --group dev pytest -q -n 3 tests/test_holding.py -k "same_code_overlap_asks_yes_first or mixed_wait_holds_only_on_depends_on or small_overlap_asks_yes_first"
Exit: 1
Output:
            measure = factory.holding.wait_text(wait)
            assert "same code: named_fn" in measure, measure
    >       assert out["question"].startswith(
                f"008-reopen-drafts overlaps 288-open-one ({measure}), not yet closed, in the same code "
                "as 288-open-one's named_fn: the landing train absorbs that. Typed, `yes, build once 288 "
                "land` holds it instead: the hold sets 288 on its depends_on:; "
                + APPROVES.format(what="this run") + " "
            ), out["question"]
    E       AssertionError: 008-reopen-drafts overlaps 288-open-one (edits src/run_state.py: src/run_state.py +1 -1 of 6 lines, same code: named_fn), not yet closed, but not in the same code: the landing train absorbs that. Typed, `yes, build o
    E       assert False
    E        +  where False = <built-in method startswith of str object at 0xa49ed4400>((('008-reopen-drafts overlaps 288-open-one (edits src/run_state.py: src/run_state.py +1 -1 of 6 lines, same code: named_...landing train absorbs that. Typed
    E        +    where <built-in method startswith of str object at 0xa49ed4400> = '008-reopen-drafts overlaps 288-open-one (edits src/run_state.py: src/run_state.py +1 -1 of 6 lines, same code: named_...t most 29 agent runs, agents in auto, a
    E        +    and   "once they have all closed, this answer starts this run with no second question; it stops and asks instead if fresh ca...he change up to date, if the base branch's factory config or gate has changed, or if a change it wa
    E        +      where <built-in method format of str object at 0x10792c030> = "once they have all closed, this answer starts {what} with no second question; it stops and asks instead if fresh can'...he change up to date, if the base branch'

    tests/test_holding.py:917: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_holding.py::test_a_mixed_wait_holds_only_on_depends_on - As...
    FAILED tests/test_holding.py::test_a_same_code_overlap_asks_yes_first_and_says_so
    2 failed, 1 passed in 1.05s

### Call 16

Command:
    uv run --group dev pytest -q -n 4 tests/test_holding.py -k "same_code_overlap_asks_yes_first or mixed_wait_holds_only_on_depends_on or small_overlap_asks_yes_first or held_question or preview_names_each_wait or nothing_waiting"
Exit: 75
Output:
    460-hold-only-on-depends-on: the machine's slots stayed short for 300.9s, so the command didn't run

### Call 17

Command:
    uv run --group dev pytest -q -n 4 tests/test_holding.py -k "same_code_overlap_asks_yes_first or mixed_wait_holds_only_on_depends_on or small_overlap_asks_yes_first or held_question or preview_names_each_wait or nothing_waiting"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 1.44s

### Call 18

Command:
    grep -n "def _run_fields" -A30 plugins/factory/scripts/factory.py | head -45; sed -n 2494,2525p plugins/factory/scripts/factory.py
Exit: 0
Output:
        asks = released and not released["starts"] and not only_waiting(released["why"])
        if asks and not out["refusals"] and not autopilot_running(root):
            # A stop that asks spends the yes (303 D5): the answer to the question it asks wins. A
            # hold only still waiting on its changes isn't one: its yes still stands (421).
            try:
                released["voided"] = holding.spend_hold(root, folder)
            except OSError as e:
                out["refusals"].append(f"couldn't spend the hold's yes before asking again: {e}")
        if not out["refusals"]:
            # What the change closes, fixed before any agent can edit its intent (219).
            try:
                record_closes(root, folder)
            except OSError as e:
                out["refusals"].append(f"couldn't record the intent's closes: in the ledger: {e}")
        return emit(out, 1 if out["refusals"] else 0)


    def _start_out(
        root: Path, ident: str, purpose: str, fable: bool = False
    ) -> tuple[dict, Path | None]:

### Call 19

Command:
    uv run --group dev pytest -q -n 4 tests/test_holding.py -k "released_hold_starts_only or seen_names_every or mixed_wait_releases"
Exit: 1
Output:
            _close(root, "288-open-one")
            out = _waits(capsys, tree)
            assert out["hold"] and out["hold"]["on"] == ["289"], "289 still overlaps, offered typed"
            assert out["released"]["starts"] is True, out["released"]

            _write(_open(root, "290-open-three") / "src" / "run_state.py", EDIT_NAMED["src/run_state.py"])
            out = _waits(capsys, tree)
            assert [w["change"] for w in out["waits_on"]] == ["289-open-two", "290-open-three"], out
    >       assert out["released"]["starts"] is True, out["released"]
    E       AssertionError: {'approves': 'build', 'on': ['288'], 'since': '2026-12-19T08:24:12Z', 'starts': False, ...}
    E       assert False is True

    tests/test_holding.py:1376: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_holding.py::test_a_released_hold_starts_only_when_nothing_changed[all closed]
    FAILED tests/test_holding.py::test_a_released_hold_starts_only_when_nothing_changed[new edits wait]
    FAILED tests/test_holding.py::test_a_released_hold_starts_only_when_nothing_changed[new same-code wait]
    FAILED tests/test_holding.py::test_seen_names_every_overlap_the_yes_saw - Ass...
    FAILED tests/test_holding.py::test_a_mixed_wait_releases_once_the_holding_change_closes
    5 failed, 8 passed in 3.02s

### Call 20

Command:
    uv run --group dev pytest -q -n 4 tests/test_holding.py -k "released_hold_starts_only or seen_names_every or mixed_wait_releases"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .............                                                            [100%]
    13 passed in 2.74s

### Call 21

Command:
    grep -rn "def test_the_holding_docstring_holds_the_rules\|def test_the_docs_point_to_the_holding_module" -A22 tests/ | head -60
Exit: 0
Output:
    tests/test_modules.py-735-    functions = set(_functions(_tree(HOLDING_PY))) - {"waits_on", "spend_hold"}
    tests/test_modules.py-736-    for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
    tests/test_modules.py-737-        text = path.read_text(encoding="utf-8")
    tests/test_modules.py-738-        assert "holding.py" in text, f"{path.name} doesn't name holding.py"
    tests/test_modules.py-739-        named = sorted(f for f in functions if re.search(rf"(?<![\w.]){re.escape(f)}\(\)", text))
    tests/test_modules.py-740-        assert not named, f"{path.name} names {named}: leave them to holding.py's docstring"
    tests/test_modules.py-741-
    tests/test_modules.py-742-
    tests/test_modules.py-743-def test_run_state_defines_no_constant() -> None:
    tests/test_modules.py-744-    """171 R4: every constant, regex and path the run's reading uses stays in `factory.py`, where
    tests/test_modules.py-745-    `test_every_shared_name_is_the_factorys` compares `factory_records.py`'s copies; the module's
    tests/test_modules.py-746-    one top-level assignment is its binding."""
    tests/test_modules.py-747-    assigned = [
    tests/test_modules.py-748-        ast.unparse(node)
    tests/test_modules.py-749-        for node in _tree(RUN_STATE_PY).body
    tests/test_modules.py-750-        if isinstance(node, ast.Assign | ast.AnnAssign | ast.AugAssign)
    tests/test_modules.py-751-    ]
    tests/test_modules.py-752-    assert assigned == ["factory = None"], assigned
    tests/test_modules.py-753-
    tests/test_modules.py-754-

### Call 22

Command:
    grep -qF 'true for `depends_on` alone' plugins/factory/scripts/holding.py && grep -qF 'only for a `depends_on:` wait' plugins/factory/skills/build/SKILL.md && grep -qF 'only for a `depends_on:` wait' plugins/factory/README.md && grep -qF 'a new overlap stops nothing' plugins/factory/skills/build/SKILL.md && grep -qF 'a new overlap stops nothing' plugins/factory/README.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 23

Command:
    uv run --group dev pytest -q -n 4 tests/test_holding.py tests/test_modules.py tests/test_skills.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  8%]
    ........................................................................ [ 17%]
    ........................................................................ [ 26%]
    ........................................................................ [ 34%]
    ........................................................................ [ 43%]
    ........................................................................ [ 52%]
    ........................................................................ [ 61%]
    ........................................................................ [ 69%]
    ........................................................................ [ 78%]
    ........................................................................ [ 87%]
    ........................................................................ [ 96%]
    ................................                                         [100%]
    824 passed in 20.15s

### Call 24

Command:
    uv run --group dev ruff check plugins/factory/scripts/holding.py tests/test_holding.py && uv run --group dev ruff format --check plugins/factory/scripts/holding.py tests/test_holding.py
Exit: 1
Output:
    E501 Line too long (104 > 100)
        --> tests/test_holding.py:1081:101
         |
    1079 |         intent = folder / "intent.md"
    1080 |         intent.write_text(intent.read_text(encoding="utf-8").replace(
    1081 |             "depends_on: [288]", "depends_on: [288, 291]"), encoding="utf-8", newline="\n")  # fmt: skip
         |                                                                                                     ^^^^
    1082 |     elif case == "unvouched":
    1083 |         record = folder / "runs" / "held.md"
         |

    Found 1 error.

### Call 25

Command:
    uv run --group dev ruff check plugins/factory/scripts/holding.py tests/test_holding.py && uv run --group dev ruff format --check plugins/factory/scripts/holding.py tests/test_holding.py
Exit: 1
Output:
    All checks passed!
    unformatted: File would be reformatted
       --> tests/test_holding.py:921:43
        |
    920 |         "land` holds it instead: the hold sets 288 on its depends_on:; "
        -         + APPROVES.format(what="this run") + " "
    921 +         + APPROVES.format(what="this run")
    922 +         + " "
    923 |     ), out["question"]
        |

    1 file would be reformatted, 1 file already formatted

### Call 26

Command:
    uv run --group dev ruff check plugins/factory/scripts/holding.py tests/test_holding.py && uv run --group dev ruff format --check plugins/factory/scripts/holding.py tests/test_holding.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 27

Command:
    git grep -ln "same code\|didn't weigh\|\"hold\": True\|\[\"hold\"\]" -- tests evals | sort
Exit: 0
Output:
    tests/prompts/autopilot-wave.txt
    tests/test_autopilot.py
    tests/test_factory_seed.py
    tests/test_holding.py
    tests/test_modules.py
    tests/test_supervisor.py

### Call 28

Command:
    git grep -n "same code\|didn't weigh\|\"hold\": True\|\[\"hold\"\]" -- tests/test_autopilot.py tests/test_factory_seed.py tests/test_supervisor.py | head -30
Exit: 0
Output:
    tests/test_autopilot.py:3276:    assert got["hold"] == "the loop can't take the step 'direct'", got
    tests/test_factory_seed.py:1206:    assert code == 0 and out["hold"]["on"] == ["007"], out
    tests/test_factory_seed.py:1247:    assert code == 0 and out["hold"]["on"] == ["007"], out
    tests/test_factory_seed.py:1249:    assert out["hold"]["run"] == factory.run_digest(fields, "make check", [], "make quick")
    tests/test_factory_seed.py:1250:    assert out["hold"]["run"] != factory.run_digest(fields, "make check", [])
    tests/test_factory_seed.py:1581:    assert code == 0 and out["hold"]["on"] == ["009"], out
    tests/test_factory_seed.py:1592:    assert out["hold"]["on"] == ["009"] and out["hold"]["approves"] == "spec", out["hold"]
    tests/test_factory_seed.py:1593:    assert out["hold"]["typed"] == ["hold until 009 land, then ask me"], out["hold"]
    tests/test_factory_seed.py:1652:    seed_hold = out["hold"]
    tests/test_factory_seed.py:1679:    assert out["hold"] and out["hold"]["on"] == ["009"] and out["spec"] is True, out
    tests/test_factory_seed.py:1680:    assert out["hold"]["run"] == seed_hold["run"], "a seed and its change read one run"
    tests/test_supervisor.py:359:    hold = _waits(capsys, tree)["hold"]

### Call 29

Command:
    uv run --group dev pytest -q -n 4 tests/test_holding.py tests/test_factory_seed.py tests/test_supervisor.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 37%]
    ........................................................................ [ 75%]
    ...............................................                          [100%]
    191 passed in 35.12s

### Call 30

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 460
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-security
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: skills (7)

    Plugin directory checks for <path-to-clone>/.claude/worktrees/460-hold-only-on-depends-on/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 31

Command:
    git status --short && git log --oneline -1
Exit: 75
Output:
    460-hold-only-on-depends-on: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 32

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M plugins/factory/README.md
     M plugins/factory/scripts/holding.py
     M plugins/factory/skills/build/SKILL.md
     M tests/test_holding.py
    ?? .sdlc/work/460-hold-only-on-depends-on/
    bd9fe1fe File 2026-12-19-18


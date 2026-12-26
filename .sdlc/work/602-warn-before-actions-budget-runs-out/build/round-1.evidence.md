# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 217a9009-a794-440c-b5c9-e6761d27749e
Task: build

### Call 1

Command:
    ls .sdlc/work/602-warn-before-actions-budget-runs-out/ && cat .sdlc/work/602-warn-before-actions-budget-runs-out/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ```bash
    uv run --group dev pytest -q tests/test_remote_gate.py tests/test_factory_gate.py tests/test_factory_spike.py
    uv run --group dev pytest -q -k "remote_warning or forecast or billing or billed or budget or spike_names"
    ./check.sh
    ```

    Healthy output: every named test passes, and `./check.sh` ends green: ruff, the format check, pytest, and both `claude plugin validate --strict`. `uv run --quiet --script scripts/sdlc.py accept <change>` runs `## The budget warning is docum

    The person's, on the clone whose `gh` has `admin:org`:

    1. **Before the build:** capture one reply of each billing endpoint (`gh api --hostname github.com organizations/<owner>/settings/billing/budgets`, and `.../usage?year=<Y>&month=<M>`), with the owner and any names replaced. The builder writ
    2. **After landing:** run `uv run --quiet --group dev python tests/remote_gate.py budget --fresh`. It prints what's left, the rate a day, the run-out and reset dates and `warn: yes|no`, and no owner or mirror.
    3. One real round gate. When `budget` said `warn: yes`, its output begins with `SDLC-REMOTE-WARN: …`, and `sdlc.py status` shows `⚠  [commands] round_remote warns: … · <age> ago` under `■ Machine`. When it said no, neither appears.
    4. After raising the budget: run `budget --fresh`, then one gate. The `status` line goes.

    ?? .sdlc/work/602-warn-before-actions-budget-runs-out/
    13d6dfd6 Close 594-landing-scans-every-pushed-file
    d6f43f69 The landing's leak scan reads every file it would push
    d93f58fc Close 590-retro-reads-the-issue-register

### Call 2

Command:
    wc -l tests/remote_gate.py tests/test_remote_gate.py plugins/factory/scripts/factory.py scripts/run_records.py scripts/sdlc.py tests/test_factory_gate.py tests/test_factory_spike.py && ls .sdlc/work/602-warn-before-actions-budget-runs-out/runs; echo $SDLC_CPUS
Exit: 0
Output:
         834 tests/remote_gate.py
        1321 tests/test_remote_gate.py
       15470 plugins/factory/scripts/factory.py
        4087 scripts/run_records.py
       16789 scripts/sdlc.py
        3145 tests/test_factory_gate.py
         696 tests/test_factory_spike.py
       42342 total
    builder.sessions
    costs.jsonl
    held.md
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    1

### Call 3

Command:
    sed -n 1,200p tests/test_remote_gate.py && grep -n "^def \|^class \|^@pytest" tests/test_remote_gate.py
Exit: 0
Output:
    1119:@pytest.mark.parametrize("record", ["unset", "unnamed"])
    1120:def test_a_failed_run_with_no_ids_pushes_nothing(world, capsys, fake_time, record) -> None:
    1130:@pytest.mark.parametrize(
    1134:def test_each_mode_falls_back_naming_its_local_gate(world, capsys, mode, local) -> None:
    1142:@pytest.mark.portable
    1143:def test_main_refuses_any_other_arguments(monkeypatch, capsys) -> None:
    1160:@pytest.mark.portable
    1161:def test_a_full_run_s_shards_hold_the_whole_suite() -> None:
    1178:def test_a_failed_run_s_shards_run_the_named_ids_alone(tmp_path, monkeypatch) -> None:
    1209:@pytest.mark.portable
    1210:def test_the_gate_workflow_is_read_only_and_dispatch_only() -> None:
    1243:def _check_lines(out: str) -> list[str]:
    1247:@pytest.mark.parametrize("run", ["passed", "red"])
    1248:def test_a_finished_run_reports_its_check_time(world, capsys, fake_time, run) -> None:
    1263:def _without(field: str, value: object) -> dict:
    1271:@pytest.mark.parametrize("how", ["missing", "empty", "bad time", "no gate steps", "fallback"])
    1272:def test_no_check_time_without_step_times_or_on_a_fallback(world, capsys, fake_time, how) -> None:
    1292:def _malformed(how: str) -> dict:
    1307:@pytest.mark.parametrize(
    1310:def test_a_malformed_run_has_no_check_time(world, capsys, fake_time, how) -> None:

### Call 4

Command:
    sed -n 200,330p tests/test_remote_gate.py && sed -n 640,760p tests/test_remote_gate.py && sed -n 920,1010p tests/test_remote_gate.py && sed -n 1140,1160p tests/test_remote_gate.py && sed -n 1240,1321p tests/test_remote_gate.py
Exit: 0
Output:
            last = [s for s in jobs[1]["steps"] if s["name"] in remote_gate.GATE_STEPS][-1]
            last["completedAt"] = "2026-12-25T10:04:00"
        return _run(jobs, conclusion="success")


    @pytest.mark.parametrize(
        "how", ["job not a dict", "step not a dict", "steps not a list", "aware and naive"]
    )
    def test_a_malformed_run_has_no_check_time(world, capsys, fake_time, how) -> None:
        """588 (nit 2026-12-26-1): a `jobs` entry that isn't a dict, a step that isn't one, steps that
        aren't a list, or an aware time beside a naive one gives no check time rather than raising.
        The run's own reading already falls back on the first three; the last reaches a verdict, which
        stands."""
        run = _malformed(how)
        assert remote_gate.check_seconds(run) is None, how
        if how != "aware and naive":
            return
        _plan(world, view=[{"out": run}])
        got, out = _gate(world, capsys)
        assert got == 0 and _check_lines(out) == [], (how, got, out)

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/602-warn-before-actions-budget-runs-out/.sdlc/work/602-warn-before-actions-budget-runs-out && cat runs/held.md; tail -50 runs/spec-questions.md; grep -rn "budget_product\|usageItems\|netAmount" . | head; ls <path-to-clone>/.sdlc/work/ | head -50; cat runs/session-start.jsonl | head -5
Exit: 0
Output:
    - **Left for you: asking you.** Nothing tells the supervisor to put the question to you. You see it in `status` and in the gate's JSON. A line in the build skill would be a prescription, so I left it out.
    - **Left for you: the API shapes.** The readers follow GitHub's documented shapes. One real reply of each endpoint, captured before the build (Verification 1), is needed so the fixtures match. Until then, a wrong guess means no warning, nev
    - **Nits taken in:** both offered, each cost S on `factory.py`, which this change edits.
      - **2026-12-26-20 (R16)** is already fixed at the base (factory.py's `_spike_row()`, pinned by `test_a_spike_row_why_is_fixed_words_and_the_exit`). Taking it in only lets the landing retire it.
      - **2026-12-26-21 (R17)** is a real edit.

      Neither is this change's theme. Say if you'd rather they rode on a spike change.
    - **The design notes:**
      - Both decisions of yours, no refusal memory and a warning that asks you to raise the budget, are taken: under Alternatives rejected, and as R1–R15.
      - The "looked up" facts are used, but the amounts aren't copied into the spec, since they're tied to the org.
      - "No token, no warning" is R7, "nothing names the mirror or org" is R3, and "raising is yours" is R6 and the Boundaries.
      - No disagreement between the notes and the intent.
      - The notes name no image or file I couldn't read.
    spec.md:58:   - a budget's product named as `budget_product_sku` or as `budget_product_skus`;
    spec.md:116:  - `usage_of()` sums the month's Actions items' `netAmount`, and finds the newest date (`through`) and the gross of the newest complete day.
    runs/spec-draft.md:58:   - a budget's product named as `budget_product_sku` or as `budget_product_skus`;
    runs/spec-draft.md:116:  - `usage_of()` sums the month's Actions items' `netAmount`, and finds the newest date (`through`) and the gross of the newest complete day.
    inbox.md
    {"session": "bfbd8dbd-628f-4adc-9528-5eb59403a95f", "role": "spec-writer", "model": "opus", "effort": "high", "model_from": "config"}
    {"session": "217a9009-a794-440c-b5c9-e6761d27749e", "role": "builder", "model": "opus", "effort": "high", "model_from": "config"}

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/602-warn-before-actions-budget-runs-out && gh auth status --hostname github.com 2>&1 | grep -i "scopes" ; owner=$(git config --get gate.mirror | cut -d/ -f1); test -n "$owner" && echo owner-set; mkdir -p /tmp/602-capture && gh api --hostname github.com "organizations/$owner/settings/billing/budgets" > /tmp/602-capture/budgets.json 2>/tmp/602-capture/budgets.err; echo "budgets exit $?"; gh api --hostname github.com "organizations/$owner/settings/billing/usage?year=2026&month=12" > /tmp/602-capture/usage.json 2>/tmp/602-capture/usage.err; echo "usage exit $?"; head -c 300 /tmp/602-capture/budgets.err /tmp/602-capture/usage.err
Exit: 0
Output:
      - Token scopes: 'admin:org', 'delete_repo', 'gist', 'repo', 'workflow'
    owner-set
    budgets exit 0
    usage exit 0
    ==> /tmp/602-capture/budgets.err <==

    ==> /tmp/602-capture/usage.err <==

### Call 7

Command:
    cd /tmp/602-capture && python3 -I -c '
    import json
    b=json.load(open("budgets.json")); u=json.load(open("usage.json"))
    print("budgets top keys", list(b))
    for x in b.get("budgets",[]):
        print({k:(v if k not in ("budget_entity_name","id","budget_alerting") else "<x>") for k,v in x.items()})
    print("usage top keys", list(u))
    items=u.get("usageItems",[])
    print(len(items))
    print({k:(v if k not in ("organizationName","repositoryName") else "<x>") for k,v in items[0].items()} if items else None)
    from collections import Counter
    print(Counter((i["product"]) for i in items))
    print(sorted(set(i["date"] for i in items))[-5:])
    acts=[i for i in items if i["product"].lower()=="actions"]
    print(Counter(i["sku"] for i in acts))
    print(sum(i["netAmount"] for i in acts), sum(i["grossAmount"] for i in acts))
    by={}
    for i in acts: by[i["date"]]=by.get(i["date"],0)+i["grossAmount"]
    print(sorted(by.items())[-4:])
    '
Exit: 0
Output:
    budgets top keys ['budgets', 'has_next_page', 'total_count']
    {'id': '<x>', 'budget_type': 'ProductPricing', 'budget_product_sku': 'actions', 'budget_scope': 'organization', 'budget_amount': 25, 'prevent_further_usage': True, 'budget_entity_name': '<x>', 'budget_alerting': '<x>'}
    {'id': '<x>', 'budget_type': 'ProductPricing', 'budget_product_sku': 'packages', 'budget_scope': 'organization', 'budget_amount': 0, 'prevent_further_usage': True, 'budget_entity_name': '<x>', 'budget_alerting': '<x>'}
    {'id': '<x>', 'budget_type': 'ProductPricing', 'budget_product_sku': 'git_lfs', 'budget_scope': 'organization', 'budget_amount': 0, 'prevent_further_usage': True, 'budget_entity_name': '<x>', 'budget_alerting': '<x>'}
    {'id': '<x>', 'budget_type': 'ProductPricing', 'budget_product_sku': 'codespaces', 'budget_scope': 'organization', 'budget_amount': 0, 'prevent_further_usage': True, 'budget_entity_name': '<x>', 'budget_alerting': '<x>'}
    usage top keys ['usageItems']
    100
    {'date': '2026-12-01T00:00:00Z', 'product': 'git_lfs', 'sku': 'Git LFS storage', 'quantity': 40.940660472, 'unitType': 'GigabyteHours', 'pricePerUnit': 9.4086e-05, 'grossAmount': 0.003851928, 'discountAmount': 0.003851928, 'netAmount': 0.0,
    Counter({'actions': 74, 'git_lfs': 26})
    ['2026-12-26T00:00:00Z', '2026-12-26T00:00:32Z', '2026-12-26T00:12:40Z', '2026-12-26T00:22:07Z', '2026-12-26T07:39:23Z']
    Counter({'Actions Linux': 51, 'Actions Windows': 23})
    5.76 96.014
    [('2026-12-26T00:00:32Z', 15.468), ('2026-12-26T00:12:40Z', 1.536), ('2026-12-26T00:22:07Z', 4.33), ('2026-12-26T07:39:23Z', 0.006)]
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/602-warn-before-actions-budget-runs-out

### Call 8

Command:
    cd /tmp/602-capture && python3 -I -c '
    import json
    u=json.load(open("usage.json"))
    acts=[i for i in u["usageItems"] if i["product"].lower()=="actions"]
    by={};net={}
    for i in acts: d=i["date"][:10]; by[d]=by.get(d,0)+i["grossAmount"]; net[d]=net.get(d,0)+i["netAmount"]
    for d in sorted(by): print(d, round(by[d],3), round(net[d],3))
    print(type(acts[0]["quantity"]), type(acts[0]["grossAmount"]), [type(x["netAmount"]).__name__ for x in acts[:5]])
    '
Exit: 0
Output:
    2026-12-09 0.006 0.0
    2026-12-10 1.02 0.0
    2026-12-11 1.708 0.0
    2026-12-12 2.342 0.0
    2026-12-13 2.67 0.0
    2026-12-14 2.554 0.0
    2026-12-15 0.964 0.0
    2026-12-16 2.2 0.0
    2026-12-17 3.458 0.0
    2026-12-18 4.568 0.0
    2026-12-19 4.404 0.0
    2026-12-20 5.196 0.0
    2026-12-21 3.374 0.0
    2026-12-22 2.926 0.0
    2026-12-23 2.302 0.0
    2026-12-24 3.278 0.0
    2026-12-25 14.078 0.0
    2026-12-26 21.34 5.76
    <class 'float'> <class 'float'> ['float', 'float', 'float', 'float', 'float']
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/602-warn-before-actions-budget-runs-out

### Call 9

Command:
    grep -n "REMOTE_CHECK_RE\|def _held_run\|def _gate_step\|def _remote_check\|def _record_write\|def _slot_dir\|CLAUDE_SEEN\|def remote_overhead\|def _remote_seconds\|REMOTE_FALLBACK_EXIT =" plugins/factory/scripts/factory.py | head -40; grep -n "CLAUDE_SEEN\|def seen_note\|def machine_use\|WARNING_CUT\|def read_" scripts/run_records.py | head -30; grep -n "machine_use\|■ Machine\|\"rules\"\|seen_note" scripts/sdlc.py | head -30
Exit: 0
Output:
    3200:def read_gate_attempts(text: str) -> list[dict]:
    3390:def read_ticket(text: str) -> dict | None:
    3511:def read_urgent(text: str) -> set[str]:
    3583:def read_hold(text: str) -> dict | None:
    3619:def read_reading(text: str) -> dict | None:
    3686:CLAUDE_SEEN = "sdlc-factory-claude-seen.json"
    3705:def seen_note(text: str) -> str | None:
    3706:    """`rules_note()` for `CLAUDE_SEEN`'s JSON text, or None for one that won't read. `factory.py`
    3755:def machine_use(text: str) -> list[dict]:
    5248:def machine_use(home: Path, trunk: str | None = None) -> dict:
    5257:    (`run_records.seen_note()`, 425), or None. Read-only: each hold's lock is opened read-only
    5264:           "by_admission": {"fit": 0, "weight": 0}, "reading": None, "rules": None}  # fmt: skip
    5286:        out["rules"] = records.seen_note((where / records.CLAUDE_SEEN).read_text(encoding="utf-8"))
    14746:            "rules": ALLOW_RULES,
    14750:        "ask": {"file": SETTINGS, "rules": ASK_RULES, "present": asked},
    16299:    if m and (m["used"] or m.get("rules") or culprit):
    16316:            f"\n■ Machine: {m['used']} of {m['slots']} slots in use ({kinds}); "
    16319:            else f"\n■ Machine{cpu}"
    16323:        if m.get("rules"):
    16740:    a["machine"] = machine_use(home, cfg["git"]["base"])

### Call 10

Command:
    sed -n 7195,7290p plugins/factory/scripts/factory.py; sed -n 7355,7640p plugins/factory/scripts/factory.py
Exit: 0
Output:
        remote = _base_command(root, base, remote_key) if remote_key else None
        # 575 R1-R3, R10: where a remote would run, it runs first only when it pays: a step whose
        # own local figure is under `REMOTE_PAYS` times the remote's overhead runs here at once, on
        # a gate's share as a fallback does. Read from the history alone, once, before any run.
        weighed = None
        if remote is not None and not leaks:
            where = _slot_dir(root)
            rows = machine_pool._history_rows(where) if where is not None else []
            here, local_s, over = remote_pays(rows, at, remote_key)
            if here is not None:
                weighed = weighed_text(local_key, local_s, remote_key, over, here)
            if here:
                remote = None
                fallback = (
                    f"[commands] {local_key} ran here: its {local_s:.1f}s here is under "
                    f"{REMOTE_PAYS} times [commands] {remote_key}'s {over:.1f}s overhead"
                )
        # The remote that decided the attempt, when one did: none on its 75's fallback (572 R7), whose
        # own reason is kept instead (600).
        decided, reason = None, None

### Call 11

Command:
    sed -n 7640,7790p plugins/factory/scripts/factory.py; sed -n 6700,6800p plugins/factory/scripts/factory.py
Exit: 0
Output:
        of `path`, its folder made first. Raises what the write raises; every caller drops `OSError`.
        An append never follows a symlink (409): a record in a change's tree is the builder's to
        replace, so a link there raises `OSError` rather than writing where it points, and where `os`
        has `O_NOFOLLOW` (not on Windows) the open refuses one swapped in after the check too."""
        if not append:
            _write_atomic(path, text)
            return
        path.parent.mkdir(parents=True, exist_ok=True)
        if path.is_symlink():
            raise OSError(f"{path} is a symlink")
        flags = os.O_WRONLY | os.O_APPEND | os.O_CREAT
        flags |= getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_BINARY", 0)
        with open(os.open(path, flags, 0o666), "a", encoding="utf-8", newline="\n") as f:
            f.write(text)


    # The raw reading `_short_of_memory()` made last (True, False or None), for `MACHINE_READING`; a
    # stand-in for it sets none, and its answer is kept instead.
    _READING: dict[str, bool | None] = {}
    # The last reading `_read_memory()` kept, as it wrote it (468), for `outside_pressure()` alone:

### Call 12

Command:
    sed -n 3675,3760p scripts/run_records.py; sed -n 5245,5300p scripts/sdlc.py; sed -n 16290,16340p scripts/sdlc.py
Exit: 0
Output:
            if culprit:
                print(f"    {culprit}")
            if m.get("rules"):
                print(f"    ⚠  {m['rules']}")

        # Left out where releasing isn't set up and nothing has landed: most repos, most of the time.
        rel = a.get("release")
        shims = rel.get("deprecations", {}) if rel else {}
        said = a.get("release_said")
        if rel and (rel["changes"] or not rel["configure"] or any(shims.values()) or said):
            # A release merged and not finished has no tag yet, so what is counted and listed since
            # the last one would be every change that ever landed.
            untagged = said and any(
                u["missing"] for u in rel.get("units", [rel]) if u.get("name") in said["units"]
            )
            changes = [] if untagged else rel["changes"]
            print("\n■ Unreleased" + ("" if untagged else f": {len(changes)}"))
            if said:
                # In place of the next release's line, and of the hint that would tag it by hand (534).
                print(f"    {said['subject']}  → {said['said']}  {said['url'] or ''}".rstrip())

### Call 13

Command:
    grep -n 'SPIKE_BRANCH\|SPIKE_TREE\|state\["worktree"\]\|state\["branch"\]\|state.get("worktree")\|state.get("branch")\|def _spike' plugins/factory/scripts/factory.py
Exit: 0
Output:
    14346:            "worktree": f".claude/worktrees/{SPIKE_TREE.format(seed)}",
    14347:            "branch": SPIKE_BRANCH.format(seed),
    14355:        tree, branch = main / state["worktree"], state["branch"]
    14368:def _spike_check(main: Path, seed: str) -> int:
    14383:    name = SPIKE_TREE.format(seed)
    14401:def _spike_heading(text: str) -> int | None:
    14419:def _spike_question(main: Path, seed: str) -> int:
    14461:def _spike_title(main: Path, seed: str) -> str:
    14467:def _spike_answer(main: Path, seed: str, state: dict, discard: bool) -> dict:
    14483:def _spike_append(main: Path, seed: str, section: str) -> bool:
    14507:def _spike_row(main: Path, seed: str, state: dict) -> dict | None:
    14518:    branch, started = state["branch"], state["started"]
    14536:def _spike_remove_tree(main: Path, seed: str) -> str | None:
    14545:def _spike_drop_branch(main: Path, seed: str, state: dict) -> list[str]:
    14548:    branch = state["branch"]
    14557:def _spike_clear(main: Path, seed: str) -> None:
    14567:def _spike_end(root: Path, main: Path, seed: str, discard: bool) -> int:
    14578:    tree = (main / state["worktree"]).resolve()
    14683:            state="ending" if ending else "open", worktree=(main / state["worktree"]).as_posix(),
    14684:            worktree_stands=_spike_listed(main, seed) is not None, branch=state.get("branch"),

### Call 14

Command:
    sed -n 14205,14700p plugins/factory/scripts/factory.py
Exit: 0
Output:
            ending = state.get("ending") or {}
            out.update(
                state="ending" if ending else "open", worktree=(main / state["worktree"]).as_posix(),
                worktree_stands=_spike_listed(main, seed) is not None, branch=state.get("branch"),
                base=state.get("base"), started=state.get("started"), answer=ending.get("answer"),
            )  # fmt: skip
        return emit(out)


    @command(
        "spike",
        "a spike on an open seed in a throwaway checkout of the base branch: its state, or --begin, "
        "--check, --question, --end",
        arg("id", help="the register id, YYYY-MM-DD-N"),
        exclusive(
            arg("--begin", action="store_true", help="make the spike's checkout and print the brief"),
            arg("--check", action="store_true", help="run the base branch's check there, in the pool"),
            arg("--question", action="store_true", help="the end's question and preview"),
            arg("--end", action="store_true", help="after the yes: append the findings, clean up"),
        ),

### Call 15

Command:
    grep -n "SDLC-REMOTE-CHECK" tests/test_factory_gate.py | head; grep -rn "seen_note\|CLAUDE_SEEN" tests/*.py | head; grep -n "^def \|^@pytest.fixture" tests/test_factory_spike.py | head -60
Exit: 0
Output:
    349:def test_spike_check_refuses_without_a_spike_or_a_check(tmp_path, capsys) -> None:
    363:def test_spike_question_previews_the_section_as_appended(tmp_path, capsys) -> None:
    392:def test_spike_question_with_empty_findings_offers_only_an_end(tmp_path, capsys) -> None:
    402:def test_spike_question_refuses_a_heading_outside_a_fence(tmp_path, capsys, line) -> None:
    412:def test_spike_question_refuses_with_no_open_spike(tmp_path, capsys) -> None:
    421:def _ended(tmp_path: Path, capsys, discard: bool = False, notes: str | None = None) -> tuple:
    431:def _cleaned(root: Path) -> None:
    439:def test_spike_end_appends_the_section_and_cleans_up(tmp_path, capsys, before) -> None:
    462:def test_spike_end_finishes_once_however_it_stopped(tmp_path, capsys, monkeypatch, step) -> None:
    488:def test_spike_end_refuses_findings_changed_since_the_question(tmp_path, capsys) -> None:
    501:def test_spike_discard_leaves_the_notes(tmp_path, capsys, before) -> None:
    514:def test_spike_end_keeps_a_branch_with_a_commit(tmp_path, capsys) -> None:
    539:def test_spike_end_on_a_seed_no_longer_open(tmp_path, capsys) -> None:
    553:def test_a_spike_row_holds_only_names_and_numbers(tmp_path, capsys, monkeypatch) -> None:
    589:def _no_path(why: str, tmp_path: Path) -> None:
    605:def test_a_spike_row_why_is_fixed_words_and_the_exit(tmp_path, capsys, monkeypatch, said) -> None:
    629:def test_the_spike_writes_only_its_findings_unasked() -> None:
    645:def test_the_spike_starts_no_session() -> None:
    657:def test_spike_runs_only_git_and_sdlc(tmp_path, capsys, monkeypatch) -> None:
    690:def test_spike_runs_through_the_cli(tmp_path) -> None:

### Call 16

Command:
    sed -n 2820,2960p tests/test_factory_gate.py; sed -n 3020,3060p tests/test_modules.py; sed -n 2736,2775p tests/test_machine.py
Exit: 0
Output:
    WRAPPER_FALLS_BACK = {"allow": {"auto"}, "bare allow": set(), "deny": {"auto", "bypassPermissions"},
                          "ask": {"auto", "bypassPermissions"},
                          "unknown": {"auto", "bypassPermissions"}}  # fmt: skip


    @pytest.mark.parametrize("mode", ["auto", "bypassPermissions"])
    @pytest.mark.parametrize("kind", list(RULE_KINDS))
    def test_rules_matching_the_wrapper_fall_back_only_where_they_could_change(
        tmp_path, monkeypatch, slots_on, kind, mode
    ) -> None:
        """376 R6: where Bash rules match the wrapper, a `deny` or `ask` rule, or a file whose rules
        can't be known, falls back in either mode; an `allow` rule falls back under `auto` unless it
        is the bare `Bash`, and leaves holds per command under `bypassPermissions`."""
        plan = _rules_plan(tmp_path, monkeypatch, "wrapper", mode, RULE_KINDS[kind])
        assert (plan is None) is (mode in WRAPPER_FALLS_BACK[kind])


    @pytest.mark.parametrize("mode", ["auto", "bypassPermissions"])
    @pytest.mark.parametrize("finding", ["command", "wrapper", None])
    def test_this_repos_own_rules_hold_per_command(tmp_path, monkeypatch, slots_on, finding, mode):

### Call 17

Command:
    grep -rn "■ Machine" tests/*.py | head; grep -rn "test_modules.*named record\|def test_.*record.*named\|REMOTE_CHECK\b" tests/test_modules.py | head
Exit: 0
Output:
    tests/test_factory_spike.py:331:    assert "■ Machine:" in (tree / "status.txt").read_text(encoding="utf-8")
    tests/test_gate_queue.py:1028:    [line] = [ln for ln in lines if ln.startswith("■ Machine:")]
    tests/test_gate_queue.py:1030:    assert line == (f"■ Machine: 3 of {slots} slots in use (gate 2, agent 1); "
    tests/test_gate_queue.py:1048:    [line] = [ln for ln in lines if ln.startswith("■ Machine:")]
    tests/test_gate_queue.py:1258:    [line] = [ln for ln in lines if ln.startswith("■ Machine:")]
    tests/test_gate_queue.py:1260:    assert line == (f"■ Machine: 3 of {slots} slots in use (gate 2, agent 1); "
    tests/test_gate_queue.py:1289:    at = lines.index("■ Machine")
    tests/test_gate_queue.py:1297:    [at] = [i for i, ln in enumerate(lines) if ln.startswith("■ Machine:")]
    tests/test_sdlc.py:4011:    at = next(i for i, ln in enumerate(lines) if ln.startswith("■ Machine"))
    tests/test_sdlc.py:4026:    at = next(i for i, ln in enumerate(lines) if ln.startswith("■ Machine"))
    tests/test_modules.py:2516:def test_no_factory_record_is_named_outside_its_reader() -> None:

### Call 18

Command:
    sed -n 1265,1310p tests/test_gate_queue.py; grep -n "^def _common\|^def _status_lines\|^def _status\b\|^def _pool\|^from\|^import\|^[A-Z_]* = " tests/test_gate_queue.py | head -30; sed -n 2516,2560p tests/test_modules.py
Exit: 0
Output:
        whitespace, that names SEED_NAMES, and each path joined with one of SEED_PARTS."""
        tree = ast.parse(source)
        hits = [
            f"line {node.lineno}: {node.value!r}"
            for node in _strings(tree)
            if not any(ch.isspace() for ch in node.value)
            and any(name in node.value for name in SEED_NAMES)
        ]
        hits += [
            f"line {node.lineno}: / {node.right.value!r}"
            for node in ast.walk(tree)
            if isinstance(node, ast.BinOp)
            and isinstance(node.op, ast.Div)
            and isinstance(node.right, ast.Constant)
            and node.right.value in SEED_PARTS
        ]
        return hits


    def test_no_seed_folder_is_named_outside_its_reader() -> None:

### Call 19

Command:
    grep -n "_gh_calls(w" tests/test_remote_gate.py; sed -n 330,372p tests/test_remote_gate.py; sed -n 1119,1140p tests/test_remote_gate.py
Exit: 0
Output:
    def test_a_failed_run_with_no_ids_pushes_nothing(world, capsys, fake_time, record) -> None:
        """572 R11: `run --failed` with no record, or one naming no ids, exits 75 saying why and
        naming `./check.sh --failed`, having pushed nothing and called no `gh`."""
        env = world.env if record == "unset" else world.env | _red_record(world.tmp, [])
        code, out = remote_gate.run(world.repo, env, "failed"), capsys.readouterr().out
        assert code == 75 and "names no failed test ids" in out, out
        assert "./check.sh --failed." in out, out
        assert _pushes(world.hook_log) == [] and _gh_calls(world) == []


    @pytest.mark.parametrize(
        ("mode", "local"),
        [("round", "./check.sh --round"), ("full", "./check.sh"), ("failed", "./check.sh --failed")],
    )
    def test_each_mode_falls_back_naming_its_local_gate(world, capsys, mode, local) -> None:
        """572 R11: each mode's fallback line names the gate to run here."""
        _git(world.repo, "config", "--unset", KEY)
        code = remote_gate.run(world.repo, world.env | _red_record(world.tmp, IDS), mode)
        out = capsys.readouterr().out
        assert code == 75 and out.rstrip().endswith(f"The gate to run here: {local}."), out

### Call 20

Command:
    cat >> tests/test_remote_gate.py <<'EOF'


    # 602: the forecast of the gate mirror's Actions budget

    OWNER = MIRROR.split("/", 1)[0]
    NOW_602 = remote_gate.dt.datetime(2026, 1, 27, 12, tzinfo=remote_gate.dt.UTC)


    def _billing(budget: float = 30, net: float = 12, through: str | None = "2026-01-27",
                 day_gross: float = 10) -> dict:  # fmt: skip
        return {"budget": budget, "net": net, "through": through, "day_gross": day_gross}


    def _rows(*spans: tuple[str, int]) -> list[dict]:
        """Billed-minutes rows, each `(at, minutes)`."""
        return [{"at": at, "minutes": minutes} for at, minutes in spans]


    # R2's worked example: 1000 own minutes since the report's newest day began (2026-01-27), and
    # 1000 more the day before but within 24 hours of `now`, 2000 in the last 24 hours.
    EXAMPLE_ROWS = _rows(("2026-01-26T13:00:00Z", 1000), ("2026-01-27T06:00:00Z", 1000))


    @pytest.mark.portable
    @pytest.mark.parametrize(
        ("case", "billing", "rows", "warns"),
        [
            ("lasts past the reset", _billing(budget=200), EXAMPLE_ROWS, False),
            ("more than WARN_DAYS away", _billing(budget=80), EXAMPLE_ROWS, False),
            ("no burn", _billing(day_gross=0), [], False),
            ("no billing", None, EXAMPLE_ROWS, False),
            ("within the days, before the reset", _billing(), EXAMPLE_ROWS, True),
            ("spent", _billing(net=31), EXAMPLE_ROWS, True),
            ("spent with no burn", _billing(net=31, day_gross=0), [], True),
        ],
    )
    def test_forecast_warns_only_within_the_days_before_the_reset(case, billing, rows, warns) -> None:
        """602 R1: the forecast warns when the budget runs out within `WARN_DAYS` and before the
        month's reset, or is spent; never when it lasts past the reset, runs out further off, burns
        nothing, or there is no billing to read."""
        said = remote_gate.forecast(billing, rows, NOW_602)
        assert (said is not None) is warns, (case, said)


    @pytest.mark.portable
    def test_forecast_figures() -> None:
        """602 R2: budget 30, net 12, 1000 own minutes since the newest day began, 2000 in the last
        24 hours, the newest complete day at 10, at 2026-01-27T12:00Z: 12 left at 12 a day, so it
        runs out on 2026-01-28, and raising it by 42 carries it to 2026-02-01."""
        got = remote_gate.figures(_billing(), EXAMPLE_ROWS, NOW_602)
        assert (got["left"], got["rate"], got["days"]) == (12, 12, 1), got
        assert got["runs_out"] == "2026-01-28" and got["reset"] == "2026-02-01", got
        assert got["raise"] == 42, got
        said = remote_gate.forecast(_billing(), EXAMPLE_ROWS, NOW_602)
        assert said == (
            "SDLC-REMOTE-WARN: the gate mirror's Actions budget runs out in about 1.0 days, on "
            "2026-01-28, before the month resets on 2026-02-01: raising it by $42 would carry it there"
        ), said
        # The report's day running past the rate the gates' own minutes give sets the rate instead.
        assert remote_gate.figures(_billing(day_gross=15), EXAMPLE_ROWS, NOW_602)["rate"] == 15
    EOF
    uv run --group dev pytest -q tests/test_remote_gate.py -k "forecast" 2>&1 | tail -5
Exit: 0
Output:
    FAILED tests/test_remote_gate.py::test_forecast_warns_only_within_the_days_before_the_reset[within the days, before the reset-billing4-rows4-True]
    FAILED tests/test_remote_gate.py::test_forecast_warns_only_within_the_days_before_the_reset[spent-billing5-rows5-True]
    FAILED tests/test_remote_gate.py::test_forecast_warns_only_within_the_days_before_the_reset[spent with no burn-billing6-rows6-True]
    FAILED tests/test_remote_gate.py::test_forecast_figures - AttributeError: mod...
    8 failed, 73 deselected in 0.58s

### Call 21

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_remote_gate.py")
    s = p.read_text()
    old = '''@pytest.mark.portable
    @pytest.mark.parametrize(
        ("case", "billing", "rows", "warns"),
        [
            ("lasts past the reset", _billing(budget=200), EXAMPLE_ROWS, False),
            ("more than WARN_DAYS away", _billing(budget=80), EXAMPLE_ROWS, False),
            ("no burn", _billing(day_gross=0), [], False),
            ("no billing", None, EXAMPLE_ROWS, False),
            ("within the days, before the reset", _billing(), EXAMPLE_ROWS, True),
            ("spent", _billing(net=31), EXAMPLE_ROWS, True),
            ("spent with no burn", _billing(net=31, day_gross=0), [], True),
        ],
    )
    def test_forecast_warns_only_within_the_days_before_the_reset(case, billing, rows, warns) -> None:
        """602 R1: the forecast warns when the budget runs out within `WARN_DAYS` and before the
        month's reset, or is spent; never when it lasts past the reset, runs out further off, burns
        nothing, or there is no billing to read."""
        said = remote_gate.forecast(billing, rows, NOW_602)
    '''
    new = '''# Two days before the reset, 12 a day burned: 30 left runs out after it, 18 before it.
    LATE_602 = remote_gate.dt.datetime(2026, 1, 30, tzinfo=remote_gate.dt.UTC)
    LATE_ROWS = _rows(("2026-01-29T06:00:00Z", 2000))


    @pytest.mark.portable
    @pytest.mark.parametrize(
        ("case", "billing", "rows", "at", "warns"),
        [
            # 2.5 days left, within `WARN_DAYS`, but the month resets in 2.
            ("lasts past the reset", _billing(budget=42, through=None), LATE_ROWS, LATE_602, False),
            # 3.5 days left, running out on 2026-01-31, before the reset.
            ("more than WARN_DAYS away", _billing(budget=60), EXAMPLE_ROWS, NOW_602, False),
            ("no burn", _billing(day_gross=0), [], NOW_602, False),
            ("no billing", None, EXAMPLE_ROWS, NOW_602, False),
            ("within the days, before the reset", _billing(), EXAMPLE_ROWS, NOW_602, True),
            ("one day before the reset", _billing(budget=30, through=None), LATE_ROWS, LATE_602, True),
            ("spent", _billing(net=31), EXAMPLE_ROWS, NOW_602, True),
            ("spent with no burn", _billing(net=31, day_gross=0), [], NOW_602, True),
        ],
    )
    def test_forecast_warns_only_within_the_days_before_the_reset(
        case, billing, rows, at, warns
    ) -> None:
        """602 R1: the forecast warns when the budget runs out within `WARN_DAYS` and before the
        month's reset, or is spent; never when it lasts past the reset, runs out further off, burns
        nothing, or there is no billing to read."""
        said = remote_gate.forecast(billing, rows, at)
    '''
    assert old in s
    p.write_text(s.replace(old, new), newline="\n")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_remote_gate.py")
    s = p.read_text()
    s = s.replace('_billing(budget=42, through=None), LATE_ROWS', '_billing(budget=42, through=LATE_DAY), LATE_ROWS')
    s = s.replace('_billing(budget=30, through=None), LATE_ROWS', '_billing(budget=30, through=LATE_DAY), LATE_ROWS')
    s = s.replace('''# Two days before the reset, 12 a day burned: 30 left runs out after it, 18 before it.
    LATE_602 = remote_gate.dt.datetime(2026, 1, 30, tzinfo=remote_gate.dt.UTC)
    ''', '''# Two days before the reset, the report through that day, 12 a day burned: 30 left runs out
    # after the reset, 18 before it.
    LATE_602 = remote_gate.dt.datetime(2026, 1, 30, tzinfo=remote_gate.dt.UTC)
    LATE_DAY = "2026-01-30"
    ''')
    p.write_text(s, newline="\n")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 23

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py -k "forecast" 2>&1 | tail -15
Exit: 0
Output:
    .........                                                                [100%]
    9 passed, 73 deselected in 0.22s

### Call 24

Command:
    cat >> tests/test_remote_gate.py <<'EOF'


    def _billed_here(w: SimpleNamespace) -> Path:
        return w.repo / ".git" / remote_gate.BILLED_FILE


    def _billed(w: SimpleNamespace) -> list[dict]:
        path = _billed_here(w)
        if not path.exists():
            return []
        return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


    def _said(out: str) -> str:
        """What `run` printed, its gate id, which is fresh each run, made one."""
        return re.sub(r"\d{8}T\d{6}Z-[0-9a-f]{8}", "<id>", out)


    @pytest.mark.parametrize("outcome", ["pass", "red", "fallback"])
    def test_a_finished_run_logs_its_billed_minutes(world, capsys, fake_time, outcome) -> None:
        """602 R4: every run `poll()` reads as completed, whatever its verdict, appends one row to
        `BILLED_FILE`: its jobs' spans, each rounded up to a whole minute, a job without both times
        counting nothing; rows older than `BILLED_KEEP` days go when it is written."""
        jobs = [_job(1), _job(2, "pytest" if outcome == "red" else None), _job(3), _job(4)]
        jobs[3]["completedAt"] = "2026-12-25T10:20:10Z"  # 20 minutes to the second
        unstarted = _job(5, startedAt=None)
        view = _run([*jobs, unstarted], conclusion="cancelled" if outcome == "fallback" else None)
        old = remote_gate.now() - remote_gate.dt.timedelta(days=remote_gate.BILLED_KEEP + 1)
        recent = remote_gate.now() - remote_gate.dt.timedelta(days=remote_gate.BILLED_KEEP - 1)
        kept = [{"at": old.isoformat(), "minutes": 7}, {"at": recent.isoformat(), "minutes": 9}]
        _billed_here(world).write_text("".join(json.dumps(r) + "\n" for r in kept), encoding="utf-8")
        _plan(world, view=[{"out": view}])
        code, out = _gate(world, capsys)
        assert code == {"pass": 0, "red": 1, "fallback": 75}[outcome], out
        rows = _billed(world)
        assert rows[:-1] == kept[1:], rows
        # Three jobs of 4 min 20 s, each 5, and one of 20 minutes exactly.
        assert rows[-1]["minutes"] == 3 * 5 + 20, rows
        at = remote_gate.dt.datetime.fromisoformat(rows[-1]["at"])
        assert abs((remote_gate.now() - at).total_seconds()) < 60, rows


    @pytest.mark.parametrize("how", ["minutes raise", "write fails"])
    def test_logging_minutes_never_changes_a_gate(world, capsys, fake_time, monkeypatch, how) -> None:
        """602 R4: a log that can't be written leaves the file as it was, prints nothing and changes
        no exit."""
        path = _billed_here(world)
        path.write_text(json.dumps({"at": remote_gate.now().isoformat(), "minutes": 3}) + "\n",
                        encoding="utf-8")  # fmt: skip
        before = path.read_bytes()
        _plan(world, view=[{"out": RED_RUN}])
        code, plain = _gate(world, capsys)
        path.write_bytes(before)

        def raises(*args, **kwargs):
            raise OSError("no room")

        if how == "minutes raise":
            monkeypatch.setattr(remote_gate, "billed_minutes", raises)
        else:
            monkeypatch.setattr(remote_gate.os, "replace", raises)
        got, out = _gate(world, capsys)
        assert (got, _said(out)) == (code, _said(plain)) == (1, _said(plain)), out
        assert path.read_bytes() == before
        assert not list(path.parent.glob(f"{remote_gate.BILLED_FILE}*.tmp"))
    EOF
    grep -n "^import re" tests/test_remote_gate.py || sed -n 10,20p tests/test_remote_gate.py
Exit: 0
Output:
    24:import remote_gate

### Call 25

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py -k "billed_minutes or logging_minutes" 2>&1 | tail -8
Exit: 0
Output:
    tests/test_remote_gate.py:1453: AttributeError
    =========================== short test summary info ============================
    FAILED tests/test_remote_gate.py::test_a_finished_run_logs_its_billed_minutes[pass]
    FAILED tests/test_remote_gate.py::test_a_finished_run_logs_its_billed_minutes[red]
    FAILED tests/test_remote_gate.py::test_a_finished_run_logs_its_billed_minutes[fallback]
    FAILED tests/test_remote_gate.py::test_logging_minutes_never_changes_a_gate[minutes raise]
    4 failed, 1 passed, 82 deselected in 4.60s

### Call 26

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py -k "billed_minutes or logging_minutes" 2>&1 | tail -8
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 82 deselected in 5.95s

### Call 27

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_remote_gate.py")
    s = p.read_text()
    old = '''if args[:2] == ["api", "user"]:
        key = "login"
    elif args[:1] == ["api"] and "/contents/" not in args[1]:'''
    new = '''if args[:2] == ["api", "user"]:
        key = "login"
    elif args[:1] == ["api"] and "/settings/billing/budgets" in args[1]:
        key = "budgets"
    elif args[:1] == ["api"] and "/settings/billing/usage" in args[1]:
        key = "usage"
    elif args[:1] == ["api"] and "/contents/" not in args[1]:'''
    assert old in s; s = s.replace(old, new)
    old = '''sys.stderr.write(answer.get("err", "").replace("{id}", ident))
    sys.exit(answer.get("code", 0))'''
    new = '''sys.stderr.write(answer.get("err", "").replace("{id}", ident))
    time.sleep(answer.get("sleep", 0))
    sys.exit(answer.get("code", 0))'''
    assert old in s; s = s.replace(old, new)
    s = s.replace('GH_STUB = r"""\nimport json, os, sys\n', 'GH_STUB = r"""\nimport json, os, sys, time\n')
    old = '''    w.plan.write_text(json.dumps(w.answers), newline="\\n")
        return w
    '''
    new = '''    w.plan.write_text(json.dumps(w.answers), newline="\\n")
        # 602: a fresh cache of a failed billing read, so a gate here reads no billing and warns of
        # nothing, as on a clone whose `gh` can't read it; the billing tests replace it.
        _billing_cache(w, None)
        return w
    '''
    assert old in s; s = s.replace(old, new)
    old = '''KEY = remote_gate.KEY
    '''
    new = '''KEY = remote_gate.KEY


    def _billing_cache(w: SimpleNamespace, billing: dict | None, at=None, owner: str = "gate-owner",
                       month: str | None = None) -> Path:  # fmt: skip
        """`BILLING_FILE` in the checkout's git common dir, as a read at `at` (now) of `owner`'s
        billing in `month` (the month now) left it: `billing`'s figures, or None for a failed read."""
        at = at or remote_gate.now()
        path = w.repo / ".git" / remote_gate.BILLING_FILE
        month = month or remote_gate.now().strftime("%Y-%m")
        body = {"owner": owner, "month": month, "at": at.isoformat(), "billing": billing}
        path.write_text(json.dumps(body), encoding="utf-8")
        return path
    '''
    assert old in s; s = s.replace(old, new, 1)
    p.write_text(s, newline="\n")
    EOF
    grep -n '^KEY = remote_gate.KEY' tests/test_remote_gate.py
Exit: 0
Output:
    293:KEY = remote_gate.KEY

### Call 28

Command:
    cat >> tests/test_remote_gate.py <<'EOF'


    # The billing replies, in the shape one real reply of each endpoint had, every name replaced and
    # every figure made up (602 R8).
    def _budget(amount: object = 30, product: object = "actions", key: str = "budget_product_sku",
                scope: str = "organization", stop: bool = True) -> dict:  # fmt: skip
        return {
            "id": "00000000-0000-0000-0000-000000000001", "budget_type": "ProductPricing",
            key: product, "budget_scope": scope, "budget_amount": amount,
            "prevent_further_usage": stop, "budget_entity_name": OWNER,
            "budget_alerting": {"will_alert": False, "alert_recipients": [OWNER]},
        }  # fmt: skip


    def _budgets(*budgets: dict) -> dict:
        return {"budgets": list(budgets), "has_next_page": False, "total_count": len(budgets)}


    def _item(date: str, gross: object, net: object, product: object = "actions",
              sku: str = "Actions Linux") -> dict:  # fmt: skip
        return {
            "date": date, "product": product, "sku": sku, "quantity": 100.0, "unitType": "Minutes",
            "pricePerUnit": 0.006, "grossAmount": gross, "discountAmount": 0.0, "netAmount": net,
            "organizationName": OWNER, "repositoryName": MIRROR,
        }  # fmt: skip


    def _usage(*items: dict) -> dict:
        return {"usageItems": list(items)}


    # Net 6 over three days, the newest 2026-12-25, the newest complete day 2026-12-24 at 4 gross;
    # one item of another product.
    USAGE_ITEMS = [
        _item("2026-12-23T00:00:00Z", 2, 0),
        _item("2026-12-24T00:00:32Z", 3, 1),
        _item("2026-12-24T07:39:23Z", 1, 1, sku="Actions Windows"),
        _item("2026-12-25T00:00:00Z", 4, 4),
        _item("2026-12-25T00:00:00Z", 9, 9, product="git_lfs", sku="Git LFS storage"),
    ]
    READ = {"budget": 30.0, "net": 6.0, "through": "2026-12-25", "day_gross": 4.0}


    def _with(index: int, **fields: object) -> dict:
        items = [dict(item) for item in USAGE_ITEMS]
        items[index].update(fields)
        return _usage(*items)


    @pytest.mark.portable
    @pytest.mark.parametrize(
        ("shape", "budgets", "usage", "read"),
        [
            ("sku", _budgets(_budget()), _usage(*USAGE_ITEMS), READ),
            ("sku malformed", _budgets(_budget(product=7)), _usage(*USAGE_ITEMS), None),
            ("skus", _budgets(_budget(product=["actions"], key="budget_product_skus")),
             _usage(*USAGE_ITEMS), READ),
            ("skus malformed", _budgets(_budget(product={"a": 1}, key="budget_product_skus")),
             _usage(*USAGE_ITEMS), None),
            ("float amounts", _budgets(_budget(30.0)), _with(3, grossAmount=4.0, netAmount=4.0), READ),
            ("amount malformed", _budgets(_budget("30")), _usage(*USAGE_ITEMS), None),
            ("product case", _budgets(_budget(product="Actions")), _with(0, product="Actions"), READ),
            ("product malformed", _budgets(_budget()), _with(0, product=None), None),
            ("other products ignored", _budgets(_budget(), _budget(5, product="packages")),
             _with(4, netAmount="lots"), READ),
            ("actions net malformed", _budgets(_budget()), _with(3, netAmount="4"), None),
            ("org budgets only, the smallest",
             _budgets(_budget(5, scope="repository"), _budget(40), _budget(30), _budget(1, stop=False)),
             _usage(*USAGE_ITEMS), READ),
            ("a budget not an object", _budgets(_budget(), "actions"), _usage(*USAGE_ITEMS), None),
            ("no budget that stops usage", _budgets(_budget(stop=False)), _usage(*USAGE_ITEMS), None),
            ("date malformed", _budgets(_budget()), _with(1, date="yesterday"), None),
            ("no usage yet", _budgets(_budget()), _usage(), {**READ, "net": 0.0, "through": None,
                                                             "day_gross": 0.0}),
            ("usage not a list", _budgets(_budget()), {"usageItems": {}}, None),
        ],
    )  # fmt: skip
    def test_billing_readers_take_each_shape(shape, budgets, usage, read) -> None:
        """602 R8: the readers take a budget's product as `budget_product_sku` or
        `budget_product_skus`, amounts as ints or floats and `product` in any case; they skip other
        products and count only organization budgets that stop usage, the smallest; a malformed entry
        they would count, or one they can't place, reads as no billing."""
        assert remote_gate.parse_billing(budgets, usage) == read, shape


    @pytest.mark.portable
    def test_the_warning_is_fixed_words_and_figures() -> None:
        """602 R3: every warning the forecast gives, read from replies naming an owner and a mirror,
        is one of the two fixed lines, its figures alone changing, and names neither."""
        billing = remote_gate.parse_billing(_budgets(_budget(30)), _usage(*USAGE_ITEMS))
        assert billing is not None
        said = set()
        start = remote_gate.dt.datetime(2026, 12, 25, 6, tzinfo=remote_gate.dt.UTC)
        for hours in range(0, 7 * 24, 7):
            at = start + remote_gate.dt.timedelta(hours=hours)
            for minutes in (0, 500, 1000, 3000, 9000):
                rows = _rows(((at - remote_gate.dt.timedelta(hours=2)).isoformat(), minutes))
                for net in (0, 6, 20, 29.5, 31):
                    said.add(remote_gate.forecast({**billing, "net": net}, rows, at))
        said.discard(None)
        kinds = {"spent" if "is spent" in s else "soon" for s in said}
        assert kinds == {"spent", "soon"}, said
        for line in said:
            assert remote_gate.WARN_SHAPE.match(line), line
            assert OWNER not in line and "gate-mirror" not in line and MIRROR not in line, line


    def _billing_calls(w: SimpleNamespace) -> list[list[str]]:
        return [c for c in _gh_calls(w) if any("billing" in a for a in c)]


    def _billing_world(w: SimpleNamespace, budget: float = 30, net: float = 29.5) -> None:
        """The stand-in `gh` answering the two billing reads with a budget that warns: 30, with 29.5
        of it spent and the newest complete day at 4."""
        _plan(w, budgets=[{"out": _budgets(_budget(budget))}],
              usage=[{"out": _usage(_item("2026-12-24T00:00:00Z", 4, 0),
                                    _item("2026-12-25T00:00:00Z", 1, net))}])  # fmt: skip
        (w.repo / ".git" / remote_gate.BILLING_FILE).unlink(missing_ok=True)


    @pytest.mark.parametrize(
        "cache", ["fresh figures", "fresh failure", "stale", "a new month", "another owner"]
    )
    def test_a_fresh_billing_cache_makes_no_call(world, capsys, cache) -> None:
        """602 R5: a cache under a day old, for the mirror's owner and the month now, makes no `gh`
        call, whether it holds figures or a failure; a stale one, one of another month or another
        owner reads both endpoints, each `--hostname github.com`, the usage for the UTC year and
        month, and rewrites the cache."""
        _billing_world(world)
        at = remote_gate.now()
        if cache == "fresh figures":
            _billing_cache(world, READ, at - remote_gate.dt.timedelta(hours=23))
        elif cache == "fresh failure":
            _billing_cache(world, None, at - remote_gate.dt.timedelta(hours=23))
        elif cache == "stale":
            _billing_cache(world, READ, at - remote_gate.dt.timedelta(hours=25))
        elif cache == "a new month":
            last = at.replace(day=1) - remote_gate.dt.timedelta(days=1)
            _billing_cache(world, READ, at - remote_gate.dt.timedelta(minutes=5),
                           month=last.strftime("%Y-%m"))  # fmt: skip
        else:
            _billing_cache(world, READ, owner="another-owner")
        remote_gate.budget_warning(world.repo, world.env)
        calls = _billing_calls(world)
        if cache.startswith("fresh"):
            assert calls == [], calls
            return
        assert calls == [
            ["api", f"organizations/{OWNER}/settings/billing/budgets", "--hostname", "github.com"],
            ["api", f"organizations/{OWNER}/settings/billing/usage?year={at.year}&month={at.month}",
             "--hostname", "github.com"],
        ], calls  # fmt: skip
        kept = json.loads((world.repo / ".git" / remote_gate.BILLING_FILE).read_text("utf-8"))
        assert (kept["owner"], kept["month"]) == (OWNER, at.strftime("%Y-%m")), kept
        assert kept["billing"]["budget"] == 30, kept
        remote_gate.budget_warning(world.repo, world.env)
        assert len(_billing_calls(world)) == 2, "the rewritten cache is fresh"


    WRITES = ("--method", "-X", "-f", "-F", "--field", "--raw-field", "--input")


    def test_the_billing_read_never_writes(world, capsys, fake_time) -> None:
        """602 R6: every billing call, from `run` and from `budget --fresh`, is a `gh api` GET: no
        method, field or input; no other call names a billing path."""
        _billing_world(world)
        code, out = _gate(world, capsys)
        assert code == 0, out
        assert remote_gate.main(["budget", "--fresh"]) in (0, 75)
        capsys.readouterr()
        remote_gate.budget(world.repo, world.env, fresh=True)
        calls = _billing_calls(world)
        assert len(calls) == 4, calls
        for call in calls:
            assert call[0] == "api" and "/settings/billing/" in call[1], call
            assert not set(call) & set(WRITES), call
            assert not any(a.startswith(("--method=", "-X", "--field=", "--raw-field=")) for a in call)


    @pytest.mark.parametrize(
        "how",
        ["403", "404", "410", "not json", "no fields", "timeout", "no budget that stops usage",
         "forecast raises"],
    )  # fmt: skip
    def test_a_failed_billing_read_changes_nothing(world, capsys, fake_time, monkeypatch, how) -> None:
        """602 R7: a `gh` that exits non-zero, a reply that isn't JSON or lacks its fields, a call
        that times out, no Actions budget that stops usage, or a forecast that raises: no warning, and
        the exit and every line as a run with no billing to read prints."""
        _plan(world, view=[{"out": RED_RUN}])
        code, plain = _gate(world, capsys)
        _billing_world(world)
        failed = {"code": 1, "err": f"gh: HTTP {how}: billing of {OWNER} {MIRROR}\n"}
        answers = {
            "403": {"budgets": [failed]},
            "404": {"budgets": [failed]},
            "410": {"usage": [failed]},
            "not json": {"usage": [{"out": "<html>busy</html>"}]},
            "no fields": {"budgets": [{"out": {"total_count": 1}}]},
            "timeout": {"usage": [{"sleep": 5}]},
            "no budget that stops usage": {"budgets": [{"out": _budgets(_budget(stop=False))}]},
            "forecast raises": {},
        }[how]
        plan = json.loads(world.plan.read_text(encoding="utf-8"))
        world.plan.write_text(json.dumps(plan | answers | {"view": [{"out": RED_RUN}]}))
        if how == "timeout":
            monkeypatch.setattr(remote_gate, "BILLING_TIMEOUT", 0.5)
        if how == "forecast raises":

            def raises(*args):
                raise ZeroDivisionError("a bug")

            monkeypatch.setattr(remote_gate, "forecast", raises)
        got, out = _gate(world, capsys)
        assert _billing_calls(world), "the billing was read"
        assert remote_gate.WARN_LINE not in out, out
        assert (got, _said(out)) == (code, _said(plain)) == (1, _said(plain)), out


    @pytest.mark.parametrize("outcome", ["pass", "red", "fallback"])
    def test_run_prints_the_warning_first_on_every_exit(world, capsys, fake_time, outcome) -> None:
        """602 R9: with a cache that warns, `run` prints the warning once, as its first line, before
        the push, on a 0, a 1 and a 75 alike; a red run's last line is still its run number."""
        _billing_cache(world, {"budget": 30, "net": 29.5, "through": None, "day_gross": 4})
        view = {"pass": PASSED_RUN, "red": RED_RUN,
                "fallback": _run([_job(1, "Run uv sync --group dev")])}[outcome]  # fmt: skip
        _plan(world, view=[{"out": view}])
        code, out = _gate(world, capsys)
        assert code == {"pass": 0, "red": 1, "fallback": 75}[outcome], out
        lines = out.splitlines()
        assert remote_gate.WARN_SHAPE.match(lines[0]), lines
        assert [ln for ln in lines if remote_gate.WARN_LINE in ln] == lines[:1], lines
        assert lines[1].startswith("Pushed the scratch commit"), lines
        if outcome == "red":
            assert str(RUN) in lines[-1], lines
        assert _billing_calls(world) == []


    def test_budget_prints_the_figures_and_fresh_rereads(world, capsys, monkeypatch) -> None:
        """602 R10: `budget` prints what's left, the rate a day, the run-out and reset dates and
        whether a gate would warn, through the cache, naming no owner or mirror, exit 0; `--fresh`
        reads again and rewrites the cache, so a raised budget clears the warning at once; with no
        figures it exits 75."""
        monkeypatch.chdir(world.repo)
        monkeypatch.setattr(remote_gate.os, "environ", world.env)
        _billing_world(world)
        assert remote_gate.main(["budget"]) == 0
        out = capsys.readouterr().out
        assert "warn: yes" in out and "left: $0.50" in out and "rate a day: $4.00" in out, out
        assert f"resets: {remote_gate.month_reset(remote_gate.now()).date().isoformat()}" in out, out
        assert "runs out: " in out, out
        assert OWNER not in out and "gate-mirror" not in out, out
        assert len(_billing_calls(world)) == 2
        _billing_world(world, budget=1000)
        _billing_cache(world, {"budget": 30, "net": 29.5, "through": None, "day_gross": 4})
        assert remote_gate.main(["budget"]) == 0
        assert "warn: yes" in capsys.readouterr().out, "through the cache"
        assert len(_billing_calls(world)) == 2
        assert remote_gate.main(["budget", "--fresh"]) == 0
        assert "warn: no" in capsys.readouterr().out
        assert len(_billing_calls(world)) == 4
        assert remote_gate.budget_warning(world.repo, world.env) is None, "the cache was rewritten"
        _plan(world, budgets=[{"code": 1, "err": "HTTP 403"}])
        assert remote_gate.main(["budget", "--fresh"]) == 75
        said = capsys.readouterr()
        assert "warn" not in said.out and OWNER not in said.out + said.err, said
    EOF
    uv run --group dev pytest -q tests/test_remote_gate.py -k "billing or warning or budget_prints" 2>&1 | tail -40
Exit: 0
Output:
    FAILED tests/test_remote_gate.py::test_the_warning_is_fixed_words_and_figures
    FAILED tests/test_remote_gate.py::test_a_fresh_billing_cache_makes_no_call[fresh figures]
    FAILED tests/test_remote_gate.py::test_a_fresh_billing_cache_makes_no_call[fresh failure]
    FAILED tests/test_remote_gate.py::test_a_fresh_billing_cache_makes_no_call[stale]
    FAILED tests/test_remote_gate.py::test_a_fresh_billing_cache_makes_no_call[a new month]
    FAILED tests/test_remote_gate.py::test_a_fresh_billing_cache_makes_no_call[another owner]
    FAILED tests/test_remote_gate.py::test_the_billing_read_never_writes - Assert...
    FAILED tests/test_remote_gate.py::test_a_failed_billing_read_changes_nothing[403]
    FAILED tests/test_remote_gate.py::test_a_failed_billing_read_changes_nothing[404]
    FAILED tests/test_remote_gate.py::test_a_failed_billing_read_changes_nothing[410]
    FAILED tests/test_remote_gate.py::test_a_failed_billing_read_changes_nothing[not json]
    FAILED tests/test_remote_gate.py::test_a_failed_billing_read_changes_nothing[no fields]
    FAILED tests/test_remote_gate.py::test_a_failed_billing_read_changes_nothing[timeout]
    FAILED tests/test_remote_gate.py::test_a_failed_billing_read_changes_nothing[no budget that stops usage]
    FAILED tests/test_remote_gate.py::test_a_failed_billing_read_changes_nothing[forecast raises]
    FAILED tests/test_remote_gate.py::test_run_prints_the_warning_first_on_every_exit[pass]
    FAILED tests/test_remote_gate.py::test_run_prints_the_warning_first_on_every_exit[red]
    FAILED tests/test_remote_gate.py::test_run_prints_the_warning_first_on_every_exit[fallback]
    FAILED tests/test_remote_gate.py::test_budget_prints_the_figures_and_fresh_rereads
    35 failed, 8 passed, 79 deselected in 17.67s

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_remote_gate.py")
    s = p.read_text()
    old = '''    assert code == 0, out
        assert remote_gate.main(["budget", "--fresh"]) in (0, 75)
        capsys.readouterr()
        remote_gate.budget(world.repo, world.env, fresh=True)
    '''
    new = '''    assert code == 0, out
        assert remote_gate.budget(world.repo, world.env, fresh=True) == 0
    '''
    assert old in s; s = s.replace(old, new)
    old = '''    _billing_cache(world, {"budget": 30, "net": 29.5, "through": None, "day_gross": 4})
        view = {"pass": PASSED_RUN'''
    new = '''    _billing_cache(world, {"budget": 30, "net": 31, "through": None, "day_gross": 4})
        view = {"pass": PASSED_RUN'''
    assert old in s; s = s.replace(old, new)
    old = '''    monkeypatch.chdir(world.repo)
        monkeypatch.setattr(remote_gate.os, "environ", world.env)
        _billing_world(world)
    '''
    new = '''    monkeypatch.chdir(world.repo)
        monkeypatch.setattr(remote_gate.os, "environ", world.env)
        at = remote_gate.dt.datetime(2026, 12, 15, 12, tzinfo=remote_gate.dt.UTC)
        monkeypatch.setattr(remote_gate, "now", lambda: at)
        _billing_world(world)
    '''
    assert old in s; s = s.replace(old, new)
    s = s.replace('''    assert f"resets: {remote_gate.month_reset(remote_gate.now()).date().isoformat()}" in out, out
        assert "runs out: " in out, out
    ''', '''    assert "resets: 2027-01-01" in out and "runs out: 2026-12-15" in out, out
    ''')
    p.write_text(s, newline="\n")
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 30

Command:
    uv run --group dev pytest -q -n 4 tests/test_remote_gate.py 2>&1 | tail -30
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 59%]
    ..................................................                       [100%]
    122 passed in 18.76s

### Call 31

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py -k test_forecast_warns_only_within_the_days_before_the_reset 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -5
Exit: 0
Output:
    E       AssertionError: ('lasts past the reset', "SDLC-REMOTE-WARN: the gate mirror's Actions budget runs out in about 2.5 days, on 2026-02-01, before the month resets on 2026-02-01: raising it by $-6 would carry it there")
    E       assert ("SDLC-REMOTE-WARN: the gate mirror's Actions budget runs out in about 2.5 days, on 2026-02-01, before the month resets on 2026-02-01: raising it by $-6 would carry it there" is not None) is False
    FAILED tests/test_remote_gate.py::test_forecast_warns_only_within_the_days_before_the_reset[lasts past the reset-billing0-rows0-at0-False]
    1 failed, 7 passed, 114 deselected in 0.07s

### Call 32

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py -k "test_forecast_figures" 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'left': 12.0, 'rate': 10, 'days': 1.2, 'runs_out': '2026-01-28', ...}
    E       assert (12.0, 10, 1.2) == (12, 12, 1)
    E
    E         At index 1 diff: 10 != 12

### Call 33

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py -k "test_the_warning_is_fixed_words_and_figures" 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -3
Exit: 0
Output:
    E           AssertionError: SDLC-REMOTE-WARN: the gate mirror's Actions budget is spent, so remote gates fall back here until 2027-01-01 at about 404: raising it by $404 would carry it there
    E           assert None
    E            +  where None = <built-in method match of re.Pattern object at 0x75933cc010>("SDLC-REMOTE-WARN: the gate mirror's Actions budget is spent, so remote gates fall back here until 2027-01-01 at about 404: raising it by $404 would c

### Call 34

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py -k "test_a_finished_run_logs_its_billed_minutes" 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: [{'at': '2026-11-15T11:39:57.733226+00:00', 'minutes': 7}, {'at': '2026-11-17T11:39:57.733231+00:00', 'minutes': 9}]
    E       assert [{'at': '2026...'minutes': 7}] == [{'at': '2026...'minutes': 9}]
    E
    E         At index 0 diff: {'at': '2026-11-15T11:39:57.733226+00:00', 'minutes': 7} != {'at': '2026-11-17T11:39:57.733231+00:00', 'minutes': 9}

### Call 35

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py -k "test_logging_minutes_never_changes_a_gate" 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: Pushed the scratch commit to the gate mirror (20261226T114005Z-81b77975)
    E         Remote gate run 4242 dispatched
    E         The remote gate couldn't run: OSError: no room. The gate to run here: ./check.sh --round.
    E

### Call 36

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py -k "test_a_fresh_billing_cache_makes_no_call" 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: []
    E       assert [] == [['api', 'org...'github.com']]
    E
    E         Right contains 2 more items, first extra item: ['api', 'organizations/gate-owner/settings/billing/budgets', '--hostname', 'github.com']

### Call 37

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py -k "test_the_billing_read_never_writes" 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -3
Exit: 0
Output:
    E           AssertionError: ['api', 'organizations/gate-owner/settings/billing/budgets', '--method', 'GET', '--hostname', 'github.com']
    E           assert not ({'--hostname', '--method', 'GET', 'api', 'github.com', 'organizations/gate-owner/settings/billing/budgets'} & {'--field', '--input', '--method', '--raw-field', '-F', '-X', ...})
    E            +  where {'--hostname', '--method', 'GET', 'api', 'github.com', 'organizations/gate-owner/settings/billing/budgets'} = set(['api', 'organizations/gate-owner/settings/billing/budgets', '--method', 'GET', '--hostname', 'github.co

### Call 38

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py -k "test_a_failed_billing_read_changes_nothing" 2>&1 | grep -E "^(FAILED|E  )|passed|failed" | head -4
Exit: 0
Output:
    _________ test_a_failed_billing_read_changes_nothing[forecast raises] __________
    world = namespace(repo=PosixPath('<tmp>/pytest-of-<user>/pytest-957/test...folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/pytest-of-<user>/pytest-957/test_a_failed_billing_read_cha7/plan
        def test_a_failed_billing_read_changes_nothing(world, capsys, fake_time, monkeypatch, how) -> None:
            failed = {"code": 1, "err": f"gh: HTTP {how}: billing of {OWNER} {MIRROR}\n"}

### Call 39

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py -k "test_a_failed_billing_read_changes_nothing" 2>&1 | grep -E "^FAILED|^E   .{0,160}|passed|failed" | head -6
Exit: 0
Output:
    _________ test_a_failed_billing_read_changes_nothing[forecast raises] __________
    world = namespace(repo=PosixPath('<tmp>/pytest-of-<user>/pytest-961/test...folders/77/7hp7dyv131s3j_278136t8cr0000gn/T/pytest-of-<user>/pytest-961/test_a_failed_billing_read_cha7/plan
        def test_a_failed_billing_read_changes_nothing(world, capsys, fake_time, monkeypatch, how) -> None:
            failed = {"code": 1, "err": f"gh: HTTP {how}: billing of {OWNER} {MIRROR}\n"}
                "403": {"budgets": [failed]},
                "404": {"budgets": [failed]},

### Call 40

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py -k "test_a_failed_billing_read_changes_nothing" 2>&1 | grep -E "^E |^FAILED|[0-9]+ (passed|failed)" | cut -c1-200 | head -8
Exit: 0
Output:
    E       AssertionError: The remote gate couldn't run: ZeroDivisionError: a bug. The gate to run here: ./check.sh --round.
    E
    E       assert (75, 'The rem...h --round.\n') == (1, 'Pushed t...: run 4242\n')
    E
    E         At index 0 diff: 75 != 1
    E         Use -v to get more diff
    FAILED tests/test_remote_gate.py::test_a_failed_billing_read_changes_nothing[forecast raises]
    1 failed, 7 passed, 114 deselected in 10.73s

### Call 41

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py -k "test_billing_readers_take_each_shape" 2>&1 | grep -E "^E |^FAILED|[0-9]+ (passed|failed)" | cut -c1-200 | head -5
Exit: 0
Output:
    16 passed, 106 deselected in 0.17s

### Call 42

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py -k "test_billing_readers_take_each_shape" 2>&1 | grep -E "^E |^FAILED|[0-9]+ (passed|failed)" | cut -c1-200 | head -5
Exit: 0
Output:
    E       AssertionError: product case
    E       assert {'budget': 30...y_gross': 2.0} == {'budget': 30...y_gross': 4.0}
    E
    E         Omitting 1 identical items, use -vv to show
    E         Differing items:

### Call 43

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py -k "test_run_prints_the_warning_first_on_every_exit" 2>&1 | grep -E "^E |^FAILED|[0-9]+ (passed|failed)" | cut -c1-200 | head -6
Exit: 0
Output:
    E       AssertionError: ['Pushed the scratch commit to the gate mirror (20261226T114122Z-c2df4736)', 'Remote gate run 4242 dispatched', 'SDLC-...or's Actions budget is spent, so remote gates fall back
    E       assert None
    E        +  where None = <built-in method match of re.Pattern object at 0x779a460a10>('Pushed the scratch commit to the gate mirror (20261226T114122Z-c2df4736)')
    E        +    where <built-in method match of re.Pattern object at 0x779a460a10> = re.compile("^SDLC-REMOTE-WARN: the gate mirror's Actions budget (?:runs out in about \\d+\\.\\d days, on \\d{4}-\\d{2
    E        +      where re.compile("^SDLC-REMOTE-WARN: the gate mirror's Actions budget (?:runs out in about \\d+\\.\\d days, on \\d{4}-\\d{2}-\\d{2}, before the month resets on \\d{4}-\\d{2}-\\d{2}|is
    E       AssertionError: ['Pushed the scratch commit to the gate mirror (20261226T114122Z-cb38f0ce)', 'Remote gate run 4242 dispatched', 'SDLC-...or's Actions budget is spent, so remote gates fall back

### Call 44

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py -k "test_budget_prints_the_figures_and_fresh_rereads" 2>&1 | grep -E "^E |^FAILED|[0-9]+ (passed|failed)" | cut -c1-200 | head -4
Exit: 0
Output:
    E       assert 'warn: no' in "left: $0.50\nrate a day: $4.00\nruns out: 2026-12-15\nresets: 2027-01-01\nwarn: yes\nSDLC-REMOTE-WARN: the gate mirro... out in about 0.1 days, on 2026-12-15, before the
    E        +  where "left: $0.50\nrate a day: $4.00\nruns out: 2026-12-15\nresets: 2027-01-01\nwarn: yes\nSDLC-REMOTE-WARN: the gate mirro... out in about 0.1 days, on 2026-12-15, before the month reset
    E        +    where CaptureResult(out="left: $0.50\nrate a day: $4.00\nruns out: 2026-12-15\nresets: 2027-01-01\nwarn: yes\nSDLC-REMOTE-WA...bout 0.1 days, on 2026-12-15, before the month resets on 20
    E        +      where readouterr = <_pytest.capture.CaptureFixture object at 0x1074c6930>.readouterr

### Call 45

Command:
    uv run --group dev pytest -q tests/test_remote_gate.py 2>&1 | tail -2; uv run --group dev ruff check tests/remote_gate.py tests/test_remote_gate.py; uv run --group dev ruff format --check tests/remote_gate.py tests/test_remote_gate.py
Exit: 1
Output:
    777 + ) -> tuple[dict | None, str | None]:
    778 |     """The forecast's figures and its warning for the clone at `root` now, through the cache
        |

    unformatted: File would be reformatted
        --> tests/test_remote_gate.py:1384:10
         |
    1383 |         ("within the days, before the reset", _billing(), EXAMPLE_ROWS, NOW_602, True),
         -         ("one day before the reset", _billing(budget=30, through=LATE_DAY), LATE_ROWS, LATE_602, True),
    1384 +         (
    1385 +             "one day before the reset",
    1386 +             _billing(budget=30, through=LATE_DAY),
    1387 +             LATE_ROWS,
    1388 +             LATE_602,
    1389 +             True,
    1390 +         ),
    1391 |         ("spent", _billing(net=31), EXAMPLE_ROWS, NOW_602, True),
         |

    2 files would be reformatted

### Call 46

Command:
    uv run --group dev ruff format tests/remote_gate.py tests/test_remote_gate.py && uv run --group dev ruff check tests/remote_gate.py tests/test_remote_gate.py && git diff --stat
Exit: 0
Output:
    2 files reformatted
    All checks passed!
     tests/remote_gate.py      | 375 +++++++++++++++++++++++++++++++++++++++-
     tests/test_remote_gate.py | 430 +++++++++++++++++++++++++++++++++++++++++++++-
     2 files changed, 803 insertions(+), 2 deletions(-)
    [This command modified 2 files you've previously read: tests/remote_gate.py, tests/test_remote_gate.py. Call Read before editing.]

### Call 47

Command:
    grep -n "^def _change\|^def _remote_config\|^def _build_report\|^def _gate\b\|^def _gate(\|^def _gate_landing\|^def _land_remote_config\|^def _record_lines\|^def _ledger\|^def _run(" tests/test_factory_gate.py tests/factory_helpers.py; grep -n "def _remote_config" -A 22 tests/test_factory_gate.py | head -40; grep -n "^def _gate(" -A 12 tests/test_factory_gate.py
Exit: 0
Output:
    424-    extra = f"round_check = {json.dumps(fast)}\nround_remote = {json.dumps(remote)}\n"
    425-    _gate_config(root, check, extra=extra)
    426-    _on_main(root, "[machine]\nslots = 6\n")
    427-
    428-
    429-def _seen_holds(root: Path, out: Path) -> str:
    430-    """A shell command writing every live hold's JSON, one a line, and `SDLC_CPUS` to `out`."""
    431-    holds = shlex.quote(str(factory._slot_dir(root))) + "/" + factory.run_records.HOLD_GLOB
    432-    return (
    433-        f'for f in {holds}; do cat "$f"; echo; done > {shlex.quote(str(out))}.holds; '
    434-        f'printf %s "$SDLC_CPUS" > {shlex.quote(str(out))}.cpus'
    435-    )
    436-
    437-
    438-def _read_holds(out: Path) -> tuple[list[dict], str]:
    439-    text = Path(f"{out}.holds").read_text(encoding="utf-8")
    440-    holds = [json.loads(line) for line in text.splitlines() if line.strip()]
    441-    return holds, Path(f"{out}.cpus").read_text(encoding="utf-8")
    442-
    443-

### Call 48

Command:
    sed -n 100,170p tests/factory_helpers.py; sed -n 310,335p tests/factory_helpers.py; sed -n 710,740p tests/test_factory_gate.py; sed -n 2075,2090p tests/test_factory_gate.py; grep -n "def test_.*remote.*75\|def test_a_remote" tests/test_factory_gate.py | head
Exit: 0
Output:
    def _check_rows(root: Path) -> list[dict]:
        path = _ledger(root)
        lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
        return [row for row in map(json.loads, lines) if "check" in row]


    def _attempts(root: Path, name: str = "round-1.gate.md") -> list[dict]:
        path = root / ".sdlc" / "work" / NAME / "build" / name
        return (factory.read_gate_file(path) or {"attempts": []})["attempts"]
    275:def test_a_remote_line_reads_as_the_attempts_remote(key) -> None:
    448:def test_a_remote_round_gate_holds_one_agent_slot(tmp_path, capsys, monkeypatch) -> None:
    466:def test_a_remote_round_gate_decides_on_its_own_exit(tmp_path, capsys, exit_code) -> None:
    492:def test_a_remote_fallback_runs_the_round_check_on_a_gates_share(
    520:def test_a_remote_fallback_is_one_attempt(tmp_path, capsys, monkeypatch) -> None:
    574:def test_a_remote_fallback_says_why(tmp_path, capsys, said, why) -> None:
    612:def test_a_remote_75_falls_back_even_where_75_is_busy(tmp_path, capsys) -> None:
    631:def test_a_remote_round_gate_that_edits_the_tree_fails(tmp_path, capsys) -> None:
    644:def test_a_remote_fallback_that_waits_past_the_slot_wait_parks(
    668:def test_a_remote_round_gate_never_teaches_the_gate_history(tmp_path, capsys, monkeypatch):

### Call 49

Command:
    sed -n 460,530p tests/test_factory_gate.py; grep -n "^def _attempt_lines\|^def _round_lines" -A 8 tests/test_factory_gate.py tests/factory_helpers.py | head -20
Exit: 0
Output:
    def test_a_remote_fallback_is_one_attempt(tmp_path, capsys, monkeypatch) -> None:
        """567 R5: a fallback is one attempt of a round attempt's lines alone: `Command:` and `Exit:`
        `round_check`'s, `Seconds:` the two runs' and `Waited:` the two waits' sums, its tail the
        remote's output then the round check's, and the output's `why` saying so."""
        root = _change(tmp_path)
        fast, remote = "echo round-said; sleep 0.5", "echo remote-said; sleep 0.5; exit 75"
        _remote_config(root, fast, remote)
        _build_report(root, 1)
        real = factory.machine_pool.machine_slots
        waits = {"agent": 1.5, "gate": 2.0}

    tests/test_factory_gate.py:113:def _attempt_lines(folder: Path, name: str = "round-1.gate.md") -> list[str]:
    tests/test_factory_gate.py-114-    return (folder / "build" / name).read_text(encoding="utf-8").splitlines()
    tests/test_factory_gate.py-115-
    tests/test_factory_gate.py-116-
    tests/test_factory_gate.py-117-def test_a_round_gate_runs_the_base_branchs_round_check(tmp_path, capsys) -> None:
    tests/test_factory_gate.py-118-    """321 R2: with `check` and `round_check` on the base branch, a round gate runs the base
    tests/test_factory_gate.py-119-    branch's `round_check`, never the checkout's own value."""
    tests/test_factory_gate.py-120-    root = _change(tmp_path)
    tests/test_factory_gate.py-121-    _round_config(root, "echo full-ran", "echo fast-ran")

### Call 50

Command:
    grep -n "def _utc_now" -A 4 plugins/factory/scripts/factory.py; grep -rn '"rules": None' tests/*.py | head; grep -n "def _run_time" -A 12 scripts/run_records.py | head -16; tail -30 tests/test_factory_gate.py | head -5; grep -n "^from factory_helpers import" -A 12 tests/test_factory_gate.py
Exit: 0
Output:
    2813-            row = json.loads(line)
    2814-        except ValueError:
        remote key are never weighed, whatever the figures: no `Weighed:` line, no `weighed`."""
        root = _change(tmp_path)
        for at in ("round", "land", "bisect"):
            remote_key = factory.REMOTE_PAIRS[at][0]
            _figures(root, at, 30.0, remote_key, 60.0)
    24:from factory_helpers import (
    25-    EVIDENCE,
    26-    FACTORY_PY,
    27-    FULL,
    28-    INTENT,
    29-    NAME,
    30-    PRESSURE_SAMPLES,
    31-    ROOT,
    32-    _build_report,
    33-    _change,
    34-    _commit_on_main,
    35-    _escalated,
    36-    _files,

### Call 51

Command:
    cat >> tests/test_factory_gate.py <<'EOF'


    # ------------------------------------------------- a remote's warning for the person (602)


    def _kept_warning(root: Path) -> dict | None:
        path = Path(factory._slot_dir(root)) / factory.run_records.REMOTE_WARNING
        return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


    def _held_remote(root: Path, remote: str) -> dict:
        """One remote run through `_held_run()`, as `_remote_check()` holds it."""
        machine = factory.load_config(root)[0]["machine"]
        held = {"root": root, "machine": machine, "change": NAME, "kind": "agent", "level": "normal",
                "held": 0, "step": "remote-gate", "record": root / ".sdlc" / "work" / NAME}  # fmt: skip
        return factory._held_run(held, "main", remote, 1, None, False,
                                 {"scope": "round", "remote": "round_remote"})  # fmt: skip


    def test_a_remote_warning_is_kept_and_cleared(tmp_path, capsys, monkeypatch) -> None:
        """602 R11: a remote's run keeps its last `SDLC-REMOTE-WARN:` line, control characters dropped
        and cut to `WARNING_CUT`, as `{text, remote, at}` in `REMOTE_WARNING`; a run that ended with
        none removes it, one that timed out leaves it; a file that can't be written changes nothing."""
        root = _change(tmp_path)
        long = "x" * (factory.run_records.WARNING_CUT + 50)
        remote = (
            "echo 'SDLC-REMOTE-WARN: an older line'; "
            r"printf 'SDLC-REMOTE-WARN: the budget\001 runs\302\205 low\t\n'; echo remote-ran"
        )
        _remote_config(root, "echo round-ran", remote)
        _build_report(root, 1)
        code, out = _gate(root, capsys)
        assert code == 0, out
        kept = _kept_warning(root)
        assert (kept["text"], kept["remote"]) == ("the budget runs low", "round_remote"), kept
        assert factory.run_records._run_time(kept["at"]) is not None, kept
        _held_remote(root, f"echo 'SDLC-REMOTE-WARN: {long}'")
        assert _kept_warning(root)["text"] == "x" * factory.run_records.WARNING_CUT
        monkeypatch.setattr(factory, "GATE_TIMEOUT", 0.3)
        assert _held_remote(root, "sleep 3")["exit_text"] == "timeout"
        assert _kept_warning(root)["text"] == "x" * factory.run_records.WARNING_CUT, "timed out"
        monkeypatch.setattr(factory, "GATE_TIMEOUT", 60)
        for code_ in (0, 1, 75):
            _held_remote(root, f"echo 'SDLC-REMOTE-WARN: again'; exit {code_}")
            assert _kept_warning(root)["text"] == "again", code_
            assert _held_remote(root, f"echo remote-ran; exit {code_}")["code"] == code_
            assert _kept_warning(root) is None, code_
        path = Path(factory._slot_dir(root)) / factory.run_records.REMOTE_WARNING
        path.mkdir()
        ran = _held_remote(root, "echo 'SDLC-REMOTE-WARN: unkept'; exit 1")
        assert ran["code"] == 1 and ran["warning"] == "unkept", ran
        assert path.is_dir()


    VOLATILE = ("Seconds: ", "Waited: ")


    def _warned_gate(tmp_path: Path, capsys, warn: bool, exit_code: int) -> tuple[int, dict, list, list]:
        """Change 008's round gate in `tmp_path`, its remote printing a warning or not, by a file
        beside the repo, so the command is the same, then exiting `exit_code`: the exit, output, the
        record's lines above its tail (times left out) and the ledger's rows (times left out)."""
        root = _change(tmp_path)
        if warn:
            (tmp_path / "warn.txt").write_text("SDLC-REMOTE-WARN: the budget runs low\n")
        remote = f"cat ../warn.txt 2>/dev/null; echo remote-said; exit {exit_code}"
        _remote_config(root, "echo round-said", remote)
        _build_report(root, 1)
        code, out = _gate(root, capsys)
        lines = _attempt_lines(root / ".sdlc" / "work" / NAME)
        above = [x for x in lines if not x.startswith("    ") and not x.startswith(VOLATILE)]
        rows = [{k: v for k, v in row.items() if k not in ("seconds", "at", "waited")}
                for row in map(json.loads, _ledger(root).read_text(encoding="utf-8").splitlines())]  # fmt: skip
        return code, out, above, rows


    @pytest.mark.parametrize("exit_code", [0, 1, 75])
    def test_a_remote_warning_never_changes_a_gate(tmp_path, capsys, exit_code) -> None:
        """602 R12: the same remote, with and without the line, gives the same verdict, `Exit:`,
        ledger row and record lines above the tail; only the JSON's `remote_warning` differs."""
        code, out, above, rows = _warned_gate(tmp_path / "plain", capsys, False, exit_code)
        w_code, w_out, w_above, w_rows = _warned_gate(tmp_path / "warned", capsys, True, exit_code)
        assert (w_code, w_out["verdict"], w_out["exit"]) == (code, out["verdict"], out["exit"])
        assert w_above == above, (w_above, above)
        assert w_rows == rows and rows, (w_rows, rows)
        volatile = ("seconds", "waited", "to", "remote_warning")
        assert {k: v for k, v in w_out.items() if k not in volatile} == {
            k: v for k, v in out.items() if k not in volatile
        }


    def test_gate_and_check_say_the_remote_warning(tmp_path, capsys, capfd) -> None:
        """602 R13: `gate`'s JSON carries `remote_warning` when its remote printed one, and none when
        it didn't; `check` prints one stderr line, `<change>: the remote gate warns: <text>`."""
        root = _change(tmp_path)
        remote = "echo 'SDLC-REMOTE-WARN: the budget runs low'; exit 75"
        _remote_config(root, "echo round-said", remote)
        _build_report(root, 1)
        code, out = _gate(root, capsys)
        assert code == 0 and out["remote_warning"] == "the budget runs low", out
        assert factory.cmd_check(root, "008") == 0
        err = capfd.readouterr().err.splitlines()
        assert err.count(f"{NAME}: the remote gate warns: the budget runs low") == 1, err
        other = _change(tmp_path / "plain")
        _remote_config(other, "echo round-said", "echo remote-said")
        _build_report(other, 1)
        code, out = _gate(other, capsys)
        assert code == 0 and "remote_warning" not in out, out
        assert factory.cmd_check(other, "008") == 0
        assert "warns" not in capfd.readouterr().err
    EOF
    uv run --group dev pytest -q tests/test_factory_gate.py -k "remote_warning" 2>&1 | grep -E "^E |^FAILED|[0-9]+ (passed|failed)" | cut -c1-180 | head -12
Exit: 75
Output:
    602-warn-before-actions-budget-runs-out: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 52

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py -k "remote_warning" 2>&1 | grep -E "^E |^FAILED|[0-9]+ (passed|failed)" | cut -c1-180 | head -12
Exit: 75
Output:
    602-warn-before-actions-budget-runs-out: the machine's slots stayed short for 302.1s, so the command didn't run

### Call 53

Command:
    grep -n "^from contextlib import\|^import contextlib\|suppress" plugins/factory/scripts/factory.py | head -3
Exit: 0
Output:
    143:from contextlib import ExitStack, contextmanager, nullcontext, redirect_stderr, suppress
    862:        with suppress(AttributeError, ValueError, OSError):
    2705:    with suppress(OSError, UnicodeDecodeError):

### Call 54

Command:
    grep -rn "_held_run" tests/ plugins/factory/scripts/*.py | grep -v "def _held_run" | head
Exit: 0
Output:
    tests/test_board.py:3483:def test_a_held_run_lock_marks_a_train_card_unattended(repo) -> None:
    plugins/factory/scripts/factory.py:7218:        ran = _held_run(held, base, remote, share, extra, False,
    plugins/factory/scripts/factory.py:7697:                runs.append(_held_run(held, base, remote, share, extra, land, taught))
    plugins/factory/scripts/factory.py:7704:                    runs.append(_held_run(held, base, command, cpus, extra, land, {"scope": scope}))
    plugins/factory/scripts/factory.py:7711:                runs.append(_held_run(held, base, command, cpus, extra, land, {"scope": scope}))

### Call 55

Command:
    grep -n "^RUN_TIME_FORMAT\|^def _run_time" scripts/run_records.py; grep -n "def _ago" -A 3 scripts/sdlc.py | head -5
Exit: 0
Output:
    2799:RUN_TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
    2802:def _run_time(value: object) -> datetime | None:
    8121:def _ago(seconds: float) -> str:
    8122-    """`12m`, `5h` or `3d`: how long ago, roughly."""
    8123-    minutes = max(int(seconds // 60), 0)
    8124-    if minutes < 60:

### Call 56

Command:
    sed -n 30,60p tests/test_gate_queue.py; sed -n 224,230p tests/test_gate_queue.py; sed -n 730,745p tests/test_gate_queue.py
Exit: 0
Output:
    def _tickets(root: Path) -> list[Path]:
        return sorted(_common(root).glob("sdlc-factory-gate-ticket-*"))

    def _status(root: Path, capsys, monkeypatch) -> list[str]:
        monkeypatch.chdir(root)
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
        capsys.readouterr()
        sdlc.main()
        return capsys.readouterr().out.splitlines()


    def test_status_shows_each_kind_waiting(tmp_path, capsys, monkeypatch) -> None:
        """R15, R9, 355 R15: `status` lists each live ticket in order, with its kind and weight,
        effective level, dependents and wait; no section with none; a dead ticket is left out and
        left in place, and no file is made or removed."""
        root = _change(tmp_path)
        assert not any("Gate queue" in line for line in _status(root, capsys, monkeypatch))
        where = _common(root)
        dead = _dead_ticket(root)

### Call 57

Command:
    cat >> tests/test_gate_queue.py <<'EOF'


    # ---------------------------------------------------------------- 602: a remote's warning


    def _warning_note(root: Path, text: object, at: str) -> Path:
        path = _common(root) / records.REMOTE_WARNING
        path.write_text(json.dumps({"text": text, "remote": "round_remote", "at": at}),
                        encoding="utf-8")  # fmt: skip
        return path


    def test_status_shows_the_remote_warning_with_its_age(tmp_path, capsys, monkeypatch) -> None:
        """602 R14: the last warning a host's remote printed is `machine_use()`'s `remote_warning`
        and a `⚠` line of `status`'s machine section, with its age, with nothing held or with holds;
        a missing file, or one that won't read, prints nothing; status writes nothing."""
        root = _change(tmp_path)
        assert sdlc.machine_use(root)["remote_warning"] is None
        assert not [ln for ln in _status(root, capsys, monkeypatch) if "Machine" in ln]
        three_hours = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(time.time() - 3 * 3600 - 60))
        path = _warning_note(root, "the budget runs low", three_hours)
        before = path.read_bytes()
        want = {"text": "the budget runs low", "remote": "round_remote", "at": three_hours}
        assert sdlc.machine_use(root)["remote_warning"] == want
        said = "    ⚠  [commands] round_remote warns: the budget runs low · 3h ago"
        lines = _status(root, capsys, monkeypatch)
        at = lines.index("■ Machine")
        assert lines[at + 1] == said, lines[at : at + 2]
        fds = _live_holds(root, HELD)
        try:
            lines = _status(root, capsys, monkeypatch)
        finally:
            for fd in fds:
                os.close(fd)
        [at] = [i for i, ln in enumerate(lines) if ln.startswith("■ Machine:")]
        assert said in lines[at + 1 :], lines[at:]
        assert path.read_bytes() == before, "status is read-only"
        path.write_text("{not json", encoding="utf-8")
        assert sdlc.machine_use(root)["remote_warning"] is None
        assert not [ln for ln in _status(root, capsys, monkeypatch) if "Machine" in ln]


    @pytest.mark.portable
    @pytest.mark.parametrize(
        "note",
        [
            "{", "[]", "7",
            {"text": "", "remote": "round_remote", "at": "2026-12-26T10:00:00Z"},
            {"text": 7, "remote": "round_remote", "at": "2026-12-26T10:00:00Z"},
            {"text": "x" * (records.WARNING_CUT + 1), "remote": "round_remote",
             "at": "2026-12-26T10:00:00Z"},
            {"text": "low\x1b[31m", "remote": "round_remote", "at": "2026-12-26T10:00:00Z"},
            {"text": "low", "remote": "round remote; rm", "at": "2026-12-26T10:00:00Z"},
            {"text": "low", "remote": None, "at": "2026-12-26T10:00:00Z"},
            {"text": "low", "remote": "round_remote", "at": "yesterday"},
            {"text": "low", "remote": "round_remote"},
        ],
    )  # fmt: skip
    def test_read_remote_warning_refuses_bad_shapes(note) -> None:
        """602 R14: a note that isn't an object, or whose text is empty, too long or holds a control
        character, whose remote isn't a key's shape, or whose time won't read, is None."""
        text = note if isinstance(note, str) else json.dumps(note)
        assert records.read_remote_warning(text) is None
        good = {"text": "x" * records.WARNING_CUT, "remote": "round_remote",
                "at": "2026-12-26T10:00:00Z"}  # fmt: skip
        assert records.read_remote_warning(json.dumps(good)) == good
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 58

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py tests/test_gate_queue.py -k "remote_warning" 2>&1 | grep -E "^E |^FAILED|[0-9]+ (passed|failed)" | cut -c1-200 | head -20
Exit: 0
Output:
    12 passed, 326 deselected in 1.55s

### Call 59

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py tests/test_gate_queue.py -k "remote_warning" -v 2>&1 | grep -E "PASS|FAIL|ERROR|SKIP" | cut -c1-150 | head -20
Exit: 0
Output:
    (Bash completed with no output)

### Call 60

Command:
    uv run --group dev pytest tests/test_factory_gate.py tests/test_gate_queue.py -k "remote_warning" -v -p no:xdist 2>&1 | tail -25 | cut -c1-160
Exit: 0
Output:
    cachedir: .pytest_cache
    rootdir: <path-to-clone>/.claude/worktrees/602-warn-before-actions-budget-runs-out
    configfile: pyproject.toml
    plugins: xdist-3.8.0
    collecting ... collected 338 items / 326 deselected / 12 selected

    tests/test_gate_queue.py::test_status_shows_the_remote_warning_with_its_age PASSED [  8%]
    tests/test_gate_queue.py::test_read_remote_warning_refuses_bad_shapes[{] PASSED [ 16%]
    tests/test_gate_queue.py::test_read_remote_warning_refuses_bad_shapes[[]] PASSED [ 25%]
    tests/test_gate_queue.py::test_read_remote_warning_refuses_bad_shapes[7] PASSED [ 33%]
    tests/test_gate_queue.py::test_read_remote_warning_refuses_bad_shapes[note3] PASSED [ 41%]
    tests/test_gate_queue.py::test_read_remote_warning_refuses_bad_shapes[note4] PASSED [ 50%]
    tests/test_gate_queue.py::test_read_remote_warning_refuses_bad_shapes[note5] PASSED [ 58%]
    tests/test_gate_queue.py::test_read_remote_warning_refuses_bad_shapes[note6] PASSED [ 66%]
    tests/test_gate_queue.py::test_read_remote_warning_refuses_bad_shapes[note7] PASSED [ 75%]
    tests/test_gate_queue.py::test_read_remote_warning_refuses_bad_shapes[note8] PASSED [ 83%]
    tests/test_gate_queue.py::test_read_remote_warning_refuses_bad_shapes[note9] PASSED [ 91%]
    tests/test_gate_queue.py::test_read_remote_warning_refuses_bad_shapes[note10] PASSED [100%]

    ====================== 12 passed, 326 deselected in 0.58s ======================

### Call 61

Command:
    uv run --group dev pytest tests/test_factory_gate.py -k "remote_warning" -p no:xdist -q 2>&1 | tail -15 | cut -c1-200
Exit: 0
Output:
    235 deselected in 0.05s

### Call 62

Command:
    tail -5 tests/test_factory_gate.py; grep -n "remote_warning" tests/test_factory_gate.py | head -3; wc -l tests/test_factory_gate.py
Exit: 0
Output:
            code, out = _run(capfd, factory.cmd_gate, root, "008", True, case == "build")
            name = "land-1.build.md" if case == "build" else "land-1.gate.md"
        assert code == (1 if case == "leak" else 0), out
        lines = _attempt_lines(folder, name)
        assert not [x for x in lines if x.startswith("Weighed:")] and "weighed" not in out, lines
        3145 tests/test_factory_gate.py

### Call 63

Command:
    cat >> tests/test_factory_gate.py <<'EOF'


    # ------------------------------------------------- a remote's warning for the person (602)


    def _kept_warning(root: Path) -> dict | None:
        path = Path(factory._slot_dir(root)) / factory.run_records.REMOTE_WARNING
        return json.loads(path.read_text(encoding="utf-8")) if path.exists() else None


    def _held_remote(root: Path, remote: str) -> dict:
        """One remote run through `_held_run()`, as `_remote_check()` holds it."""
        machine = factory.load_config(root)[0]["machine"]
        held = {"root": root, "machine": machine, "change": NAME, "kind": "agent", "level": "normal",
                "held": 0, "step": "remote-gate", "record": root / ".sdlc" / "work" / NAME}  # fmt: skip
        return factory._held_run(held, "main", remote, 1, None, False,
                                 {"scope": "round", "remote": "round_remote"})  # fmt: skip


    def test_a_remote_warning_is_kept_and_cleared(tmp_path, capsys, monkeypatch) -> None:
        """602 R11: a remote's run keeps its last `SDLC-REMOTE-WARN:` line, control characters dropped
        and cut to `WARNING_CUT`, as `{text, remote, at}` in `REMOTE_WARNING`; a run that ended with
        none removes it, one that timed out leaves it; a file that can't be written changes nothing."""
        root = _change(tmp_path)
        long = "x" * (factory.run_records.WARNING_CUT + 50)
        remote = (
            "echo 'SDLC-REMOTE-WARN: an older line'; "
            r"printf 'SDLC-REMOTE-WARN: the budget\001 runs\302\205 low\t\n'; echo remote-ran"
        )
        _remote_config(root, "echo round-ran", remote)
        _build_report(root, 1)
        code, out = _gate(root, capsys)
        assert code == 0, out
        kept = _kept_warning(root)
        assert (kept["text"], kept["remote"]) == ("the budget runs low", "round_remote"), kept
        assert factory.run_records._run_time(kept["at"]) is not None, kept
        _held_remote(root, f"echo 'SDLC-REMOTE-WARN: {long}'")
        assert _kept_warning(root)["text"] == "x" * factory.run_records.WARNING_CUT
        monkeypatch.setattr(factory, "GATE_TIMEOUT", 0.3)
        assert _held_remote(root, "sleep 3")["exit_text"] == "timeout"
        assert _kept_warning(root)["text"] == "x" * factory.run_records.WARNING_CUT, "timed out"
        monkeypatch.setattr(factory, "GATE_TIMEOUT", 60)
        for code_ in (0, 1, 75):
            _held_remote(root, f"echo 'SDLC-REMOTE-WARN: again'; exit {code_}")
            assert _kept_warning(root)["text"] == "again", code_
            assert _held_remote(root, f"echo remote-ran; exit {code_}")["code"] == code_
            assert _kept_warning(root) is None, code_
        path = Path(factory._slot_dir(root)) / factory.run_records.REMOTE_WARNING
        path.mkdir()
        ran = _held_remote(root, "echo 'SDLC-REMOTE-WARN: unkept'; exit 1")
        assert ran["code"] == 1 and ran["warning"] == "unkept", ran
        assert path.is_dir()


    VOLATILE = ("Seconds: ", "Waited: ")


    def _warned_gate(tmp_path: Path, capsys, warn: bool, exit_code: int) -> tuple:
        """Change 008's round gate in `tmp_path`, its remote printing a warning or not, by a file
        beside the repo, so the command is the same, then exiting `exit_code`: the exit, output, the
        record's lines above its tail (times left out) and the ledger's rows (times left out)."""
        root = _change(tmp_path)
        if warn:
            (tmp_path / "warn.txt").write_text("SDLC-REMOTE-WARN: the budget runs low\n")
        remote = f"cat ../warn.txt 2>/dev/null; echo remote-said; exit {exit_code}"
        _remote_config(root, "echo round-said", remote)
        _build_report(root, 1)
        code, out = _gate(root, capsys)
        lines = _attempt_lines(root / ".sdlc" / "work" / NAME)
        above = [x for x in lines if not x.startswith("    ") and not x.startswith(VOLATILE)]
        rows = [
            {k: v for k, v in row.items() if k not in ("seconds", "at", "waited")}
            for row in map(json.loads, _ledger(root).read_text(encoding="utf-8").splitlines())
        ]
        return code, out, above, rows


    @pytest.mark.parametrize("exit_code", [0, 1, 75])
    def test_a_remote_warning_never_changes_a_gate(tmp_path, capsys, exit_code) -> None:
        """602 R12: the same remote, with and without the line, gives the same verdict, `Exit:`,
        ledger row and record lines above the tail; only the JSON's `remote_warning` differs."""
        code, out, above, rows = _warned_gate(tmp_path / "plain", capsys, False, exit_code)
        w_code, w_out, w_above, w_rows = _warned_gate(tmp_path / "warned", capsys, True, exit_code)
        assert (w_code, w_out["verdict"], w_out["exit"]) == (code, out["verdict"], out["exit"])
        assert w_above == above, (w_above, above)
        assert w_rows == rows and rows, (w_rows, rows)
        volatile = ("seconds", "waited", "to", "remote_warning")
        assert {k: v for k, v in w_out.items() if k not in volatile} == {
            k: v for k, v in out.items() if k not in volatile
        }
        assert w_out["remote_warning"] == "the budget runs low" and "remote_warning" not in out


    def test_gate_and_check_say_the_remote_warning(tmp_path, capsys, capfd) -> None:
        """602 R13: `gate`'s JSON carries `remote_warning` when its remote printed one, and none when
        it didn't; `check` prints one stderr line, `<change>: the remote gate warns: <text>`."""
        root = _change(tmp_path)
        remote = "echo 'SDLC-REMOTE-WARN: the budget runs low'; exit 75"
        _remote_config(root, "echo round-said", remote)
        _build_report(root, 1)
        code, out = _gate(root, capsys)
        assert code == 0 and out["remote_warning"] == "the budget runs low", out
        assert factory.cmd_check(root, "008") == 0
        err = capfd.readouterr().err.splitlines()
        assert err.count(f"{NAME}: the remote gate warns: the budget runs low") == 1, err
        other = _change(tmp_path / "plain")
        _remote_config(other, "echo round-said", "echo remote-said")
        _build_report(other, 1)
        code, out = _gate(other, capsys)
        assert code == 0 and "remote_warning" not in out, out
        assert factory.cmd_check(other, "008") == 0
        assert "warns" not in capfd.readouterr().err
    EOF
    uv run --group dev pytest tests/test_factory_gate.py -k "remote_warning" -p no:xdist -q 2>&1 | grep -E "^E |^FAILED|[0-9]+ (passed|failed)" | cut -c1-200 | head -20
Exit: 0
Output:
    E       cannot use capfd and capsys at the same time
    E       AssertionError: ([{'change': '008-reopen-drafts', 'record': 'build/round-1.evidence.md', 'sha256': '31dd619f4344da610516a7439e8dfa45dd...ts', 'record': 'build/round-1.gate.md', 'sha256': '28ba
    E       assert ([{'change': '...174b75ea7e8'}] == [{'change': '...a68fb43ff3e'}]
    E
    E         At index 1 diff: {'change': '008-reopen-drafts', 'record': 'build/round-1.gate.md', 'sha256': '928cd85bc02e880c2ae2575d5ba5e0dc4ab140a2bfcdab18b09b1174b75ea7e8'} != {'change': '008-reopen-dr
    E         Use -v to get more diff)
    E       AssertionError: ([{'change': '008-reopen-drafts', 'record': 'build/round-1.evidence.md', 'sha256': '31dd619f4344da610516a7439e8dfa45dd...ts', 'record': 'build/round-1.gate.md', 'sha256': 'ad5c
    E       assert ([{'change': '...d06c4ffacb6'}] == [{'change': '...35aabaf4f69'}]
    E
    E         At index 1 diff: {'change': '008-reopen-drafts', 'record': 'build/round-1.gate.md', 'sha256': 'cbd7e2c32c38779d7404ac3fe4d10256847f9b50d1d2510eb124ed06c4ffacb6'} != {'change': '008-reopen-dr
    E         Use -v to get more diff)
    E       AssertionError: ([{'change': '008-reopen-drafts', 'record': 'build/round-1.evidence.md', 'sha256': '31dd619f4344da610516a7439e8dfa45dd...ts', 'record': 'build/round-1.gate.md', 'sha256': 'ee79
    E       assert ([{'change': '...a6745a441f2'}] == [{'change': '...256096d3440'}]
    E
    E         At index 1 diff: {'change': '008-reopen-drafts', 'record': 'build/round-1.gate.md', 'sha256': '1d3554693278f8d5217a66f6912ebd9bb07d899c122cfb5a75fcda6745a441f2'} != {'change': '008-reopen-dr
    E         Use -v to get more diff)
    FAILED tests/test_factory_gate.py::test_a_remote_warning_never_changes_a_gate[0]
    FAILED tests/test_factory_gate.py::test_a_remote_warning_never_changes_a_gate[1]
    FAILED tests/test_factory_gate.py::test_a_remote_warning_never_changes_a_gate[75]
    3 failed, 1 passed, 235 deselected, 1 error in 3.05s

### Call 64

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_gate.py")
    s = p.read_text()
    old = '''    record's lines above its tail (times left out) and the ledger's rows (times left out)."""'''
    new = '''    record's lines above its tail (times left out) and the ledger's rows (the hash of the record
        they vouch for, whose tail and times differ, left out)."""'''
    assert old in s; s = s.replace(old, new)
    old = '''        {k: v for k, v in row.items() if k not in ("seconds", "at", "waited")}'''
    new = '''        {k: v for k, v in row.items() if k not in ("seconds", "at", "waited", "sha256")}'''
    assert old in s; s = s.replace(old, new)
    old = '''def test_gate_and_check_say_the_remote_warning(tmp_path, capsys, capfd) -> None:'''
    new = '''def test_gate_and_check_say_the_remote_warning(tmp_path, capfd) -> None:'''
    assert old in s; s = s.replace(old, new)
    seg_start = s.index(new)
    seg = s[seg_start:]
    seg = seg.replace("code, out = _gate(root, capsys)", "code, out = _gate(root, capfd)").replace("code, out = _gate(other, capsys)", "code, out = _gate(other, capfd)")
    s = s[:seg_start] + seg
    p.write_text(s, newline="\n")
    EOF
    uv run --group dev pytest tests/test_factory_gate.py -k "remote_warning" -p no:xdist -q 2>&1 | grep -E "^E |^FAILED|[0-9]+ (passed|failed)" | cut -c1-200 | head -20
Exit: 0
Output:
    5 passed, 235 deselected in 3.24s

### Call 65

Command:
    uv run --group dev pytest tests/test_factory_gate.py -k "test_a_remote_warning_is_kept_and_cleared" -p no:xdist -q 2>&1 | grep -E "^E |[0-9]+ (passed|failed)" | cut -c1-200 | head -4
Exit: 0
Output:
    E       TypeError: 'NoneType' object is not subscriptable
    1 failed, 239 deselected in 0.44s

### Call 66

Command:
    uv run --group dev pytest tests/test_factory_gate.py -k "test_a_remote_warning_is_kept_and_cleared" -p no:xdist -q 2>&1 | grep -E "^E |[0-9]+ (passed|failed)" | cut -c1-200 | head -4
Exit: 0
Output:
    E       AssertionError: no note was kept
    E       assert None is not None
    1 failed, 239 deselected in 0.41s

### Call 67

Command:
    uv run --group dev pytest tests/test_factory_gate.py -k "test_a_remote_warning_never_changes_a_gate" -p no:xdist -q 2>&1 | grep -E "^E |[0-9]+ (passed|failed)" | cut -c1-200 | head -4
Exit: 0
Output:
    E       AssertionError: (['GATE: PASS', '', '## Attempt 1', '', 'Verdict: PASS', 'Command: cat ../warn.txt 2>/dev/null; echo remote-said; exit...PASS', '', '## Attempt 1', '', 'Verdict: PASS', 'Comman
    E       assert ['GATE: PASS'... exit 0', ...] == ['GATE: PASS'... exit 0', ...]
    E
    E         At index 10 diff: 'Warned: yes' != 'Build: ca35f8849ec564d7'

### Call 68

Command:
    uv run --group dev pytest tests/test_factory_gate.py -k "test_gate_and_check_say_the_remote_warning" -p no:xdist -q 2>&1 | grep -E "^E |[0-9]+ (passed|failed)" | cut -c1-200 | head -4
Exit: 0
Output:
    E       AssertionError: ["008-reopen-drafts: [commands] round_remote couldn't run (exit 75), so [commands] check runs here"]
    E       assert 0 == 1
    E        +  where 0 = <built-in method count of list object at 0x107a36fc0>('008-reopen-drafts: the remote gate warns: the budget runs low')
    E        +    where <built-in method count of list object at 0x107a36fc0> = ["008-reopen-drafts: [commands] round_remote couldn't run (exit 75), so [commands] check runs here"].count

### Call 69

Command:
    uv run --group dev pytest tests/test_gate_queue.py -k "test_status_shows_the_remote_warning_with_its_age" -p no:xdist -q 2>&1 | grep -E "^E |[0-9]+ (passed|failed)" | cut -c1-200 | head -4
Exit: 0
Output:
    E       ValueError: '■ Machine' is not in list
    1 failed, 102 deselected in 0.62s

### Call 70

Command:
    uv run --group dev pytest tests/test_gate_queue.py -k "test_status_shows_the_remote_warning_with_its_age" -p no:xdist -q 2>&1 | grep -E "^E |[0-9]+ (passed|failed)" | cut -c1-200 | head -4
Exit: 0
Output:
    E       AssertionError: no machine section for a warning alone
    E       assert '■ Machine' in ['<tmp>/pytest-of-<user>/pytest-1073/test_status_shows_the_remot...', '■ Designing: 1', '    008  T2 design    86d
    1 failed, 102 deselected in 0.40s

### Call 71

Command:
    uv run --group dev pytest tests/test_gate_queue.py -k "test_read_remote_warning_refuses_bad_shapes" -p no:xdist -q 2>&1 | grep -E "^E |^FAILED|[0-9]+ (passed|failed)" | cut -c1-200 | head -4
Exit: 0
Output:
    E       assert {'text': 'low\x1b[31m', 'remote': 'round_remote', 'at': '2026-12-26T10:00:00Z'} is None
    E        +  where {'text': 'low\x1b[31m', 'remote': 'round_remote', 'at': '2026-12-26T10:00:00Z'} = <function read_remote_warning at 0x109a263e0>('{"text": "low\\u001b[31m", "remote": "round_remote",
    E        +    where <function read_remote_warning at 0x109a263e0> = records.read_remote_warning
    FAILED tests/test_gate_queue.py::test_read_remote_warning_refuses_bad_shapes[note6]

### Call 72

Command:
    sed -n 20,140p tests/test_factory_spike.py; sed -n 421,460p tests/test_factory_spike.py
Exit: 0
Output:
        notes after, and with none they start with the seed's heading; one row; the worktree, branch,
        state, findings and `shown` gone, the records kept."""
        root, asked, code, out = _ended(tmp_path, capsys, notes=before)
        assert code == 0 and out["refusals"] == [], out
        notes = (root / NOTES).read_text(encoding="utf-8")
        assert notes.endswith(asked["section"]) and notes.count("## From a spike") == 1
        if before is None:
            assert notes.startswith(f"# {IDEA} — Keep reopened drafts\n\n## From a spike")
        else:
            assert notes.startswith(before)
        assert [r["kept"] for r in _rows(root)] == [True]
        _cleaned(root)


    # The steps of an end in order, each a function `--end` runs once the answer is recorded.
    END_STEPS = ("_spike_answer", "_spike_append", "_spike_row", "_spike_remove_tree",
                 "_spike_drop_branch", "_spike_clear")  # fmt: skip


    @needs_uv

### Call 73

Command:
    cat >> tests/test_factory_spike.py <<'EOF'


    # ---------------------------------------------------------------- 602 R17: names from the id


    @needs_uv
    def test_a_spike_names_its_branch_and_worktree_from_its_id(tmp_path, capsys) -> None:
        """602 R17 (nit 2026-12-26-21): every reader builds the spike's branch and worktree from its
        id, never from `state.json`: with the state naming another branch and worktree, both real,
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
    EOF
    uv run --group dev pytest tests/test_factory_spike.py -k "test_a_spike_names_its_branch_and_worktree_from_its_id" -p no:xdist -q 2>&1 | grep -E "^E |^FAILED|[0-9]+ (passed|failed)" | cut -c1-200 | head -6
Exit: 0
Output:
    E       AssertionError: {'seed': '2026-12-04-34', 'state': 'open', 'refusals': [], 'worktree': '<tmp>/pytest-of-<user>/pytest-1077/test_a_spike_na
    E       assert ('/private/va...other-branch') == ('/private/va...026-12-04-34')
    E
    E         At index 0 diff: '<tmp>/pytest-of-<user>/pytest-1077/test_a_spike_names_its_branch_0/host/.claude/worktrees/elsewhere' != '/private/var/
    E         Use -v to get more diff
    FAILED tests/test_factory_spike.py::test_a_spike_names_its_branch_and_worktree_from_its_id

### Call 74

Command:
    grep -n 'state\["worktree"\]\|state\["branch"\]\|state.get("branch")\|state.get("worktree")' plugins/factory/scripts/factory.py; uv run --group dev pytest tests/test_factory_spike.py -p no:xdist -q 2>&1 | grep -E "^E |^FAILED|[0-9]+ (passed|failed)" | cut -c1-200 | head -6
Exit: 0
Output:
    41 passed in 17.83s

### Call 75

Command:
    uv run --group dev pytest tests/test_factory_spike.py -k test_a_spike_names_its_branch_and_worktree_from_its_id -p no:xdist -q 2>&1 | grep -E "^E |[0-9]+ (passed|failed)" | cut -c1-200 | head -4
Exit: 0
Output:
    E       AssertionError: {'seed': '2026-12-04-34', 'answer': 'keep', 'appended': True, 'row': {'seed': '2026-12-04-34', 'started': '2026-12-26T12:14:38Z', 'ended': '2026-12-26T12:14:38Z', 'kept': True,
    E       assert (1 == 0)
    1 failed, 40 deselected in 1.09s

### Call 76

Command:
    grep -n "SDLC-REMOTE-CHECK" docs/REFERENCE.md plugins/factory/README.md docs/CONTRIBUTING.md | head; grep -n "round gate off this machine" docs/CONTRIBUTING.md; grep -n "What sdlc reads and writes of the factory's" -A 40 plugins/factory/README.md | grep -n "CLAUDE_SEEN"
Exit: 0
Output:
    docs/REFERENCE.md:850:its check took, which your remote command may print on a line of its own, `SDLC-REMOTE-CHECK:
    plugins/factory/README.md:470:  overhead, the median of the remote's last 20 runs' seconds less the `SDLC-REMOTE-CHECK:
    docs/CONTRIBUTING.md:224:prints `SDLC-REMOTE-CHECK: <seconds>`, the longest job's span over its gate steps, and the factory
    177:### The round gate off this machine
    29:1998-- **The `claude` version the newest per-command session ran under** (`CLAUDE_SEEN`), for

### Call 77

Command:
    sed -n 840,860p docs/REFERENCE.md; echo ----; sed -n 460,480p plugins/factory/README.md; echo ----; sed -n 1994,2004p plugins/factory/README.md; echo ----; sed -n 177,240p docs/CONTRIBUTING.md
Exit: 0
Output:
    can't run.

    Each remote runs first only when it pays (575). After a verdict of 0 or 1, `remote_gate.py`
    prints `SDLC-REMOTE-CHECK: <seconds>`, the longest job's span over its gate steps, and the factory
    keeps the remote's overhead, its whole time less that, beside each local gate's own time in the
    machine history. Where a step's local time is under twice its remote's overhead, the local
    command runs here instead, the attempt saying `Weighed: … so here`; with fewer than five of either
    figure, the remote runs first. This repo's gates run minutes against a minute or so of overhead,
    so they stay remote, each attempt saying `Weighed: … so remote` once the figures exist.

    While the remote runs, the factory's gate holds one agent slot of the machine's pool, not a
    gate's share, so other changes' gates and agents start beside it, and its rows of the machine's
    use (`step: remote-gate`) never size a gate that runs here.

    What still runs here: the validates, a gate whose remote couldn't run, the builder's and
    reviewers' own commands, acceptance checks and ship by hand. CI's `check.yml` is unchanged.
    Nothing the helper prints names the mirror, since a gate record's tail is committed with the
    change and reaches the public repo at close.

    To set it up, once per clone (the setting is shared by every worktree and never committed):

### Call 78

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_modules.py")
    s = p.read_text()
    old = '''"TRAIN_LOG", "SUPERVISOR_LEDGER", "CLAUDE_SEEN", "HOLD_NAME", "MACHINE_READING",'''
    new = '''"TRAIN_LOG", "SUPERVISOR_LEDGER", "CLAUDE_SEEN", "REMOTE_WARNING", "HOLD_NAME",
                 "MACHINE_READING",'''
    assert s.count(old) == 1; s = s.replace(old, new)
    p.write_text(s, newline="\n")
    EOF
    sed -n 3030,3040p tests/test_modules.py
Exit: 0
Output:
        readme = (ROOT / "plugins" / "factory" / "README.md").read_text(encoding="utf-8")
        mechanism = readme.split("\n## Mechanism\n", 1)[1].split("\n## ", 1)[0]
        assert f"\n{CORES_READS_HEADING}\n" in mechanism, "the section isn't under ## Mechanism"
        section = mechanism.split(f"\n{CORES_READS_HEADING}\n", 1)[1].split("\n#", 1)[0]
        names = ("AUTOPILOT_STATE", "AUTOPILOT_RUN_LOCK", ".sdlc/reports/autopilot/", "TRAIN_STATE",
                 "TRAIN_LOG", "SUPERVISOR_LEDGER", "CLAUDE_SEEN", "REMOTE_WARNING", "HOLD_NAME",
                 "MACHINE_READING",
                 "BUSY_GLOB", "runs/owed.md", "runs/step.md", "runs/land-step.md", "train_of()",
                 "missing owed record", ".sdlc/reports/seeds/", ".sdlc/reports/shots/",
                 "_vouch()", "_note_cause()", "_take_hold()")  # fmt: skip
        missing = [name for name in names if name not in section]

### Call 79

Command:
    uv run --quiet --script scripts/sdlc.py accept 602 2>&1 | tail -15
Exit: 0
Output:
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "13d6dfd69116efbac1efba8ac14c39789e885ecd",
      "problems": [],
      "warnings": []
    }

### Call 80

Command:
    git grep -n 'run \[--full\|remote_gate.py run\b\|remote_gate.py shard' -- README.md docs plugins/factory/README.md AGENTS.md | head; echo ---; git grep -n '"weighed"\|`weighed`' -- README.md docs plugins/factory/README.md | head; echo ---; git grep -n '`rules`\|by_admission' -- README.md docs plugins/factory/README.md | head
Exit: 0
Output:
    docs/CONTRIBUTING.md:179:`./check.sh --round --remote` runs `tests/remote_gate.py run` first. It makes a throwaway commit
    docs/CONTRIBUTING.md:184:`pytest --round` (`remote_gate.py shard`), and the first also runs `ruff check` and `ruff format
    docs/CONTRIBUTING.md:211:`[commands] land_remote`, is `remote_gate.py run --full`: the runners run the whole of pytest,
    docs/CONTRIBUTING.md:215:`remote_gate.py run --failed`, whose scratch commit carries them one a `Failed:` line under its
    docs/CONTRIBUTING.md:232:its push, `remote_gate.py run` reads the mirror owner's budgets and this month's usage report, at
    ---
    ---
    docs/REFERENCE.md:2992:are never one. `rules` gives `{kind, at_start, at_end, added, removed, missing_at}` for

### Call 81

Command:
    awk '/^def cmd_gate\(/,/"""$/' plugins/factory/scripts/factory.py | grep -n "weighed\|\`remote\`\|575\|600" 
Exit: 0
Output:
    27:    names it as `remote`; a fallback's ends them with `Fallback: <why>`, the remote's own reason
    28:    (`remote_reason()`, 600), which its `why` ends with too. Each remote runs first only when it
    29:    pays (575, `remote_pays()`): a step whose local figure is under `REMOTE_PAYS` times its
    31:    weighed with both figures says how in a `Weighed:` line before where `Remote:` stands (the
    32:    output's `weighed`), with a `why` when kept here. PASS only on exit 0, within `GATE_TIMEOUT`,

### Call 82

Command:
    awk '/^def cmd_gate\(/,/"""$/' plugins/factory/scripts/factory.py | sed -n 30,40p; uv run --group dev ruff format --check . ; uv run --group dev ruff check .
Exit: 1
Output:
    3739 +         CONTROL_RE.search(said)
    3740 +         or not isinstance(remote, str)
    3741 +         or not REMOTE_KEY_RE.fullmatch(remote)
    3742 +     ):
    3743 |         return None
         |

    1 file would be reformatted, 497 files already formatted
    E501 Line too long (101 > 100)
        --> scripts/run_records.py:3738:101
         |
    3736 |     if not isinstance(said, str) or not said.strip() or len(said) > WARNING_CUT:
    3737 |         return None
    3738 |     if CONTROL_RE.search(said) or not isinstance(remote, str) or not REMOTE_KEY_RE.fullmatch(remote):
         |                                                                                                     ^
    3739 |         return None
    3740 |     if _run_time(at) is None:
         |

    Found 1 error.

### Call 83

Command:
    uv run --group dev ruff format --check . && uv run --group dev ruff check . && git status --short
Exit: 0
Output:
    498 files already formatted
    All checks passed!
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/remote_gate.py
     M tests/test_factory_gate.py
     M tests/test_factory_spike.py
     M tests/test_gate_queue.py
     M tests/test_modules.py
     M tests/test_remote_gate.py
    ?? .sdlc/work/602-warn-before-actions-budget-runs-out/

### Call 84

Command:
    rm -r /tmp/602-capture && cd <path-to-clone>/.claude/worktrees/602-warn-before-actions-budget-runs-out && uv run --group dev pytest -q -p no:xdist tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py tests/test_gate_queue.py tests/test_feature_map.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 82%]
    ........................................................................ [ 92%]
    ......................................................                   [100%]
    702 passed in 69.31s (0:01:09)

### Call 85

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_remote_gate.py -k "budget_prints or main_refuses" 2>&1 | tail -2
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 120 deselected in 0.87s

### Call 86

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 602 2>&1 | tail -25
Exit: 0
Output:
    remote-gate-time 16.950 tests/test_factory_decisions.py
    remote-gate-time 1.273 tests/test_factory_eval.py
    remote-gate-time 36.206 tests/test_factory_spike.py
    remote-gate-time 15.883 tests/test_factory_sweep.py
    remote-gate-time 4.854 tests/test_feature_map.py
    remote-gate-time 23.986 tests/test_gate_queue.py
    remote-gate-time 0.069 tests/test_git_harness.py
    remote-gate-time 0.584 tests/test_indicators.py
    remote-gate-time 3.241 tests/test_next_up.py
    remote-gate-time 66.474 tests/test_pr_reading.py
    remote-gate-time 121.237 tests/test_record_pull_request.py
    remote-gate-time 16.341 tests/test_release_lifecycle.py
    remote-gate-time 2.607 tests/test_ship_marker.py
    remote-gate-time 5.016 tests/test_suite_shape.py
    remote-gate-time 3.144 tests/test_update.py
    remote-gate-time 1.883 tests/test_upstream.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_suite_shape.py::test_no_test_takes_a_fixture_it_never_uses - AssertionError: drop the argument:
    Remote gate red (red at gate (4): pytest): run 51946519585

### Call 87

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_suite_shape.py -k test_no_test_takes_a_fixture_it_never_uses 2>&1 | grep -E "^E " | head -10
Exit: 0
Output:
    E       AssertionError: drop the argument:
    E         test_remote_gate.py: test_a_fresh_billing_cache_makes_no_call: capsys
    E       assert ['test_remote...call: capsys'] == []
    E
    E         Left contains one more item: 'test_remote_gate.py: test_a_fresh_billing_cache_makes_no_call: capsys'
    E         Use -v to get more diff

### Call 88

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_suite_shape.py tests/test_remote_gate.py -k "fixture_it_never_uses or fresh_billing_cache" 2>&1 | tail -2
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed, 122 deselected in 3.01s

### Call 89

Command:
    common=$(git rev-parse --path-format=absolute --git-common-dir); ls -la "$common"/remote-gate-billing.json "$common"/remote-gate-billed.jsonl "$common"/sdlc-factory-remote-warning.json 2>&1 | awk '{print $NF}'; python3 -I -c 'import json,sys; d=json.load(open(sys.argv[1])); print(d["remote"], d["at"], d["text"][:90])' "$common/sdlc-factory-remote-warning.json" 2>&1 | head -2
Exit: 0
Output:
    directory
    <path-to-clone>/.git/remote-gate-billed.jsonl
    <path-to-clone>/.git/remote-gate-billing.json
    Traceback (most recent call last):
      File "<string>", line 1, in <module>

### Call 90

Command:
    common=$(git rev-parse --path-format=absolute --git-common-dir); python3 -I -c 'import json,sys; d=json.load(open(sys.argv[1])); print("month", d["month"], "at", d["at"], "figures" if d["billing"] else "failed read")' "$common/remote-gate-billing.json"; wc -l < "$common/remote-gate-billed.jsonl"
Exit: 0
Output:
    month 2026-12 at 2026-12-26T12:17:20.876953+00:00 figures
           1

### Call 91

Command:
    uv run --quiet --group dev python tests/remote_gate.py budget
Exit: 0
Output:
    left: $18.46
    rate a day: $14.08
    runs out: 2026-12-27
    resets: 2027-01-01
    warn: yes
    SDLC-REMOTE-WARN: the gate mirror's Actions budget runs out in about 1.3 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $59 would carry it there

### Call 92

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 602 > /tmp/602-check.log 2>&1; echo "exit $?"; head -3 /tmp/602-check.log | cut -c1-80; tail -6 /tmp/602-check.log
Exit: 0
Output:
    exit 0
    602-warn-before-actions-budget-runs-out: weighed check 439.4s here, round_remote
    SDLC-REMOTE-WARN: the gate mirror's Actions budget runs out in about 1.3 days, o
    Pushed the scratch commit to the gate mirror (20261226T122509Z-475bcd92)

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 93

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_remote_gate.py tests/test_factory_spike.py
Exit: 0
Output:
    ........................................................................ [ 44%]
    ........................................................................ [ 88%]
    ...................                                                      [100%]
    163 passed in 97.39s (0:01:37)

### Call 94

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_gate.py tests/test_gate_queue.py -k "remote_warning"
Exit: 0
Output:
    .................                                                        [100%]
    17 passed, 326 deselected in 8.33s

### Call 95

Command:
    uv run --quiet --script scripts/sdlc.py accept 602 > /dev/null && echo accepted
Exit: 0
Output:
    accepted

### Call 96

Command:
    uv run --quiet --script scripts/sdlc.py accept 602
Exit: 0
Output:
      "checks": [
        {
          "name": "The budget warning is documented",
          "command": "for f in docs/REFERENCE.md plugins/factory/README.md docs/CONTRIBUTING.md; do grep -q 'SDLC-REMOTE-WARN:' \"$f\" || exit 1; done && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'admin:org' && tr -s '[:space:]' '
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "13d6dfd69116efbac1efba8ac14c39789e885ecd",
      "problems": [],
      "warnings": []
    }

### Call 97

Command:
    git status --short && git rev-parse HEAD
Exit: 0
Output:
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/remote_gate.py
     M tests/test_factory_gate.py
     M tests/test_factory_spike.py
     M tests/test_gate_queue.py
     M tests/test_modules.py
     M tests/test_remote_gate.py
    ?? .sdlc/work/602-warn-before-actions-budget-runs-out/
    13d6dfd69116efbac1efba8ac14c39789e885ecd

### Call 98

Command:
    rm -f /tmp/602-check.log
Exit: 0
Output:
    (Bash completed with no output)

## Run 2

Session: 217a9009-a794-440c-b5c9-e6761d27749e
Task: mend
Replaced: 257703b4489df138

### Call 1

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_modules.py tests/test_windows.py tests/test_nothing_local.py tests/test_gate_queue.py tests/test_feature_map.py
Exit: 0
Output:
    ........................................................................ [ 10%]
    ........................................................................ [ 20%]
    ........................................................................ [ 30%]
    ........................................................................ [ 41%]
    ........................................................................ [ 51%]
    ........................................................................ [ 61%]
    ........................................................................ [ 71%]
    ........................................................................ [ 82%]
    ........................................................................ [ 92%]
    ......................................................                   [100%]
    702 passed in 78.19s (0:01:18)

### Call 2

Command:
    uv run --group dev ruff format --check .
Exit: 0
Output:
    506 files already formatted

### Call 3

Command:
    uv run --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 4

Command:
    uv run --quiet --group dev python tests/remote_gate.py budget
Exit: 0
Output:
    left: $18.30
    rate a day: $14.08
    runs out: 2026-12-27
    resets: 2027-01-01
    warn: yes
    SDLC-REMOTE-WARN: the gate mirror's Actions budget runs out in about 1.3 days, on 2026-12-27, before the month resets on 2027-01-01: raising it by $59 would carry it there

### Call 5

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_remote_gate.py tests/test_factory_spike.py
Exit: 0
Output:
    ........................................................................ [ 44%]
    ........................................................................ [ 88%]
    ...................                                                      [100%]
    163 passed in 124.41s (0:02:04)

### Call 6

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_factory_gate.py tests/test_gate_queue.py -k "remote_warning"
Exit: 0
Output:
    .................                                                        [100%]
    17 passed, 326 deselected in 5.74s

### Call 7

Command:
    uv run --quiet --script scripts/sdlc.py accept 602
Exit: 0
Output:
      "checks": [
        {
          "name": "The budget warning is documented",
          "command": "for f in docs/REFERENCE.md plugins/factory/README.md docs/CONTRIBUTING.md; do grep -q 'SDLC-REMOTE-WARN:' \"$f\" || exit 1; done && tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'admin:org' && tr -s '[:space:]' '
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "13d6dfd69116efbac1efba8ac14c39789e885ecd",
      "problems": [],
      "warnings": []
    }


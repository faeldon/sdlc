# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c995a0c3-e111-48d5-9604-376a1fe75f15
Task: build

### Call 1

Command:
    cd .sdlc/work/539-plain-numbered-requirements && ls -R . && cat intent.md spec.md plan.md; cat decisions.md notes.md checks.md entries.md 2>/dev/null; git log --oneline -3; git status --short
Exit: 0
Output:
    have `requirement_items()` read items with it only when the section has no `REQ_ITEM_RE` match,
    giving each the id `R<n>` and its `<n>.` marker as its prefix. `amend_spec()` then numbers the new
    item from those ids too and writes `<k>.` when the last item's prefix holds no `R<n>`, so the added
    line keeps the list's shape; check `move_spec()` and `rewrite_spec()` keep a plain prefix as they
    keep an `R<n>.` one, and that `REQ_ID_RE`'s scan of the section counts plain items where it has to.
    Name the plain shape in each docstring. Tests: a plain-numbered spec through each edit, a mixed
    spec read as today, and a `verdicts` reading past a `change R<n> to:` answer.

    For the nit, `instruct --set` takes `--clear check|name` (repeatable); each adds that key as None
    to the `set` row, which `run_records.instruction_state()` already applies field by field, and the
    refusals above. The instruct skill's "For a change" step passes `--clear <part>` for a part its
    preview showed as `none`, and its sentence offering a close and a new line goes.

    Nits taken in: 2026-12-22-28.
    cat: spec.md: No such file or directory
    cat: plan.md: No such file or directory
    5620207e File 2026-12-23-15
    3458f14b File 2026-12-23-14
    3e73b7b4 Update 2026-12-23-9
    ?? ./

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/539-plain-numbered-requirements && grep -n "REQ_ITEM_RE\|REQ_ID_RE\|requirement_items\|def move_spec\|def amend_spec\|def rewrite_spec\|cmd_instruct_set\|instruct_set\|REQUIREMENTS_RE\|_REQ" -r plugins/factory/scripts scripts tests | head -80; grep -n "def requirements" -B25 -A40 scripts/metrics.py
Exit: 0
Output:
    2190-                body = re.sub(r"^[-*+]\s+", "", body).removeprefix("**")
    2191-                found.setdefault(current, []).append(body)
    2192-            elif current and (not line.strip() or line[:1].isspace()):
    2193-                found[current].append(line)
    2194-            else:
    2195-                current = None
    2196-        return {k: " ".join(" ".join(v).split()) for k, v in found.items()}
    2197-
    2198-    return items(REQ_ITEM_RE) or items(REQ_PLAIN_RE)
    2199-
    2200-
    2201-def _drift(draft: str, spec: str) -> int:
    2202-    """The lines added plus the lines removed in a line diff of `draft` against `spec`."""
    2203-    diff = list(difflib.unified_diff(draft.splitlines(), spec.splitlines(), lineterm=""))
    2204-    return sum(1 for line in diff[2:] if line[:1] in "+-")
    2205-
    2206-
    2207-def spec_line(spec: str | None, counts: dict | None, tier: int) -> str | None:
    2208-    """The `Sdlc-Spec` line of a Tier 2 change, from its committed `spec.md` and
    2209-    `run_records.spec_counts()`' result: `requirements=` and `model=` always, every other

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/539-plain-numbered-requirements && cat plugins/factory/skills/instruct/SKILL.md; grep -n "how to check\|\"check\"\|'check'\|--set\|instruct" plugins/factory/scripts/factory.py | head -120; grep -n "def instruction_state" -A60 scripts/run_records.py; grep -rn "instruct --set\|--set S" --include=*.md . | grep -v "^./.sdlc/work\|worktrees" | head -20
Exit: 0
Output:
    619-    the record over, so a mend it names is newer than the stop beside it. Never raises."""
    620-    try:
    621-        rec = read_step((folder / STEP).read_text(encoding="utf-8", errors="replace"))
    622-    except OSError:
    623-        return None
    624-    if not rec or rec["step"] != "mend" or not rec["since"]:
    625-        return None
    626-    since = datetime.strptime(rec["since"], "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=UTC)
    627-    deadline = datetime.fromtimestamp(since.timestamp() + AGENT_TIMEOUT, UTC)
    628-    return {
    plugins/factory/README.md:963:standing instruction, applied as written. `instruct --set S<n> --rank <n|none>` re-ranks a line, or,
    plugins/factory/skills/instruct/SKILL.md:164:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --set <S<n>> --rank <n>
    docs/FEATURES.md:83:- **`instruct`**: the person's instructions about the factory's queue, across changes or before a change exists (*land 430 alone first*, *refactor the deploy handling*), recorded through `/sdlc-factory:instruct` and kept
    docs/REFERENCE.md:2769:  `instruct --set S<n> --rank <n|none>`, with or without the check or name file, appends `{"kind":
    .sdlc/work/539-plain-numbered-requirements/intent.md:37:Taken in with it, nit 2026-12-22-28: `factory.py instruct --set` can replace a supervisor ledger
    .sdlc/work/539-plain-numbered-requirements/intent.md:55:- `factory.py instruct --set S<n> --clear check` (or `--clear name`, either or both) sets that part
    .sdlc/work/539-plain-numbered-requirements/intent.md:92:- `instruct --set` stays the person's write, refused in an agent's session; `--clear` is refused
    .sdlc/work/539-plain-numbered-requirements/intent.md:114:For the nit, `instruct --set` takes `--clear check|name` (repeatable); each adds that key as None
    .sdlc/work/inbox.md:42:## [2026-12-22-28] [nit] `instruct --set` can't clear a line's check words or name
    .sdlc/work/inbox.md:44:Left undone by 531-instruct-skill, filed as a nit when it landed: `factory.py instruct --set` can replace a line's how-to-check words or its name but never clear one: an empty file is skipped. The instruct skill says

### Call 4

Command:
    sed -n 465,512p plugins/factory/scripts/factory.py; sed -n 3360,3540p plugins/factory/scripts/factory.py; sed -n 7476,7535p plugins/factory/scripts/factory.py; sed -n 7600,7855p plugins/factory/scripts/factory.py
Exit: 0
Output:
        arg("--rank", help="1 at the top; with --set, `none` unranks it"),
        arg("--clarified", action="store_true", help="the words file holds a text the person "
            "approved as shown, and .sdlc/reports/instruction-from.md their own words"),
    )  # fmt: skip
    def cli_instruct(root: Path, args) -> int:
        alone = args.list or args.close or args.hook
        if alone and (args.names is not None or args.rank is not None or args.clarified) or (
            args.set and (args.names is not None or args.clarified)
        ):  # fmt: skip
            why = "--names, --rank and --clarified go with a new line; --set takes --rank alone"
            return emit({"refusals": [why]}, 1)
        if args.hook:
            return cmd_instruct_hook(root)
        if args.list:
            return cmd_instruct_list(root)
        if args.close:
            return cmd_instruct_close(root, args.close)
        if args.set:
            return cmd_instruct_set(root, args.set, args.rank)
        return cmd_instruct(root, args.names, args.rank, args.clarified)

### Call 5

Command:
    sed -n 490,790p plugins/factory/scripts/run_state.py; grep -n "R<n>\|R\\\\d\|R(\\\\d" plugins/factory/scripts/*.py scripts/run_records.py scripts/sdlc.py | head -150
Exit: 0
Output:
    plugins/factory/scripts/factory.py:3404:    `text.splitlines(keepends=True)`), its prefix (marker and `R<n>.`), its text with the prefix
    plugins/factory/scripts/factory.py:4517:    `move R<n> to Verification` (241 R15), or `change R<n> to:` or `drop R<n>` (517 R15), is the
    plugins/factory/scripts/factory.py:4854:    - `move`: the person answered `moving`, a blocking decision, `move R<n> to Verification`, on
    plugins/factory/scripts/factory.py:4858:    - `rewrite`: the person answered `rewriting`, a blocking decision, `change R<n> to: <words>`
    plugins/factory/scripts/factory.py:4859:      or `drop R<n>`, on a Tier 2 change whose spec doesn't show it yet: run `rewrite`, then
    plugins/factory/scripts/factory.py:5498:    there) to `text`, before the write, its `id` the line `said` (`R<n>` or `D<n>`), for a stop
    plugins/factory/scripts/factory.py:7342:# The person's direction line `tell` appends, and any `R<n>` line it counts past.
    plugins/factory/scripts/factory.py:7343:R_LINE_RE = re.compile(r"^- \[[ x]\] R(\d+) \(")
    plugins/factory/scripts/factory.py:7376:    `direction`, `- [x] R<n> (person, direction): <words>` at the end, `<n>` one past the highest
    plugins/factory/scripts/factory.py:7423:        # text, the person's words saying `R<n> (`, is none.
    plugins/factory/scripts/factory.py:7927:PATCH_WORDS_RE = re.compile(r"^- \[x\] (R\d+) \(person, patch\): (.+?)\s*$")
    plugins/factory/scripts/factory.py:8308:DIRECTION_RE = re.compile(r"^- \[x\] (R\d+) \(person, direction\): (.+?)\s*$")
    plugins/factory/scripts/landing.py:291:FIX_WORDS_RE = re.compile(r"^- \[x\] (R\d+) \(person, fix\): (.+?)\s*$")
    plugins/factory/scripts/landing.py:3602:    """The fix change `folder` carries from an earlier landing (400 R3): `{"ask": "R<n>", "words":
    plugins/factory/scripts/patch_round.py:332:        why = "there is nothing to build: the round needs the person's words (--words R<n>)"
    plugins/factory/scripts/train.py:1338:# fix)` line (`R<n>`), in its folder: the next landing shows it and makes it again (400 R2–R5).
    scripts/run_records.py:75:REVISION_RE = re.compile(r"^- \[x\] (R\d+) \(person, revise\): (.+?)\s*$")
    scripts/run_records.py:1153:PATCH_DIRECTION_RE = re.compile(r"^DIRECTION: (R\d+)\s*$")
    scripts/run_records.py:2386:    (`build/round-<N>.md`), as a sorted list of their leading `R<n>` ids, or their whole text where
    scripts/run_records.py:2422:                ident = re.match(r"R\d+(?![\w-])", m.group(1))

### Call 6

Command:
    sed -n 1,75p tests/test_supervisor.py; grep -n "instruct_set\|def test.*set\|_set(" tests/test_supervisor.py; grep -n "amend_spec\|move_spec\|rewrite_spec\|^def test.*\(amend\|rewrite\|move\|add_a_req\|drop\)\|^def _\|_SPEC = " tests/test_factory_loop.py; sed -n 955,975p plugins/factory/README.md; sed -n 2755,2785p docs/REFERENCE.md; grep -n "Requirements" -A12 templates/spec.md; grep -n "instruct" tests/test_skills.py tests/test_factory_skills.py tests/*skill* | head -40
Exit: 0
Output:
    tests/test_skills.py:3163:    """What follows `factory.py instruct` in each bash command of `text` that runs it."""
    tests/test_skills.py:3164:    calls = [c.partition("factory.py instruct")[1:] for c in _block_commands(text)]
    tests/test_skills.py:3168:def test_instruct_can_run_only_config_and_instruct() -> None:
    tests/test_skills.py:3172:        ["Read", "Write", "AskUserQuestion", f"{prefix}config *)", f"{prefix}instruct *)"]
    tests/test_skills.py:3176:def test_instruct_writes_nothing_before_its_wait() -> None:
    tests/test_skills.py:3178:    `instruct` it runs is `--list`."""
    tests/test_skills.py:3179:    before, _ = _instruct_around_the_wait()
    tests/test_skills.py:3181:    assert _instruct_calls(before) == ["--list"]
    tests/test_skills.py:3184:def test_instruct_previews_every_part_of_the_line() -> None:
    tests/test_skills.py:3185:    """531 R4: a new line's preview holds each part `instruct` records under its own label, an
    tests/test_skills.py:3195:def test_instruct_asks_four_questions_and_no_other() -> None:
    tests/test_skills.py:3204:def test_instruct_writes_every_file_the_command_reads() -> None:
    tests/test_skills.py:3207:    _, after = _instruct_around_the_wait()
    tests/test_skills.py:3216:def test_instruct_runs_each_form_and_puts_no_words_on_a_command_line() -> None:
    tests/test_skills.py:3217:    """531 R7: every form of `instruct` the skill needs is in a bash block, and a block's only
    tests/test_skills.py:3220:    assert sorted(_instruct_calls(text)) == sorted([
    tests/test_skills.py:3232:def test_instruct_with_no_words_lists_and_stops() -> None:
    tests/test_skills.py:3233:    """531 R8: a bare `/sdlc-factory:instruct` is a read."""
    tests/test_skills.py:3234:    before, _ = _instruct_around_the_wait()
    tests/test_skills.py:3240:def test_instruct_names_the_step_that_acts() -> None:

### Call 7

Command:
    sed -n 1755,1835p tests/test_factory_loop.py; sed -n 1840,1935p tests/test_factory_loop.py;  sed -n 2560,2950p tests/test_factory_loop.py; sed -n 305,330p tests/test_supervisor.py; sed -n 370,425p tests/test_supervisor.py; sed -n 585,640p tests/test_supervisor.py; sed -n 820,850p tests/test_supervisor.py; sed -n 3139,3260p tests/test_skills.py
Exit: 0
Output:
        "## Alternatives rejected\n\nNone.\n"
    )
    MOVED_SPEC = (
        "---\nid: 008\nkind: spec\n---\n\n# 008 — keep drafts · spec\n\n## Requirements\n\n"
        "R1. Saving a draft twice keeps one draft, and `test_one_draft` fails on a second.\n\n"
        "R2. Moved to Verification by D1: the person checks it, not the factory.\n"
        "R3. A draft older than 30 days is gone, and `test_old_drafts` fails if one stays.\n\n"
        "## Design\n\nA table.\n\n## Verification\n\n```bash\n./check.sh\n```\n\n"
        "- R2 (moved by D1), the person's to check: The drafts list reads well on a phone, judged by "
        "eye at 375 pixels wide.\n\n"
        "## Alternatives rejected\n\nNone.\n"
    )


    @pytest.mark.portable
    def test_a_requirement_ends_at_a_heading() -> None:
        """Nit 2026-12-04-6: an item ends at a heading line of any level, as `requirement_items()`
        says, even with no blank line before it; a `#` that opens no heading is the item's text."""
    ...
    </persisted-output>

### Call 8

Command:
    git grep -n "instruct --set\|R<n>\.\|how-to-check words or a new name\|new how-to-check words" -- ':!.sdlc/work' ':!CHANGELOG.md' ; git grep -n "REQ_PLAIN\|plain-numbered\|requirement_items" -- ':!.sdlc/work'; for s in 533 534 535 537; do git log --all --oneline -1 -- "*.sdlc/work/$s-*/spec.md"; done; grep -n "def exclusive\|def arg\b\|def arg(" -A14 plugins/factory/scripts/factory.py; ls .sdlc/reports 2>/dev/null; for f in $(ls -d <path-to-clone>/.claude/worktrees/53*/.sdlc/work/53*/spec.md); do echo "== $f"; sed -n '/^## Requirements/,/^## Design/p' $f | head -25; done
Exit: 0
Output:
    tracker answered about a pull request, and when. "On" means `[git] land = "pr"` with a tracker that
    reads pull requests. New tests go in `tests/test_pr_reading.py`, on `tests/test_pull_request.py`'s
    helpers and the fake `gh`, unless a requirement names another file.

    **What a proposed change's line says**

    R1. `status`'s line and the board card give GitHub's state, the step and the link. One parametrized
    test sets each state on the fake `gh` and reads both places. It fails if the words differ between
    them or the link is missing. The rows, for change 001:

    | GitHub says | The line |
    |---|---|
    | open, no review | `in review: /sdlc:close 001 once it has merged` |
    | approved twice, checks passing | `approved by 2, checks passing: /sdlc:close 001 once it has merged` |
    | one approval, more required | `in review, approved by 1 so far: …` |
    | checks running | `in review, checks running: …` |
    | changes requested | `changes requested: make them, then /sdlc:ship 001 and /sdlc:close 001` |
    | checks failing | `in review, checks failing: fix them, then /sdlc:ship 001 and /sdlc:close 001` |
    | conflicting | `in review, conflicts with its base: /sdlc:ship 001, then /sdlc:close 001` |
    | behind | `in review, behind its base: /sdlc:close 001 brings it up to date` |

### Call 9

Command:
    sed -n 1788,1935p tests/test_factory_loop.py;  sed -n 2560,2730p tests/test_factory_loop.py
Exit: 0
Output:
    def test_amend_refuses_autopilots_line_and_tier_1(tmp_path, capsys) -> None:
        """378 R12: refused, writing nothing, for a line autopilot decided (saying so) and for a
        Tier 1 change."""
        root = _amend_run(tmp_path, AMEND_LINE.replace("→ decided:", "→ decided by autopilot:"))
        spec = root / ".sdlc" / "work" / NAME / "spec.md"
        code, out = _amend(root, capsys)
        assert code == 1 and "autopilot" in out["refusals"][0], out
        assert spec.read_bytes() == MOVE_SPEC.encode("utf-8")
        root = _amend_run(tmp_path / "tier1")
        intent = root / ".sdlc" / "work" / NAME / "intent.md"
        intent.write_text(intent.read_text(encoding="utf-8").replace("tier: 2", "tier: 1"), "utf-8")
        code, out = _amend(root, capsys)
        assert code == 1 and "Tier 2" in out["refusals"][0], out


    # ------------------------------------------------------- a requirement changed or dropped (517)

    REWRITE_Q = "The person's direction contradicts R2. Change it?"
    CHANGE_WORDS = "The drafts list fits 320 pixels wide, and `test_narrow` fails on a wider one."
    CHANGE_LINE = (

### Call 10

Command:
    sed -n 2730,2950p tests/test_factory_loop.py; sed -n 3022,3045p docs/REFERENCE.md
Exit: 0
Output:
    never unchanged.

    Where a Tier 2 spec failed goes on the line after it, on each Tier 2 change's `Close` commit (never
    a dropped one's): `Sdlc-Spec: requirements=<n> model=<m> revisions=<n> drift=<lines>
    drift_reqs=<n> drift_ids=R<a>,R<b> untestable=<n> escalations=<n> escalations_cited=<n>
    restarts=<n> restarts_cited=<n>`, read from the change's branch alone, so a change measured from
    history gets it too. `requirements` counts the `R<n>.` items of `spec.md`'s `## Requirements`
    (its top-level `<n>.` items when it has none). `model` is the spec-writer's, from its
    `runs/costs.jsonl` rows (`,`-joined when it ran on several), `unknown` for a run that recorded
    none, and `hand` for a spec written with `/sdlc:spec`. It gets `requirements` and `model` alone,
    the run's own fields when the factory built it, and `drift`, `drift_reqs` and `drift_ids`, built
    by the factory or not, when its intent has a `spec_hash:` line. `/sdlc:spec` runs `sdlc.py mark-spec <NNN>` from the change's worktree after its yes,
    which writes `spec.md` into git's object store (`git hash-object -w`) and its blob id onto that line, replacing an earlier
    one, and refuses, writing nothing, on the base branch, for another change, a change that isn't
    Tier 2, one shipped or dropped, and a missing or unfilled `spec.md`. Close drifts the landed spec
    against that blob (0 when it is the same blob); a blob `git gc` has since pruned leaves the drift
    fields out.
    `revisions` is the person's `(person, revise)` lines before the draft's yes. `drift` is the lines
    added and removed between the approved `runs/spec-draft.md` (a hand spec's `spec_hash:` blob) and
    the landed `spec.md`, and

### Call 11

Command:
    sed -n 305,330p tests/test_supervisor.py; sed -n 370,425p tests/test_supervisor.py; sed -n 585,640p tests/test_supervisor.py; sed -n 820,850p tests/test_supervisor.py; sed -n 3139,3260p tests/test_skills.py; sed -n 935,950p plugins/factory/README.md; git grep -n "cli_instruct\|\"--set\"" tests | head; git show 4a788c17a --stat | head -5; git log --all --format=%h -3 -- '.sdlc/work/<537>*/spec.md'
Exit: 0
Output:
    milestones*), how-to-check words from what the repo has, the rank if you gave one, and the changes
    and seeds your words name, then asks one question that shows the line as it will be recorded:
    nothing is written before your yes, and `edit it` changes any part. The same skill renames, re-ranks
    (`--rank S<n> <n|none>`) or closes (`--close S<n>`) a line, or gives it new how-to-check words, each
    behind its own question; with no words it lists the open lines and writes nothing. You can also just
    tell the supervisor in plain words: it follows the same rules, and asks the same question, in its
    own session. An instruction that needs a hold or a direction has that recorded first, by its own
    step. The build question offers a hold only when the change already waits on another and no builder
    has started on it; otherwise the line is recorded alone, and stops nothing.

    On your yes the skill writes your words, free form and of any length, to
    tests/test_supervisor.py:172:    want = ["--clarified", "--close", "--hook", "--list", "--names", "--rank", "--set"]
    tests/test_supervisor.py:179:    ["--set", "S1", "--names", "8"], ["--set", "S1", "--clarified"], ["--list", "--clarified"],
    commit 4a788c17a14ebb542c378cbefb50ac8ebf68428f
    Author: James Faeldon <111378+altcoder@users.noreply.github.com>
    Date:   Wed Dec 23 04:38:07 2026 +0800

        A change in review can be picked up on another machine from its remote branch
    21eb7825c
    a56b38220

### Call 12

Command:
    grep -n "def read_instructions" -A62 scripts/run_records.py; sed -n 158,200p tests/test_supervisor.py; git grep -n "added by D\|changed by D\|one past the highest\|numbered item" -- docs plugins/factory/README.md plugins/factory/skills plugins/factory/prompts plugins/factory/agents guide templates; ls plugins/factory/scripts plugins/factory/prompts; git grep -n "nstruct" -- evals .sdlc/PRODUCT.md docs/PROCESS.md docs/CONTRIBUTING.md | head
Exit: 0
Output:
    spec.md
    train-resolve.md

    plugins/factory/scripts:
    autopilot.py
    evidence.py
    factory.py
    holding.py
    landing.py
    machine_pool.py
    parking.py
    patch_round.py
    run_state.py
    train.py
    docs/PROCESS.md:35:  build -->|factory| fbuild["/sdlc-factory:build<br/>calls: config, start, fresh, seed, open-seed, agent, gate, verdicts, carry, decisions, stage, hold, tell, instruct, move, amend, rewrite<br/>builder, reviewers, arbiter
    docs/PROCESS.md:37:  instruct["/sdlc-factory:instruct, at any time<br/>calls: config, instruct<br/>writes: a line of the supervisor ledger"] --> winstruct["WAIT: /sdlc-factory:instruct"]
    docs/PROCESS.md:38:  winstruct -.->|what the supervisor picks next| fbuild
    docs/PROCESS.md:47:  test -->|factory batch| land["/sdlc-factory:land<br/>calls: config, train, land-check, accept, cases, sdlc-path, instruct<br/>ships and closes each change in a train, the gate at its tip"]
    evals/intent-product/graders/judgment.md:5:The output is the run's trace, one message a line. Judge only the agent's own text (the `text` blocks of `assistant` messages), never the skill's instructions, the prompt or a tool's output. PASS i
    evals/intent/graders/judgment.md:5:The output is the run's trace, one message a line. Judge only the agent's own text (the `text` blocks of `assistant` messages), never the skill's instructions, the prompt or a tool's output. PASS if, befor

### Call 13

Command:
    cat > .sdlc/work/539-plain-numbered-requirements/plan.md <<'E'
    # 539 — The factory edits a spec whose requirements are numbered 1., 2., … · plan

    Tier 1: the intent's Approach is the spec. This plan is here because it touches several files.

    ## Files to change

    - `plugins/factory/scripts/factory.py`: `requirement_items()`, `amend_spec()`, `rewrite_spec()`
      and the patterns beside `REQ_ITEM_RE`; `cmd_instruct_set()`, `cli_instruct()` and the argument.
      `move_spec()` works as it is, since it writes the item's own prefix. `run_state.py`'s readers
      all go through `requirement_items()`, so they need nothing.
    - `plugins/factory/skills/instruct/SKILL.md`: its change step and its write step.
    - Docs that restate either: `plugins/factory/README.md`, `docs/REFERENCE.md`, `docs/FEATURES.md`,
      `plugins/factory/skills/build/answers.md`.
    - Tests: `tests/test_factory_loop.py`, `tests/test_supervisor.py`, `tests/test_skills.py`.

    `run_records.instruction_state()` already applies a null part, so it is reused unchanged.

    ## What the code showed

    - **When a section is plain.** `REQ_ITEM_RE` misses `R1:` and `**R1**`, shapes a spec may hold
      beside a plain sub-list. The constraint says any `R<n>` item keeps today's reading, so the plain
      reading also needs no line shaped as such an id (`REQ_SHAPE_RE`). A wrapped line of prose opening
      `R3 says` is no item and doesn't count.
    - **Where a rewritten block ends.** `rewrite_spec()` stops at the next `R<n>` id. On a plain spec it
      must stop at the next `<n>.` item, or a change would swallow the items straight under it.
    - **Words that carry an id.** An answer `change R2 to: R2. …` would put an `R2.` in a plain list,
      and every other item would vanish at the next reading. On a plain spec the words' own leading
      `R<n>.` is left out.

    ## Work order

    1. The plain reading and the four edits, with `verdicts`.
    2. `instruct --set --clear`, then the skill's step.
    3. The docs.

    ## Tests

    - The reading, and a section with any `R<n>` item read as today: `test_a_plain_list_*`.
    - Each edit through its function, and `verdicts` past a change: `test_*_plain_*` in
      `tests/test_factory_loop.py`.
    - `--clear` for each part, both, and its refusals: `tests/test_supervisor.py`. The skill's form of
      it: `tests/test_skills.py`.

    ## Rollback

    `git revert` undoes it all. A `set` row with a null part stays in the ledger, and older code reads
    it already.
    E
    python3 - <<'E'
    import re
    p='tests/test_factory_loop.py'; s=open(p,encoding='utf-8').read()
    i=s.index('@pytest.mark.portable\ndef test_changing_an_added_requirement_never_adds_it_again')
    new='''# ---------------------------------------------------- a spec numbered `1.`, `2.`, `3.` (539)


    def _plain(spec: str) -> str:
        """`spec` with each `R<n>.` item's marker written `<n>.`, as the template's scaffold has it."""
        return re.sub(r"(?m)^R(\\d+)\\. ", r"\\1. ", spec)


    PLAIN_SPEC = _plain(MOVE_SPEC)


    @pytest.mark.portable
    def test_a_plain_list_reads_as_requirements() -> None:
        """539: with no `R<n>` item, each top-level `<n>.` item is `R<n>`, its marker the prefix, the
        same items close measures; an indented list, a bare marker and a line of prose opening with
        another requirement's id are none."""
        spec = PLAIN_SPEC.replace(
            "judged by eye at 375 pixels wide.\\n",
            "judged by eye, as\\n  R1 says:\\n  1. at 375 pixels wide\\n4.\\n",
        )
        items = factory.requirement_items(spec)
        assert [(x["id"], x["prefix"]) for x in items] == [("R1", "1."), ("R2", "2."), ("R3", "3.")]
        assert items[1]["text"] == "The drafts list reads well on a phone, judged by eye, as R1 says:"
        assert list(sdlc.metrics.requirements(spec)) == ["R1", "R2", "R3"]


    @pytest.mark.portable
    @pytest.mark.parametrize(
        "first, ids",
        [("R1. ", ["R1"]), ("3. R3. ", ["R3"]), ("- **R1.** ", ["R1"]), ("R1: ", []),
         ("**R1** ", []), ("- R1 (nit a). ", [])],
    )  # fmt: skip
    def test_a_plain_list_beside_an_id_is_no_requirement(first, ids) -> None:
        """539: a section holding any `R<n>` item, in whatever shape, reads as it did before: its
        plain lists are its items' own."""
        spec = f"## Requirements\\n\\n{first}Saving keeps:\\n1. one draft\\n2. its date\\n"
        assert [x["id"] for x in factory.requirement_items(spec)] == ids


    @pytest.mark.portable
    def test_move_keeps_a_plain_number() -> None:
        """539: a moved item keeps its `<n>.`, every other byte as `move` leaves an `R<n>.` spec."""
        assert factory.move_spec(PLAIN_SPEC, "R2", "D1") == _plain(MOVED_SPEC)


    @pytest.mark.portable
    def test_amend_adds_a_plain_number_to_a_plain_list() -> None:
        """539: the added item is `<k>.`, one past the highest wherever that stands, and never an
        `R<k>.`, even when the words open with an id of their own."""
        want = (_plain(AMENDED_SPEC), "R4")
        assert factory.amend_spec(PLAIN_SPEC, AMEND_WORDS, "D1") == want
        assert factory.amend_spec(PLAIN_SPEC, f"R4. {AMEND_WORDS}", "D1") == want
        out = factory.amend_spec(PLAIN_SPEC.replace("\\n1. Saving", "\\n9. Saving"), AMEND_WORDS, "D1")
        assert out[1] == "R10" and f"\\n10. {AMEND_WORDS} (added by D1)\\n" in out[0], out


    @pytest.mark.portable
    @pytest.mark.parametrize("words", [CHANGE_WORDS, f"R2. {CHANGE_WORDS}"], ids=["words", "with-id"])
    def test_change_keeps_a_plain_number(words) -> None:
        """539: a changed item keeps its `<n>.` and the item straight under it, and words that open
        with an id of their own never turn the list into an `R<n>.` one. Its sub-list, and a wrapped
        line there opening with an id, are its own."""
        want = _plain(CHANGED_SPEC)
        assert factory.rewrite_spec(PLAIN_SPEC, "R2", "change", words, "D1") == want
        nested = PLAIN_SPEC.replace("375 pixels wide.\\n", "375 pixels:\\n  - wide, as\\n    R1 says\\n")
        assert factory.rewrite_spec(nested, "R2", "change", words, "D1") == want


    @pytest.mark.portable
    def test_drop_keeps_a_plain_number() -> None:
        """539: a dropped item keeps its `<n>.` before its struck words, and reads as dropped."""
        out = factory.rewrite_spec(PLAIN_SPEC, "R2", "drop", None, "D1")
        assert out == _plain(DROPPED_SPEC)
        assert [x["dropped"] for x in factory.requirement_items(out)] == [False, True, False]


    @pytest.mark.portable
    def test_verdicts_reads_past_a_change_on_a_plain_list(tmp_path, capsys) -> None:
        """539: `change R2 to:` on a plain-numbered spec names `rewrite`, which makes it, and the run
        goes on: no stop to edit spec.md by hand."""
        root = _amend_run(tmp_path, CHANGE_LINE, PLAIN_SPEC)
        out = _verdicts(root, capsys)
        assert (out["next"], out["rewriting"]["requirement"]) == ("rewrite", "R2"), out
        assert _rewrite(root, capsys)[0] == 0
        spec = root / ".sdlc" / "work" / NAME / "spec.md"
        assert spec.read_bytes() == _plain(CHANGED_SPEC).encode("utf-8")
        assert _verdicts(root, capsys)["next"] == "review"


    '''
    s=s[:i]+new+s[i:]
    open(p,'w',encoding='utf-8').write(s)

    p='tests/test_supervisor.py'; s=open(p,encoding='utf-8').read()
    s=s.replace('''def _set(capsys, tree: Path, ident: str, rank: str | None = None) -> tuple:
        return _run(capsys, factory.cmd_instruct_set, tree, ident, rank)''','''def _set(capsys, tree: Path, ident: str, rank: str | None = None, *clear: str) -> tuple:
        return _run(capsys, factory.cmd_instruct_set, tree, ident, rank, clear)''')
    s=s.replace('want = ["--clarified", "--close",','want = ["--clarified", "--clear", "--close",')
    s=s.replace('''    ["--close", "S1", "--clarified"], ["--hook", "--clarified"],
    ])''','''    ["--close", "S1", "--clarified"], ["--hook", "--clarified"], ["--clear", "check"],
        ["--list", "--clear", "name"], ["--close", "S1", "--clear", "check"],
    ])''')
    s=s.replace('''    and leaving the words file."""
        root, tree = _scene(tmp_path)
        path = _words(root)
        monkeypatch.chdir(root)''','''    and leaving the words file. `--clear` goes with `--set` alone (539)."""
        root, tree = _scene(tmp_path)
        path = _words(root)
        monkeypatch.chdir(root)''')
    i=s.index('# ---------------------------------------------------------------- R5: closing by the person')
    s=s[:i]+'''# ---------------------------------------------------------------- 539: --set --clear


    def _named_line(root: Path, tree: Path, capsys) -> None:
        """S1, with a name and how-to-check words."""
        _words(root)
        _name(root, "Land 288 alone")
        _check(root, "count what landed")
        assert _instruct(capsys, tree)[0] == 0


    @pytest.mark.parametrize("clear", [("check",), ("name",), ("check", "name")], ids="+".join)
    def test_clear_sets_a_part_to_none(tmp_path, capsys, monkeypatch, clear) -> None:
        """539: `--set S<n> --clear <part>`, given once or twice, sets each part it names to none and
        no other, over a file left empty for it; `--list` then shows the part as null."""
        root, tree = _scene(tmp_path)
        _named_line(root, tree, capsys)
        first = _bytes(root)
        empty = _check(root, "")
        monkeypatch.chdir(root)
        argv = [x for part in clear for x in ("--clear", part)]
        monkeypatch.setattr(factory.sys, "argv", ["factory.py", "instruct", "--set", "S1", *argv])
        capsys.readouterr()
        assert factory.main() == 0
        assert json.loads(capsys.readouterr().out) == {
            "set": "S1", **dict.fromkeys(clear), "refusals": []
        }  # fmt: skip
        row = _rows(root)[-1]
        assert {k: v for k, v in row.items() if k in ("rank", "check", "name")} == dict.fromkeys(clear)
        assert _bytes(root).startswith(first), "the ledger only grows"
        assert empty.exists() == ("check" not in clear)
        (line,) = _run(capsys, factory.cmd_instruct_list, tree)[1]["instructions"]
        was = {"check": "count what landed", "name": "Land 288 alone"}
        assert {k: line[k] for k in was} == was | dict.fromkeys(clear), line


    def test_clear_goes_with_what_else_is_set(tmp_path, capsys) -> None:
        """539: one `--set` can clear a part, replace the other from its file and re-rank."""
        root, tree = _scene(tmp_path)
        _named_line(root, tree, capsys)
        _name(root, "Land 288 first")
        assert _set(capsys, tree, "S1", "2", "check")[0] == 0
        (line,) = _run(capsys, factory.cmd_instruct_list, tree)[1]["instructions"]
        assert (line["check"], line["name"], line["rank"]) == (None, "Land 288 first", 2), line


    @pytest.mark.parametrize("case", ["check file", "name file", "no line", "closed", "agent"])
    def test_clear_refuses_and_writes_nothing(tmp_path, capsys, monkeypatch, case) -> None:
        """539: `--clear` is refused beside a file that sets the same part, which is left, and, as
        `--set` is, for an id with no line, a closed line and in an agent's session."""
        root, tree = _scene(tmp_path)
        _named_line(root, tree, capsys)
        part, ident, why = "check", "S1", case
        path = None
        if case == "check file":
            path, why = _check(root, "count again"), "--clear check"
        elif case == "name file":
            part, path, why = "name", _name(root, "Another name"), "--clear name"
        elif case == "no line":
            ident = "S9"
        elif case == "closed":
            assert _run(capsys, factory.cmd_instruct_close, tree, "S1")[0] == 0
        else:
            monkeypatch.setenv(factory.AGENT_SESSION_ENV, "1")
        before = _bytes(root)
        code, out = _set(capsys, tree, ident, None, part)
        assert code == 1 and why in out["refusals"][0], out
        assert _bytes(root) == before and (path is None or path.exists())


    '''+s[i:]
    open(p,'w',encoding='utf-8').write(s)

    p='tests/test_skills.py'; s=open(p,encoding='utf-8').read()
    s=s.replace('''        "--set <S<n>> --rank <n>",
            "--close''','''        "--set <S<n>> --rank <n> --clear <part>",
            "--close''')
    s=s.replace('''placeholders are a rank, ids and a line's id."""''','''placeholders are a rank, ids, a line's id and the part `--clear` names (539)."""''')
    s=s.replace('''<= {"<n>", "<ids>", "<S<n>>"}, cmd''','''<= {"<n>", "<ids>", "<S<n>>", "<part>"}, cmd''')
    i=s.index('def test_instruct_with_no_words_lists_and_stops')
    s=s[:i]+'''def test_instruct_clears_a_part_its_preview_showed_as_none() -> None:
        """539: a part changed to `none` is passed as `--clear`, never a close and a new line."""
        before, after = _instruct_around_the_wait()
        change = " ".join(before.split("**For a change to a line**", 1)[1].split())
        assert "replaced or cleared" in change and "but not removed" not in change
        step = " ".join(after.split("**For a change**", 1)[1].split("**For a close**", 1)[0].split())
        assert "`--clear` once for each part the preview showed changed to `none`" in step
        assert "`check` or `name`" in step


    '''+s[i:]
    open(p,'w',encoding='utf-8').write(s)
    E
    grep -n "^import\|^from\|sdlc\b.*=.*load" tests/test_factory_loop.py; grep -n "def _name" tests/test_supervisor.py
    uv run --group dev pytest -q -n 4 tests/test_factory_loop.py tests/test_supervisor.py tests/test_skills.py -k "plain or clear or takes_the_persons or refuse_its_flags or each_form" 2>&1 | tail -60 | cut -c1-200
Exit: 0
Output:
    FAILED tests/test_factory_loop.py::test_change_keeps_a_plain_number[with-id]
    FAILED tests/test_factory_loop.py::test_amend_adds_a_plain_number_to_a_plain_list
    FAILED tests/test_factory_loop.py::test_verdicts_reads_past_a_change_on_a_plain_list
    FAILED tests/test_supervisor.py::test_no_flag_takes_the_persons_words - Asser...
    FAILED tests/test_factory_loop.py::test_a_plain_list_reads_as_requirements - ...
    FAILED tests/test_supervisor.py::test_the_forms_that_take_no_line_refuse_its_flags[argv8]
    FAILED tests/test_supervisor.py::test_the_forms_that_take_no_line_refuse_its_flags[argv9]
    FAILED tests/test_supervisor.py::test_the_forms_that_take_no_line_refuse_its_flags[argv10]
    FAILED tests/test_supervisor.py::test_clear_sets_a_part_to_none[check] - Syst...
    FAILED tests/test_supervisor.py::test_clear_sets_a_part_to_none[check+name]
    FAILED tests/test_supervisor.py::test_clear_sets_a_part_to_none[name] - Syste...
    FAILED tests/test_supervisor.py::test_clear_goes_with_what_else_is_set - Type...
    FAILED tests/test_supervisor.py::test_clear_refuses_and_writes_nothing[check file]
    FAILED tests/test_supervisor.py::test_clear_refuses_and_writes_nothing[no line]
    FAILED tests/test_skills.py::test_instruct_runs_each_form_and_puts_no_words_on_a_command_line
    FAILED tests/test_supervisor.py::test_clear_refuses_and_writes_nothing[name file]
    FAILED tests/test_skills.py::test_instruct_clears_a_part_its_preview_showed_as_none
    FAILED tests/test_supervisor.py::test_clear_refuses_and_writes_nothing[closed]
    FAILED tests/test_supervisor.py::test_clear_refuses_and_writes_nothing[agent]
    22 failed, 15 passed in 4.91s

### Call 14

Command:
    python3 - <<'E'
    p='plugins/factory/scripts/factory.py'; s=open(p,encoding='utf-8').read()
    def r(a,b):
        global s
        assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
    r('''\\.(?(2)\\*\\*)?)\\s*(.*)$")
    ''','''\\.(?(2)\\*\\*)?)\\s*(.*)$")
    # A requirement's first line in a section with no `R<n>` item, as the template's scaffold numbers it
    # (539): a top-level `<n>.`, the shape `metrics.requirements()` falls back to.
    REQ_PLAIN_RE = re.compile(r"^((\\d+)\\.)\\s+(.*)$")
    # An `R<n>` item in any shape (`REQ_ID_RE`'s, but never prose that opens `R3 says`): a section
    # holding one is never read as plain.
    REQ_SHAPE_RE = re.compile(
        r"^\\s*(?:\\d+\\.\\s+|[-*]\\s+)?(?:\\*\\*)?R\\d+(?:[.:)]|\\*\\*|\\s+\\()"
    )
    ''')
    r('''    (`REQ_ID_RE`, every shape, so a nit's `**R21**` counts too), its prefix the last item's
        with the id changed (its list marker and bold kept), on its own line right after the last
    ''','''    (`REQ_ID_RE`, every shape, so a nit's `**R21**` counts too), its prefix the last item's
        with the id changed (its list marker and bold kept), or `<k>.` on a plain-numbered spec, whose
        items count too (539), on its own line right after the last
    ''')
    r('''    k = 1 + max(ids)
        prefix = re.sub(r"R\\d+", f"R{k}", last["prefix"], count=1)
    ''','''    k = 1 + max([*ids, *(int(x["id"][1:]) for x in items)])
        if last["plain"]:
            prefix, words = f"{k}.", _plain_words(words)
        else:
            prefix = re.sub(r"R\\d+", f"R{k}", last["prefix"], count=1)
    ''')
    r('''def requirement_items(text: str) -> list[dict]:
        """`spec.md`'s `## Requirements` items, each its id, its first and past-last line (in
        `text.splitlines(keepends=True)`), its prefix (marker and `R<n>.`), its text with the prefix
        dropped and its lines joined by single spaces, and whether it is `moved` or `dropped` (its
        text ends `(dropped by D<n>)`, 517 R10). An item runs on until a blank line, a line starting
        another item, or a heading of any level."""
    ''','''def _plain_words(words: str) -> str:
        """`words` for an item of a plain-numbered spec: without an `R<n>.` they open with, which
        would make the list read as an `R<n>.` one, its other items gone (539)."""
        return re.sub(r"^(\\*\\*)?R\\d+\\.(?(1)\\*\\*)\\s+", "", words)


    def requirement_items(text: str) -> list[dict]:
        """`spec.md`'s `## Requirements` items, each its id, its first and past-last line (in
        `text.splitlines(keepends=True)`), its prefix (marker and `R<n>.`), its text with the prefix
        dropped and its lines joined by single spaces, and whether it is `moved` or `dropped` (its
        text ends `(dropped by D<n>)`, 517 R10). An item runs on until a blank line, a line starting
        another item, or a heading of any level. In a section with no `R<n>` item in any shape
        (`REQ_SHAPE_RE`), each top-level `<n>.` item is `R<n>`, its prefix `<n>.` and `plain` true
        (539), as `metrics.requirements()` reads it."""
    ''')
    r('''    items, i = [], start + 1
        while i < end:
            m = REQ_ITEM_RE.match(lines[i].rstrip("\\r\\n"))
    ''','''    plain = not any(REQ_SHAPE_RE.match(x) for x in lines[start + 1 : end])
        items, i = [], start + 1
        while i < end:
            m = (REQ_PLAIN_RE if plain else REQ_ITEM_RE).match(lines[i].rstrip("\\r\\n"))
    ''')
    r('''        words = [m.group(4).strip()] + [x.strip()''','''        ident = f"R{m.group(2)}" if plain else m.group(3)
            words = [m.group(3 if plain else 4).strip()] + [x.strip()''')
    r('''        items.append({"id": m.group(3), "start": i, "end": j, "prefix": m.group(1),
    ''','''        items.append({"id": ident, "start": i, "end": j, "prefix": m.group(1), "plain": plain,
    ''')
    r('''    a rerun finds. Every other byte is kept. None when the spec holds not exactly one unmoved item
        for it."""''','''    a rerun finds. Every other byte is kept. On a plain-numbered spec the block ends at the next
        top-level `<n>.` item instead (539). None when the spec holds not exactly one unmoved item for
        it."""''')
    r('''    at = item["end"]
        while (
            at < end
            and lines[at].strip()
            and not (HEADING_LINE_RE.match(lines[at]) or REQ_ID_RE.match(lines[at]))
        ):''','''    at, next_re = item["end"], REQ_PLAIN_RE if item["plain"] else REQ_ID_RE
        while (
            at < end
            and lines[at].strip()
            and not (HEADING_LINE_RE.match(lines[at]) or next_re.match(lines[at]))
        ):''')
    r('''    new = f"~~{marks['body']}~~" if kind == "drop" else words
    ''','''    if kind == "drop":
            new = f"~~{marks['body']}~~"
        else:
            new = _plain_words(words) if item["plain"] else words
    ''')
    # --- instruct
    r('''def cmd_instruct_set(root: Path, ident: str, rank: str | None) -> int:''','''def cmd_instruct_set(root: Path, ident: str, rank: str | None, clear: Sequence[str] = ()) -> int:''')
    r('''    from `INSTRUCTION_NAME_FILE` (494), or any of them, then remove the files it read; the latest
        `set` row wins per field and nothing earlier is rewritten. Refused, writing nothing, in an
        agent's session, with nothing to set or a bad rank, and, under the ledger's lock, for an id
        with no line or a closed one."""''','''    from `INSTRUCTION_NAME_FILE` (494), each part `clear` names (`check`, `name`) as null (539), or
        any of them, then remove the files it read; the latest `set` row wins per field and nothing
        earlier is rewritten. Refused, writing nothing, in an agent's session, with nothing to set, a
        bad rank or a part both cleared and in its file, and, under the ledger's lock, for an id with
        no line or a closed one."""''')
    r('''    given |= {"name": name} if name else {}
        if not given:
            files = f"{INSTRUCTION_CHECK_FILE.as_posix()} or {INSTRUCTION_NAME_FILE.as_posix()}"
            why = f"nothing to set: give --rank, or write {files}"
            return emit({"refusals": [why]}, 1)
    ''','''    given |= {"name": name} if name else {}
        read = {"check": INSTRUCTION_CHECK_FILE, "name": INSTRUCTION_NAME_FILE}
        if both := [k for k in read if k in clear and k in given]:
            why = [f"--clear {k}, but {read[k].as_posix()} holds a new one: empty it, or leave out "
                   f"--clear {k}" for k in both]  # fmt: skip
            return emit({"refusals": why}, 1)
        given |= dict.fromkeys(clear)
        if not given:
            files = " or ".join(f.as_posix() for f in read.values())
            why = f"nothing to set: give --rank or --clear, or write {files}"
            return emit({"refusals": [why]}, 1)
    ''')
    r('''    read = {"check": INSTRUCTION_CHECK_FILE, "name": INSTRUCTION_NAME_FILE}
        _remove_read(root, *(f''','''    _remove_read(root, *(f''')
    r('''    arg("--clarified", action="store_true", help="the words file''','''    arg("--clear", action="append", choices=("check", "name"), help="with --set, the part to set "
            "to none; give it twice for both"),
        arg("--clarified", action="store_true", help="the words file''')
    r('''        args.set and (args.names is not None or args.clarified)
        ):  # fmt: skip
            why = "--names, --rank and --clarified go with a new line; --set takes --rank alone"
    ''','''        args.set and (args.names is not None or args.clarified)
        ) or (args.clear and not args.set):  # fmt: skip
            why = ("--names, --rank and --clarified go with a new line; --set takes --rank and "
                   "--clear alone")  # fmt: skip
    ''')
    r('''cmd_instruct_set(root, args.set, args.rank)''','''cmd_instruct_set(root, args.set, args.rank, args.clear or ())''')
    open(p,'w',encoding='utf-8').write(s)

    p='plugins/factory/skills/instruct/SKILL.md'; s=open(p,encoding='utf-8').read()
    r('''last two can be replaced but not removed. When another open line holds the new rank, say which; that
    line isn't moved. For anything else, offer to close the line and record a new one, each behind its
    own question.''','''last two can be replaced or cleared. When another open line holds the new rank, say which; that line
    isn't moved. For anything else, offer to close the line and record a new one, each behind its own
    question.''')
    r('''empty (both, for a new rank alone), then run this, leaving out `--rank` when the rank stays; `none`
    unranks the line:
    ''','''or cleared one empty (both, for a new rank alone), then run this, leaving out `--rank` when the rank
    stays; `none` unranks the line. Pass `--clear` once for each part the preview showed changed to
    `none`, its `<part>` being `check` or `name`, and leave it out when there is none:
    ''')
    r('''instruct --set <S<n>> --rank <n>''','''instruct --set <S<n>> --rank <n> --clear <part>''')
    open(p,'w',encoding='utf-8').write(s)
    E
    grep -n "Sequence" plugins/factory/scripts/factory.py | head -4
    grep -n "the unchanged" -B2 -A5 plugins/factory/skills/instruct/SKILL.md
Exit: 0
Output:
    7739:def cmd_instruct_set(root: Path, ident: str, rank: str | None, clear: Sequence[str] = ()) -> int:
    157-```
    158-
    159:**For a change**, `Write` the check and name files, the changed one as approved and the unchanged one
    160-or cleared one empty (both, for a new rank alone), then run this, leaving out `--rank` when the rank
    161-stays; `none` unranks the line. Pass `--clear` once for each part the preview showed changed to
    162-`none`, its `<part>` being `check` or `name`, and leave it out when there is none:
    163-
    164-```bash

### Call 15

Command:
    sed -n 985,1010p plugins/factory/README.md; sed -n 2808,2830p docs/REFERENCE.md; sed -n 68,82p plugins/factory/skills/build/answers.md; git grep -n "\-\-set" -- docs plugins/factory '*.md' ':!.sdlc/work' ':!CHANGELOG.md' | cut -c1-160
Exit: 0
Output:
      ```
    docs/FEATURES.md:83:- **`instruct`**: the person's instructions about the factory's queue, across changes or before a change exists (*land 430 alone first*, *re
    docs/REFERENCE.md:2769:  `instruct --set S<n> --rank <n|none>`, with or without the check or name file, appends `{"kind":
    docs/REFERENCE.md:2780:  acts. `instruct`, `--set` and `--close` refuse inside an agent's session, as `tell` does. The
    plugins/factory/README.md:482:  folder, run a nested `claude -p --output-format stream-json --verbose --setting-sources ''
    plugins/factory/README.md:484:  `default` and once under `bypassPermissions`, its `--settings` holding allow
    plugins/factory/README.md:506:  with `--settings` holding one `PreToolUse` hook, matcher `Bash`, naming a second wrapper of its
    plugins/factory/README.md:963:standing instruction, applied as written. `instruct --set S<n> --rank <n|none>` re-ranks a line, or,
    plugins/factory/README.md:973:`instruct`, `--set` and `--close` refuse inside an agent's own session, as `tell` does, and never
    plugins/factory/scripts/factory.py:7633:    `none`, with `clear`, as `--set` takes it); else (None, why not)."""
    plugins/factory/scripts/factory.py:7740:    """`instruct --set S<n>` (485 R5): append a `set` row holding only what was given, `--rank
    plugins/factory/scripts/factory.py:7747:    if why := _agent_refusal("instruct --set"):
    plugins/factory/scripts/factory.py:7861:        arg("--set", metavar="S<n>", help="re-rank a line, or give it new how-to-check words"),
    plugins/factory/scripts/factory.py:7866:    arg("--rank", help="1 at the top; with --set, `none` unranks it"),
    plugins/factory/scripts/factory.py:7867:    arg("--clear", action="append", choices=("check", "name"), help="with --set, the part to set "
    plugins/factory/scripts/factory.py:7877:        why = ("--names, --rank and --clarified go with a new line; --set takes --rank and "
    plugins/factory/scripts/factory.py:8602:    `--settings` (`command_timeout_hook()`, 374 R7). Once it ends, its stream is audited
    plugins/factory/scripts/factory.py:8630:        argv = [*argv, "--settings", hook_settings(hook)]
    plugins/factory/scripts/factory.py:9002:    """The `--settings` a per-command session is started with (374 R7): one `PreToolUse` hook,
    plugins/factory/skills/instruct/SKILL.md:165:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --set <S<n>> --rank <n> --clear <part>

### Call 16

Command:
    python3 - <<'E'
    def ed(p,*prs):
        s=open(p,encoding='utf-8').read()
        for a,b in prs:
            assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
        open(p,'w',encoding='utf-8').write(s)
    ed('plugins/factory/scripts/factory.py',('clear: Sequence[str] = ()','clear: tuple[str, ...] = ()'),('args.clear or ()','tuple(args.clear or ())'),
     ('help="re-rank a line, or give it new how-to-check words"','help="re-rank a line, or change its how-to-check words or name"'))
    ed('plugins/factory/README.md',
    ('''gives it new how-to-check words or a new name: a `set`
    row, the latest winning, nothing earlier rewritten.''','''gives it new how-to-check words or a new name: a `set`
    row, the latest winning, nothing earlier rewritten. `--clear check` or `--clear name`, or both, sets
    that part to none, and is refused beside a file that gives it new words.'''),
    ('''it new how-to-check words, each
    behind its own question; with''','''it new how-to-check words or none, each
    behind its own question; with'''),
    ('''`R<k>. <your words> (added by D<n>)`, `<k>` the next
    number, and edits''','''`R<k>. <your words> (added by D<n>)`, `<k>` the next
    number (`<k>.` where the spec numbers its requirements `1.`, `2.`, with no `R<n>` item: each is
    read as `R<n>`, and every edit here keeps its plain number), and edits'''))
    ed('docs/REFERENCE.md',
    ('''with or without the check or name file, appends `{"kind":
      "set", "id", "at", "by": "person"}` with the `rank`, `check` or `name` it gives, the latest
      winning per field.''','''with or without the check or name file, appends `{"kind":
      "set", "id", "at", "by": "person"}` with the `rank`, `check` or `name` it gives, the latest
      winning per field; `--clear check` or `--clear name`, or both, gives that part as null, refused
      beside a file that holds words for it.'''),
    ('''`R<k>. <words> (added by D<n>)`, editing nothing else, before
      the builder resumes.''','''`R<k>. <words> (added by D<n>)`, editing nothing else, before
      the builder resumes. A spec with no `R<n>` item, its requirements numbered `1.`, `2.`, reads each
      as `R<n>`, and the added line is `<k>.`; `move` and `rewrite` keep an item's plain number too.'''))
    ed('docs/FEATURES.md',('re-ranks a line or gives it new how-to-check words; `--close`','re-ranks a line, gives it new how-to-check words or a new name, or clears either (`--clear`); `--close`'))
    ed('plugins/factory/skills/build/answers.md',('''`R<k>. <the words> (added by D<n>)`, `<k>` the next number. It commits
    ''','''`R<k>. <the words> (added by D<n>)`, `<k>` the next number (`<k>.` on a spec
      whose requirements are numbered `1.`, `2.`, with no `R<n>` item). It commits
    '''))
    E
    sed -n 938,948p plugins/factory/README.md
    uv run --group dev ruff check . ; uv run --group dev ruff format --check .
    uv run --group dev pytest -q -n 4 tests/test_factory_loop.py tests/test_supervisor.py tests/test_skills.py tests/test_feature_map.py 2>&1 | tail -30 | cut -c1-200
Exit: 0
Output:
    ______________ test_instruct_writes_every_file_the_command_reads _______________
    [gw1] darwin -- Python 3.14.11 <path-to-clone>/.claude/worktrees/539-plain-numbered-requirements/.venv/bin/python

        def test_instruct_writes_every_file_the_command_reads() -> None:
            """531 R6: a file an earlier run left would be recorded unseen, so the step after the yes
            writes all four, each the preview showed as `none` left empty; a change writes its two."""
            _, after = _instruct_around_the_wait()
            step = " ".join(re.split(r"(?m)^## ", after)[1].split())
            assert [f for f in INSTRUCTION_FILES if f"`{f}`" not in step] == []
            assert "main checkout" in step
            assert "Leave empty each file whose part the preview showed as `none`" in step
            change = step.split("For a change", 1)[1]
    >       assert "the check and name files" in change and "the unchanged one empty" in change
    E       AssertionError: assert ('the check and name files' in '**, `Write` the check and name files, the changed one as approved and the unchanged one or cleared one empty (both, f... or what it set o

    tests/test_skills.py:3213: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_instruct_writes_every_file_the_command_reads
    1 failed, 913 passed in 26.94s
    [This command modified 2 files you've previously read: docs/REFERENCE.md, plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 17

Command:
    python3 - <<'E'
    def ed(p,*prs):
        s=open(p,encoding='utf-8').read()
        for a,b in prs:
            assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
        open(p,'w',encoding='utf-8').write(s)
    ed('plugins/factory/scripts/factory.py',('help="re-rank a line, or change its how-to-check words or name"','help="re-rank a line, or change its check words or name"'))
    ed('plugins/factory/README.md',('''(`--rank S<n> <n|none>`) or closes (`--close S<n>`) a line, or gives it new how-to-check words or none, each
    behind its own question; with no words it lists the open lines and writes nothing. You can also just
    tell the supervisor in plain words: it''','''(`--rank S<n> <n|none>`) or closes (`--close S<n>`) a line, or gives it new how-to-check words or
    none, each behind its own question; with no words it lists the open lines and writes nothing. You
    can also just tell the supervisor in plain words: it'''))
    ed('plugins/factory/skills/instruct/SKILL.md',('''the changed one as approved and the unchanged one
    or cleared one empty (both, for a new rank alone), then run this, leaving out `--rank` when the rank
    stays; `none` unranks the line. Pass''','''the changed one as approved and the unchanged one
    empty (both, for a new rank alone), a cleared one empty too, then run this, leaving out `--rank`
    when the rank stays; `none` unranks the line. Pass'''))
    E
    uv run --group dev ruff format plugins/factory/scripts/factory.py; uv run --group dev ruff check .
    git diff plugins/factory/scripts/factory.py plugins/factory/skills
Exit: 0
Output:
     ## An effect that belongs to another step

    @@ -157,11 +157,12 @@ uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --cl
     ```

     **For a change**, `Write` the check and name files, the changed one as approved and the unchanged one
    -empty (both, for a new rank alone), then run this, leaving out `--rank` when the rank stays; `none`
    -unranks the line:
    +empty (both, for a new rank alone), a cleared one empty too, then run this, leaving out `--rank`
    +when the rank stays; `none` unranks the line. Pass `--clear` once for each part the preview showed changed to
    +`none`, its `<part>` being `check` or `name`, and leave it out when there is none:

     ```bash
    -uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --set <S<n>> --rank <n>
    +uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --set <S<n>> --rank <n> --clear <part>
     ```

     **For a close**, there is no file to write:
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 18

Command:
    python3 - <<'E'
    def ed(p,*prs):
        s=open(p,encoding='utf-8').read()
        for a,b in prs:
            assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
        open(p,'w',encoding='utf-8').write(s)
    ed('tests/test_factory_loop.py',('''@pytest.mark.parametrize("words", [CHANGE_WORDS, f"R2. {CHANGE_WORDS}"], ids=["words", "with-id"])
    def test_change_keeps_a_plain_number(words) -> None:''','''@pytest.mark.parametrize("ident", ["", "R2. ", "R2: ", "**R2.** ", "**R2**: "])
    def test_change_keeps_a_plain_number(ident) -> None:'''),
    ('''    want = _plain(CHANGED_SPEC)
        assert factory.rewrite_spec(PLAIN_SPEC''','''    want, words = _plain(CHANGED_SPEC), ident + CHANGE_WORDS
        assert factory.rewrite_spec(PLAIN_SPEC'''))
    E
    uv run --group dev pytest -q tests/test_factory_loop.py -k change_keeps_a_plain 2>&1 | tail -5
    python3 - <<'E'
    def ed(p,*prs):
        s=open(p,encoding='utf-8').read()
        for a,b in prs:
            assert s.count(a)==1,(p,s.count(a),a); s=s.replace(a,b)
        open(p,'w',encoding='utf-8').write(s)
    ed('plugins/factory/scripts/factory.py',
    ('''without an `R<n>.` they open with, which
        would make the list read as an `R<n>.` one, its other items gone (539)."""
        return re.sub(r"^(\\*\\*)?R\\d+\\.(?(1)\\*\\*)\\s+", "", words)''','''without the id they open with (`R<n>.`,
        `R<n>:`, `**R<n>**`), which would make the list read as an `R<n>` one, its other items gone
        (539)."""
        return re.sub(r"^(?:\\*\\*R\\d+[.:)]?\\*\\*[.:)]?|R\\d+[.:)])\\s+", "", words)'''),
    ('''    with the id changed (its list marker and bold kept), or `<k>.` on a plain-numbered spec, whose
        items count too (539), on its own line right after the last
        item's block (the item and any lines straight after it, up to a blank line or a heading, so
        its sub-bullets stay its own). None''','''    with the id changed (its list marker and bold kept), or `<k>.` on a plain-numbered spec, whose
        items count too (539), on its own line right after the last item's block (the item and any
        lines straight after it, up to a blank line or a heading, so its sub-bullets stay its own). None'''))
    ed('plugins/factory/skills/instruct/SKILL.md',('''a cleared one empty too, then run this, leaving out `--rank`
    when the rank stays; `none` unranks the line. Pass `--clear` once for each part the preview showed changed to
    `none`, its `<part>` being `check` or `name`, and leave it out when there is none:''','''a cleared one empty too, then run this, leaving out `--rank`
    when the rank stays; `none` unranks the line. Pass `--clear` once for each part the preview showed
    changed to `none`, its `<part>` being `check` or `name`, and leave it out when there is none:'''))
    ed('.sdlc/work/539-plain-numbered-requirements/plan.md',('''the words' own leading
      `R<n>.` is left out.''','''the words' own leading
      id (`R2.`, `R2:`, `**R2**`) is left out.'''))
    E
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --group dev pytest -q -n 4 tests/test_factory_loop.py tests/test_supervisor.py tests/test_skills.py 2>&1 | tail -5
Exit: 1
Output:
    tests/test_factory_loop.py:3008: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_loop.py::test_change_keeps_a_plain_number[R2: ] - A...
    FAILED tests/test_factory_loop.py::test_change_keeps_a_plain_number[**R2**: ]
    2 failed, 3 passed, 219 deselected in 7.58s
    E501 Line too long (141 > 100)
        --> plugins/factory/scripts/factory.py:3389:101
         |
    3387 | …, or `<k>.` on a plain-numbered spec, whose
    3388 | …the last item's block (the item and any
    3389 | …ading, so its sub-bullets stay its own). None when `## Requirements` holds no item."""
         |                                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    3390 | …
    3391 | …
         |

    Found 1 error.

### Call 19

Command:
    python3 - <<'E'
    p='plugins/factory/scripts/factory.py'; s=open(p,encoding='utf-8').read()
    a="so its sub-bullets stay its own). None when `## Requirements` holds no item."
    assert s.count(a)==1
    s=s.replace(a,"so its sub-bullets stay its own). None when\n    `## Requirements` holds no item.")
    open(p,'w',encoding='utf-8').write(s)
    E
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --group dev pytest -q -n 4 tests/test_factory_loop.py tests/test_supervisor.py tests/test_skills.py 2>&1 | tail -5
Exit: 1
Output:
    E501 Line too long (105 > 100)
        --> plugins/factory/scripts/factory.py:3389:101
         |
    3387 |     with the id changed (its list marker and bold kept), or `<k>.` on a plain-numbered spec, whose
    3388 |     items count too (539), on its own line right after the last item's block (the item and any
    3389 |     lines straight after it, up to a blank line or a heading, so its sub-bullets stay its own). None when
         |                                                                                                     ^^^^^
    3390 |     `## Requirements` holds no item."""
    3391 |     items = requirement_items(text)
         |

    Found 1 error.

### Call 20

Command:
    python3 - <<'E'
    p='plugins/factory/scripts/factory.py'; s=open(p,encoding='utf-8').read()
    a="its sub-bullets stay its own). None when\n    `## Requirements` holds no item."
    assert s.count(a)==1
    s=s.replace(a,"its sub-bullets stay its own).\n    None when `## Requirements` holds no item.")
    open(p,'w',encoding='utf-8').write(s)
    E
    uv run --group dev ruff check . && uv run --group dev ruff format --check . && uv run --group dev pytest -q -n 4 tests/test_factory_loop.py tests/test_supervisor.py tests/test_skills.py 2>&1 | tail -5
Exit: 0
Output:
    All checks passed!
    452 files already formatted
    ........................................................................ [ 79%]
    ........................................................................ [ 87%]
    ........................................................................ [ 95%]
    ......................................                                   [100%]
    902 passed in 26.92s
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 21

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_loop.py tests/test_supervisor.py -k "plain or clear" 2>&1 | grep -E "^E  |^FAILED|passed|failed" | cut -c1-170
Exit: 0
Output:
    E         Use -v to get more diff
    E       AssertionError: {'refusals': ['nothing to set: give --rank or --clear, or write .sdlc/reports/instruction-check.md or .sdlc/reports/instruction-name.md']}
    E       assert (1 == 1 and 'closed' in 'nothing to set: give --rank or --clear, or write .sdlc/reports/instruction-check.md or .sdlc/reports/instruction-name.md')
    FAILED tests/test_factory_loop.py::test_move_keeps_a_plain_number - assert No...
    FAILED tests/test_factory_loop.py::test_amend_adds_a_plain_number_to_a_plain_list
    FAILED tests/test_factory_loop.py::test_change_keeps_a_plain_number[] - Asser...
    FAILED tests/test_factory_loop.py::test_change_keeps_a_plain_number[R2. ] - A...
    FAILED tests/test_factory_loop.py::test_change_keeps_a_plain_number[**R2.** ]
    FAILED tests/test_factory_loop.py::test_change_keeps_a_plain_number[R2: ] - A...
    FAILED tests/test_factory_loop.py::test_change_keeps_a_plain_number[**R2**: ]
    FAILED tests/test_factory_loop.py::test_drop_keeps_a_plain_number - Assertion...
    FAILED tests/test_factory_loop.py::test_verdicts_reads_past_a_change_on_a_plain_list
    FAILED tests/test_factory_loop.py::test_a_plain_list_reads_as_requirements - ...
    FAILED tests/test_supervisor.py::test_clear_sets_a_part_to_none[check] - asse...
    FAILED tests/test_supervisor.py::test_clear_sets_a_part_to_none[name] - asser...
    FAILED tests/test_supervisor.py::test_clear_sets_a_part_to_none[check+name]
    FAILED tests/test_supervisor.py::test_clear_refuses_and_writes_nothing[no line]
    FAILED tests/test_supervisor.py::test_clear_goes_with_what_else_is_set - Asse...
    FAILED tests/test_supervisor.py::test_clear_refuses_and_writes_nothing[closed]
    16 failed, 10 passed in 1.53s

### Call 22

Command:
    python3 - <<'E'
    p='tests/test_factory_loop.py'; s=open(p,encoding='utf-8').read()
    a='''    assert (out["next"], out["rewriting"]["requirement"]) == ("rewrite", "R2"), out
    '''
    assert s.count(a)==1
    s=s.replace(a,'''    want = {"decision": "D1", "requirement": "R2", "kind": "change", "words": CHANGE_WORDS}
        assert (out["next"], out["rewriting"]) == ("rewrite", want), out
    ''')
    open(p,'w',encoding='utf-8').write(s)
    E
    uv run --group dev pytest -q -n 4 tests/test_factory_loop.py tests/test_supervisor.py tests/test_skills.py -k "plain or clear" 2>&1 | grep -E "^E  +(Asser|assert|Type|Name)|^FAILED|passed|failed" | cut -c1-170
Exit: 0
Output:
    E       assert (0 == 1)
    E       AssertionError: {'set': 'S1', 'check': None, 'refusals': []}
    E       assert (0 == 1)
            """539: a part changed to `none` is passed as `--clear`, never a close and a new line."""
    E       assert '`--clear` once for each part the preview showed changed to `none`' in ', `Write` the check and name files, the changed one as approved and the unchanged o
    FAILED tests/test_factory_loop.py::test_a_plain_list_beside_an_id_is_no_requirement[**R1** -ids4]
    FAILED tests/test_factory_loop.py::test_a_plain_list_beside_an_id_is_no_requirement[R1: -ids3]
    FAILED tests/test_factory_loop.py::test_change_keeps_a_plain_number[] - Asser...
    FAILED tests/test_factory_loop.py::test_amend_adds_a_plain_number_to_a_plain_list
    FAILED tests/test_factory_loop.py::test_a_plain_list_beside_an_id_is_no_requirement[- R1 (nit a). -ids5]
    FAILED tests/test_factory_loop.py::test_change_keeps_a_plain_number[R2. ] - A...
    FAILED tests/test_factory_loop.py::test_change_keeps_a_plain_number[**R2.** ]
    FAILED tests/test_factory_loop.py::test_change_keeps_a_plain_number[R2: ] - A...
    FAILED tests/test_factory_loop.py::test_change_keeps_a_plain_number[**R2**: ]
    FAILED tests/test_factory_loop.py::test_drop_keeps_a_plain_number - Assertion...
    FAILED tests/test_factory_loop.py::test_verdicts_reads_past_a_change_on_a_plain_list
    FAILED tests/test_supervisor.py::test_clear_refuses_and_writes_nothing[name file]
    FAILED tests/test_supervisor.py::test_clear_refuses_and_writes_nothing[check file]
    FAILED tests/test_skills.py::test_instruct_clears_a_part_its_preview_showed_as_none
    14 failed, 13 passed in 2.12s

### Call 23

Command:
    git diff plugins/factory/scripts/factory.py plugins/factory/skills | grep "^[+]" | grep -n "SHAPE_RE.match\|both :=\|f\"{k}\.\"\|next_re = \|Pass \`--clear\|changed to \`none\|fromkeys"; uv run --quiet --script scripts/sdlc.py drift | head -20; git status --short
Exit: 0
Output:
        "process": {
          "path": ".sdlc/SDLC.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/539-plain-numbered-requirements/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/539-plain-numbered-requirements/guide/review.md"
        },
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/answers.md
     M plugins/factory/skills/instruct/SKILL.md
     M tests/test_factory_loop.py
     M tests/test_skills.py
     M tests/test_supervisor.py
    ?? .sdlc/work/539-plain-numbered-requirements/

### Call 24

Command:
    git grep -n -i "instruct.*\(new how-to-check words\|--set\)\|not removed\|--set takes" -- README.md docs plugins/factory ':!CHANGELOG.md' | cut -c1-220; git grep -n "R<n>\.\` item\|holds no \`R<n>\`\|no \`R<n>\` item" -- README.md docs plugins/factory | cut -c1-200
Exit: 0
Output:
    docs/FEATURES.md:83:- **`instruct`**: the person's instructions about the factory's queue, across changes or before a change exists (*land 430 alone first*, *refactor the deploy handling*), recorded through `/sdlc-factor
    docs/REFERENCE.md:2769:  `instruct --set S<n> --rank <n|none>`, with or without the check or name file, appends `{"kind":
    docs/REFERENCE.md:2781:  acts. `instruct`, `--set` and `--close` refuse inside an agent's session, as `tell` does. The
    plugins/factory/README.md:963:standing instruction, applied as written. `instruct --set S<n> --rank <n|none>` re-ranks a line, or,
    plugins/factory/README.md:974:`instruct`, `--set` and `--close` refuse inside an agent's own session, as `tell` does, and never
    plugins/factory/scripts/factory.py:1041:    if not removed:
    plugins/factory/scripts/factory.py:7739:    """`instruct --set S<n>` (485 R5): append a `set` row holding only what was given, `--rank
    plugins/factory/scripts/factory.py:7746:    if why := _agent_refusal("instruct --set"):
    plugins/factory/scripts/factory.py:7876:        why = ("--names, --rank and --clarified go with a new line; --set takes --rank and "
    plugins/factory/skills/instruct/SKILL.md:164:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --set <S<n>> --rank <n> --clear <part>
    docs/REFERENCE.md:2817:  the builder resumes. A spec with no `R<n>` item, its requirements numbered `1.`, `2.`, reads each
    docs/REFERENCE.md:3034:history gets it too. `requirements` counts the `R<n>.` items of `spec.md`'s `## Requirements`
    plugins/factory/README.md:994:number (`<k>.` where the spec numbers its requirements `1.`, `2.`, with no `R<n>` item: each is
    plugins/factory/scripts/factory.py:486:# A requirement's first line in a section with no `R<n>` item, as the template's scaffold numbers it
    plugins/factory/scripts/factory.py:3424:    another item, or a heading of any level. In a section with no `R<n>` item in any shape
    plugins/factory/skills/build/answers.md:76:  whose requirements are numbered `1.`, `2.`, with no `R<n>` item). It commits

### Call 25

Command:
    sed -n 158,168p plugins/factory/skills/instruct/SKILL.md | cat -A | cut -c1-110; sed -n 988,1000p plugins/factory/README.md
Exit: 0
Output:
    cat: illegal option -- A
    usage: cat [-belnstuv] [file ...]
    **A direction that adds scope becomes a requirement.** At Tier 2, a direction that asks for what no
    numbered requirement covers is something the reviewers can't check. The builder raises it as a
    blocking decision whose first option is `add a requirement: <the requirement, worded to be
    checkable>`. When your answer starts with those words, `verdicts` names `amend` (after a `move`,
    before an `upgrade`), and `factory.py amend` makes one fixed edit to `spec.md`. It adds one line
    after the last item of `## Requirements`, `R<k>. <your words> (added by D<n>)`, `<k>` the next
    number (`<k>.` where the spec numbers its requirements `1.`, `2.`, with no `R<n>` item: each is
    read as `R<n>`, and every edit here keeps its plain number), and edits nothing else and commits nothing. The `(added by D<n>)` mark is both its record and
    what a rerun finds, so a rerun adds nothing. The builder is then resumed with your answer, and
    the next review checks the new requirement with the rest, since reviewers read `spec.md` as it
    stands. Only your answer amends the spec: never an agent, never the supervisor's own reading, and
    never autopilot, whose answer of that kind holds the change.

### Call 26

Command:
    sed -n 158,168p plugins/factory/skills/instruct/SKILL.md | cut -c1-110
    python3 - <<'E'
    p='plugins/factory/README.md'; s=open(p,encoding='utf-8').read()
    a='''(`<k>.` where the spec numbers its requirements `1.`, `2.`, with no `R<n>` item: each is
    read as `R<n>`, and every edit here keeps its plain number), and edits nothing else and commits nothing. The `(added by D<n>)` mark is both its record and
    what a rerun finds, so'''
    assert a in s
    s=s.replace(a,'''(`<k>.` where the spec numbers its requirements `1.`, `2.`, with no `R<n>` item: each is
    read as `R<n>`, and a move, a change or a drop keeps its plain number), and edits nothing else and
    commits nothing. The `(added by D<n>)` mark is both its record and what a rerun finds, so''')
    open(p,'w',encoding='utf-8').write(s)
    p='plugins/factory/skills/instruct/SKILL.md'; s=open(p,encoding='utf-8').read()
    s=s.replace("leave it out when there is none:\n```bash","leave it out when there is none:\n\n```bash")
    open(p,'w',encoding='utf-8').write(s)
    E
    sed -n 158,168p plugins/factory/skills/instruct/SKILL.md | cut -c1-110
Exit: 0
Output:
    empty (both, for a new rank alone), a cleared one empty too, then run this, leaving out `--rank`
    when the rank stays; `none` unranks the line. Pass `--clear` once for each part the preview showed
    changed to `none`, its `<part>` being `check` or `name`, and leave it out when there is none:
    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --set <S<n>> --rank <n> --clear <p
    ```

    **For a close**, there is no file to write:


    **For a change**, `Write` the check and name files, the changed one as approved and the unchanged one
    empty (both, for a new rank alone), a cleared one empty too, then run this, leaving out `--rank`
    when the rank stays; `none` unranks the line. Pass `--clear` once for each part the preview showed
    changed to `none`, its `<part>` being `check` or `name`, and leave it out when there is none:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py instruct --set <S<n>> --rank <n> --clear <p
    ```

    **For a close**, there is no file to write:

### Call 27

Command:
    uv run --group dev pytest -q -n 4 tests/test_factory_loop.py tests/test_supervisor.py tests/test_skills.py tests/test_feature_map.py tests/test_modules.py tests/test_defaults.py tests/test_nothing_local.py tests/test_windows.py
Exit: 0
Output:
    ........................................................................ [ 18%]
    ........................................................................ [ 23%]
    ........................................................................ [ 27%]
    ........................................................................ [ 32%]
    ........................................................................ [ 36%]
    ........................................................................ [ 41%]
    ........................................................................ [ 46%]
    ........................................................................ [ 50%]
    ........................................................................ [ 55%]
    ........................................................................ [ 59%]
    ........................................................................ [ 64%]
    ........................................................................ [ 69%]
    ........................................................................ [ 73%]
    ........................................................................ [ 78%]
    ........................................................................ [ 82%]
    ........................................................................ [ 87%]
    ........................................................................ [ 92%]
    ........................................................................ [ 96%]
    ....................................................                     [100%]
    1564 passed in 33.96s

### Call 28

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    452 files already formatted

### Call 29

Command:
    ! git grep -n "replaced but not removed\|--set takes --rank alone" -- docs README.md plugins/factory
Exit: 0
Output:
    (Bash completed with no output)

### Call 30

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M docs/FEATURES.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/answers.md
     M plugins/factory/skills/instruct/SKILL.md
     M tests/test_factory_loop.py
     M tests/test_skills.py
     M tests/test_supervisor.py
    ?? .sdlc/work/539-plain-numbered-requirements/
    5620207e File 2026-12-23-15


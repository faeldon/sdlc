# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 49f39e0f-40e3-452d-bf64-a2087a630e11
Task: build

### Call 1

Command:
    ls -R .sdlc/work/371-undone-notes-as-nits && cat .sdlc/work/371-undone-notes-as-nits/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Filing approver nits through the agents' nit path (`agent_findings()`, `finding_dispositions()`).** Those are keyed by review round and role and weighed across rounds. An undone note has neither, and forcing it in would let a later roun
    - **A new read-only `factory.py nits <seed>` command for the Tier 1 offer.** It would mean a new allowed-tools rule, a feature-map entry and a README row for one list. `seed`'s output carries it, read from the entries the intent is drafted
    - **Letting the spec-writer run `sdlc.py nits` itself.** It has no Bash, and giving it one widens a judging agent's tools.
    - **Offering nits in the supervisor's intent for a Tier 2 as well.** That would offer them twice and depart from the hand path, where `/sdlc:intent` leaves a Tier 2's nits to `/sdlc:spec`.
    - **Matching through `sdlc.py nits --touching`.** `nit_touches()` misses a nit on a file under a directory the draft names. Changing core's rule would change what `/sdlc:intent`, `/sdlc:spec` and `preflight` offer, which the intent doesn't

    ## Verification

    - `./check.sh` passes in full: ruff, `ruff format --check`, pytest and `claude plugin validate --strict`.
    - `uv run --group dev pytest -q tests/test_land.py tests/test_factory_seed.py tests/test_factory_decisions.py tests/test_prompts.py -n auto` passes, R1–R14's tests among them.
    - The approve goldens are re-recorded as `tests/test_prompts.py`'s docstring says (`SDLC_RECORD_PROMPTS=1`). The diff of `tests/prompts/approve*.txt` changes only the `undone` sentence, and no `tests/prompts/spec*.txt` file changes.
    - Every `checks.md` section passes through `factory.py precheck`; each is a `grep -F` on one file.
    - Checks only a person runs:
      - If `preflight` names cases in scope (the build and land skills changed), the skills' cases (`sdlc.py run-cases`), a paid run.
      - The first real factory landing whose approver proposes a `→ nit:`. Its question should show `filed as a nit, [nit] …`, its `Close` commit should add a `[nit]` entry that `sdlc.py nits` lists with no `problems`, and a later factory spec

    ?? .sdlc/work/371-undone-notes-as-nits/
    a2c0b9a4 File 2026-12-14-20
    1f01bc76 Retire 2026-12-10-7
    149c7b8d Close 368-undone-wrapped-lines

### Call 2

Command:
    grep -n "UNDONE_RE\|BUG_PROPOSAL_RE\|NIT_WEIGHT_RE\|NIT_COSTS\|NIT_VALUES\|NIT_CAP\|def _seed_nits\|def seed_spec_prompt\|def cmd_seed\b\|def cmd_seed(\|def cmd_seed_start\|def seed_question\|def seed_preview\|def missing_nits\|def _task_prompt\|def prompt_part\|def taken_lines\|def named_nits\|def autopilot_running\|def land_parts\|def land_shown\|def land_question\|def land_signals\|def cmd_seed_spec\|def _sdlc\b\|def _sdlc(" plugins/factory/scripts/*.py | head -80
Exit: 0
Output:
    plugins/factory/scripts/factory.py:2310:    """A `- NIT:` line's text and its weights (`NIT_WEIGHT_RE`): `theme`, `cost` and `value`, each
    plugins/factory/scripts/factory.py:2312:    m = NIT_WEIGHT_RE.match(line)
    plugins/factory/scripts/factory.py:3984:    `[nit]` entry (`file`), but one naming no path, and any past the first `NIT_CAP`, `minor`.
    plugins/factory/scripts/factory.py:4068:            elif filed >= NIT_CAP:
    plugins/factory/scripts/factory.py:5410:def autopilot_running(root: Path) -> bool:
    plugins/factory/scripts/factory.py:6999:def prompt_part(name: str, key: str, /, **values: object) -> str:
    plugins/factory/scripts/factory.py:7863:def _task_prompt(
    plugins/factory/scripts/factory.py:8922:UNDONE_RE = re.compile(r"^\s*- UNDONE:\s*(.+?)\s+→\s+(seed|dropped|bug):\s*(.+?)\s*$")
    plugins/factory/scripts/factory.py:8923:BUG_PROPOSAL_RE = re.compile(r"^([^\s:]+):\s*(.*?):\s+(.+)$")
    plugins/factory/scripts/factory.py:8995:def _sdlc(
    plugins/factory/scripts/factory.py:9159:def taken_lines(text: str) -> str:
    plugins/factory/scripts/factory.py:9186:def named_nits(root: Path, folder: Path, text: str | None = None) -> list[str]:
    plugins/factory/scripts/factory.py:9992:def _seed_nits(main: Path) -> tuple[list[str], str | None]:
    plugins/factory/scripts/factory.py:10045:def cmd_seed(root: Path, ids: list[str] | str, discard: bool = False) -> int:
    plugins/factory/scripts/factory.py:10182:def seed_spec_prompt(main: Path, folder: Path, words: str | None, recheck: bool) -> str:
    plugins/factory/scripts/factory.py:10195:def cmd_seed_spec(root: Path, seed: str, revise: str | None, recheck: bool) -> int:
    plugins/factory/scripts/factory.py:10286:def seed_question(
    plugins/factory/scripts/factory.py:10331:def seed_preview(
    plugins/factory/scripts/factory.py:10357:def missing_nits(folder: Path, tier: int) -> list[str]:
    plugins/factory/scripts/factory.py:10392:def cmd_seed_start(root: Path, seed: str, purpose: str) -> int:

### Call 3

Command:
    sed -n 8900,8995p plugins/factory/scripts/factory.py && sed -n 320,400p plugins/factory/scripts/landing.py
Exit: 0
Output:
        while j < len(lines):
            nxt = lines[j]
            if not nxt.strip():
                j += 1
                continue
            bare = factory.unwrapped(nxt)
            if len(nxt) - len(nxt.lstrip()) <= indent or ITEM_START.match(bare):
                break
            under.append(nxt.rstrip())
            i = j = j + 1
        return under, i


    def read_recover(folder: Path) -> tuple[list[tuple[str, str]], list[str]]:
        """`decision.md`'s `- RECOVER:` items, each as (its subject, its way back), and the lines
        starting `- RECOVER:` that don't read as one, verbatim. An item is its line and every line
        under it indented deeper, up to the first that isn't (`item_lines()`: blank lines between
        them skipped, and another `- RECOVER:` or `- UNDONE:` line never one of them, wrapped or not,
        368): those lines follow the first line's way back, each on its own line, dedented and
        indented two spaces, so a numbered list of steps is shown and committed whole. An item with

### Call 4

Command:
    sed -n 555,760p plugins/factory/scripts/landing.py
Exit: 0
Output:
                             for d in c.get("settled") or []])  # fmt: skip
            lines += listed("How to recover", c["recover"])
            lines += listed("Agents' nits to file", [n["shown"] for n in c.get("nits") or []])
            if kept := c.get("kept"):
                lines += listed(f"Kept by the landing review (land-{kept['round']})", kept["lines"])
                lines.append(f"  Offered as the fix: {kept['offer']}")
            lines += listed("Escalated", c.get("escalations") or [])
            blocks.append("\n".join(lines))
        return "\n\n".join(blocks)


    def _assumed_shown(d: dict) -> str:
        """An assumed default as the landing shows it: `D2: <question> — assumed: <default> (the
        approver: <reason>)`, each of the last two only when `land_parts()` has it."""
        line = f"{d['id']}: {d['text']}"
        if d.get("default"):
            line += f" — assumed: {d['default']}"
        if d.get("reason"):
            line += f" (the approver: {d['reason']})"
        return line

### Call 5

Command:
    sed -n 1165,1260p plugins/factory/scripts/landing.py; grep -n "def _dispose\|\"bug\" in\|'bug'\|\"bug\"" plugins/factory/scripts/landing.py
Exit: 0
Output:
        moved = _z_listing(worktree, "diff", "--name-only", "--no-renames", "-z", fork,
                           f"refs/heads/{base}") if fork else None  # fmt: skip
        mine = set(factory._changed_paths(worktree, base))
        return int(count), [p for p in moved or [] if p in mine]


    def cmd_land_check(root: Path, idents: list[str]) -> int:
    358:        if (m := factory.UNDONE_RE.match(line)) and m.group(2) == "bug":
    362:                m.group(1), ("bug", b.group(1), paths, b.group(3)) if b else ("bug", "", [], "")
    441:        if "bug" not in u:
    443:        bug, item = u["bug"], u["text"]
    580:        if kind == "bug":
    582:            part["bug"] = {"severity": severity, "paths": paths, "title": title}
    732:            f"{u['text']} → {u['shown']}" if "bug" in u
    1062:    if any("bug" in u for u in undone):
    1214:    bugs = any("bug" in u for c in batch for u in c["undone"])
    1830:def _dispose(root: Path, folder: Path, pre: dict) -> tuple[list[str], str | None]:
    1844:    seeds = [u for u in parts["undone"] if "seed" in u or "bug" in u]
    1859:            if bug := item.get("bug"):
    1887:                said = f"{'bug' if 'bug' in item else 'seed'}: {next(given)}"

### Call 6

Command:
    sed -n 425,470p plugins/factory/scripts/landing.py; sed -n 1040,1075p plugins/factory/scripts/landing.py; sed -n 1760,1960p plugins/factory/scripts/landing.py
Exit: 0
Output:
        )
        if excluded:
            return {**out, "refusal": f"ship it by hand: {'; '.join(excluded)}"}
        if by == "auto" and signals:
            return {**out, "refusal": f"the gate is the person's: {'; '.join(signals)}"}
        at_test = meta.get("stage") == "test"
        if at_test and impact is None:
            return {**out, "refusal": "no impact to set: decision.md has no - IMPACT:"}
        # A change shipped whose commit was refused is still uncommitted: its checks must have passed
        # on it as it stands before the rerun commits, as at `stage: test` (316).
        uncommitted = at_test or factory._commit_failed(root, folder)
        checks = (pre.get("checks") or {}).get("checks")
        if uncommitted and checks and _accept_state(root, folder) != "PASS":
            out["before"].append("accept")
        if at_test and _cases_due(pre) and not _note_says(folder, factory.CASES_RE):
            out["before"].append("cases")
        return out


    def cmd_land(root: Path, ident: str, by: str) -> int:

### Call 7

Command:
    sed -n 9980,10470p plugins/factory/scripts/factory.py
Exit: 0
Output:
        waits, warned = [], []
        if not refusals:
            waits, warned = holding.waits_on(main, out["base"], depends_ids(text), None, texts)
        hold_only = tier == 2 and spec is None
        if hold_only and not refusals and not any("depends_on" in w["why"].split("; ") for w in waits):
            refusals.append(no_spec)
        out["hold_only"] = hold_only
        if refusals:
            return emit(out, 1)
        out["light"] = {**cfg["light"], "reviewers": light_reviewers(cfg, tier)}
        out["models_at"] = {
            level: {role: model_for(role, cfg, tier, level) for role in ROLES}
            for level in ("light", "full")
        }
        base = out["base"]
        check = _base_check(main, base)
        serving = serving_clause(meta.get("serves") or "", _outcome_names(config, open_ids))
        ids_from = (config.get("archive") or {}).get("ids_from")
        setup = out["worktree_setup"] = _base_setup(main)
        out["question"] = seed_question(

### Call 8

Command:
    sed -n 10470,10520p plugins/factory/scripts/factory.py; sed -n 9155,9215p plugins/factory/scripts/factory.py; grep -n "def named_paths\|def _tracked\|def waits_on" plugins/factory/scripts/holding.py
Exit: 0
Output:
        for line in text.splitlines():
            if FENCE_RE.match(line):
                fenced = not fenced
            elif not fenced and (m := NIT_RE.match(line)):
                found.append(m.group(1))
        return [i for i in found if re.search(rf"(?<![\w-]){re.escape(i)}(?![\w-])", named)]


    # A register entry's heading, `## [<id>] [<tag>] <title>`, by its id; a heading at level one or
    # two ends it, a deeper one is its own.
    ENTRY_RE = re.compile(r"^##\s*\[(\d{4}-\d{2}-\d{2}-\d+)\]\s*\[[^\]]+\]")
    ENTRY_END_RE = re.compile(r"^#{1,2}(?!#)")
    ENTRY_ID_RE = re.compile(r"^\d{4}-\d{2}-\d{2}-\d+$")


    def frontmatter_ids(text: str, key: str) -> list[str]:
        """The register ids an intent's `key:` names (`idea: 2026-11-17-6`, `fixes: [a, b]`), read as
    253:def named_paths(tracked: list[str], texts: list[str]) -> tuple[set[str], set[str]]:
    485:def _tracked(root: Path, base: str) -> list[str]:
    500:def waits_on(

### Call 9

Command:
    sed -n 240,300p plugins/factory/scripts/holding.py; sed -n 480,560p plugins/factory/scripts/holding.py
Exit: 0
Output:
                    p for p in factory._changed_paths(t["tree"], base)
                    if p in files or any(p.startswith(d + "/") for d in dirs)
                ]  # fmt: skip
                if touched:
                    found.setdefault(name, []).append("edits " + ", ".join(touched))
                    fork = factory._git(t["tree"], "merge-base", base, "HEAD")
                    overlaps[name] = [
                        overlap_of(t["tree"], fork, p, symbols, sensitive) for p in touched
                    ]
        order = sorted(found, key=lambda n: int(factory.DIR_RE.match(n).group(1)))
        waits = []
        for n in order:
            wait = {"change": n, "why": "; ".join(found[n])}
            if n in overlaps:
                wait["overlap"] = overlaps[n]
            wait["hold"] = "depends_on" in found[n] or any(
                o["unread"] or (o["touched"] and not o["layout_only"]) for o in overlaps.get(n, [])
            )
            waits.append(wait)
        return waits, warnings

### Call 10

Command:
    sed -n 7863,7990p plugins/factory/scripts/factory.py; sed -n 5405,5425p plugins/factory/scripts/factory.py; sed -n 6990,7030p plugins/factory/scripts/factory.py; ls plugins/factory/prompts; cat plugins/factory/prompts/spec.md; grep -n "undone\|UNDONE" plugins/factory/prompts/approve.md
Exit: 0
Output:
    It was upgraded from Tier 1 to Tier 2 before round ${round}, on the person's answer to ${decision} (${question}): ${answer}. The build so far, up to round ${before}, is in the worktree: specify the whole change, what is built included.

    ## seed

    This change isn't opened yet: its folder is a private draft, and it gets its number and its worktree only when the person approves the intent and this spec together. Read the code in this checkout, the base branch the change will branch fro

    ## revise

    Revise your draft, as the person asks: ${words}

    ## recheck

    Your draft is missing one of these: every <...> prompt replaced, the requirements numbered and each checkable, a Contracts touched line for each invariant the change comes near, and every requirement checked by something the factory runs wi

    ## autopilot

    This run is autopilot's, while the person is away: no one reads it before it lands. If the change can only be built by breaking a contract, a hard rule or a guard (in ${policy}, AGENTS.md or the invariant tests), say so on its own line, `-
    36:## undone
    38:For each unticked `- [ ]` item in notes.md, propose its disposition at landing: `- UNDONE: <the item's text, exactly> → seed: <a short title>` or `→ dropped: <why>`; an item starting `pre-existing:` may instead be filed as a bug, `→ bug:

### Call 11

Command:
    grep -n '"spec": {\|PROMPT_PARTS = \|"autopilot", policy\|prompt_part("spec", "autopilot"\|"spec", "autopilot"' plugins/factory/scripts/*.py; grep -n "PROMPT_PARTS" plugins/factory/scripts/factory.py | head -3
Exit: 0
Output:
    plugins/factory/scripts/factory.py:315:    "spec": {(2, "plan")},
    plugins/factory/scripts/factory.py:6889:        "spec": {"draft": "", "upgraded": "round decision question answer before",
    plugins/factory/scripts/factory.py:8790:    return prompt_part(task, "autopilot", policy=policy)
    6882:PROMPT_PARTS: dict[str, dict[str, frozenset[str]]] = {
    6950:    (`PROMPT_PARTS`). Read on every call, never cached, from the plugin alone (`PROMPTS_DIR`);
    6953:    declared = PROMPT_PARTS[name]

### Call 12

Command:
    sed -n 6880,6900p plugins/factory/scripts/factory.py; sed -n 8770,8800p plugins/factory/scripts/factory.py; grep -n "autopilot_part\|def _autopilot_prompt" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
        doc = ((cfg or {}).get("docs") or {}).get("policy")
        return str(doc["path"]) if isinstance(doc, dict) and doc.get("path") else "the policy doc"


    def autopilot_part(task: str, policy: str) -> str:
        """The autopilot part of `task`'s prompt (R20), sent only in autopilot's run: the
        `- CONTRACT:` and `- RELAX:` lines it asks for, naming the policy doc."""
        return prompt_part(task, "autopilot", policy=policy)


    def autopilot_prompt(task: str, brief: str, seed: str | None, template: str) -> str:
        """The planner's (`wave`) or the intent-writer's (`intent`) prompt, naming its brief."""
        if task == "wave":
            return prompt_part("autopilot", "wave", brief=brief)
        return prompt_part("autopilot", "intent", brief=brief, seed=seed, template=template)


    def _intent_template(main: Path) -> str:
    8552:        prompt += "\n\n" + autopilot_part(task, policy_doc(root))
    8787:def autopilot_part(task: str, policy: str) -> str:

### Call 13

Command:
    sed -n 8525,8560p plugins/factory/scripts/factory.py; sed -n 1,60p tests/test_prompts.py
Exit: 0
Output:
    factory = _load("factory_prompts_under_test", SCRIPT)

    INTENT = """\
    ---
    id: 008
    slug: reopen-drafts
    tier: 2
    stage: build
    idea: 2026-11-01-3
    fixes: [2026-11-02-1]
    ---

    # 008 — Reopen saved drafts
    """

    UPGRADE = {
        "round": 2,
        "decision": "D3",

### Call 14

Command:
    grep -n "monkeypatch\|_sdlc\|def _case\|\"spec\"\|'spec'\|RECORD\|approve" tests/test_prompts.py | head -60; ls tests/prompts | head -80
Exit: 0
Output:
    review-directed.txt
    review-earlier.txt
    review-handed.txt
    review-reworked-kept.txt
    review-reworked.txt
    review-upgraded.txt
    review-versions.txt
    review.txt
    rework-docs.txt
    rework-handed.txt
    rework-versions.txt
    rework.txt
    spec-autopilot.txt
    spec-recheck.txt
    spec-revise.txt
    spec-seed.txt
    spec-upgraded.txt
    spec.txt
    train-resolve-deleted.txt
    train-resolve.txt

### Call 15

Command:
    sed -n 85,160p tests/test_prompts.py; sed -n 480,620p tests/test_prompts.py
Exit: 0
Output:
        declared = {(f, p) for f, parts in factory.PROMPT_PARTS.items() for p in parts}
        assert declared - seen == set()
        assert sorted(p.stem for p in PROMPTS.glob("*.md")) == sorted(factory.PROMPT_PARTS)
        for name in factory.PROMPT_PARTS:
            assert not isinstance(factory._prompt_file(name), str), name


    def _doctored(tmp_path: Path, monkeypatch, name: str, old: str, new: str) -> None:
        """A copy of the prompts folder with `old` in `name`'s file replaced by `new`, read in place
        of the plugin's own."""
        copy = tmp_path / "prompts"
        shutil.copytree(PROMPTS, copy)
        path = copy / f"{name}.md"
        text = path.read_text(encoding="utf-8")
        assert old in text, old
        path.write_text(text.replace(old, new), encoding="utf-8", newline="\n")
        monkeypatch.setattr(factory, "PROMPTS_DIR", copy)


    FAKE_CLAUDE = """\

### Call 16

Command:
    grep -n "NIT_RAISED_RE\|^def nit_entries\|^def held_entries\|^def nit_touches\|^def cmd_nits" scripts/sdlc.py; grep -n "NIT_RAISED_RE = " -A3 scripts/sdlc.py
Exit: 0
Output:
    217:NIT_RAISED_RE = re.compile(r"^(\d{3,}-[a-z0-9][a-z0-9-]*)\s*(?:\(([^)]*)\))?\s*$")
    1824:def nit_entries(root: Path) -> tuple[list[dict], list[str]]:
    1841:        raised = NIT_RAISED_RE.match(fields.get("Raised by", ""))
    1877:def nit_touches(nit: dict, paths: list[str]) -> bool:
    3036:def cmd_nits(root: Path, touching: list[str] | None, change: str | None) -> int:
    5615:def held_entries(text: str) -> dict:
    217:NIT_RAISED_RE = re.compile(r"^(\d{3,}-[a-z0-9][a-z0-9-]*)\s*(?:\(([^)]*)\))?\s*$")
    218-NIT_COSTS = ("S", "M")
    219-NIT_VALUES = ("med", "low")
    220-# notes.md is free-form, with one rule: anything left undone is an unticked `- [ ]` line.

### Call 17

Command:
    sed -n 1824,1900p scripts/sdlc.py; sed -n 3036,3080p scripts/sdlc.py; sed -n 5615,5670p scripts/sdlc.py
Exit: 0
Output:
    def _stage_change(
        tree: Path,
        path: Path,
        leave: list[str] | tuple[str, ...],
        add: list[str] | tuple[str, ...] = (),
    ) -> tuple[list[str], str | None]:
        """Stage what change `path` owns in its checkout `tree`, but `leave`: every tracked path with
        uncommitted edits, its own untracked files (`_own_untracked()`) and the untracked paths `add`
        names; never by `-A`: the paths are named after `--`. Nothing outside git. A path already
        staged as it is in the tree is listed but not added: git refuses a staged deletion's path."""
        own = set(_own_untracked(tree, path)[0]) | set(add)
        entries = [
            (xy, p) for xy, p in _status_entries(tree)
            if p not in leave and (xy != "??" or p in own)
        ]  # fmt: skip
        staging = [p for xy, p in entries if xy[1] != " "]
        paths = [p for _, p in entries]
        return paths, (_git_err(tree, "add", "--", *staging) if staging else None)

### Call 18

Command:
    grep -n "^def _nits_report" -A40 scripts/sdlc.py | head -50
Exit: 0
Output:
    3031-        n["building"] = _claimed_by(n, claims)
    3032-        n["taken_by"] = taken.get(n["id"])
    3033-    return {"path": _shown(register_path(work_dir(root)), root), "nits": nits, "problems": problems}
    3034-
    3035-
    3036-def cmd_nits(root: Path, touching: list[str] | None, change: str | None) -> int:
    3037-    """The open nits, the register's `[nit]` entries, as JSON, with their age, for intent and
    3038-    spec to offer and ship to retire. `--change` keeps those a change's diff against the base
    3039-    branch touches, `--touching` those the given paths do. Writes nothing."""
    3040-    path = None
    3041-    if change:
    3042-        path = _one_change(root, change)
    3043-        if path is None:
    3044-            return 1
    3045-    out = _nits_report(root, path, touching)
    3046-    if out is None:
    3047-        trunk = load_config(main_root(root))[0]["git"]["base"]
    3048-        print(f"⚠  no merge base with {trunk!r}: is this a git checkout?", file=sys.stderr)
    3049-        return 1
    3050-    print(json.dumps(out, indent=2, ensure_ascii=False))

### Call 19

Command:
    sed -n 30,42p plugins/factory/prompts/approve.md; grep -n "UNDONE\|→ seed\|→ bug" plugins/factory/agents/approver.md; grep -n "Nits taken in\|nit" plugins/factory/agents/spec-writer.md; grep -n "Take in no nit\|S2" plugins/factory/skills/build/*.md | head; grep -n "→ bug\|→ seed\|entries.md\|\[bug\]\|\[nit\]" plugins/factory/skills/land/*.md; grep -n "undone\|UNDONE" plugins/factory/README.md; grep -n "Raised by" docs/REFERENCE.md
Exit: 0
Output:
    130:  seed in the register, or `- UNDONE: <item text> → dropped: <reason>` when it is done after all,
    133:  `- UNDONE: <item text> → bug: <severity>: <path>[, <path>…]: <title>`, its severity one of the
    139:  single spaces, up to the first line that isn't indented deeper or starts `- UNDONE:` or
    50:- **Nits taken in.** Take in only the nits the intent names (in its Problem, or on a `Nits taken
    52:  requirement, and its id goes on the Requirements section's `Nits taken in: <id>, <id>` line; an
    53:  id written anywhere else is never taken in, and the landing retires only the nits on that line.
    332:**S2. Draft the intent** yourself, in this turn, as `/sdlc:intent` drafts one: read
    336:every entry, as `/sdlc:intent <id> <id>` drafts one. Take in no nit but the group's. `Write` it to
    3:description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed or the one the person gives, its acceptance checks and skills' cases run, its undone notes carried o
    96:disposition (`→ seed: <title>`, `→ dropped: <reason>`, or a bug's `shown` line, `filed as a bug,
    98:nit to file, its `shown` line, `[nit] <title> (<theme>, <cost>, <value>; <paths>)`; the
    235:  person` it writes each disposition (a carried item's seed held in the change's `entries.md`,
    236:  ticked `→ seed: <id>`; a bug held there with its `Severity:` and `Paths:`, ticked `→ bug: <id>`;
    237:  a dropped one ticked `→ dropped: <reason>`), files each nit to file as a `[nit]` entry with its
    244:  line to `entries.md` for each open nit on a `Nits taken in:` line in its intent's Approach or
    247:  change's branch never edits the register: close files what `entries.md` holds, and retires the
    215:  that didn't read), your `[land] probe` refusing it or not reading, undone notes, nits to file, a
    230:  which your yes approves as shown, as ship's `wrong` does; each undone note carried to the
    494:  an undone kept change again in its own words so the script can tell), or when the builder's
    675:tagged `[nit]`, each with `Theme:`, `Paths:`, `Cost:`, `Value:` and `Raised by: NNN-slug (pass)`

### Call 20

Command:
    sed -n 120,145p plugins/factory/agents/approver.md; sed -n 45,58p plugins/factory/agents/spec-writer.md; sed -n 325,350p plugins/factory/skills/build/SKILL.md; sed -n 90,102p plugins/factory/skills/land/SKILL.md; sed -n 230,250p plugins/factory/skills/land/SKILL.md; sed -n 225,236p plugins/factory/README.md; sed -n 668,685p docs/REFERENCE.md
Exit: 0
Output:
      confirmed; and the `How to recover:` its commit carries for an irreversible path. A change
      touching an irreversible path its approver proposed no way back for, or with a bug proposed on a
    file. Every entry there is a seed, and its tag is its kind: `[idea]`, `[bug]` or `[nit]` (the
    process doc's "Seeds, and the changes they become" says what each is, and the change types they grow
    into). Any other tag reads as an idea, and `[seed]`, what ideas were tagged before they had their
    own, does so for good. It was `.sdlc/work/ideas.md` before 1.2.0; since 1.4.0 that file, and a host
    template `.sdlc/templates/ideas.md`, are not read at all. `sdlc.py config`'s `work.register` names
    the inbox, and every skill that writes an entry writes there, never a second file. The findings
    `/sdlc:ship`, or the factory's landing, approved unfixed are entries there too,
    tagged `[nit]`, each with `Theme:`, `Paths:`, `Cost:`, `Value:` and `Raised by: NNN-slug (pass)`
    lines under the process doc's rubric, offered by `/sdlc:intent` and `/sdlc:spec` to a change on
    the same paths, retired by the ship whose diff fixes it, and counted by theme and age by
    `/sdlc:retro`.
    `sdlc.py nits` lists them (`--change NNN` or `--touching <path>…` to narrow), and `check` reports
    an entry it can't read.

    **Bugs** are entries there too: something shipped and broken, tagged `[bug]`, with `Severity:`,
    `Paths:` and, once someone confirms it, `Introduced by: NNN-slug` lines. The severity words are the
    process doc's, from the `- **severity:**` bullet in its section headed `Bugs…`, most severe first
    (`high` · `med` · `low` when it has none). `/sdlc:bug` files one, retires one that needs no fix

### Call 21

Command:
    sed -n 222,236p plugins/factory/README.md; grep -n "offered\|Nits taken" plugins/factory/README.md | head
Exit: 0
Output:
      for the commands your yes showed, or, for one changed since, when every added or edited command
      passes the read-only list and the approver judges it harmless, its
      judgement filed in `build/land-<n>.checks.md`; the approver's word alone never runs one), and the
      skills' cases with their cost cap (a host's own, from its `[cases]` scope, or a scope that
      failed to read), run before the question through `factory.py cases`, behind
      the same prompt, so it shows each case that failed (with its failing graders and its traces),
      hit the sandbox, or was skipped (`cases --skip` when you decline the run), a host run that was
      inconclusive, and a scope that didn't read (its cap unknown, left out of the question's total),
      which your yes approves as shown, as ship's `wrong` does; each undone note carried to the
      register as a seed or dropped, as its approver proposed, and a `pre-existing:` one it proposed
      as a bug filed as a `[bug]` with its severity and paths (`filed as a bug, <severity>: <title>
      (<paths>)`); each nit its agents weighed to file, as a `[nit]` entry with its theme, paths,
      cost and value (`[nit] <title> (<theme>, <cost>, <value>; <paths>)`); each assumed decision
      confirmed; and the `How to recover:` its commit carries for an irreversible path. A change
      touching an irreversible path its approver proposed no way back for, or with a bug proposed on a
    146:  the nits on its intent's or spec's `Nits taken in:` line retired, committed, and landed as a
    198:  shows the kept lines, offered as the fix, and is never clear; `yes, with a change` sends them,
    748:                                of it as it was, runs/<name>.<session>.before, offered only while

### Call 22

Command:
    grep -n "^def test_.*\(undone\|bug\|nit\)" tests/test_land.py | head -40
Exit: 0
Output:
    768:def test_a_change_with_acceptance_checks_or_undone_items_is_in_the_batch_behind_the_persons_yes(
    1827:def test_a_landing_retires_the_nits_its_intent_names(tmp_path, capsys) -> None:
    1865:def test_the_landings_nits_are_the_ones_sdlc_reads(tmp_path) -> None:
    1889:def test_a_nit_named_but_not_taken_in_stays(tmp_path, capsys) -> None:
    1919:def test_the_nits_taken_in_line_is_read_in_its_forms(tmp_path) -> None:
    1925:def test_core_reads_nits_taken_in_as_the_factory_does(tmp_path) -> None:
    3249:def test_the_approver_may_propose_a_preexisting_item_as_a_bug(tmp_path) -> None:
    3303:def test_a_wrapped_undone_item_reads_as_its_one_line_twin(tmp_path, item, wrapped) -> None:
    3318:def test_a_wrapped_undone_item_stops_at_the_next_item(tmp_path) -> None:
    3358:def test_land_check_shows_a_wrapped_undone_items_disposition(tmp_path, capsys) -> None:
    3380:def test_a_landing_files_each_approved_bug_once(tmp_path, capsys) -> None:
    3455:def test_land_check_shows_the_nits_it_would_file(tmp_path, capsys) -> None:
    3473:def test_land_question_names_the_nits() -> None:
    3496:def test_nits_to_file_keep_the_gate_the_persons(tmp_path, capsys) -> None:
    3514:def test_a_landing_files_the_nits_sdlc_reads(tmp_path, capsys) -> None:
    3547:def test_a_landing_rerun_files_each_nit_once(tmp_path) -> None:
    3751:def test_a_landing_resolution_never_keeps_the_nits_it_retired(tmp_path, capsys) -> None:
    5210:def test_a_landing_holds_its_carried_seeds_bugs_and_nits(tmp_path, capsys) -> None:

### Call 23

Command:
    sed -n 3240,3600p tests/test_land.py
Exit: 0
Output:
        assert _stack(root, tree, capsys, "person")["state"] == "stacked"
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "gate", out
        assert _run(capsys, factory.cmd_gate, tree, "001", True)[0] == 0
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "accept" and out["missing"] == ["behaviour"], out
        assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 0
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "review", out

        (tree / "broken.txt").write_text("", encoding="utf-8")
        assert _run(capsys, factory.cmd_accept, tree, "001")[0] == 1
        code, out = _run(capsys, factory.landing.cmd_land_verdicts, tree, "001")
        assert out["next"] == "stop" and "build/land-accept.md" in out["problems"][0], out


    def _train(root: Path, capsys, trees: list[Path], by: str = "auto") -> None:
        """Begin a train over `trees`' changes, unless one is under way."""
        if factory.read_train(root) is not None:
            return

### Call 24

Command:
    sed -n 1120,1140p plugins/factory/scripts/landing.py; grep -n "undone" plugins/factory/scripts/landing.py | sed -n 1,60p | grep -n "add(\|signal" 
Exit: 0
Output:
            n = len(pre["cases"].get("scope") or [])
            said = (f"skills' cases' scope unread: {pre['cases']['unread']}"
                    if pre["cases"].get("unread") else f"skills' cases in scope: {n}")  # fmt: skip
            add("cases", said, *_cases_signals(parts["cases"]))
        if probe and (command := cfg["land"].get("probe")) and (got := run_probe(worktree, command)):
            state, said = got
            add("probe", f"the host's probe refuses it: {said}" if state == "refused"
                else f"the host's probe didn't read: {said}")  # fmt: skip
        if n := len(parts["nits"]):
            past = sum(i["reason"] == factory.CAP_REASON for i in nit_findings(worktree, folder, cfg))
            add(
                "nits",
                f"nits to file: {n}" + (f", {past} past the cap of {factory.NIT_CAP}" if past else ""),
            )
        add("held", *[f"autopilot held it: {why}" for why in autopilot_holds(folder)])
        return signals, excluded


    13:699:    the host's probe's signal (`Host's probe:`, 365 R9), each undone note with its disposition,
    20:1115:        add("undone", f"undone notes to dispose of: {n}")

### Call 25

Command:
    grep -n "^def \|^@\|_seed_nits\|FAKE\|nits" tests/test_factory_seed.py | head -120
Exit: 0
Output:
    1293:def test_build_skill_opens_a_seed_behind_its_one_wait() -> None:
    1313:@pytest.mark.portable
    1314:def test_build_skill_opens_a_group_and_reports_its_setup() -> None:
    1316:    intent carry the group's nits on its `Nits taken in:` line, and names the repo's
    1332:@pytest.mark.portable
    1333:def test_seed_commands_are_documented() -> None:
    1382:def _after_host(tmp_path: Path, config: str = "") -> Path:
    1394:@needs_uv
    1395:def test_seed_gives_the_after_seeds_changes_as_depends_on(tmp_path, capsys) -> None:
    1416:@needs_uv
    1417:def test_seed_refusals_say_why_a_seed_is_not_open(tmp_path, capsys) -> None:
    1441:@needs_uv
    1442:def test_open_seed_says_why_a_seed_is_no_longer_open(tmp_path, capsys) -> None:
    1467:def _waiting_seed(tmp_path: Path, capsys, ids: list[str], tier: int, depends: str) -> tuple:
    1481:@needs_uv
    1482:def test_seed_start_refuses_a_draft_that_drops_an_after_wait(tmp_path, capsys) -> None:
    1497:@needs_uv
    1498:def test_seed_start_offers_the_hold_alone_to_a_tier_2_with_no_spec(tmp_path, capsys) -> None:
    1556:@needs_uv
    1557:def test_a_held_seed_opens_at_plan_with_no_spec_and_holds(tmp_path, capsys) -> None:

### Call 26

Command:
    sed -n 1,160p tests/test_factory_seed.py; sed -n 360,680p tests/test_factory_seed.py
Exit: 0
Output:
                    encoding="utf-8",
                )

        write(f"Fixes {NIT_2} in passing.\n\nNits taken in: {IDEA}.")
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert code == 1 and not (folder / "shown").exists(), out
        [why] = out["refusals"]
        assert NIT in why and NIT_2 in why and "Nits taken in:" in why, why
        write(f"Nits taken in: {NIT}, {NIT_2}.")
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert code == 0 and out["ids"] == [IDEA, NIT, NIT_2], out
        assert json.loads((folder / "shown").read_text(encoding="utf-8"))["ids"] == [IDEA, NIT, NIT_2]
        assert out["question"].startswith(f"Open {IDEA}, {NIT} and {NIT_2} as Tier {tier}")


    def test_start_routes_a_seed_to_its_form(tmp_path, monkeypatch) -> None:
        seen = []
        monkeypatch.setattr(factory, "cmd_seed_start", lambda *a: seen.append(a) or 0)
        args = factory.argparse.Namespace(id=IDEA, purpose="build")
        assert factory.cli_start(tmp_path, args) == 0 and seen == [(tmp_path, IDEA, "build")]

### Call 27

Command:
    grep -rn "no nit but\|only the nits the intent names\|→ seed: <title>\` to carry\|carried or dropped" tests/ | head; grep -n "^def main_checkout" -A15 plugins/factory/scripts/factory.py | head -20; grep -n "^def warn\b\|^def _warn\|^def warn(" plugins/factory/scripts/factory.py
Exit: 0
Output:
    tests/test_land.py:1056:    assert "its undone notes carried or dropped as shown," in notes and "assumed" not in notes
    tests/test_land.py:3490:        "its undone notes carried or dropped as shown, its agents' nits filed as shown, " in notes
    tests/test_land.py:3652:    for clause in ("its acceptance checks run as shown", "undone notes carried or dropped",
    9820:def main_checkout(root: Path) -> Path:
    9821-    """The repo's main checkout, the first git lists, from any of its checkouts."""
    9822-    found = _all_checkouts(root)
    9823-    return found[0] if found else root
    9824-
    9825-
    9826-def seed_folder(main: Path, seed: str) -> Path:
    9827-    """Where seed `seed`'s private drafts live until the yes: `.sdlc/reports/seeds/<id>/`."""
    9828-    return main / SEEDS / seed
    9829-
    9830-
    9831-def entry_text(main: Path, seed: str) -> str:
    9832-    """The register entry for `seed`, its heading and its lines, from the main checkout. A copy of
    9833-    autopilot's `seed_text()`, pinned by a test."""
    9834-    path = main / INBOX
    9835-    lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []

### Call 28

Command:
    grep -n "^def test.*spec\|_task(.*\"spec\"\|cmd_agent(.*spec" tests/test_factory_decisions.py | head -20; sed -n 1,40p tests/test_factory_decisions.py | head -40
Exit: 0
Output:
        UPGRADE_LINE,
        UPGRADE_Q,
        _build_report,
        _change,
        _escalated,
        _fields,
        _gate,
        _gate_config,
        _git,
        _head,
        _main_moves,
        _record,
        _restart,
        _review,
        _round,
        _run,
        _tier1_run,
        _touch,
        _upgraded,
        _verdicts,

### Call 29

Command:
    sed -n 1370,1420p tests/test_factory_decisions.py; grep -n "^def _change\b\|^def _change(" -A40 tests/factory_helpers.py | head -60; grep -n "def claude\|^def _autopilot\|autopilot_running" tests/conftest.py tests/factory_helpers.py tests/test_prompts.py | head
Exit: 0
Output:
    100-
    101-
    102-def _run(capsys, fn, *args) -> tuple[int, dict]:
    103-    code = fn(*args)
    104-    return code, json.loads(capsys.readouterr().out)
    105-
    106-
    107-def _review(root: Path, n: int, role: str, verdict: str, *changes: str) -> None:
    108-    folder = root / ".sdlc" / "work" / NAME / "reviews" / f"round-{n}"
    109-    folder.mkdir(parents=True, exist_ok=True)
    110-    body = "".join(f"- CHANGE: {c}\n" for c in changes)
    111-    tail = EVIDENCE if role == "behaviour" else ""
    112-    text = f"{verdict}\n{body}\n## Notes\n\nFine.\n{tail}"
    113-    (folder / f"{role}.md").write_text(text, encoding="utf-8")
    114-    if role == "behaviour":
    115-        _recorded(folder / f"{role}.md")
    116-
    117-
    tests/conftest.py:337:def claude(tmp_path: Path, monkeypatch):
    tests/test_prompts.py:398:def _autopilot(c: Case, task: str, state: dict, role: str) -> str:

### Call 30

Command:
    grep -rn 'cmd_agent, root, "[0-9]*", "spec"' tests/ | head; sed -n 1,60p tests/factory_helpers.py | grep -n "INTENT\|NAME" ; grep -n "^INTENT = " -A20 tests/factory_helpers.py; sed -n 330,370p tests/conftest.py
Exit: 0
Output:
        print(json.dumps({"type": "result", "is_error": code != 0, "result": reply, **figures}))
    sys.exit(code)
    """


    @pytest.fixture
    def claude(tmp_path: Path, monkeypatch):
        """A fake `claude` on PATH that records each call's argv and cwd; returns a reader for them."""
        bin_dir = tmp_path / "claude-bin"
        bin_dir.mkdir()
        (bin_dir / "claude").write_text(FAKE_CLAUDE, encoding="utf-8")
        (bin_dir / "claude").chmod(0o755)
        log = tmp_path / "claude.jsonl"
        monkeypatch.setenv("PATH", f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
        monkeypatch.setenv("FAKE_CLAUDE_LOG", str(log))
        monkeypatch.setenv("FAKE_CLAUDE_REPLY", "the report\n\n## Evidence\n$ ./check.sh\nok\nexit: 0")
        monkeypatch.delenv("FAKE_CLAUDE_EXIT", raising=False)
        monkeypatch.delenv("FAKE_CLAUDE_FIGURES", raising=False)
        monkeypatch.delenv("FAKE_CLAUDE_REPLIES", raising=False)
        return lambda: [json.loads(x) for x in log.read_text().splitlines()] if log.exists() else []

### Call 31

Command:
    sed -n 930,1010p tests/test_factory_agent.py
Exit: 0
Output:
        assert [ln for ln in after if ln not in before.splitlines() and runs not in ln] == []


    def test_a_long_spec_preview_is_cut(tmp_path, capsys, claude, monkeypatch) -> None:
        """210 R4, R5: Requirements past 40 lines keep the first 40, naming the draft for the rest; a
        recheck previews its own new draft."""
        root = _change(tmp_path, tier=2, stage="plan")
        reqs = "\n".join(f"R{n}. Requirement {n}." for n in range(1, 46))
        monkeypatch.setenv("FAKE_CLAUDE_REPLY", f"---\nid: 008\n---\n\n## Requirements\n\n{reqs}\n")
        code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
        assert code == 0, out
        lines = out["preview"].splitlines()
        assert len(lines) == factory.PREVIEW_LINES + 1
        assert lines[-1] == f"… 7 more lines in .sdlc/work/{NAME}/runs/spec-draft.md"
        monkeypatch.setenv("FAKE_CLAUDE_REPLY", "---\nid: 008\n---\n\n## Requirements\n\nR1. One.\n")
        code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None, None, True)
        assert code == 0 and out["preview"] == "## Requirements\n\nR1. One.", out


    SCAFFOLD = "---\nid: 008\nkind: spec\n---\n\n# 008 — spec\n\n<requirements>\n\n<design>\n"

### Call 32

Command:
    uv run --group dev pytest -q tests/test_land.py -k "reads_a_nit_in_every_shape" 2>&1 | tail -8
Exit: 0
Output:
    tests/test_land.py:3343: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_read_proposals_reads_a_nit_in_every_shape[one-line]
    FAILED tests/test_land.py::test_read_proposals_reads_a_nit_in_every_shape[wrapped]
    FAILED tests/test_land.py::test_read_proposals_reads_a_nit_in_every_shape[backticked]
    FAILED tests/test_land.py::test_read_proposals_reads_a_nit_in_every_shape[backticked-paths]
    FAILED tests/test_land.py::test_read_proposals_reads_a_nit_in_every_shape[spaced-weights]
    5 failed, 243 deselected in 4.34s

### Call 33

Command:
    uv run --group dev pytest -q tests/test_land.py -k "reads_a_nit_in_every_shape or wrapped_undone or preexisting_item_as_a_bug" 2>&1 | tail -4
Exit: 0
Output:
    ............                                                             [100%]
    12 passed, 236 deselected in 1.59s

### Call 34

Command:
    grep -n "^def _entry" -A15 tests/test_land.py
Exit: 0
Output:
    990:def _entry(name: str, **parts) -> dict:
    991-    empty = {"checks": [], "cases": {}, "undone": [], "assumed": [], "recover": [], "nits": []}
    992-    return {"change": name, **empty, **parts}
    993-
    994-
    995-def test_the_landing_question_names_only_what_the_batch_holds() -> None:
    996-    """103 R3: the script words the question, a clause for each thing some change holds."""
    997-    plain = factory.landing.land_question([_entry("001-a"), _entry("002-b")], "main")
    998-    assert plain == (
    999-        "Land 2 changes in this order, 001-a, 002-b, each shipped with its approver's impact as "
    1000-        "shown, or the one you give, "
    1001-        "committed, stacked in this order on main, gated once at the tip (a red tip bisected, "
    1002-        "the change at fault left out with why and the rest landed; a conflict resolved by one "
    1003-        "landing agent and reviewed again), brought up to date as often as main moves while "
    1004-        "landing, up to 3 times (a move that touches only the register rebased as each "
    1005-        "change closes, never gated or reviewed again), and closed in order, pushed as git.push "

### Call 35

Command:
    uv run --group dev pytest -q tests/test_land.py -k "cant_be_filed or shows_an_undone_nit" 2>&1 | tail -9
Exit: 0
Output:
    tests/test_land.py:3393: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_land.py::test_a_nit_that_cant_be_filed_is_carried_as_a_seed[no-path]
    FAILED tests/test_land.py::test_a_nit_that_cant_be_filed_is_carried_as_a_seed[no-weights]
    FAILED tests/test_land.py::test_a_nit_that_cant_be_filed_is_carried_as_a_seed[cost]
    FAILED tests/test_land.py::test_a_nit_that_cant_be_filed_is_carried_as_a_seed[value]
    FAILED tests/test_land.py::test_a_nit_that_cant_be_filed_is_carried_as_a_seed[unsplit]
    FAILED tests/test_land.py::test_land_check_shows_an_undone_nit_and_the_question_names_it
    6 failed, 248 deselected in 2.35s

### Call 36

Command:
    uv run --group dev pytest -q tests/test_land.py -k "cant_be_filed or shows_an_undone_nit or nit_in_every_shape or undone or bug or question" -n 4 2>&1 | tail -5
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .............................                                            [100%]
    29 passed in 7.12s

### Call 37

Command:
    uv run --group dev pytest -q tests/test_land.py -k "undone_nit" -n 3 2>&1 | grep -E "Error|assert|passed|failed" | head -20
Exit: 0
Output:
            assert f"nits to file: {cap}" in signals and "undone notes to dispose of: 1" in signals, signals
    >       assert refused is None and len(filed) == cap + 1, filed
    E       AssertionError: ['2026-12-14-1', '2026-12-14-2', '2026-12-14-3', '2026-12-14-4', '2026-12-14-5']
    E       assert (None is None and 5 == (5 + 1))
    tests/test_land.py:3733: AssertionError
    3 failed, 1 passed in 3.57s

### Call 38

Command:
    uv run --group dev pytest -q tests/test_land.py -k "undone_nit" -n 3 2>&1 | grep -E "Error|assert|passed|failed" | head -20
Exit: 0
Output:
    4 passed in 30.40s

### Call 39

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/prompts/approve.md")
    t = p.read_text(encoding="utf-8")
    old = "never guessed: with no word that fits, carry it as a seed.\n"
    assert t.count(old) == 1
    new = ("never guessed: with no word that fits, carry it as a seed. A small, local fix on named paths that a later change on those paths can take in is filed as a nit rather than carried as a seed: `→ nit: <path>[, <path>…]: <title> {<theme> <cost> <value>}`, its cost `S` or `M` and its value `med` or `low`, weighed as the reviewers weigh a nit; anything bigger stays a seed.\n")
    p.write_text(t.replace(old, new), encoding="utf-8", newline="\n")
    EOF
    git diff --stat
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 7, in <module>
    TypeError: write_text() got an unexpected keyword argument 'newline'
     plugins/factory/scripts/factory.py |   9 +-
     plugins/factory/scripts/landing.py |  87 ++++++++++++++++---
     tests/test_land.py                 | 171 +++++++++++++++++++++++++++++++++++++
     3 files changed, 254 insertions(+), 13 deletions(-)

### Call 40

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k "approve" 2>&1 | tail -2 && git diff --stat -- tests/prompts
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed, 81 deselected in 1.35s
     tests/prompts/approve-autopilot.txt          | 2 +-
     tests/prompts/approve-defaults-bare.txt      | 2 +-
     tests/prompts/approve-defaults-closes.txt    | 2 +-
     tests/prompts/approve-defaults-sensitive.txt | 2 +-
     tests/prompts/approve-defaults.txt           | 2 +-
     tests/prompts/approve-directed.txt           | 2 +-
     tests/prompts/approve-exhausted.txt          | 2 +-
     tests/prompts/approve-irreversible.txt       | 2 +-
     tests/prompts/approve-person.txt             | 2 +-
     tests/prompts/approve-stuck.txt              | 2 +-
     tests/prompts/approve-untestable.txt         | 2 +-
     tests/prompts/approve-upgraded.txt           | 2 +-
     tests/prompts/approve.txt                    | 2 +-
     13 files changed, 13 insertions(+), 13 deletions(-)

### Call 41

Command:
    git diff --word-diff=porcelain -- tests/prompts | grep '^[+-][^+-]' | sort | uniq -c
Exit: 0
Output:
      13 +Use `→ nit: <path>[, <path>…]: <title> {<theme> <cost> <value>}` rather than `→ seed:` for a small, local fix on named paths that a later change on those paths can take in, its cost `S` or `M` and its value `med` or `low`, weighed as

### Call 42

Command:
    sed -n 154,180p tests/test_factory_seed.py; grep -n "^def _nit_claims" -A25 scripts/sdlc.py | head -35
Exit: 0
Output:
    9544-        if load_change(p, home)["stage"] == "dropped":
    9545-            continue
    9546-        held = p / ENTRIES
    9547-        text = held.read_text(encoding="utf-8") if held.is_file() else ""
    9548-        retiring = [i for i, _ in held_entries(text)["retire"] if i in ids]
    9549-        for i in [*nits_taken_in(p, ids), *retiring]:
    9550-            claims.setdefault(i, p.name)
    9551-    return claims
    9552-
    9553-
    9554-def _claimed_by(entry: dict, claims: list[tuple[str, str]]) -> str | None:
    9555-    """The first open change `claims` (`_open_claims()`) says builds or fixes this entry, by its
    9556-    folder name; None when none does."""
    9557-    return next((name for ref, name in claims if ref_matches(ref, entry)), None)
    9558-
    9559-
    9560-def _as_written(entry: dict | None) -> dict | None:
    9561-    """An entry as its own lines hold it: without `after`, which `parse_entries()` resolves to the
    9562-    title of an entry still in the file, so a neighbour's removal would read as an edit. The
    9563-    `After:` line as written stays in `fields`."""

### Call 43

Command:
    sed -n 1580,1640p tests/test_factory_seed.py; tail -30 tests/test_factory_seed.py
Exit: 0
Output:
        offers `draft the spec now` and holds a hold-only seed with `open-seed` and `hold` alone;
        intent reads `next_up.seeds` from `status --json` for register ids."""
        build = " ".join(SKILL.read_text(encoding="utf-8").split())
        for words in (
            "`depends_on:` (`seed`'s `depends_on`, as given",
            "A Tier 2 that waits skips S3.",
            "go straight to S4",
            "`draft the spec now` (offered when `hold_only`): run S3, then S4 again",
            "run `open-seed` and `hold` only, with no `write-spec` and no `stage`",
            "for a Tier 2 with a spec draft also send the spec-writer",
            "With `hold_only` there is no spec draft to revise",
        ):
            assert words in build, words
        intent = " ".join((ROOT / "skills" / "intent" / "SKILL.md").read_text(encoding="utf-8").split())
        for words in (
            "sdlc.py status --json", "`next_up.seeds`", "`depends_on`", "`depends_on:` line",
            "It covers ideas and bugs only", "`[nit]` has no standing there, and is taken as before",
            "an id the register has no entry for at all",
        ):  # fmt: skip
            assert words in intent, words

### Call 44

Command:
    grep -n "^import\|^from" plugins/factory/scripts/factory.py | head -30; grep -n "^holding = \|holding = _load\|^    holding\b" plugins/factory/scripts/factory.py | head
Exit: 0
Output:
    115:import posixpath
    116:import re
    117:import shlex
    118:import shutil
    119:import socket
    120:import stat
    121:import subprocess
    122:import sys
    123:import tempfile
    124:import time
    125:import tomllib
    126:import uuid
    127:from collections.abc import Iterator
    128:from contextlib import ExitStack, contextmanager, nullcontext, redirect_stderr, suppress
    129:from datetime import UTC, date, datetime
    130:from pathlib import Path, PurePosixPath, PureWindowsPath
    131:from string import Template
    132:from typing import BinaryIO
    133:from urllib.parse import urlparse
    11314:holding = _load_holding()

### Call 45

Command:
    cat >> tests/test_factory_seed.py <<'EOF'


    # ---------------------------------------------------------------- 371: the nits offered on a path

    O_IDEA = "2026-12-10-1"
    N_FILE = "2026-12-10-2"
    N_UNDER = "2026-12-10-3"
    N_HOLDING = "2026-12-10-4"
    N_BUILDING = "2026-12-10-5"
    N_TAKEN = "2026-12-10-6"
    N_EXCLUDED = "2026-12-10-7"
    N_ELSEWHERE = "2026-12-10-8"


    def _offer_nit(ident: str, title: str, paths: str, cost: str = "S") -> str:
        return (
            f"## [{ident}] [nit] {title}\n\n{title}.\n\nTheme: drafts\nPaths: {paths}\nCost: {cost}\n"
            "Value: low\nRaised by: 007-keep-drafts (correctness)\n"
        )


    OFFER_REGISTER = "\n".join([
        "# Inbox\n\n> The register.\n",
        f"## [{O_IDEA}] [idea] Keep reopened drafts\n\nReopened drafts vanish in `src/drafts.py`.\n",
        _offer_nit(N_FILE, "The drafts module logs twice", "src/drafts.py"),
        _offer_nit(N_UNDER, "The guide's draft section is stale", "docs/guide.md", "M"),
        _offer_nit(N_HOLDING, "The source folder has a stray file", "src/"),
        _offer_nit(N_BUILDING, "A draft's id isn't checked", "src/drafts.py"),
        _offer_nit(N_TAKEN, "A draft's title isn't trimmed", "src/drafts.py"),
        _offer_nit(N_EXCLUDED, "A draft's date is local", "src/drafts.py"),
        _offer_nit(N_ELSEWHERE, "The other module is untidy", "other.py"),
    ])  # fmt: skip


    def _offer_host(tmp_path: Path, claimed: bool = False) -> Path:
        """A host on `main` with tracked `src/drafts.py`, `src/list.py`, `docs/guide.md` and
        `other.py`, and the register above; with `claimed`, an open change 009 building `N_BUILDING`
        (its `idea:`) and taking in `N_TAKEN` (its Approach's `Nits taken in:` line)."""
        root = tmp_path / "host"
        (root / ".sdlc" / "work").mkdir(parents=True)
        for rel in ("src/drafts.py", "src/list.py", "docs/guide.md", "other.py"):
            (root / rel).parent.mkdir(parents=True, exist_ok=True)
            (root / rel).write_text("x = 1\n", encoding="utf-8")
        (root / ".gitignore").write_text(".claude/worktrees/\n", encoding="utf-8")
        (root / ".sdlc" / "work" / "inbox.md").write_text(OFFER_REGISTER, encoding="utf-8")
        _git(root, "init", "-q", "-b", "main")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        if claimed:
            _taken(root, N_BUILDING, f"\n## Approach\n\nKeep them.\n\nNits taken in: {N_TAKEN}.\n")
        return root


    @needs_uv
    def test_offered_nits_are_the_open_unclaimed_ones_on_the_named_paths(
        tmp_path, monkeypatch
    ) -> None:
        """371 R9: a nit is offered when no open change claims it (by `building` or `taken_by`), it
        isn't excluded, and its path is a named file, sits under a named directory, or is a directory
        holding a named file; each with its fields, in the register's order. An unreadable register
        offers none, with why, never a stop."""
        root = _offer_host(tmp_path, claimed=True)
        texts = ["Edits `src/drafts.py` and the guide under `docs/`."]
        nits, why = factory.offered_nits(root, "main", texts, [N_EXCLUDED])
        assert why is None
        assert [n["id"] for n in nits] == [N_FILE, N_UNDER, N_HOLDING], nits
        assert nits[0] == {"id": N_FILE, "title": "The drafts module logs twice", "theme": "drafts",
                           "cost": "S", "value": "low", "paths": ["src/drafts.py"]}  # fmt: skip
        assert factory.offered_nits(root, "main", ["Names nothing at all."], []) == ([], None)
        monkeypatch.setattr(factory, "_sdlc", lambda args, cwd, **k: (1, None, "boom"))
        nits, why = factory.offered_nits(root, "main", texts, [])
        assert nits == [] and "sdlc.py nits couldn't be read" in why and "boom" in why


    def _offer_seeded(tmp_path: Path, capsys, tier: int, approach: str = "") -> tuple[Path, Path]:
        """The group `O_IDEA`, `N_FILE` prepared on the offer host, its draft intent naming
        `src/drafts.py` and taking in `N_FILE` (and `approach`'s ids) on the right line."""
        root = _offer_host(tmp_path)
        code, out = _run(capsys, factory.cmd_seed, root, [O_IDEA, N_FILE])
        assert code == 0, out
        folder = root / SEEDS / O_IDEA
        draft = _draft(tier).replace(
            "Reopened drafts vanish on reload.",
            f"Reopened drafts vanish in `src/drafts.py`; {N_FILE} logs twice.",
        )
        if tier == 1:
            draft = draft.replace("Keep them.", f"Keep them.\n\nNits taken in: {N_FILE}{approach}.")
        (folder / "intent.md").write_text(draft, encoding="utf-8", newline="\n")
        return root, folder


    @needs_uv
    def test_seed_offers_the_open_nits_on_the_entries_paths(tmp_path, capsys) -> None:
        """371 R12: `seed`'s output names the open nits on the paths its entries name, the group's own
        left out, and writes nothing but `entry.md`; none is `[]`."""
        root = _offer_host(tmp_path)
        code, out = _run(capsys, factory.cmd_seed, root, [O_IDEA, N_FILE])
        assert code == 0, out
        assert [n["id"] for n in out["offered_nits"]] == [
            N_HOLDING, N_BUILDING, N_TAKEN, N_EXCLUDED
        ], out["offered_nits"]  # fmt: skip
        assert sorted(p.name for p in (root / SEEDS / O_IDEA).iterdir()) == ["entry.md"]
        code, out = _run(capsys, factory.cmd_seed, root, N_ELSEWHERE)
        assert code == 0 and out["offered_nits"] == [], out


    @needs_uv
    def test_seed_spec_prompt_offers_the_nits_on_the_drafts_paths(
        tmp_path, capsys, monkeypatch
    ) -> None:
        """371 R11: the seed's first spec draft is told the open nits on the draft intent's paths,
        the group's own left out; a revision is not."""
        root, folder = _offer_seeded(tmp_path, capsys, 2)
        session = Session()
        monkeypatch.setattr(factory, "_claude", session)
        code, out = _run(capsys, factory.cmd_seed_spec, root, O_IDEA, None, False)
        assert code == 0, out
        prompt = session.calls[-1]["argv"][2]
        assert "These open nits sit on paths this change names: " in prompt, prompt
        assert f'{N_HOLDING} "The source folder has a stray file" (S low, drafts; src/)' in prompt
        assert N_FILE not in prompt.split("These open nits", 1)[1], "the group's own nit"
        code, out = _run(capsys, factory.cmd_seed_spec, root, O_IDEA, None, True)
        assert "These open nits" not in session.calls[-1]["argv"][2]


    @needs_uv
    @pytest.mark.parametrize("tier", [1, 2])
    def test_seed_question_names_the_nits_taken_in_beyond_the_group(tmp_path, capsys, tier) -> None:
        """371 R13: the seed's question names each nit its drafts take in that isn't the group's, and
        a Tier 1's preview shows the Approach's `Nits taken in:` line."""
        root, folder = _offer_seeded(tmp_path, capsys, tier, f", {N_HOLDING}, {N_UNDER}")
        if tier == 2:
            (folder / "runs").mkdir()
            (folder / "runs" / "spec-draft.md").write_text(
                DRAFTED_SPEC.replace(
                    "## Requirements\n\n", f"## Requirements\n\nNits taken in: {N_FILE}, {N_HOLDING}.\n\n"
                ),
                encoding="utf-8",
            )
        code, out = _run(capsys, factory.cmd_seed_start, root, O_IDEA, "build")
        assert code == 0, out
        extra = f"nits {N_HOLDING} and {N_UNDER}" if tier == 1 else f"nit {N_HOLDING}"
        assert f", taking in {extra} from the register" in out["question"], out["question"]
        taken = (
            f"Nits taken in: {N_FILE}, {N_HOLDING}, {N_UNDER}." if tier == 1
            else f"Nits taken in: {N_FILE}, {N_HOLDING}."
        )  # fmt: skip
        assert taken in out["preview"], out["preview"]


    @needs_uv
    def test_seed_start_refuses_taking_in_a_claimed_nit(tmp_path, capsys) -> None:
        """371 R14: `start` refuses, writing nothing, drafts that take in a nit an open change claims,
        naming it."""
        root, folder = _offer_seeded(tmp_path, capsys, 1, f", {N_TAKEN}")
        _taken(root, N_BUILDING, f"\n## Approach\n\nKeep them.\n\nNits taken in: {N_TAKEN}.\n")
        code, out = _run(capsys, factory.cmd_seed_start, root, O_IDEA, "build")
        assert code == 1 and not (folder / "shown").exists(), out
        assert any(N_TAKEN in r for r in out["refusals"]), out["refusals"]
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "offered_nits or offers_the or nits_taken_in_beyond or claimed_nit" -n 4 2>&1 | grep -E "^(FAILED|ERROR)|passed|failed"
Exit: 0
Output:
    FAILED tests/test_factory_seed.py::test_seed_offers_the_open_nits_on_the_entries_paths
    FAILED tests/test_factory_seed.py::test_seed_spec_prompt_offers_the_nits_on_the_drafts_paths
    FAILED tests/test_factory_seed.py::test_seed_question_names_the_nits_taken_in_beyond_the_group[2]
    FAILED tests/test_factory_seed.py::test_seed_start_refuses_taking_in_a_claimed_nit
    FAILED tests/test_factory_seed.py::test_seed_question_names_the_nits_taken_in_beyond_the_group[1]
    5 failed, 2 passed in 10.01s

### Call 46

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -k "offers_the or nits_taken_in_beyond or claimed_nit" -n 4 2>&1 | grep -E "^E " | head -12
Exit: 0
Output:
    E       KeyError: 'offered_nits'
    E       AssertionError: Change folder: .sdlc/reports/seeds/2026-12-10-1. Worktree: <tmp>/pytest-of-<user>/pytest-721/popen-gw2/test_seed_spec_prompt_offers_t0/host. Draft spec.md for thi
    E       assert 'These open nits sit on paths this change names: ' in "Change folder: .sdlc/reports/seeds/2026-12-10-1. Worktree: <tmp>/p... Keep the scaffold's frontmatter and its `# NNN` h
    E       AssertionError: Open 2026-12-10-1 and 2026-12-10-2 as Tier 1 change NNN-keep-drafts (NNN if still free when created), found here, in a new worktree and branch off main, and run the factory on it: the builder plans and builds it, wit
    E       assert ', taking in nits 2026-12-10-4 and 2026-12-10-3 from the register' in 'Open 2026-12-10-1 and 2026-12-10-2 as Tier 1 change NNN-keep-drafts (NNN if still free when created), found here, in ...ost 29 agent runs, agents in auto,
    E       AssertionError: {'seed': '2026-12-10-1', 'folder': '.sdlc/reports/seeds/2026-12-10-1', 'for': 'build', 'tier': 1, ...}
    E       assert (0 == 1)
    E       AssertionError: Open 2026-12-10-1 and 2026-12-10-2 as Tier 2 change NNN-keep-drafts (NNN if still free when created), found here, in a new worktree and branch off main, write this spec (the spec-writer's draft run already spent), an
    E       assert ', taking in nit 2026-12-10-4 from the register' in 'Open 2026-12-10-1 and 2026-12-10-2 as Tier 2 change NNN-keep-drafts (NNN if still free when created), found here, in ... agents in auto, all left uncommitted at stage: test

### Call 47

Command:
    grep -n "^TAKEN_RE\|^def _listed" -A4 plugins/factory/scripts/factory.py
Exit: 0
Output:
    1797:def _listed(names: list[str]) -> str:
    1798-    """`a`, `a and b`, `a, b and c`; `no reviewer` for none, which the config allows."""
    1799-    if not names:
    1800-        return "no reviewer"
    1801-    return names[0] if len(names) == 1 else f"{', '.join(names[:-1])} and {names[-1]}"
    --
    9158:TAKEN_RE = re.compile(r"^\s*(?:[-*]\s+)?(?:\*\*)?nits taken in:(?:\*\*)?(.*)$", re.IGNORECASE)
    9159-
    9160-
    9161-# An indented line that starts a list item of its own: never a `Nits taken in:` line's wrap.
    9162-LIST_ITEM_RE = re.compile(r"^\s+(?:[-*+]|\d+\.)\s")
    --
    10699:def _listed_value(ids: list[str]) -> str:
    10700-    """A frontmatter value as intent writes it: `[a, b]`."""
    10701-    return f"[{', '.join(ids)}]"
    10702-
    10703-

### Call 48

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -n 4 2>&1 | grep -E "^(FAILED|ERROR)|^E  |passed|failed" | head -20
Exit: 0
Output:
    69 passed in 46.58s

### Call 49

Command:
    grep -n "^def _autopilot" -A15 tests/test_prompts.py; grep -rn "AUTOPILOT_RUN_ENV\|autopilot_running" tests/*.py | grep -v "^tests/test_autopilot" | head -8
Exit: 0
Output:
    402-
    403-CASES: dict[str, Callable[[Case], str]] = {
    404-    "spec": lambda c: c.task(_state(next="spec"), "spec", "spec-writer"),
    405-    "spec-upgraded": lambda c: c.task(_state(next="spec", upgraded=UPGRADE), "spec", "spec-writer"),
    406-    "spec-revise": _spec_revise,
    407-    "spec-recheck": lambda c: c.task(_state(next="spec"), "spec", "spec-writer", recheck=True),
    408-    "spec-seed": lambda c: factory.seed_spec_prompt(
    409-        c.root, c.root / ".sdlc" / "reports" / "seeds" / "2026-12-04-34", None, False
    410-    ),
    411-    "build": lambda c: c.task(_state(), "build", "builder"),
    412-    "build-restart": lambda c: _restart(c, reconsider=False, words=False),
    413-    "build-restart-reconsider": lambda c: _restart(c, reconsider=True, words=False),
    tests/test_factory_gate.py:1251:    monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV, "held")
    tests/test_factory_gate.py:1254:    name = factory.AUTOPILOT_RUN_ENV
    tests/test_factory_agent.py:1606:    monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
    tests/test_factory_agent.py:1608:    monkeypatch.setattr(factory, "autopilot_running", lambda r: False)
    tests/test_factory_seed.py:1094:    monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV, "held")
    tests/test_factory_seed.py:1096:    name = factory.AUTOPILOT_RUN_ENV
    tests/test_factory_seed.py:1107:    monkeypatch.setenv(factory.AUTOPILOT_RUN_ENV, str(common / factory.AUTOPILOT_RUN_LOCK))
    tests/test_holding.py:492:        monkeypatch.setattr(factory, "autopilot_running", lambda root: True)

### Call 50

Command:
    grep -n "^from factory_helpers\|^    _verdicts,\|^)" tests/test_factory_decisions.py | head -5; sed -n 40,60p tests/test_factory_decisions.py
Exit: 0
Output:
        _verified,
        factory,
        needs_uv,
        sdlc,
    )

    # ---------------------------------------------------------------- decisions that are a person's


    def test_decisions_reach_the_ledger_once_with_stable_ids(tmp_path, capsys) -> None:
        root = _change(tmp_path)
        _build_report(root, 1, "- DECISION: [blocking] Keep drafts 30 days or forever? Recommend 30.\n")
        _review(root, 1, "security", "VERDICT: PASS", "")
        review = root / ".sdlc" / "work" / NAME / "reviews" / "round-1" / "security.md"
        review.write_text(review.read_text() + "- DECISION: [default] Log the draft id? Assuming no.\n")
        code, out = _run(capsys, factory.cmd_decisions, root, "008")
        assert code == 0 and out["added"] == ["D1", "D2"]
        assert (out["pending"], out["assumed"]) == (["D1"], ["D2"])
        ledger = (root / ".sdlc" / "work" / NAME / "decisions.md").read_text(encoding="utf-8")
        assert "- [ ] D1 (builder round 1, blocking): Keep drafts 30 days" in ledger

### Call 51

Command:
    cat >> tests/test_factory_decisions.py <<'EOF'


    # ---------------------------------------------------------------- 371: nits offered to the spec

    NAMED_NIT = "2026-12-10-1"
    OFFERED_NIT = "2026-12-10-2"
    ELSEWHERE_NIT = "2026-12-10-3"


    def _nit_entry(ident: str, title: str, paths: str) -> str:
        return (
            f"## [{ident}] [nit] {title}\n\n{title}.\n\nTheme: docs\nPaths: {paths}\nCost: S\n"
            "Value: low\nRaised by: 007-keep-drafts (correctness)\n"
        )


    def _offering(tmp_path: Path) -> Path:
        """A Tier 2 change at plan whose Problem names `README.md` and `NAMED_NIT`, with a register
        of three nits: the one it names, one on `README.md`, and one elsewhere."""
        root = _change(tmp_path, tier=2, stage="plan")
        register = root / ".sdlc" / "work" / "inbox.md"
        register.write_text(
            "# Inbox\n\n> The register.\n\n"
            + _nit_entry(NAMED_NIT, "The readme's first line is vague", "README.md") + "\n"
            + _nit_entry(OFFERED_NIT, "The readme has no title", "README.md") + "\n"
            + _nit_entry(ELSEWHERE_NIT, "The changelog is terse", "CHANGELOG.md"),
            encoding="utf-8",
        )  # fmt: skip
        intent = root / ".sdlc" / "work" / NAME / "intent.md"
        intent.write_text(
            intent.read_text(encoding="utf-8").replace(
                "Real prose, not a template.",
                f"Real prose: `README.md` says too little, and {NAMED_NIT} says why.",
            ),
            encoding="utf-8",
        )
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "register")
        return root


    @needs_uv
    def test_the_spec_prompt_offers_the_nits_on_the_intents_paths(tmp_path, capsys, claude) -> None:
        """371 R10: a first spec draft is told the open nits on the intent's paths, leaving out those
        the intent names; a recheck is not."""
        root = _offering(tmp_path)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
        assert code == 0, out
        prompt = claude()[-1]["argv"][1]
        assert factory.prompt_part(
            "spec", "nits", nits=f'{OFFERED_NIT} "The readme has no title" (S low, docs; README.md)'
        ) in prompt, prompt  # fmt: skip
        assert NAMED_NIT not in prompt.split("These open nits", 1)[1]
        assert ELSEWHERE_NIT not in prompt
        code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None, None, True)
        assert code == 0 and "These open nits" not in claude()[-1]["argv"][1], out


    @needs_uv
    def test_an_autopilot_spec_prompt_offers_no_nits(tmp_path, capsys, claude, monkeypatch) -> None:
        """371 R10: under autopilot the spec-writer is offered no nit: autopilot takes none unasked."""
        root = _offering(tmp_path)
        monkeypatch.setattr(factory, "autopilot_running", lambda r: True)
        code, out = _run(capsys, factory.cmd_agent, root, "008", "spec", None, None)
        assert code == 0, out
        prompt = claude()[-1]["argv"][1]
        assert "never break or relax one yourself" in prompt, "autopilot's own part is there"
        assert "These open nits" not in prompt and OFFERED_NIT not in prompt
    EOF
    uv run --group dev pytest -q tests/test_factory_decisions.py -k "offers" -n 2 2>&1 | grep -E "^(FAILED|ERROR)|^E  |passed|failed" | head
Exit: 0
Output:
    E       AssertionError: Change folder: .sdlc/work/008-reopen-drafts. Worktree: <tmp>/pytest-of-<user>/pytest-723/popen-gw0/test_the_spec_prompt_offers_th0/repo. Draft spec.md for this ch
    E       assert 'These open nits sit on paths this change names: 2026-12-10-2 "The readme has no title" (S low, docs; README.md). Take...becomes a requirement and goes on the Nits taken in: line; name in your questions each one you took and
    E        +  where 'These open nits sit on paths this change names: 2026-12-10-2 "The readme has no title" (S low, docs; README.md). Take...becomes a requirement and goes on the Nits taken in: line; name in your questions each one you took a
    E        +    where <function prompt_part at 0x10a4047c0> = factory.prompt_part
    FAILED tests/test_factory_decisions.py::test_the_spec_prompt_offers_the_nits_on_the_intents_paths
    1 failed, 1 passed in 1.53s

### Call 52

Command:
    uv run --group dev pytest -q tests/test_factory_decisions.py -k "offers or spec_prompt" -n 2 2>&1 | grep -E "^(FAILED|ERROR)|^E  |passed|failed" | head
Exit: 0
Output:
    3 passed in 2.66s

### Call 53

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k "spec-nits" 2>&1 | tail -1 && cat tests/prompts/spec-nits.txt && uv run --group dev pytest -q tests/test_prompts.py -n 4 2>&1 | tail -1 && git status --short tests/prompts
Exit: 1
Output:
    1 failed, 96 deselected in 0.98s
    cat: tests/prompts/spec-nits.txt: No such file or directory

### Call 54

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k "spec-nits" 2>&1 | grep -E "^E  " | head -8
Exit: 0
Output:
    E       AssertionError: ('worktree', 'list', '--porcelain')

### Call 55

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k "spec-nits" 2>&1 | tail -1 && cat tests/prompts/spec-nits.txt && echo && uv run --group dev pytest -q tests/test_prompts.py -n 4 2>&1 | tail -1 && git status --short tests/prompts
Exit: 1
Output:
    1 failed, 96 deselected in 0.50s
    cat: tests/prompts/spec-nits.txt: No such file or directory

### Call 56

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k "spec-nits" 2>&1 | grep -E "^E  |Error" | head -8; grep -n "^def _all_checkouts" -A15 plugins/factory/scripts/factory.py
Exit: 0
Output:
    >       raise AssertionError(args)
    E       AssertionError: ('rev-parse', '--path-format=absolute', '--git-common-dir')
    tests/test_prompts.py:127: AssertionError
    779:def _all_checkouts(root: Path) -> list[Path]:
    780-    """Every checkout of this repo, a detached one (a rebase under way) included."""
    781-    out = _git(root, "worktree", "list", "--porcelain") or ""
    782-    return [
    783-        Path(line[len("worktree ") :]) for line in out.splitlines() if line.startswith("worktree ")
    784-    ]
    785-
    786-
    787-def load_config(root: Path, text: str | None = None) -> tuple[dict, list[str]]:
    788-    """`.sdlc/factory.toml` over the defaults, and what was wrong with it. A bad key is a warning,
    789-    never quietly ignored: a reviewer spelled `secruity` would otherwise never run. With `text`,
    790-    that is the file's text, read in place of this checkout's (`_run_fields()`). The base
    791-    branch's file is read once a call, each table's reader asking the same (`git_memo()`, 310)."""
    792-    with git_memo():
    793-        return _load_config(root, text)
    794-

### Call 57

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q tests/test_prompts.py -k "spec-nits" 2>&1 | tail -1 && cat tests/prompts/spec-nits.txt && echo && uv run --group dev pytest -q tests/test_prompts.py -n 4 2>&1 | tail -1 && git status --short tests/prompts
Exit: 0
Output:
    1 passed, 96 deselected in 0.07s
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Draft spec.md for this change. Every nit it takes in becomes a requirement, and its id goes on the Requirements section's `Nits taken in: <id>, <id>` line; an id written anywher
    97 passed in 1.17s
     M tests/prompts/approve-autopilot.txt
     M tests/prompts/approve-defaults-bare.txt
     M tests/prompts/approve-defaults-closes.txt
     M tests/prompts/approve-defaults-sensitive.txt
     M tests/prompts/approve-defaults.txt
     M tests/prompts/approve-directed.txt
     M tests/prompts/approve-exhausted.txt
     M tests/prompts/approve-irreversible.txt
     M tests/prompts/approve-person.txt
     M tests/prompts/approve-stuck.txt
     M tests/prompts/approve-untestable.txt
     M tests/prompts/approve-upgraded.txt
     M tests/prompts/approve.txt
    ?? tests/prompts/spec-nits.txt

### Call 58

Command:
    grep -n "never counted against the agents' cap" plugins/factory/README.md
Exit: 0
Output:
    235:  <value>; <paths>)`), never counted against the agents' cap; each nit its agents weighed to file, as a `[nit]` entry with its theme, paths,

### Call 59

Command:
    awk '/^```sh$/{f=1;next} /^```$/{f=0;next} f' .sdlc/work/371-undone-notes-as-nits/checks.md > /tmp/371-checks.sh && n=0 && while IFS= read -r line; do n=$((n+1)); sh -c "$line" || { echo "check $n failed"; exit 1; }; done < /tmp/371-checks.sh && echo "all $n checks pass"
Exit: 0
Output:
    all 6 checks pass

### Call 60

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    1889 |     `Theme:`, `Paths:`, `Cost:`, `Value:` and `Raised by:` (ids from one `next-entry` call; the
    1890 |     file started with its title when missing), each item ticked
    1891 |     `→ seed: <id>`, `→ bug: <id>` or `→ nit: <id>`, each dropped one ticked `→ dropped: <reason>`, and each
         |                                                                                                     ^^^^^^^
    1892 |     assumed decision ticked as confirmed. What a rerun finds ticked, or filed (`filed_nit()`), it
    1893 |     never writes again. The ids of the nits it filed, and None or why nothing was
         |

    E501 Line too long (102 > 100)
        --> tests/test_factory_seed.py:1754:101
         |
    1752 |         (folder / "runs" / "spec-draft.md").write_text(
    1753 |             DRAFTED_SPEC.replace(
    1754 |                 "## Requirements\n\n", f"## Requirements\n\nNits taken in: {N_FILE}, {N_HOLDING}.\n\n"
         |                                                                                                     ^^
    1755 |             ),
    1756 |             encoding="utf-8",
         |

    Found 3 errors.

### Call 61

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    597 |     with what the question shows of it; a nit with its weights and what the question shows of it,
    598 |     or, when it can't be filed, a seed saying why, 371), its assumed decisions (the open
    599 |     defaults, each with what the build assumed, its first `- OPTION:`, and the approver's `- CONFIRM:` reason, each None
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^^
    600 |     when it has none), the defaults the approver settled, each with its reason, never among those
    601 |     to confirm, the `How to recover:` lines its commit will carry, and, read from its worktree
        |

    E501 Line too long (129 > 100)
        --> plugins/factory/scripts/landing.py:1892:101
         |
    1890 |     file started with its title when missing), each item ticked
    1891 |     `→ seed: <id>`, `→ bug: <id>` or `→ nit: <id>`, each dropped one ticked
    1892 |     `→ dropped: <reason>`, and each assumed decision ticked as confirmed. What a rerun finds ticked, or filed (`filed_nit()`), it
         |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    1893 |     never writes again. The ids of the nits it filed, and None or why nothing was
    1894 |     written."""
         |

    Found 2 errors.

### Call 62

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
    598 |     or, when it can't be filed, a seed saying why, 371), its assumed decisions (the open
    599 |     defaults, each with what the build assumed, its first `- OPTION:`, and the approver's
    600 |     `- CONFIRM:` reason, each None when it has none), the defaults the approver settled, each with its reason, never among those
        |                                                                                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    601 |     to confirm, the `How to recover:` lines its commit will carry, and, read from its worktree
    602 |     `root` with `cfg`, the agents' nits to file as `[nit]` entries (`nit_findings()`'s `file`,
        |

    E501 Line too long (118 > 100)
        --> plugins/factory/scripts/landing.py:1893:101
         |
    1891 |     `→ seed: <id>`, `→ bug: <id>` or `→ nit: <id>`, each dropped one ticked
    1892 |     `→ dropped: <reason>`, and each assumed decision ticked as confirmed. What a rerun finds
    1893 |     ticked, or filed (`filed_nit()`), it never writes again. The ids of the nits it filed, and None or why nothing was
         |                                                                                                     ^^^^^^^^^^^^^^^^^^
    1894 |     written."""
    1895 |     cfg, _ = factory.load_config(root)
         |

    Found 2 errors.

### Call 63

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 1
Output:
         --> plugins/factory/scripts/factory.py:10063:10
          |
    10062 |         f'{n["id"]} "{n["title"]}" ({n["cost"]} {n["value"]}, {n["theme"]}; '
          -         f'{", ".join(n["paths"] or [])})'
    10063 +         f"{', '.join(n['paths'] or [])})"
    10064 |         for n in nits
          |

    unformatted: File would be reformatted
        --> tests/test_factory_seed.py:1673:70
         |
    1672 | @needs_uv
         - def test_offered_nits_are_the_open_unclaimed_ones_on_the_named_paths(
         -     tmp_path, monkeypatch
         - ) -> None:
    1673 + def test_offered_nits_are_the_open_unclaimed_ones_on_the_named_paths(tmp_path, monkeypatch) -> None:
    1674 |     """371 R9: a nit is offered when no open change claims it (by `building` or `taken_by`), it
         |

    2 files would be reformatted, 397 files already formatted

### Call 64

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py tests/test_factory_seed.py && git diff --stat
Exit: 0
Output:
     plugins/factory/skills/land/SKILL.md         |   6 +-
     tests/prompts/approve-autopilot.txt          |   2 +-
     tests/prompts/approve-defaults-bare.txt      |   2 +-
     tests/prompts/approve-defaults-closes.txt    |   2 +-
     tests/prompts/approve-defaults-sensitive.txt |   2 +-
     tests/prompts/approve-defaults.txt           |   2 +-
     tests/prompts/approve-directed.txt           |   2 +-
     tests/prompts/approve-exhausted.txt          |   2 +-
     tests/prompts/approve-irreversible.txt       |   2 +-
     tests/prompts/approve-person.txt             |   2 +-
     tests/prompts/approve-stuck.txt              |   2 +-
     tests/prompts/approve-untestable.txt         |   2 +-
     tests/prompts/approve-upgraded.txt           |   2 +-
     tests/prompts/approve.txt                    |   2 +-
     tests/test_factory_decisions.py              |  68 +++++++++++
     tests/test_factory_seed.py                   | 155 ++++++++++++++++++++++++
     tests/test_land.py                           | 171 +++++++++++++++++++++++++++
     tests/test_prompts.py                        |  18 +++
     27 files changed, 665 insertions(+), 52 deletions(-)
    [This command modified 2 files you've previously read: plugins/factory/scripts/factory.py, tests/test_factory_seed.py. Call Read before editing.]

### Call 65

Command:
    uv run --group dev pytest -q tests/test_land.py tests/test_factory_seed.py tests/test_factory_decisions.py tests/test_prompts.py -n "${SDLC_CPUS:-4}"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 12%]
    ........................................................................ [ 25%]
    ........................................................................ [ 38%]
    ........................................................................ [ 51%]
    ........................................................................ [ 64%]
    ........................................................................ [ 77%]
    ........................................................................ [ 90%]
    ..................................................                       [100%]
    554 passed in 575.14s (0:09:35)

### Call 66

Command:
    echo "SDLC_CPUS=${SDLC_CPUS:-unset}"; cd <path-to-clone>/.claude/worktrees/371-undone-notes-as-nits && ls tests/*.py | wc -l
Exit: 0
Output:
    SDLC_CPUS=1
          80

### Call 67

Command:
    grep -lE "approver\.md|spec-writer\.md|land.*SKILL|build.*SKILL|factory.*README|REFERENCE\.md|prompts/spec|seed_spec_prompt|seed_question|seed_preview|read_proposals|land_parts|_dispose|missing_nits" tests/*.py | tr '\n' ' '
Exit: 0
Output:
    tests/test_archive.py tests/test_autopilot.py tests/test_config_resolution.py tests/test_defaults.py tests/test_evals.py tests/test_factory_agent.py tests/test_factory_decisions.py tests/test_factory_depth.py tests/test_factory_docs.py test

### Call 68

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_modules.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_defaults.py tests/test_surface.py tests/test_nothing_local.py tests/test_windows.py -n "${SDLC_CPUS:-1}"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  6%]
    ........................................................................ [ 12%]
    ........................................................................ [ 19%]
    ........................................................................ [ 25%]
    ........................................................................ [ 31%]
    ........................................................................ [ 38%]
    ........................................................................ [ 44%]
    ........................................................................ [ 50%]
    ........................................................................ [ 57%]
    ........................................................................ [ 63%]
    ........................................................................ [ 69%]
    ........................................................................ [ 76%]
    ........................................................................ [ 82%]
    ........................................................................ [ 88%]
    ........................................................................ [ 95%]
    .......................................................                  [100%]
    1135 passed in 50.31s

### Call 69

Command:
    uv run --group dev pytest -q tests/test_factory_agent.py tests/test_holding.py tests/test_nits.py -k "spec or seed or nit or offer" -n "${SDLC_CPUS:-1}"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..............................                                           [100%]
    30 passed in 9.96s

### Call 70

Command:
    uv run --group dev pytest -q tests/test_autopilot.py -k "spec or seed or intent" -n "${SDLC_CPUS:-1}"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..........                                                               [100%]
    10 passed in 19.69s

### Call 71

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    400 files already formatted

### Call 72

Command:
    awk '/^```sh$/{f=1;next} /^```$/{f=0;next} f' .sdlc/work/371-undone-notes-as-nits/checks.md > /tmp/371-checks.sh && n=0 && while IFS= read -r line; do n=$((n+1)); sh -c "$line" || { echo "check $n failed"; exit 1; }; done < /tmp/371-checks.sh && echo "all $n checks pass"
Exit: 0
Output:
    all 6 checks pass

### Call 73

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py tests/test_factory_decisions.py tests/test_prompts.py -k "offered_nits or offers_the or nits_taken_in_beyond or claimed_nit or offers_no_nits or spec" -n "${SDLC_CPUS:-1}"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................                                                 [100%]
    24 passed in 23.82s

## Run 2

Session: 49f39e0f-40e3-452d-bf64-a2087a630e11
Task: fix

### Call 1

Command:
    grep -nE "FAILED|Error|^E |failed|passed" .sdlc/work/371-undone-notes-as-nits/build/round-1.gate.md | head -40
Exit: 0
Output:
    93:    tests/test_factory_depth.py:790: AssertionError
    95:    FAILED tests/test_factory_depth.py::test_the_docs_round_rework_prompt_names_only_doc_paths
    96:    1 failed, 5995 passed, 62 skipped in 722.43s (0:12:02)

### Call 2

Command:
    sed -n 40,95p .sdlc/work/371-undone-notes-as-nits/build/round-1.gate.md; grep -n "def test_the_docs_round_rework_prompt_names_only_doc_paths" -A40 tests/test_factory_depth.py
Exit: 0
Output:
    794-    """271 R11: with `[light] rounds` equal to `rounds`, or no sensitive list, neither the
    795-    question nor the preview names a docs round, which can't happen there."""
    796-    config = '[commands]\ncheck = "./check.sh"\n\n[review]\nsensitive = ["src/auth/"]\n'
    797-    root = _change(tmp_path / "equal", 1, "plan", config=config)
    798-    _on_base(root, "rounds = 2\n")
    799-    out = _preview(root, capsys)
    800-    assert "(or code and behaviour in up to 2 rounds when the diff touches no" in out["question"]
    801-    assert "docs-only" not in out["question"] and "docs-only" not in out["preview"]
    802-    out = _preview(_change(tmp_path / "unlisted", 1, "plan"), capsys)
    803-    assert "docs-only" not in out["question"] and "docs-only" not in out["preview"]
    804-
    805-
    806-def test_readme_names_the_docs_round() -> None:
    807-    """271 R13: the *Depth follows risk* bullet says when a light run gets its docs round and
    808-    when it exhausts."""
    809-    text = " ".join((ROOT / "plugins" / "factory" / "README.md").read_text("utf-8").split())
    810-    bullet = text.split("**Depth follows risk.**")[1].split("### ")[0]
    811-    assert "one docs-only round" in bullet and "the docs reviewer alone" in bullet
    812-    assert "`[light] rounds` is below `rounds`" in bullet
    813-    assert "exhausts" in bullet and "a docs round that strays" in bullet.lower()

### Call 3

Command:
    grep -n "^FACTORY_SCRIPT" plugins/factory/scripts/factory.py
Exit: 0
Output:
    8904:FACTORY_SCRIPT = Path(__file__).resolve()

### Call 4

Command:
    uv run --group dev pytest -q tests/test_factory_depth.py::test_the_docs_round_rework_prompt_names_only_doc_paths
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 27.93s

### Call 5

Command:
    uv run --group dev ruff check tests/test_factory_depth.py && uv run --group dev ruff format --check tests/test_factory_depth.py
Exit: 0
Output:
    All checks passed!
    1 file already formatted


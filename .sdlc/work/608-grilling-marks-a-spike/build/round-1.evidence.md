# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c9d6887f-fa00-4bd3-abba-3e3a0e4dbe34
Task: build

### Call 1

Command:
    ls .sdlc/work/608-grilling-marks-a-spike/ && cat .sdlc/work/608-grilling-marks-a-spike/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Spike an unfiled idea with `/sdlc-factory:spike`.** The spike takes a register id and appends to the filed notes. Making it work before filing is a change to the spike of its own, so the feasibility case stops the filing instead (R10).
    - **Have autopilot hold a seed with an unanswered mark.** Autopilot may not read the notes, and it never runs a spike. That would be a change to autopilot's own contract.

    ## Verification

    - `./check.sh`: ruff, the format check, pytest and `claude plugin validate --strict`, all green. That includes `tests/test_factory_seed.py`, `tests/test_factory_spike.py`, `tests/test_skills.py` and `test_nothing_else_names_the_notes`.
    - `uv run --group dev pytest -q tests/test_factory_seed.py -k "spike or marks"`: the new tests for R2–R8 pass.
    - `uv run --group dev pytest -q -m portable`: the reader's tests pass on the Windows job's selection.
    - `factory.py accept` on the change: each *checks.md* section exits 0.
    - The person's, by hand:
      1. Grill an idea with a question that only trying settles, and see the tagged line in the filing preview.
      2. Run `/sdlc-factory:build <id>` and see the offer, with no seed folder made.
      3. Run `/sdlc-factory:spike <id>` in a second session.
      4. Run `/sdlc-factory:build <id>` again and see the question's `⚠ ` line naming the spike's day.
    - The person's: `sdlc.py run-cases`, a paid run, if a skill case for idea or build is added or changed.

    ?? .sdlc/work/608-grilling-marks-a-spike/
    13d6dfd6 Close 594-landing-scans-every-pushed-file
    d6f43f69 The landing's leak scan reads every file it would push
    d93f58fc Close 590-retro-reads-the-issue-register

### Call 2

Command:
    F=plugins/factory/scripts/factory.py; wc -l $F; grep -n "SPIKE_HEADING\|def spike_section\|def _spike_heading\|def seeds_notes\|def joined_notes\|NOTES_CODE\|SEED_NOTES\|def cmd_seed\b\|def cmd_seed(\|def cmd_seed_start\|def seed_short\|def seed_question\|def seed_preview\|def _spike_seed_why\|def _spike_refusals\|def register_on_issues\|FENCE_RE =\|def _spike_append\|without.spike\|\"seed\"" $F | head -80
Exit: 0
Output:
    14313:        "seed": seed, "state": "open", "resumed": resumed,
    14318:        "heading": SPIKE_HEADING.format(day=state["started"][:10]),
    14328:    out: dict = {"seed": seed, "refusals": _spike_refusals(root, main, seed)}
    14345:            "seed": seed,
    14375:        return emit({"seed": seed, "refusals": [f"no spike open on {seed}: begin one first"]}, 1)
    14380:        return emit({"seed": seed, "refusals": [why]}, 1)
    14401:def _spike_heading(text: str) -> int | None:
    14407:        elif not fenced and SPIKE_HEADING_RE.match(line):
    14412:def spike_section(state: dict, findings: str) -> str:
    14416:    return f"{SPIKE_HEADING.format(day=day)}\n\n{note}\n\n{findings.strip(chr(10))}\n"
    14423:    out: dict = {"seed": seed, "refusals": []}
    14483:def _spike_append(main: Path, seed: str, section: str) -> bool:
    14515:    if any((r["seed"], r.get("started")) == (seed, state["started"]) for r in rows):
    14520:    row = {"seed": seed, "started": started, "ended": ending["at"],
    14573:    out: dict = {"seed": seed, "answer": None, "appended": False, "row": None, "why": None,
    14621:    seen = {(r["seed"], r.get("started")) for r in have}
    14627:            if (row["seed"], row.get("started")) not in seen:
    14628:                seen.add((row["seed"], row.get("started")))
    14671:        return emit({"seed": seed, "refusals": [refusal]}, 1)
    14679:    out = {"seed": seed, "state": "none", "refusals": []}

### Call 3

Command:
    F=plugins/factory/scripts/factory.py; sed -n 12690,12730p $F; echo ----; sed -n 12895,12960p $F; echo ----; sed -n 13270,13420p $F
Exit: 0
Output:
            warnings=[w for i in ids for w in after_warnings(i, seeds)]
            + ([why_offered] if why_offered else []),
            offered_nits=offered, notes=_notes(notes, notes.relative_to(main).as_posix()),
        )  # fmt: skip
        return emit(out)


    @command(
        "seed",
        "prepare a seed group's private draft folder for /sdlc-factory:build, or --discard it",
        arg("id", nargs="+", help="the register ids, YYYY-MM-DD-N, the first the group's lead"),
        arg("--discard", action="store_true", help="remove the lead's draft folder, and nothing else"),
    )
    def cli_seed(root: Path, args) -> int:
        return cmd_seed(root, args.id, args.discard)


    def _seed_draft(folder: Path) -> tuple[str | None, dict, str | None]:
        """The seed's draft `intent.md`, its frontmatter, and its title (`# NNN — <title>`, else the
        slug, de-hyphenated, as `new` titles a change with none); (None, {}, None) with no draft."""

### Call 4

Command:
    F=plugins/factory/scripts/factory.py; sed -n 13570,13870p $F
Exit: 0
Output:
        spec = spec_draft.read_text(encoding="utf-8") if tier == 2 and spec_draft.is_file() else None
        texts = [text, spec] if spec is not None else [text]
        waits, warned = [], []
        if not refusals:
            waits, warned = holding.waits_on(main, out["base"], depends_ids(text), None, texts)
        hold_only = tier == 2 and spec is None
        if hold_only and not refusals and not any("depends_on" in w["why"].split("; ") for w in waits):
            refusals.append(no_spec)
        out["hold_only"] = hold_only
        if refusals:
            return emit(out, 1)
        out["light"] = light_fields(cfg, tier)
        out["models_at"], out["efforts_at"] = run_models(main, folder, cfg, tier, fable)
        out["fable"] = fable_offer(True, 1) if fable else None
        base = out["base"]
        check = _base_check(main, base)
        serving = serving_clause(meta.get("serves") or "", _outcome_names(config, open_ids))
        ids_from = (config.get("archive") or {}).get("ids_from")
        setup = out["worktree_setup"] = _base_setup(main)
        # The one list the question, the hold's digest and the preview are each given (514 R1).

### Call 5

Command:
    F=plugins/factory/scripts/factory.py; sed -n 14210,14300p $F; echo ----; sed -n 14395,14420p $F; echo; grep -n "NOTES_CODE\|def test_nothing_else_names_the_notes\|FILED_NOTES" -r tests scripts plugins | head -20
Exit: 0
Output:
    tests/test_board.py:5436:        _write(repo / records.FILED_NOTES / f"{ident}.md", f"# {ident}\n\n## [{ident}] [idea] x\n")
    tests/test_board.py:5438:    _write(repo / records.FILED_NOTES / "2026-11-08-1" / "entry.md", "## [2026-11-08-1] [idea] x\n")
    tests/test_factory_seed.py:2399:FILED_NOTES = ".sdlc/reports/notes"
    tests/test_factory_seed.py:2528:    r"CHANGE_NOTES|SEED_NOTES|FILED_NOTES|reports/notes|notes_part|notes_refusal|filed_notes"
    tests/test_factory_seed.py:2533:NOTES_CODE = {
    tests/test_factory_seed.py:2542:    ROOT / "scripts" / "run_records.py": {"FILED_NOTES", "CHANGE_NOTES", "joined_notes"},
    tests/test_factory_seed.py:2571:def test_nothing_else_names_the_notes() -> None:
    tests/test_factory_seed.py:2573:    spec-writer's (502 R18), and no script but the four `NOTES_CODE` lists names the notes: not
    tests/test_factory_seed.py:2582:    files += [p for p in (ROOT / "scripts").rglob("*.py") if p not in NOTES_CODE]
    tests/test_factory_seed.py:2583:    files += [p for p in FACTORY_PY.parent.glob("*.py") if p not in NOTES_CODE]
    tests/test_factory_seed.py:2589:    for path, allowed in NOTES_CODE.items():
    scripts/run_records.py:3834:FILED_NOTES = REPORTS / "notes"
    scripts/sdlc.py:1043:            "notes": str(home / run_records.FILED_NOTES),
    scripts/sdlc.py:12659:# A seed's design notes (545): `run_records.FILED_NOTES`, one ignored file a seed in the main
    scripts/sdlc.py:12667:    return home / run_records.FILED_NOTES / f"{ident}.md"
    scripts/sdlc.py:12717:            why = notes_unignored(home, run_records.FILED_NOTES / path.name)
    scripts/sdlc.py:12721:            why = f"{run_records.FILED_NOTES.as_posix()} can't be made: {e}"
    scripts/sdlc.py:12825:            if why := notes_unignored(home, run_records.FILED_NOTES / path.name):
    scripts/sdlc.py:13246:        if why := notes_unignored(home, run_records.FILED_NOTES / path.name):
    plugins/factory/scripts/factory.py:12906:# entries (`run_records.FILED_NOTES`, 545), then a change's in its worktree's `.sdlc/reports/`

### Call 6

Command:
    sed -n 2380,2620p tests/test_factory_seed.py; sed -n 3820,3860p scripts/run_records.py; grep -n "def joined_notes" -A20 scripts/run_records.py
Exit: 0
Output:
    3844-    """Several design notes as one text, in the order given, a blank line between them, one alone
    3845-    byte for byte. A text the joined ones already hold whole is skipped, so notes that several
    3846-    seeds repeat are kept once and joining again changes nothing. Compared by whole lines: a short
    3847-    text inside a longer line isn't held, since the file it came from is removed after."""
    3848-    out = ""
    3849-    for text in texts:
    3850-        body = text.strip("\n")
    3851-        if not out.strip("\n"):
    3852-            out = text
    3853-        elif body and f"\n{body}\n" not in "\n" + out.strip("\n") + "\n":
    3854-            out = out.rstrip("\n") + "\n\n" + text
    3855-    return out
    3856-
    3857-
    3858-def review_debt(state: dict) -> dict:
    3859-    """The run's review debt (245), the sum over its calls of each kind's weight, every call
    3860-    counted once by its kind, change and id."""
    3861-    weights = state["config"]["debt_weights"]
    3862-    seen, by_kind = set(), {}
    3863-    for call in state.get("calls") or []:

### Call 7

Command:
    F=plugins/factory/scripts/factory.py; sed -n 13870,13960p $F; grep -n "def cli_seed_start\|\"--for\"" $F | head
Exit: 0
Output:
        if split is None:
            raise ValueError("the change's spec.md scaffold has no frontmatter")
        rest = body[1] if body is not None else draft
        return "".join(split[0]) + _numbered(rest, number)


    def _shown_refusals(main: Path, folder: Path, seed: str, tier: str | None) -> list[str]:
        """Why the drafts aren't the ones `start` showed: never shown, or changed since, the group
        `entry.md` holds, the base branch's `commands.worktree_setup` and the design notes (added,
        edited or removed, 486 R9) included."""
        try:
            shown = json.loads((folder / SEED_SHOWN).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return [f"nothing was shown: run start {seed} --for build and ask first"]
        found = []
        if seed_ids(folder) != shown.get("ids"):
            found.append(f"the seed group changed since start showed it: run start {seed} again")
        if _base_setup(main) != shown.get("setup"):
            found.append(
    2844:    arg("--for", dest="purpose", choices=sorted(STARTS), required=True),

### Call 8

Command:
    grep -n "def ask_fields" -A30 plugins/factory/scripts/factory.py | head -45; cat plugins/factory/skills/build/seed.md | sed -n 1,80p
Exit: 0
Output:
    When it exits, check the draft, in `<folder>/runs/`, as Step 1 does, with `--recheck` once.

    **A Tier 2 that waits skips S3.** When `seed`'s `depends_on` is non-empty and the group holds no
    nit, go straight to S4: its question offers the hold, and the spec is drafted when the hold is
    released, so it never goes stale behind the wait. A group with a nit runs S3 as usual.

    **S4. Ask for the run:**

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start <id> --for build
    ```

    On refusals, show them and stop. Its one write is `<folder>/shown`, the hashes of what it showed:
    `open-seed` refuses when any changed after it. Then show, naming the seeds: the draft intent, its
    `serves:` and `origin:` lines each with where it came from in a comment
    (`serves: [O3]  # proposed from <id>: O3 (Few stops)`, `origin: self  # proposed from <id>` or
    `# inferred`); with `notes.exists`, the design notes whole, each part named by its own source line;
    for a Tier 2 with a spec draft, the draft and its questions; then the run, as Step 1 shows it for a
    change. A seed's `preview` puts the drafts first, so when it ends in "… more lines" the run is what
    it cut: show `details` whole and each role's model from `models_at` instead. Say that the only spend

### Call 9

Command:
    sed -n 80,200p plugins/factory/skills/build/seed.md; grep -n "seed\|without" plugins/factory/skills/build/SKILL.md | head -30
Exit: 0
Output:
    3:description: Add one change to the factory's supervisor, this session — the spec-writer drafts a Tier 2's spec first, and after one approval the builder plans and implements it in its own session in the change's worktree, reviewers check
    4:argument-hint: "[NNN — the change to add, or one or more register ids (YYYY-MM-DD-N …) — the seeds to open and build as one change] [--model fable — its builder on Fable, on your word]"
    12:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py seed *)'
    13:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py open-seed *)'
    45:that it runs without the person until it reaches a decision of theirs, runs out of rounds, or hits a
    70:context summary, and before a step on a change or seed, read the open lines with `instruct --list`,
    81:**Given register ids rather than a change** (one or more `YYYY-MM-DD-N`), read `seed.md` and follow
    192:setup command a seed's yes runs), an `Also, typed:` line naming the answers in `typed`, then the
    201:its answers. Its fullest form without a spec draft, each clause only where the base branch's
    216:For a seed group it opens the change first, every id, its tier, what it serves and where it came
    227:A Tier 1 seed's dialog is `(yes / show the details / edit the intent / change the tier)`, its
    229:`change the tier` typed, and its no a dismissed dialog or a typed no. Its answers are *The seed's
    230:answers*, in `seed.md`.
    245:share, then on usage credits, which a headless session spends without asking)`), and the preview's
    261:me`), typed, holds without approving the run: the next `/sdlc-factory:build NNN` asks again. An answer in `hold.typed` is left out of the dialog, and is still taken when
    262:typed in Other. `hold.answer` is a yes option and carries the same preview as `yes`. A seed's `hold_only` question
    269:then `start`'s `preview` with a spec draft, or `start`'s `preview` alone without one or for a seed
    296:`rerun.md` says; on the hold's answer, take only the steps `hold.md` gives; for a seed, open the
    297:change as `seed.md` says. With a `restart`, `rerun.md` says what runs in place of `write-spec` and
    351:   without stopping the run or asking a question. When the person answers one, `words.md` says how

### Call 10

Command:
    cat skills/idea/grill.md; grep -n "Still open" -B30 -A12 skills/idea/SKILL.md | head -90
Exit: 0
Output:
    175-```
    176-## Decided by the person
    177-- <decision>: <answer>. <why, in a line; "the recommendation, taken with a yes" where it was>
    178-
    179-## Looked up
    180-- <fact> (<path>)
    181-
    182:## Still open
    183-- <decision>? Recommended, not decided: <answer>. <why>
    184-```
    185-
    186-Show them whole, beside the entry. They are never committed, so they may hold what the public entry
    187-can't, but never a password, token or key: they are plain text, and a later session reads them.
    188-Several ideas from one discussion each get notes that stand alone, with what they share repeated.
    189-Only a new entry gets notes: an edit, a retirement and `--themes` write none.
    190-
    191-**An idea better as several seeds.** After a grilling or a discussion, never for an idea filed as
    192-told, an idea that holds several things, each of which could be built and landed on its own, is
    193-drafted split. Say why in one line before the drafts. Take every id in one call,
    194-`next-entry --count <n>` with `<n>` the seeds, and show each entry as above with its own id and

### Call 11

Command:
    F=plugins/factory/scripts/factory.py; sed -n 14483,14512p $F; sed -n 2620,2700p tests/test_factory_seed.py; sed -n 1,140p tests/test_factory_seed.py | grep -n "^def \|^[A-Z_]* =\|^import\|^from" 
Exit: 0
Output:
    16:import re
    17:import subprocess
    18:import sys
    19:from datetime import date
    20:from pathlib import Path
    22:import orphans
    23:import pytest
    24:from factory_helpers import (
    38:IDEA = "2026-12-04-34"
    39:BUG = "2026-12-04-35"
    40:FILED = "2026-12-04-36"
    41:BAD_ISSUE = "2026-12-04-37"
    43:NIT = "2026-12-04-3"
    45:REGISTER = f"""\
    91:def _host(tmp_path: Path, config: str = "") -> Path:
    105:def _tree(root: Path) -> dict[str, bytes]:
    114:def _git_state(root: Path) -> dict:
    123:SEEDS = ".sdlc/reports/seeds"
    126:REPORTS_IGNORE = ".sdlc/reports/.gitignore"
    129:def _outside(before: dict, after: dict, seed: str) -> dict:

### Call 12

Command:
    T=tests/test_factory_seed.py; sed -n 20,140p $T; grep -n "def _seeded\|def _draft\|def _with_notes\|def _run\b\|def _run(\|def test_the_seed_question_shows_the_notes\|_sdlc_on_issues(monkeypatch" $T
Exit: 0
Output:
    def _outside(before: dict, after: dict, seed: str) -> dict:
        """The files written, changed or removed outside the seed's folder."""
        inside = f"{SEEDS}/{seed}/"
        keys = (before.keys() | after.keys()) - {REPORTS_IGNORE}
        return {
            k: k in after for k in keys if not k.startswith(inside) and before.get(k) != after.get(k)
        }


    # ---------------------------------------------------------------- R1, R2, R12: seed


    379:def _draft(tier: int = 2, slug: str = "keep-drafts", serves: str = "none") -> str:
    397:def _seeded(
    2102:def _with_notes(folder: Path, text: str = NOTES) -> Path:
    2285:def test_the_seed_question_shows_the_notes(tmp_path, capsys) -> None:
    2619:def _sdlc_on_issues(monkeypatch, backend: str = "issues") -> list[list[str]]:
    2647:    ran = _sdlc_on_issues(monkeypatch)
    2662:    _sdlc_on_issues(monkeypatch, backend="file")

### Call 13

Command:
    T=tests/test_factory_seed.py; sed -n 375,430p $T; sed -n 2095,2115p $T; sed -n 2280,2330p $T; sed -n 2660,2760p $T
Exit: 0
Output:
        git = _git_state(root)
        if case == "added":
            _with_notes(folder)
        elif case == "edited":
            _with_notes(folder, NOTES + "\nA cache after all.\n")
        else:
            (folder / "notes.md").unlink()
        code, out = _run(capsys, factory.cmd_open_seed, root, IDEA)
        assert code == 1 and out["refusals"] == [
            f"the design notes changed since start showed them: run start {IDEA} again"
        ], out
        assert _git_state(root) == git and not (folder / "opened").exists()


    @needs_uv
    def test_an_old_shown_with_no_notes_still_opens(tmp_path, capsys, monkeypatch) -> None:
        assert {a[0] for a in ran} == {"config", "entries"}
        # `config` decides: a config that names the value but resolves to the file keeps the file.
        _sdlc_on_issues(monkeypatch, backend="file")
        assert factory.named_nits(root, folder) == [NIT, NIT_2]

### Call 14

Command:
    F=plugins/factory/scripts/factory.py; grep -n "^def _sdlc\b\|^def _sdlc(\|^def _seed_items\|^def _seed_config\|^def entry_text\|^def _seed_nits\|^def offered_nits" $F; sed -n "$(grep -n '^def _sdlc(' $F | cut -d: -f1),+25p" $F; sed -n "$(grep -n '^def _seed_items' $F | cut -d: -f1),+25p" $F; sed -n "$(grep -n '^def _seed_config' $F | cut -d: -f1),+12p" $F
Exit: 0
Output:
        if seed is None:
            return f"{ident}: no entry in the register has that id"
        if seed.get("state") == "waiting":
            after = [
                f"{a.get('id') or a.get('title')} ("
                + (f"taken by {a['change']}" if a.get("change") else "no change has taken it") + ")"
                for a in seed.get("after") or [] if a.get("open")
    def _seed_config(main: Path) -> tuple[dict, str | None]:
        """`sdlc.py config`, or why it can't be read."""
        code, data, said = _sdlc(["config"], main)
        if code or data is None:
            return {}, f"sdlc.py config couldn't be read: {said.strip()[-300:]}"
        return data, None


    def _outcome_names(config: dict, open_ids: list[str] | None) -> list[dict] | None:
        """Each open outcome's `id` and `name`, from `config`'s product doc; None without one."""
        product = (config.get("docs") or {}).get("product") or {}
        if not product.get("exists") or open_ids is None:
            return None

### Call 15

Command:
    grep -rn "cmd_seed\b\|cmd_seed(\|\"seed\"," plugins/factory/scripts/*.py scripts/*.py | grep -v "^plugins/factory/scripts/factory.py:1[34][0-9][0-9][0-9]:.*emit" | head -20; grep -n "def short_question" -A15 plugins/factory/scripts/factory.py
Exit: 0
Output:
    scripts/sdlc.py:12133:                rows.append({"entry": seed, "kind": "seed", "verdict": "shipped",
    scripts/sdlc.py:12136:                rows.append({"entry": seed, "kind": "seed", "verdict": "open"})
    scripts/sdlc.py:12144:                rows.append({"entry": seed, "kind": "seed",
    scripts/sdlc.py:12259:    the one call `seed` takes again (306). This is a copy of `factory.py`'s `cmd_seed()` refusals
    2470:def short_question(opening: str, eye: list[str], dialog: list[str], typed: list[str]) -> str:
    2471-    """The short form (499 R2): the `opening` line, a `⚠ ` line for each of `eye`, one
    2472-    `Also, typed:` line naming each of `typed` but `no` when there is one, and `SHORT_ASK` with
    2473-    the `dialog`'s answers in parentheses."""
    2474-    lines = [opening, *(f"{EYE}{e}" for e in eye)]
    2475-    if named := [f"`{t}`" for t in typed if t != "no"]:
    2476-        lines.append(f"{TYPED_LEAD}{', '.join(named)}.")
    2477-    lines.append(f"{SHORT_ASK} ({' / '.join(dialog)})")
    2478-    return "\n".join(lines)
    2479-
    2480-
    2481-def ask_fields(long: str, opening: str, eye: list[str], hold: dict | None = None) -> dict:
    2482-    """`question`, `details` and `typed` from a long builder's `long` question and the short
    2483-    form's `opening` and `eye` lines (499 R1): `details` is `long` up to its closing
    2484-    ` (<answers>)`, byte for byte. Its answers, then the long question's overflow on a `hold`'s
    2485-    `typed`, are cut by `dialog_answers()`; the hold's own `answer` and `plain`, where its

### Call 16

Command:
    sed -n 1,40p tests/test_factory_spike.py; grep -n "spike_section" tests/test_factory_spike.py | head -5; grep -n "spike\|notes" plugins/factory/README.md | head -30; grep -n "needs a spike\|From a spike\|build <id> takes it\|grilling" docs/REFERENCE.md | head
Exit: 0
Output:
    786:  of its own), an `L` or a `high` value is carried to `notes.md`, and an unweighed nit is only
    1364:  notes.md                      - [ ] lines for what the last round still kept, and pre-existing ones
    1394:  runs/spike.jsonl              each spike run on the change's seeds before it existed, a row
    1395:                                open-seed carried from .sdlc/reports/spikes/<id>/: seed, started,
    1459:  notes.md                      the design notes, when there are any: seed starts it from the ones
    1460:                                kept when the seeds were filed (.sdlc/reports/notes/<id>.md), and
    1463:                                .sdlc/reports/notes.md, never committed, and removes the filed ones
    1475:A spike on a seed (`/sdlc-factory:spike`) keeps its state beside them, ignored too, and only its
    1476:record outlives its end, until `open-seed` carries it into the change's `runs/spike.jsonl`:
    1479:.sdlc/reports/spikes/<id>/
    1480:  state.json                    the spike: its seed, worktree, branch, base commit and started,
    1484:                                appends to .sdlc/reports/notes/<id>.md under ## From a spike
    1487:  records.jsonl                 a row a spike: seed, started, ended, kept, base, and figures (its
    1692:notes landed as its call. A look and a reconsider line are yours alone: autopilot never answers
    1881:`sdlc.py entries` prints, a seed's design notes then read by `entries --notes` (558). A run's
    1979:notes both keep:
    2020:- **The design notes**, at `run_records.py`'s two paths. The ones kept when a seed is filed,
    2021:  `.sdlc/reports/notes/<id>.md` in the main checkout, are core's: the factory's `seed` reads them
    1325:where nothing was discussed, a line under the heading saying which. After a grilling, which
    1342:| `/sdlc-factory:spike <id>` ends with a yes | its findings appended as one `## From a spike, <day>` section, made into the ignored file when there was none; with the register on GitHub issues the spike is refused |

### Call 17

Command:
    sed -n 1318,1350p docs/REFERENCE.md; grep -n "seed paragraph\|/sdlc-factory:build <register id\|draft folder\|Given register ids\|\*\*\`/sdlc-factory:build" plugins/factory/README.md | head; sed -n 176,200p plugins/factory/README.md
Exit: 0
Output:
      renames, re-ranks or closes one the same way; with no words, lists the open lines (*Your
      instructions about the queue*, below).
    - **`/sdlc-factory:spike <register id> [question]`**, from the main checkout, in a session of its
      own that you start (with `claude --effort ultracode` when you want its workflows; nothing in the
      plugin turns it on), never the supervisor's. It settles by trying what no one could settle by
      reading, just before a seed's spec: `factory.py spike <id> --begin` makes a throwaway checkout of
      the base branch, `.claude/worktrees/spike-<id>` on `sdlc-spike/<id>` (names no reader of change
      worktrees takes for a change, nor numbering for a number), the session moves in with
      `EnterWorktree`, and works there with Claude Code's own tools, the suite through
      `spike <id> --check`, which holds a gate's weight in the machine's pool. It commits nothing. Its
      one question shows the `## From a spike, <date>` section exactly as the end appends it to the
      seed's filed notes, under a line saying it is what the spike showed and never your decision; the
      yes appends it, the no throws it away, and either way `--end` records the spike's tokens and
      minutes from the transcripts on its branch (`sdlc.py branch-figures`) and removes the checkout
      and its branch (`git branch -d` alone: a branch holding a commit is kept, for you to delete).
      The spec-writer reads the section once the seed is built, and close reports the cost as
      `Sdlc-Spike`'s `seed*` keys. Refused on an open change (whose own `stage: spike` serves), a seed
      `seed` has a folder for, the register on GitHub issues, an agent's session and autopilot; and
      `seed` refuses a seed with a spike standing.
    - **`/sdlc-factory:land [NNN…]`**, from the main checkout. It lands the ready

### Call 18

Command:
    sed -n 46,70p plugins/factory/README.md
Exit: 0
Output:
    (ideas, bugs and a theme's nits) as one change, as `/sdlc:intent <id> <id>` does, and builds it
    behind the supervisor's one question. `seed` prepares a private folder for it, named by its first
    id, `.sdlc/reports/seeds/<id>/`,
    which ignores itself; the supervisor drafts the intent there, as `/sdlc:intent` would, the
    spec-writer drafts a Tier 2's spec there, and `start <id> --for build` asks one question showing
    the intent (its tier, `serves:` and `origin:`), the spec, the repo's `commands.worktree_setup`
    when it names one, and the run. Nothing is created, filed, run or committed before the yes: then
    `open-seed` makes the change through `sdlc.py new` (its worktree, branch and issue), runs that
    setup command once from the main checkout, as `/sdlc:intent` does (a failure reported, never a
    stop), writes the intent and the spec draft as they were shown, with the number filled and the
    group on `idea:`, `fixes:` and `closes:`, and the run starts. A no removes the folder
    (`seed <id> --discard`) and leaves the seeds in the register. A `;` batch goes through
    `/sdlc:intent`.

    A change that should land after others can be opened now and built later. `start` reads its
    `depends_on:` and gives `waits_on`: each change it names that has no `Close` commit on the base
    branch yet. It also proposes each other open change whose diff touches a path the intent or spec
    (or a seed's drafts) names, for the person to confirm, with a measure of each shared file: the
    lines it changes, and whether it is the same code (a function, symbol or section the intent or
    spec names, whose lines the open change edits), layout only, or only mentioned. On a change no

### Call 19

Command:
    grep -n "^# -------" tests/test_factory_seed.py | tail -5; tail -30 tests/test_factory_seed.py; grep -n "^def spike\|def _spike_state_of\|^def _host\|def _begin\|spike_section(" tests/test_factory_spike.py | head
Exit: 0
Output:
        folder.mkdir(parents=True)
        (folder / "intent.md").write_text(f"## Approach\n\nNits taken in: {NIT}, {NIT_2}\n", "utf-8")
        ran = _sdlc_on_issues(monkeypatch)
        assert factory.named_nits(root, folder) == [NIT, NIT_2]
        assert "Reopened drafts vanish" in factory.entry_text(root, IDEA)
        assert ran == [], "the file backend asks sdlc.py nothing"
        (root / ".sdlc" / "config.toml").write_text(
            '[archive]\ntarget = "github"\n[register]\nbackend = "issues"\n', encoding="utf-8"
        )
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "issues")
        assert factory.named_nits(root, folder) == [NIT_2], "the file's nit isn't read"
        assert [b["title"] for b in factory.open_bugs(root)] == ["The drafts list crashes on GitHub"]
        assert "Read from the issues." in factory.entry_text(root, IDEA)
        assert factory.seeds_notes(root, [IDEA]) == [f"# Notes of {IDEA}\n"]
        assert {a[0] for a in ran} == {"config", "entries"}
        # `config` decides: a config that names the value but resolves to the file keeps the file.
        _sdlc_on_issues(monkeypatch, backend="file")
        assert factory.named_nits(root, folder) == [NIT, NIT_2]
    52:def _host(tmp_path: Path, config: str = "") -> Path:

### Call 20

Command:
    cat >> tests/test_factory_seed.py <<'EOF'


    # ---------------------------------------------------------------- 608: a mark that asks for a spike

    MARK = (
        "- (needs a spike: try it on a phone) Does the drawer fit? Recommended, not decided: yes. "
        "It fits."
    )
    ASKED = "Does the drawer fit? Recommended, not decided: yes. It fits."
    SPIKE_20 = "## From a spike, 2026-12-20\n\n> From a spike session.\n\nIt fits.\n"
    SPIKE_21 = "## From a spike, 2026-12-21\n\nIt still fits.\n"
    # Each text, the marks `spike_marks()` reads in it (question, settles, answered) and its findings.
    MARK_SHAPES = {
        "plain": (MARK, [(ASKED, "try it on a phone", False)], []),
        "any case": ("- (Needs A Spike: run it) Is it fast?", [("Is it fast?", "run it", False)], []),
        "parentheses": (
            "- (needs a spike: time `run(x)` (twice)) Is it fast?",
            [("Is it fast?", "time `run(x)` (twice)", False)],
            [],
        ),
        "continued": (
            "- (needs a spike: run\n  it) Is it\n  fast enough?\nNot the bullet.",
            [("Is it fast enough?", "run it", False)],
            [],
        ),
        "star": ("* (needs a spike: run it) Is it fast?", [("Is it fast?", "run it", False)], []),
        "indented": ("  - (needs a spike: run it) Is it fast?", [("Is it fast?", "run it", False)], []),
        "unclosed": (
            "- (needs a spike: run it and see. Is it fast?",
            [("", "run it and see. Is it fast?", False)],
            [],
        ),
        "fenced": (f"```\n{MARK}\n```\n", [], []),
        "mid-line": ("- Is it fast? (needs a spike: run it)", [], []),
        "prose": ("This needs a spike: run it, then decide.", [], []),
        "answered": (
            f"# 1 — A\n\n## Still open\n{MARK}\n\n{SPIKE_20}",
            [(ASKED, "try it on a phone", True)],
            ["2026-12-20"],
        ),
        "two spikes": (
            f"{MARK}\n\n{SPIKE_20}\n{SPIKE_21}",
            [(ASKED, "try it on a phone", True)],
            ["2026-12-20", "2026-12-21"],
        ),
        "a fenced heading": (
            f"{MARK}\n\n```\n{SPIKE_20}```\n", [(ASKED, "try it on a phone", False)], []
        ),
        "a spike before it": (
            f"# 1 — A\n\n{SPIKE_20}\n## Still open\n{MARK}\n",
            [(ASKED, "try it on a phone", False)],
            ["2026-12-20"],
        ),
        "another seed's spike": (
            f"# 1 — A\n\n{MARK}\n\n# 2 — B\n\n{SPIKE_21}",
            [(ASKED, "try it on a phone", False)],
            ["2026-12-21"],
        ),
    }


    @pytest.mark.portable
    @pytest.mark.parametrize("shape", MARK_SHAPES)
    def test_spike_marks_reads_the_shapes_a_model_writes(shape) -> None:
        """608 R3: the tag in any case, with parentheses of its own, continued, a `*` bullet, and
        unclosed (its rest all `settles`) is a mark; one fenced, mid-line or in prose isn't. A spike
        heading outside a fence after a mark, within the same `# ` seed, answers it, and each is a
        finding in order."""
        text, marks, findings = MARK_SHAPES[shape]
        read = factory.spike_marks(text)
        got = [(m["question"], m["settles"], m["answered"]) for m in read["marks"]]
        assert got == marks and read["findings"] == findings, read


    def _fenced(text: str, holding: str) -> str:
        """The inside of the first fenced block in `text` that holds `holding`."""
        blocks = re.findall(r"^```[^\n]*\n(.*?)^```", text, re.S | re.M)
        return next(b for b in blocks if holding in b)


    @pytest.mark.portable
    def test_the_grilling_template_holds_one_spike_mark() -> None:
        """608 R2: the idea skill's grilling notes template holds exactly one marked line, which the
        reader finds unanswered, so the template and the reader can't change shape apart."""
        text = (ROOT / "skills" / "idea" / "SKILL.md").read_text(encoding="utf-8")
        template = _fenced(text, "## Still open")
        marks = factory.spike_marks(template)["marks"]
        assert len(marks) == 1 and marks[0]["answered"] is False, marks
        assert marks[0]["settles"] == "<what would settle it>"
    EOF
    cat >> tests/test_factory_spike.py <<'EOF'


    @pytest.mark.portable
    def test_spike_marks_reads_a_spikes_own_section() -> None:
        """608 R3: what the spike's end appends is read as a finding, its day the spike's start, and
        answers a mark before it: the reader's heading is built from `SPIKE_HEADING`."""
        state = {"started": "2026-12-20T09:30:00Z", "base": "0123456789abcdef"}
        mark = "- (needs a spike: try it on a phone) Does the drawer fit?"
        text = f"# {IDEA} — Keep reopened drafts\n\n## Still open\n{mark}\n\n"
        text += factory.spike_section(state, "It fits.\n\n### What was tried\n\nA phone.\n")
        read = factory.spike_marks(text)
        assert read["findings"] == ["2026-12-20"], read
        assert [(m["question"], m["answered"]) for m in read["marks"]] == [
            ("Does the drawer fit?", True)
        ]
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "spike_marks or grilling_template" tests/test_factory_spike.py::test_spike_marks_reads_a_spikes_own_section 2>&1 | tail -5
Exit: 0
Output:
    FAILED tests/test_factory_seed.py::test_spike_marks_reads_the_shapes_a_model_writes[a spike before it]
    FAILED tests/test_factory_seed.py::test_spike_marks_reads_the_shapes_a_model_writes[another seed's spike]
    FAILED tests/test_factory_seed.py::test_the_grilling_template_holds_one_spike_mark
    FAILED tests/test_factory_spike.py::test_spike_marks_reads_a_spikes_own_section
    17 failed, 109 deselected in 2.61s

### Call 21

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py -k "spike_marks or grilling_template" tests/test_factory_spike.py::test_spike_marks_reads_a_spikes_own_section 2>&1 | tail -5
Exit: 0
Output:
    tests/test_factory_seed.py:2751: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_the_grilling_template_holds_one_spike_mark
    1 failed, 16 passed, 109 deselected in 0.51s

### Call 22

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py::test_the_grilling_template_holds_one_spike_mark 2>&1 | tail -2; sed -n 150,160p skills/idea/SKILL.md
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.13s

    | What came before filing | Notes |
    |---|---|
    | A discussion | What was decided and why, what was turned down and why, examples, and the person's words where they matter |
    | A grilling | Its three kinds of line, kept apart: each decision the person settled, as theirs, a bare yes to a recommendation included; each fact an Explore agent found, as looked up, with its path; each decision still open when the perso
    | Nothing, and the idea is obvious | None |
    | Nothing, and the idea is clear but not trivial | Your own reading of it |

    Draft them in prose, under a heading and one line saying where they come from, which tells the
    spec's writer whose word they are. Never give your own reading as the person's words:

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_seed.py")
    t = p.read_text()
    old = '''def _sdlc_on_issues(monkeypatch, backend: str = "issues") -> list[list[str]]:
        """`sdlc.py` stood in for: `config` says `backend`, `entries` prints ON_ISSUES and `entries
        --notes` a seed's notes. The calls made, in order."""
        ran: list[list[str]] = []

        def stand_in(args, cwd, **_):
            ran.append(list(args))
            if args[0] == "config":
                data = {"register": {"backend": backend, "conflict": None}}
                return 0, data, json.dumps(data)
            if args[:2] == ["entries", "--notes"]:
                return 0, None, f"# Notes of {args[2]}\\n"
    '''
    new = '''def _sdlc_on_issues(
        monkeypatch, backend: str = "issues", notes: dict | None = None, rest: dict | None = None
    ) -> list[list[str]]:
        """`sdlc.py` stood in for: `config` says `backend`, `entries` prints ON_ISSUES and `entries
        --notes` a seed's notes, from `notes` by id when given; any other command `rest` names, by
        its first word, answers what `rest` holds. The calls made, in order."""
        ran: list[list[str]] = []

        def stand_in(args, cwd, **_):
            ran.append(list(args))
            if args[0] == "config":
                data = {"register": {"backend": backend, "conflict": None}}
                return 0, data, json.dumps(data)
            if args[:2] == ["entries", "--notes"]:
                if notes is not None:
                    return (0, None, notes[args[2]]) if args[2] in notes else (1, None, "none")
                return 0, None, f"# Notes of {args[2]}\\n"
            if rest and args[0] in rest:
                return rest[args[0]]
    '''
    assert old in t
    p.write_text(t.replace(old, new))
    EOF
    cat >> tests/test_factory_seed.py <<'EOF'


    def _spike_offer(seed: str, question: str = ASKED, settles: str = "try it on a phone") -> dict:
        return {"seed": seed, "question": question, "settles": settles,
                "command": f"/sdlc-factory:spike {seed}"}  # fmt: skip


    @needs_uv
    @pytest.mark.parametrize("case", ["marked", "none"])
    def test_seed_lists_each_seeds_spike_marks(tmp_path, capsys, case) -> None:
        """608 R4: `seed` gives `spikes`, every mark in each seed's filed notes read one seed at a
        time, so a spike in the first seed's notes never answers the second's mark; with no mark,
        `spikes` is empty and nothing else changes."""
        root = _host(tmp_path)
        ids = [FILED, IDEA]
        if case == "marked":
            _file_notes(root, FILED, f"# {FILED} — Show kept drafts\n\n{SPIKE_20}")
            _file_notes(root, IDEA, f"# {IDEA} — Keep reopened drafts\n\n## Still open\n{MARK}\n")
        code, out = _run(capsys, factory.cmd_seed, root, ids, without_spike=True)
        assert code == 0 and out["refusals"] == [], out
        want = [{"seed": IDEA, "question": ASKED, "settles": "try it on a phone", "answered": False}]
        assert out["spikes"] == (want if case == "marked" else []), out
        assert out["spike_offer"] == []
        assert (root / SEEDS / FILED / "entry.md").is_file()


    @needs_uv
    def test_seed_offers_a_spike_and_writes_nothing(tmp_path, capsys) -> None:
        """608 R5: an unanswered mark, no seed folder yet, no `--without-spike` and the register in
        its file: `seed` exits 0, no refusal, with `spike_offer` naming the question and the spike's
        command, and writes nothing, so the spike it names isn't refused for a seed folder."""
        root = _host(tmp_path)
        _file_notes(root, IDEA, f"# {IDEA} — Keep reopened drafts\n\n## Still open\n{MARK}\n")
        before, git = _tree(root), _git_state(root)
        code, out = _run(capsys, factory.cmd_seed, root, IDEA)
        assert code == 0 and out["refusals"] == [], out
        assert out["spike_offer"] == [_spike_offer(IDEA)], out
        assert out["spikes"] == [{**_spike_offer(IDEA), "answered": False, "command": None}] or [
            {k: v for k, v in s.items()} for s in out["spikes"]
        ] == [{"seed": IDEA, "question": ASKED, "settles": "try it on a phone", "answered": False}]
        assert _tree(root) == before and _git_state(root) == git
        assert not (root / SEEDS / IDEA).exists()
        assert factory._spike_seed_why(root, IDEA) is None


    @needs_uv
    @pytest.mark.parametrize("case", ["without", "held", "answered"])
    def test_seed_goes_on_past_a_mark(tmp_path, capsys, case) -> None:
        """608 R6: `--without-spike`, a lead's folder already holding the group, or every mark
        answered: `seed` prepares the folder as before, no offer, the marks still listed."""
        root = _host(tmp_path)
        notes = f"# {IDEA} — Keep reopened drafts\n\n## Still open\n{MARK}\n"
        _file_notes(root, IDEA, notes + (f"\n{SPIKE_20}" if case == "answered" else ""))
        if case == "held":
            code, out = _run(capsys, factory.cmd_seed, root, IDEA, without_spike=True)
            assert code == 0, out
        code, out = _run(capsys, factory.cmd_seed, root, IDEA, without_spike=case == "without")
        assert code == 0 and out["refusals"] == [] and out["spike_offer"] == [], out
        answered = case == "answered"
        assert out["spikes"] == [
            {"seed": IDEA, "question": ASKED, "settles": "try it on a phone", "answered": answered}
        ]
        assert (root / SEEDS / IDEA / "entry.md").is_file()
        assert (root / SEEDS / IDEA / "notes.md").is_file()


    @needs_uv
    def test_seed_on_issues_warns_rather_than_offers(tmp_path, capsys, monkeypatch) -> None:
        """608 R7: with the register on GitHub issues, where a spike can't run, an unanswered mark
        never stops `seed`: one warning names the seed and the question, and the folder is made."""
        root = _host(tmp_path)
        status = factory._sdlc(["status", "--json"], root)
        assert status[0] == 0, status
        notes = {IDEA: f"# {IDEA} — Keep reopened drafts\n\n## Still open\n{MARK}\n"}
        _sdlc_on_issues(monkeypatch, notes=notes, rest={"status": status})
        (root / ".sdlc" / "config.toml").write_text(
            '[archive]\ntarget = "github"\n[register]\nbackend = "issues"\n', encoding="utf-8"
        )
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "issues")
        code, out = _run(capsys, factory.cmd_seed, root, IDEA)
        assert code == 0 and out["refusals"] == [] and out["spike_offer"] == [], out
        assert [w for w in out["warnings"] if "spike" in w] == [
            f"{IDEA}'s design notes ask for a spike first ({ASKED}), but a spike can't run with the "
            "register on GitHub issues: the build goes on without it"
        ], out["warnings"]
        assert (root / SEEDS / IDEA / "entry.md").is_file()
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "spike_marks or seed_offers or goes_on_past or on_issues_warns or each_seeds_spike" -x 2>&1 | tail -5
Exit: 0
Output:
    tests/test_factory_seed.py:2778: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_seed_lists_each_seeds_spike_marks[marked]
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    1 failed, 16 passed, 109 deselected in 25.94s

### Call 24

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = '''def seeds_notes(main: Path, ids: list[str]) -> list[str]:
        """The notes filed with each of `ids` that has any, in order, every byte kept: with the
        register on GitHub issues, read from each seed's issue by `sdlc.py entries --notes` (558 R14),
        else from the filed file, as before."""
        if register_on_issues(main):
            found = [_sdlc(["entries", "--notes", i], main) for i in ids]
            return [said for code, _, said in found if code == 0 and said.strip()]
        filed = [p for i in ids if (p := filed_notes(main, i)).is_file()]
        return [p.read_bytes().decode("utf-8", errors="surrogateescape") for p in filed]
    '''
    new = '''def notes_by_seed(main: Path, ids: list[str]) -> list[tuple[str, str]]:
        """Each of `ids` that has filed notes, with them, in order, every byte kept: with the register
        on GitHub issues, read from each seed's issue by `sdlc.py entries --notes` (558 R14), else
        from the filed file. One seed at a time, so `seed` reads each one's spike marks (608 R4)."""
        if register_on_issues(main):
            found = [(i, _sdlc(["entries", "--notes", i], main)) for i in ids]
            return [(i, said) for i, (code, _, said) in found if code == 0 and said.strip()]
        filed = [(i, p) for i in ids if (p := filed_notes(main, i)).is_file()]
        return [(i, p.read_bytes().decode("utf-8", errors="surrogateescape")) for i, p in filed]


    def seeds_notes(main: Path, ids: list[str]) -> list[str]:
        """The notes filed with each of `ids` that has any, in order, every byte kept
        (`notes_by_seed()`)."""
        return [text for _, text in notes_by_seed(main, ids)]
    '''
    assert old in t
    t = t.replace(old, new)

    old = '''@memo_call
    def cmd_seed(root: Path, ids: list[str] | str, discard: bool = False) -> int:'''
    new = '''@memo_call
    def cmd_seed(
        root: Path, ids: list[str] | str, discard: bool = False, without_spike: bool = False
    ) -> int:'''
    assert old in t
    t = t.replace(old, new)

    old = '''    it is, whether it exists and its lines (545).

        The seed path's writes'''
    new = '''    it is, whether it exists and its lines (545).

        `spikes` is every spike mark in each seed's filed notes (`spike_marks()`, 608 R4). An
        unanswered one, while the lead has no folder yet, gives `spike_offer`, each with the command
        that runs its spike, and writes nothing (R5), so the spike isn't refused for a folder;
        `without_spike` goes on past it (R6). With the register on GitHub issues, where no spike runs,
        each is a warning instead (R7).

        The seed path's writes'''
    assert old in t
    t = t.replace(old, new)

    old = '''    if out["refusals"]:
            return emit(out, 1)
        _reports(main)
        folder.mkdir(parents=True, exist_ok=True)
        text = "\\n".join(texts[i] for i in ids)
        (folder / run_records.SEED_ENTRY).write_text(text, encoding="utf-8", newline="\\n")
        # The notes filed with the group's entries start the folder's own (545), byte for byte; one
        # already there was added to since, so it is kept.
        notes = folder / SEED_NOTES
        texts_filed = seeds_notes(main, ids)
        if texts_filed and not notes.is_file():'''
    new = '''    if out["refusals"]:
            return emit(out, 1)
        # Each seed's spike marks, read before the first write, so an offer writes nothing (608).
        filed = notes_by_seed(main, ids)
        spikes = [{"seed": i, **m} for i, said in filed for m in spike_marks(said)["marks"]]
        open_marks = [s for s in spikes if not s["answered"]]
        on_issues = bool(open_marks) and register_on_issues(main)
        if open_marks and not on_issues and not without_spike and not folder.is_dir():
            offer = [{"seed": s["seed"], "question": s["question"], "settles": s["settles"],
                      "command": f"/sdlc-factory:spike {s['seed']}"} for s in open_marks]  # fmt: skip
            return emit({**out, "spikes": spikes, "spike_offer": offer})
        unspiked = [
            f"{s['seed']}'s design notes ask for a spike first ({s['question'] or s['settles']}), "
            "but a spike can't run with the register on GitHub issues: the build goes on without it"
            for s in open_marks if on_issues
        ]  # fmt: skip
        _reports(main)
        folder.mkdir(parents=True, exist_ok=True)
        text = "\\n".join(texts[i] for i in ids)
        (folder / run_records.SEED_ENTRY).write_text(text, encoding="utf-8", newline="\\n")
        # The notes filed with the group's entries start the folder's own (545), byte for byte; one
        # already there was added to since, so it is kept.
        notes = folder / SEED_NOTES
        texts_filed = [said for _, said in filed]
        if texts_filed and not notes.is_file():'''
    assert old in t
    t = t.replace(old, new)

    old = '''        warnings=[w for i in ids for w in after_warnings(i, seeds)]
            + ([why_offered] if why_offered else []),
            offered_nits=offered, notes=_notes(notes, notes.relative_to(main).as_posix()),
        )  # fmt: skip
        return emit(out)'''
    new = '''        warnings=[w for i in ids for w in after_warnings(i, seeds)]
            + ([why_offered] if why_offered else []) + unspiked,
            offered_nits=offered, notes=_notes(notes, notes.relative_to(main).as_posix()),
            spikes=spikes, spike_offer=[],
        )  # fmt: skip
        return emit(out)'''
    assert old in t
    t = t.replace(old, new)

    old = '''    arg("--discard", action="store_true", help="remove the lead's draft folder, and nothing else"),
    )
    def cli_seed(root: Path, args) -> int:
        return cmd_seed(root, args.id, args.discard)'''
    new = '''    arg("--discard", action="store_true", help="remove the lead's draft folder, and nothing else"),
        arg("--without-spike", action="store_true",
            help="prepare the folder though the notes ask for a spike first"),  # fmt: skip
    )
    def cli_seed(root: Path, args) -> int:
        return cmd_seed(root, args.id, args.discard, args.without_spike)'''
    assert old in t
    t = t.replace(old, new)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k "spike_marks or seed_offers or goes_on_past or on_issues_warns or each_seeds_spike" 2>&1 | tail -8
Exit: 0
Output:
    tests/test_factory_seed.py:2816: TypeError
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_seed_lists_each_seeds_spike_marks[marked]
    FAILED tests/test_factory_seed.py::test_seed_lists_each_seeds_spike_marks[none]
    FAILED tests/test_factory_seed.py::test_seed_goes_on_past_a_mark[without] - T...
    FAILED tests/test_factory_seed.py::test_seed_goes_on_past_a_mark[held] - Type...
    FAILED tests/test_factory_seed.py::test_seed_goes_on_past_a_mark[answered] - ...
    5 failed, 18 passed, 109 deselected in 15.95s

### Call 25

Command:
    grep -n "^def _run" -A12 tests/factory_helpers.py; grep -n "def memo_call" -A25 plugins/factory/scripts/factory.py | head -30
Exit: 0
Output:
    685-    command function for."""
    686-
    687-    @functools.wraps(fn)
    688-    def call(*args, **kwargs):
    689-        with globals()["git_memo"]():
    690-            return fn(*args, **kwargs)
    691-
    692-    call._memo_call = True
    693-    return call
    694-
    695-
    696-def _memo_commands(mod) -> None:
    697-    """Every `cmd_*` of a module loaded by path wrapped with `memo_call` in place, as it is bound:
    698-    it can't name `factory` while it is defined. Its own calls by bare name reach the wrapped one,
    699-    and nest into the same memo."""
    700-    for name, fn in list(vars(mod).items()):
    701-        if name.startswith("cmd_") and callable(fn) and not getattr(fn, "_memo_call", False):
    702-            setattr(mod, name, memo_call(fn))
    703-
    704-

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_seed.py")
    t = p.read_text()
    t = t.replace('_run(capsys, factory.cmd_seed, root, ids, without_spike=True)', '_run(capsys, factory.cmd_seed, root, ids, False, True)')
    t = t.replace('_run(capsys, factory.cmd_seed, root, IDEA, without_spike=True)', '_run(capsys, factory.cmd_seed, root, IDEA, False, True)')
    t = t.replace('_run(capsys, factory.cmd_seed, root, IDEA, without_spike=case == "without")', '_run(capsys, factory.cmd_seed, root, IDEA, False, case == "without")')
    p.write_text(t)
    EOF
    grep -n "without_spike=" tests/test_factory_seed.py; uv run --group dev pytest -q tests/test_factory_seed.py -k "spike_marks or seed_offers or goes_on_past or on_issues_warns or each_seeds_spike" 2>&1 | tail -4
Exit: 0
Output:
    .......................                                                  [100%]
    23 passed, 109 deselected in 6.52s

### Call 27

Command:
    grep -n "^EYE =" plugins/factory/scripts/factory.py; cat >> tests/test_factory_seed.py <<'EOF'


    # Three notes of one length, so the preview's line count is the same in each (608 R8).
    SPIKE_NOTES = {
        "neither": "# N\n\n## Still open\n- Is it fast? Recommended, not decided: yes.\n\n## Tried\n",
        "findings": (
            "# N\n\n## Still open\n- Is it fast? Recommended, not decided: yes.\n\n"
            "## From a spike, 2026-12-20\n"
        ),
        "unanswered": (
            "# N\n\n## Still open\n- (needs a spike: run it) Is it fast? Recommended, not decided: "
            "yes.\n\n## Tried\n"
        ),
    }


    @needs_uv
    def test_the_seed_question_names_what_the_notes_hold(tmp_path, capsys) -> None:
        """608 R8: `start` gives `spikes` from the seed folder's notes. Findings add a `⚠ ` line to
        the short form, a clause to `details` and the days to the preview's notes line; an unanswered
        mark adds a `⚠ ` line holding its question; with neither, nothing changes."""
        root, folder = _seeded(tmp_path, capsys, 1)
        got = {}
        for case, text in SPIKE_NOTES.items():
            _with_notes(folder, text)
            code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
            assert code == 0, out
            got[case] = out
        neither, found, unanswered = got["neither"], got["findings"], got["unanswered"]
        assert neither["spikes"] == {"findings": [], "unanswered": []}
        assert found["spikes"] == {"findings": ["2026-12-20"], "unanswered": []}
        assert unanswered["spikes"] == {
            "findings": [], "unanswered": [{"question": "Is it fast? Recommended, not decided: yes.",
                                            "settles": "run it"}],
        }  # fmt: skip
        line = (
            "\n⚠ The design notes shown above hold the findings of the spike of 2026-12-20: the "
            "spec-writer reads them."
        )
        assert line in found["question"]
        assert found["question"].replace(line, "") == neither["question"]
        clause = ", drawing on the findings of the spike of 2026-12-20 in its design notes"
        assert clause in found["details"]
        assert found["details"].replace(clause, "") == neither["details"]
        held = ", holding the findings of the spike of 2026-12-20"
        assert held in found["preview"]
        assert found["preview"].replace(held, "") == neither["preview"]
        asked = (
            "\n⚠ The design notes ask for a spike first (Is it fast? Recommended, not decided: "
            "yes.): the build goes on without it."
        )
        assert asked in unanswered["question"]
        assert unanswered["question"].replace(asked, "") == neither["question"]
        assert unanswered["details"] == neither["details"]
        assert unanswered["preview"] == neither["preview"]
        assert "spike" not in neither["question"] + neither["details"] + neither["preview"]
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py::test_the_seed_question_names_what_the_notes_hold 2>&1 | tail -3
Exit: 0
Output:
    2453:EYE = "⚠ "
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_the_seed_question_names_what_the_notes_hold
    1 failed in 3.01s

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)

    # seed_question
    rep('''    if setup:
            question += f", set up by running `{setup}` from the main checkout"
        if tier == 2 and not start.get("hold_only"):''', '''    if setup:
            question += f", set up by running `{setup}` from the main checkout"
        if found := spike_days(start):
            question += f", drawing on the findings of {found} in its design notes"
        if tier == 2 and not start.get("hold_only"):''')
    rep('''    configured, a Tier 2's spec and its spend so far, then `build_question()`'s run clauses,
        unchanged.''', '''    configured, the spike findings its design notes hold (608 R8), a Tier 2's spec and its spend
        so far, then `build_question()`'s run clauses, unchanged.''')

    # seed_short
    rep('''    if setup:
            eye.append(f"Runs `{setup}` from the main checkout to set up its worktree.")
        return opening, eye''', '''    if setup:
            eye.append(f"Runs `{setup}` from the main checkout to set up its worktree.")
        if found := spike_days(start):
            eye.append(f"The design notes shown above hold the findings of {found}: the spec-writer "
                       "reads them.")  # fmt: skip
        for mark in (start.get("spikes") or {}).get("unanswered") or []:
            asked = mark["question"] or mark["settles"]
            eye.append(f"The design notes ask for a spike first ({asked}): the build goes on without it.")
        return opening, eye''')
    rep('''    (`run_eye()`), each nit taken in beyond the group, and the `setup` command its yes runs."""''',
        '''    (`run_eye()`), each nit taken in beyond the group, the `setup` command its yes runs, and what
        the design notes say of spikes (608 R8): the findings they hold, and each mark no spike
        answered, which the build goes on without."""''')

    # seed_preview
    rep('''    if notes and notes["exists"]:
            lines += ["", f"Design notes: {notes['path']} ({notes['lines']} lines), read by the "
                          "spec-writer and kept, ignored, in the change's worktree"]  # fmt: skip''',
    '''    if notes and notes["exists"]:
            found = f", holding the findings of {days}" if (days := spike_days(start)) else ""
            lines += ["", f"Design notes: {notes['path']} ({notes['lines']} lines){found}, read by "
                          "the spec-writer and kept, ignored, in the change's worktree"]  # fmt: skip''')
    rep('''    worktree's `setup` command, the design notes' one line when they exist (`_notes()`, 486 R8),''',
        '''    worktree's `setup` command, the design notes' one line when they exist (`_notes()`, 486 R8),
        naming the spike findings they hold (608 R8),''')

    # helper before seed_question
    rep('''def seed_question(
        start: dict,''', '''def spike_days(start: dict) -> str | None:
        """`the spike of <day>`, or `the spikes of <day> and <day>`, for the findings `start`'s
        `spikes` names (608 R8); None with none."""
        days = (start.get("spikes") or {}).get("findings") or []
        return f"the spike{'s' if len(days) > 1 else ''} of {_listed(days)}" if days else None


    def seed_question(
        start: dict,''')

    # cmd_seed_start
    rep('''    notes = folder / SEED_NOTES
        out["notes"] = _notes(notes, notes.relative_to(main).as_posix())
        spec_draft = folder / run_records.SPEC_DRAFT''', '''    notes = folder / SEED_NOTES
        out["notes"] = _notes(notes, notes.relative_to(main).as_posix())
        # What they say of spikes, read from the file `shown` hashes, so the question names what
        # `open-seed` checks is unchanged (608 R8).
        said = spike_marks(notes.read_text(encoding="utf-8", errors="replace")) if (
            notes.is_file()) else {"marks": [], "findings": []}  # fmt: skip
        out["spikes"] = {"findings": said["findings"], "unanswered": [
            {"question": m["question"], "settles": m["settles"]} for m in said["marks"]
            if not m["answered"]]}  # fmt: skip
        spec_draft = folder / run_records.SPEC_DRAFT''')
    rep('''    main checkout, whether they exist and their lines; with them, the preview names them in one
        line and `shown` holds their hash (486 R8, R9)."""''', '''    main checkout, whether they exist and their lines; with them, the preview names them in one
        line and `shown` holds their hash (486 R8, R9). Its `spikes` is what they say of spikes
        (`spike_marks()`, 608 R8): the `findings`' days, and each `unanswered` mark's `question` and
        `settles`, which the question and the preview name."""''')
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py::test_the_seed_question_names_what_the_notes_hold tests/test_factory_seed.py::test_the_seed_question_shows_the_notes 2>&1 | tail -15
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 4.95s

### Call 29

Command:
    uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory_seed.py tests/test_factory_spike.py; uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory_seed.py tests/test_factory_spike.py
Exit: 1
Output:
    13693 |     return opening, eye
    --------------------------------------------------------------------------------
    14352 |     return {"marks": marks, "findings": findings}
    14353 +
    14354 +
    14355 | SPIKE_ANSWERS = {
          |

    unformatted: File would be reformatted
        --> tests/test_factory_seed.py:2717:43
         |
    2716 |     "a fenced heading": (
         -         f"{MARK}\n\n```\n{SPIKE_20}```\n", [(ASKED, "try it on a phone", False)], []
    2717 +         f"{MARK}\n\n```\n{SPIKE_20}```\n",
    2718 +         [(ASKED, "try it on a phone", False)],
    2719 +         [],
    2720 |     ),
         |

    2 files would be reformatted, 1 file already formatted

### Call 30

Command:
    sed -n 13620,13628p plugins/factory/scripts/factory.py
Exit: 0
Output:
        """The build gate's question for a seed group, worded here so the skill never words its own:
        open every id (`start`'s `ids`, else its `seed`) as a change of its tier (`NNN` until `new`
        claims the number), each nit its drafts take in beyond the group (`nits_beyond`, 371 R13),
        what it serves and where it came from as `/sdlc:intent` asks them, the
        GitHub issue a yes opens, the worktree and the `setup` command that runs on it, as
        configured, the spike findings its design notes hold (608 R8), a Tier 2's spec and its spend
        so far, then `build_question()`'s run clauses, unchanged. A Tier 2 offers `revise a requirement` and leaves `no` to a dismissed dialog; a
        Tier 1 offers `no`."""
        tier, base = start["tier"], start["base"]

### Call 31

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py tests/test_factory_seed.py && uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_factory_seed.py tests/test_factory_spike.py && git diff --stat
Exit: 0
Output:
    2 files reformatted
    All checks passed!
     plugins/factory/scripts/factory.py | 165 ++++++++++++++++++++++---
     skills/idea/SKILL.md               |   4 +
     tests/test_factory_seed.py         | 245 ++++++++++++++++++++++++++++++++++++-
     tests/test_factory_spike.py        |  15 +++
     4 files changed, 408 insertions(+), 21 deletions(-)
    [This command modified 2 files you've previously read: plugins/factory/scripts/factory.py, tests/test_factory_seed.py. Call Read before editing.]

### Call 32

Command:
    git diff -U0 plugins/factory/scripts/factory.py | grep "^@@"
Exit: 0
Output:
    @@ -12928,4 +12928,4 @@ def filed_notes(main: Path, ident: str) -> Path:
    @@ -12933,4 +12933,10 @@ def seeds_notes(main: Path, ids: list[str]) -> list[str]:
    @@ -13279 +13285,3 @@ def _other_folders(main: Path, lead: str, ids: list[str]) -> list[str]:
    @@ -13293,0 +13302,6 @@ def cmd_seed(root: Path, ids: list[str] | str, discard: bool = False) -> int:
    @@ -13381,0 +13396,14 @@ def cmd_seed(root: Path, ids: list[str] | str, discard: bool = False) -> int:
    @@ -13389 +13417 @@ def cmd_seed(root: Path, ids: list[str] | str, discard: bool = False) -> int:
    @@ -13402 +13430 @@ def cmd_seed(root: Path, ids: list[str] | str, discard: bool = False) -> int:
    @@ -13403,0 +13432 @@ def cmd_seed(root: Path, ids: list[str] | str, discard: bool = False) -> int:
    @@ -13412,0 +13442,5 @@ def cmd_seed(root: Path, ids: list[str] | str, discard: bool = False) -> int:
    @@ -13415 +13449 @@ def cli_seed(root: Path, args) -> int:
    @@ -13577,0 +13612,7 @@ def serving_clause(serves: str, outcomes: list[dict] | None) -> str | None:
    @@ -13587,3 +13628,3 @@ def seed_question(
    @@ -13606,0 +13648,2 @@ def seed_question(
    @@ -13625 +13668,3 @@ def seed_short(
    @@ -13639,0 +13685,8 @@ def seed_short(
    @@ -13659,0 +13713 @@ def seed_preview(
    @@ -13678,2 +13732,3 @@ def seed_preview(
    @@ -13791 +13846,3 @@ def cmd_seed_start(root: Path, seed: str, purpose: str, model: str | None = None
    @@ -13812,0 +13870,7 @@ def cmd_seed_start(root: Path, seed: str, purpose: str, model: str | None = None
    @@ -14227,0 +14292,63 @@ SPIKE_HEADING_RE = re.compile(r"^#{1,2}(?:\s|$)")

### Call 33

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py::test_nothing_else_names_the_notes 2>&1 | grep -E "AssertionError|assert|users" | head -5
Exit: 0
Output:
            assert agents / "builder.md" in files
            assert FACTORY_PY.parent / "landing.py" in files and FACTORY_PY.parent / "autopilot.py" in files
            assert ROOT / "scripts" / "board.py" in files and ROOT / "scripts" / "retro.py" in files
            assert ROOT / "scripts" / "trackers" / "github.py" in files
            assert named == []

### Call 34

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py::test_nothing_else_names_the_notes 2>&1 | grep -E "^E" | head -8
Exit: 0
Output:
    E           AssertionError: ('factory.py', {'notes_by_seed', 'seed_question', 'seed_short', 'spike_marks'}, {'seeds_notes'})
    E           assert {'SEED_NOTES'..._prompt', ...} == {'SEED_NOTES'..._prompt', ...}
    E
    E             Extra items in the left set:
    E             'spike_marks'
    E             'seed_short'
    E             'notes_by_seed'
    E             'seed_question'

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = '''    """The notes filed with each of `ids` that has any, in order, every byte kept
        (`notes_by_seed()`)."""'''
    new = '''    """The design notes filed with each of `ids` that has any, in order, every byte kept
        (`notes_by_seed()`)."""'''
    assert old in t; t = t.replace(old, new); p.write_text(t)
    p = Path("tests/test_factory_seed.py")
    t = p.read_text()
    old = '''        # A spike's brief names the notes, its question previews them, its end appends (584 R9).
            "_spike_brief", "_spike_question", "_spike_append",
        },'''
    new = '''        # A spike's brief names the notes, its question previews them, its end appends (584 R9).
            "_spike_brief", "_spike_question", "_spike_append",
            # The two fixed shapes read in them, a spike mark and a spike's heading, by seed, and
            # the seed question's words for what they say (608 R11).
            "spike_marks", "notes_by_seed", "seed_question", "seed_short",
        },'''
    assert old in t; t = t.replace(old, new); p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py::test_nothing_else_names_the_notes 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.82s

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old = '''# (`run_records.CHANGE_NOTES`), where its spec-writer runs, which ignores itself. Read by the
    # spec-writer alone; the script only joins them, counts their lines, hashes them for `shown` and
    # moves them, never reading what they say.
    SEED_NOTES = "notes.md"'''
    new = '''# (`run_records.CHANGE_NOTES`), where its spec-writer runs, which ignores itself. Read by the
    # spec-writer alone; the script joins them, counts their lines, hashes them for `shown` and moves
    # them, and reads two fixed shapes in them, a spike mark and a spike's heading (`spike_marks()`,
    # 608), and nothing else of what they say.
    SEED_NOTES = "notes.md"'''
    assert old in t; t = t.replace(old, new); p.write_text(t)
    p = Path("scripts/run_records.py")
    t = p.read_text()
    old = '''# are removed with the entry. A change's are one file in its own checkout (486), which its spec
    # runs read. Only the functions `test_nothing_else_names_the_notes` lists touch either.'''
    new = '''# are removed with the entry. A change's are one file in its own checkout (486), which its spec
    # runs read. Only the functions `test_nothing_else_names_the_notes` lists touch either, and the
    # factory script reads two fixed shapes in them, a spike mark and a spike's heading (608), and
    # nothing else of what they say.'''
    assert old in t; t = t.replace(old, new); p.write_text(t)

    p = Path("skills/idea/grill.md")
    t = p.read_text()
    old = '''End the turn there, and read the reply:'''
    new = '''A decision that neither a lookup nor the person can settle, only trying it (whether a thing is
    possible at all, which of two approaches holds up, how a Claude Code built-in behaves), keeps its
    recommendation and is marked in the round with what would settle it, so the person can still
    decide it there:

    ```
    3. (needs a spike: <what would settle it>) <decision>? Recommend <answer>: <why, one line>.
    ```

    End the turn there, and read the reply:'''
    assert old in t; t = t.replace(old, new)
    old = '''A grilling that shows the idea describes something already broken stops there: it is a bug, and'''
    new = '''- **A decision that needs a spike, whose answer decides whether the idea is worth filing at
      all:** the grilling stops there, and nothing is filed. Say so, naming the decision and what
      would settle it: the person settles it by trying, in a session of their own, then runs
      `/sdlc:idea` again with what that showed. A spike on a filed seed, `/sdlc-factory:spike <id>`,
      is there only with the factory enabled, and only once the seed is filed.

    A grilling that shows the idea describes something already broken stops there: it is a bug, and'''
    assert old in t; t = t.replace(old, new)
    old = '''- each decision still open, its recommendation written as a recommendation, never as the
      person's.'''
    new = '''- each decision still open, its recommendation written as a recommendation, never as the
      person's; one only trying could settle keeps its mark, the bullet opening with `(needs a
      spike: <what would settle it>)`, as Step 3's template shows. One the person decided in a round
      is decided, with no mark. The mark is only a line in the notes, which the WAIT approves with
      the rest; with the factory enabled, `/sdlc-factory:build <id>` offers the spike before its
      spec.'''
    assert old in t; t = t.replace(old, new)
    p.write_text(t)
    EOF
    git diff skills/idea/grill.md | head -60
Exit: 0
Output:
    +  would settle it: the person settles it by trying, in a session of their own, then runs
    +  `/sdlc:idea` again with what that showed. A spike on a filed seed, `/sdlc-factory:spike <id>`,
    +  is there only with the factory enabled, and only once the seed is filed.
    +
     A grilling that shows the idea describes something already broken stops there: it is a bug, and
     `/sdlc:bug` files it, as Step 1 says. One that shows an open entry already covers it goes back to
     Step 0's offer to sharpen that one instead.
    @@ -79,7 +94,11 @@ approves. Step 3's row for a grilling keeps three kinds of line apart:
     - each decision the person settled, as theirs, a bare yes to a recommendation included;
     - each fact an agent looked up, as looked up, with its path;
     - each decision still open, its recommendation written as a recommendation, never as the
    -  person's.
    +  person's; one only trying could settle keeps its mark, the bullet opening with `(needs a
    +  spike: <what would settle it>)`, as Step 3's template shows. One the person decided in a round
    +  is decided, with no mark. The mark is only a line in the notes, which the WAIT approves with
    +  the rest; with the factory enabled, `/sdlc-factory:build <id>` offers the spike before its
    +  spec.

     When the settled tree shows several things that could each be built and landed alone, Step 3
     recommends the split, saying why.

### Call 37

Command:
    sed -n 14,22p plugins/factory/skills/build/SKILL.md; sed -n 1,12p plugins/factory/skills/build/SKILL.md | cut -c1-200; sed -n 78,90p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    allowed-tools:
      - Read
      - Write
      - Edit
      - AskUserQuestion
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py start *)'
      - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py seed *)'
    (`${CLAUDE_PLUGIN_ROOT}/prompts/orienting.md`) at this session's first build; after a context
    summary the factory's hook prints it. Give the update it describes after every turn that did work.

    **Given register ids rather than a change** (one or more `YYYY-MM-DD-N`), read `seed.md` and follow
    it in place of Steps 0 and 1: it says what runs before Step 2's question, and how Step 3 opens the
    change after its yes.

    ## Step 0 — The change and the run (mechanical, no confirmation needed)

    **With `--model fable` among the arguments, or once `start` gives a `restart`, `upgraded`, `reask`
    or `fable`,** read `rerun.md`: it says how that run starts, is shown and is run, from Step 0 to Step
    3.

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/build/seed.md")
    t = p.read_text()
    old = '''uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py seed <id> [<id> …]
    ```

    **If there are refusals, show them and stop.** Show each of `warnings`. The entries' text is in
    `<folder>/entry.md`.
    '''
    new = '''uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py seed <id> [<id> …] [--without-spike]
    ```

    Pass `--without-spike` only when the build's arguments hold it, or on a `go on` (below).

    **If there are refusals, show them and stop.** Show each of `warnings`. The entries' text is in
    `<folder>/entry.md`.

    **With a `spike_offer`, `seed` wrote nothing: say the offer and end the turn**, before S2, so no
    intent is drafted and no spec-writer runs. The seeds' notes ask for a spike, a question only trying
    can settle. Name each entry's question, what would settle it (`settles`) and its `command`, which the
    person runs from the main checkout in a session of their own, never this one. Say that
    `/sdlc-factory:build <ids>` after the spike brings in its findings, and that replying `go on`, or
    running `/sdlc-factory:build <ids> --without-spike`, builds without the spike. This asks nothing:
    there is no dialog, and the build's one question is still Step 2's. On `go on`, run S1 again with
    `--without-spike`.
    '''
    assert old in t; t = t.replace(old, new); p.write_text(t)
    p = Path("plugins/factory/skills/build/SKILL.md")
    t = p.read_text()
    old = '''the seeds to open and build as one change] [--model fable — its builder on Fable, on your word]"'''
    new = '''the seeds to open and build as one change] [--model fable — its builder on Fable, on your word] [--without-spike — a seed built without the spike its notes ask for]"'''
    assert old in t; t = t.replace(old, new); p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_skills.py 2>&1 | tail -3
Exit: 0
Output:
    FAILED tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets
    FAILED tests/test_skills.py::test_the_build_skill_runs_the_same_commands - As...
    2 failed, 659 passed in 16.16s

### Call 39

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "budgets or same_commands" 2>&1 | grep -E "^E|def test" | head -30
Exit: 0
Output:
        def test_the_factory_build_and_land_skills_stay_under_their_budgets() -> None:
    E           AssertionError: sdlc-factory:build's SKILL.md is 31552 bytes, past its 31500
    E           assert 31552 <= 31500
        def test_the_build_skill_runs_the_same_commands() -> None:
    E       AssertionError: {'seed <id> [<id> …]', 'seed <id> [<id> …] [--without-spike]'}
    E       assert {'agent <NNN>... direct', ...} == {'agent <NNN>... direct', ...}
    E
    E         Extra items in the left set:
    E         'seed <id> [<id> …] [--without-spike]'
    E         Extra items in the right set:
    E         'seed <id> [<id> …]'
    E         Use -v to get more diff

### Call 40

Command:
    grep -n "def test_the_build_skill_runs_the_same_commands" -B3 -A30 tests/test_skills.py | grep -n "seed\|BUILD_COMMANDS\|def \|=" | head; grep -n "seed <id> \[<id> …\]" tests/*.py
Exit: 0
Output:
    4:1995:def test_the_build_skill_runs_the_same_commands() -> None:
    6:1997-    commands = _block_commands(_skill_text(BY_ID["sdlc-factory:build"]))
    7:1998-    script = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py '
    8:1999-    assert [c for c in commands if not c.startswith(script)] == []
    9:2000-    ran = {c.removeprefix(script) for c in commands}
    10:2001-    assert ran == BUILD_COMMANDS, ran ^ BUILD_COMMANDS
    13:2004-def test_ship_skill_names_untracked_and_add() -> None:
    17:2008-    text = " ".join(BY_ID["sdlc:ship"].read_text(encoding="utf-8").split())
    18:2009-    step0 = text.split("## Step 0", 1)[1].split("## Step 1", 1)[0]
    20:2011-    step6 = text.split("## Step 6", 1)[1].split("## Step 7", 1)[0]
    tests/test_factory_seed.py:1582:    assert "Nits taken in:" in seed and "fixes:" in seed and f"{RUN} seed <id> [<id> …]" in seed
    tests/test_skills.py:1983:    "seed <id> [<id> …]",

### Call 41

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/build/seed.md")
    t = p.read_text()
    old = '''seed <id> [<id> …] [--without-spike]
    ```

    Pass `--without-spike` only when the build's arguments hold it, or on a `go on` (below).
    '''
    new = '''seed <id> [<id> …]
    ```

    With `--without-spike` among the build's arguments, or on a `go on` (below), add it to `seed`'s.
    '''
    assert old in t; t = t.replace(old, new); p.write_text(t)
    p = Path("plugins/factory/skills/build/SKILL.md")
    t = p.read_text()
    new = '''the seeds to open and build as one change] [--model fable — its builder on Fable, on your word]"'''
    old = '''the seeds to open and build as one change] [--model fable — its builder on Fable, on your word] [--without-spike — a seed built without the spike its notes ask for]"'''
    assert old in t; t = t.replace(old, new); p.write_text(t)
    EOF
    git diff --stat plugins/factory/skills/build/SKILL.md; uv run --group dev pytest -q tests/test_skills.py 2>&1 | tail -2
Exit: 0
Output:
    .............                                                            [100%]
    661 passed in 15.46s

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    t = p.read_text()
    old = '''marked as looked up, with its path, and each decision still open is marked open, its
    recommendation never written as the person's. The filing question shows them'''
    new = '''marked as looked up, with its path, and each decision still open is marked open, its
    recommendation never written as the person's. One only trying could settle opens its bullet with
    `(needs a spike: <what would settle it>)`; one that decides whether the idea is worth filing at all
    stops the grilling, and nothing is filed. The filing question shows them'''
    assert old in t; t = t.replace(old, new)
    old = '''| `/sdlc-factory:build <id>` takes it | copied into the seed folder's `notes.md`, added to there, and moved to the same place in the worktree by `open-seed`, which removes the filed ones; a no leaves them |'''
    new = '''| `/sdlc-factory:build <id>` takes it | copied into the seed folder's `notes.md`, added to there, and moved to the same place in the worktree by `open-seed`, which removes the filed ones; a no leaves them. A `(needs a spike: …)` line no `## From a spike` section after it answers stops `seed` before the folder: it writes nothing and offers `/sdlc-factory:spike <id>`, and `go on` or `--without-spike` builds without it. The build question names each spike's findings, and each mark left unanswered |'''
    assert old in t; t = t.replace(old, new)
    p.write_text(t)

    p = Path("plugins/factory/README.md")
    t = p.read_text()
    old = '''(`seed <id> --discard`) and leaves the seeds in the register. A `;` batch goes through
    `/sdlc:intent`.'''
    new = '''(`seed <id> --discard`) and leaves the seeds in the register. A `;` batch goes through
    `/sdlc:intent`. When a seed's design notes hold a `(needs a spike: …)` line, grilling's mark for a
    question only trying settles, and no spike's findings come after it, `seed` writes nothing and the
    supervisor offers `/sdlc-factory:spike <id>`, to run in a session of your own, and ends its turn;
    `go on`, or `/sdlc-factory:build <id> --without-spike`, builds without it. The question names the
    findings of each spike the notes hold, and each mark left unanswered.'''
    assert old in t; t = t.replace(old, new)
    old = '''  `seed` has a folder for, the register on GitHub issues, an agent's session and autopilot; and
      `seed` refuses a seed with a spike standing.'''
    new = '''  `seed` has a folder for, the register on GitHub issues, an agent's session and autopilot; and
      `seed` refuses a seed with a spike standing. A seed whose notes mark a question `(needs a
      spike: …)` is offered one by `/sdlc-factory:build <id>`, which writes nothing then, so the
      spike isn't refused for a folder; `--without-spike` builds without it.'''
    assert old in t; t = t.replace(old, new)
    p.write_text(t)
    EOF
    git diff --stat
Exit: 0
Output:
     docs/REFERENCE.md                    |   6 +-
     plugins/factory/README.md            |  10 +-
     plugins/factory/scripts/factory.py   | 170 +++++++++++++++++++++---
     plugins/factory/skills/build/seed.md |  11 ++
     scripts/run_records.py               |   4 +-
     skills/idea/SKILL.md                 |   4 +
     skills/idea/grill.md                 |  20 ++-
     tests/test_factory_seed.py           | 248 ++++++++++++++++++++++++++++++++++-
     tests/test_factory_spike.py          |  15 +++
     9 files changed, 459 insertions(+), 29 deletions(-)

### Call 43

Command:
    git grep -n -- "--discard" -- README.md docs plugins/factory/README.md plugins/factory/skills | grep -v "seed.md" | head; git grep -n "SPIKE_HEADING\|spike_marks" -- docs plugins/factory/README.md | head
Exit: 0
Output:
    docs/REFERENCE.md:1828:takes its place, or `seed --discard` removes the folder. A change whose `depends_on:` names an
    plugins/factory/README.md:62:(`seed <id> --discard`) and leaves the seeds in the register. A `;` batch goes through
    plugins/factory/README.md:1857:`resolve`); a seed's private draft folder before its yes (`seed`, and `seed --discard`), and the
    plugins/factory/skills/spike/SKILL.md:46:  `--end` for `keep` and `--end --discard` for `discard`, asking nothing: the person already
    plugins/factory/skills/spike/SKILL.md:130:- `no, throw them away`: Step 5 with `--discard`.
    plugins/factory/skills/spike/SKILL.md:144:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py spike <id> --end --discard

### Call 44

Command:
    grep -n "two fixed shapes" plugins/factory/scripts/factory.py scripts/run_records.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:12909:# them, and reads two fixed shapes in them, a spike mark and a spike's heading (`spike_marks()`,
    plugins/factory/scripts/factory.py:14322:    order. Pure: two fixed shapes outside a code fence, and nothing else the notes say. A mark is
    scripts/run_records.py:3834:# factory script reads two fixed shapes in them, a spike mark and a spike's heading (608), and

### Call 45

Command:
    uv run --quiet --script scripts/sdlc.py accept 608 2>&1 | tail -15
Exit: 0
Output:
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "13d6dfd69116efbac1efba8ac14c39789e885ecd",
      "problems": [],
      "warnings": [
        "checks.md: ## Grilling writes the marked line: greps a phrase in a .md file line by line, so a rewrap can fail it, or, negated, it can't fail: join the file's whitespace first, tr -s '[:space:]' ' ' < <file> | grep -qF '…'"
      ]
    }

### Call 46

Command:
    uv run --quiet --script scripts/sdlc.py accept 608 > /tmp/608-accept.json; python3 -c "import json;d=json.load(open('/tmp/608-accept.json'));print(d['passed'],d['warnings'],[c['name'] for c in d['checks']] if 'checks' in d else '')"
Exit: 0
Output:
    True [] ['Grilling writes the marked line', 'The build skill says the offer', 'A feasibility question stops the filing', 'The docs say the offer']

### Call 47

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py::test_spike_marks_reads_the_shapes_a_model_writes tests/test_factory_spike.py::test_spike_marks_reads_a_spikes_own_section 2>&1 | grep -E "^FAILED|^E  +assert|passed|failed" | head -8
Exit: 0
Output:
    E       assert ([('Does the d...hone', False)] == [('Does the d...phone', True)]
    E       assert ([('Does the d...hone', False)] == [('Does the d...phone', True)]
    FAILED tests/test_factory_seed.py::test_spike_marks_reads_the_shapes_a_model_writes[answered]
    FAILED tests/test_factory_seed.py::test_spike_marks_reads_the_shapes_a_model_writes[two spikes]
    FAILED tests/test_factory_spike.py::test_spike_marks_reads_a_spikes_own_section
    3 failed, 13 passed in 0.29s

### Call 48

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py::test_spike_marks_reads_the_shapes_a_model_writes 2>&1 | grep -E "^FAILED|passed|failed" | head -8
Exit: 0
Output:
    FAILED tests/test_factory_seed.py::test_spike_marks_reads_the_shapes_a_model_writes[any case]
    FAILED tests/test_factory_seed.py::test_spike_marks_reads_the_shapes_a_model_writes[star]
    2 failed, 13 passed in 0.28s

### Call 49

Command:
    uv run --group dev pytest -q tests/test_factory_seed.py::test_the_grilling_template_holds_one_spike_mark 2>&1 | grep -E "^E  +assert|passed|failed" | head -4
Exit: 0
Output:
    E       assert (0 == 1)
    1 failed in 0.23s

### Call 50

Command:
    grep -n 'spikes = \[{"seed"\|if open_marks and not on_issues\|for s in open_marks if on_issues\|question += f", drawing on the findings' plugins/factory/scripts/factory.py
Exit: 0
Output:
    13399:    spikes = [{"seed": i, **m} for i, said in filed for m in spike_marks(said)["marks"]]
    13402:    if open_marks and not on_issues and not without_spike and not folder.is_dir():
    13409:        for s in open_marks if on_issues
    13650:        question += f", drawing on the findings of {found} in its design notes"

### Call 51

Command:
    uv run --group dev pytest -q "tests/test_factory_seed.py::test_seed_lists_each_seeds_spike_marks" 2>&1 | grep -E "^E  +assert|^FAILED|passed|failed" | head -4
Exit: 0
Output:
    E       assert [{'seed': '20...ered': False}] == [{'seed': '20...ered': False}]
    FAILED tests/test_factory_seed.py::test_seed_lists_each_seeds_spike_marks[marked]
    1 failed, 1 passed in 1.19s

### Call 52

Command:
    uv run --group dev pytest -q "tests/test_factory_seed.py::test_seed_offers_a_spike_and_writes_nothing" 2>&1 | grep -E "^E  +assert|^FAILED|passed|failed" | head -4
Exit: 0
Output:
    E       assert [] == [{'seed': '20...26-12-04-34'}]
    FAILED tests/test_factory_seed.py::test_seed_offers_a_spike_and_writes_nothing
    1 failed in 0.79s

### Call 53

Command:
    uv run --group dev pytest -q "tests/test_factory_seed.py::test_seed_goes_on_past_a_mark" 2>&1 | grep -E "^E  +assert|^FAILED|passed|failed" | head -4
Exit: 0
Output:
    E       assert (0 == 0 and [] == []
    E       assert (0 == 0 and [] == []
    FAILED tests/test_factory_seed.py::test_seed_goes_on_past_a_mark[without] - A...
    FAILED tests/test_factory_seed.py::test_seed_goes_on_past_a_mark[held] - Asse...

### Call 54

Command:
    uv run --group dev pytest -q "tests/test_factory_seed.py::test_seed_goes_on_past_a_mark" 2>&1 | grep -E "^FAILED|passed|failed" | head -4
Exit: 0
Output:
    FAILED tests/test_factory_seed.py::test_seed_goes_on_past_a_mark[held] - Asse...
    1 failed, 2 passed in 2.19s

### Call 55

Command:
    uv run --group dev pytest -q "tests/test_factory_seed.py::test_seed_on_issues_warns_rather_than_offers" 2>&1 | grep -E "^E  +assert|^FAILED|passed|failed" | head -4
Exit: 0
Output:
    E       assert (0 == 0 and [] == []
    FAILED tests/test_factory_seed.py::test_seed_on_issues_warns_rather_than_offers
    1 failed in 1.30s

### Call 56

Command:
    uv run --group dev pytest -q "tests/test_factory_seed.py::test_the_seed_question_names_what_the_notes_hold" 2>&1 | grep -E "^E  +assert|^FAILED|passed|failed" | head -4
Exit: 0
Output:
    FAILED tests/test_factory_seed.py::test_the_seed_question_names_what_the_notes_hold
    1 failed in 2.61s

### Call 57

Command:
    uv run --group dev pytest -q "tests/test_factory_seed.py::test_the_seed_question_names_what_the_notes_hold" 2>&1 | grep -E "^E " | head -3
Exit: 0
Output:
    E       AssertionError: assert ', drawing on the findings of the spike of 2026-12-20 in its design notes' in 'Open 2026-12-04-34 as Tier 1 change NNN-keep-drafts (NNN if still free when created), found here, in a new worktree a...en every c

### Call 58

Command:
    grep -n 'for mark in (start.get("spikes") or {}).get("unanswered") or \[\]:' plugins/factory/scripts/factory.py
Exit: 0
Output:
    13689:    for mark in (start.get("spikes") or {}).get("unanswered") or []:

### Call 59

Command:
    uv run --group dev pytest -q "tests/test_factory_seed.py::test_the_seed_question_names_what_the_notes_hold" 2>&1 | grep -E "^E  " | head -2
Exit: 75
Output:
    608-grilling-marks-a-spike: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 60

Command:
    uv run --group dev pytest -q "tests/test_factory_seed.py::test_the_seed_question_names_what_the_notes_hold" 2>&1 | grep -E "^E  |passed|failed|slots" | head -3
Exit: 0
Output:
    E       AssertionError: assert '\n⚠ The design notes ask for a spike first (Is it fast? Recommended, not decided: yes.): the build goes on without it.' in 'Yes opens 2026-12-04-34 as Tier 1 change NNN-keep-drafts in a new worktree and branc
    1 failed in 12.51s

### Call 61

Command:
    uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_factory_seed.py tests/test_factory_spike.py && uv run --group dev pytest -q tests/test_factory_seed.py tests/test_factory_spike.py -n 4 2>&1 | tail -2
Exit: 0
Output:
    3 files already formatted
    ..............................                                           [100%]
    174 passed in 80.45s (0:01:20)

### Call 62

Command:
    ! git diff | grep -nE '^\+.*(and False|needs spike:|"seed": ident, \*\*m|question \+= ""|answered"\] = False|and \[\] or \[\])'
Exit: 0
Output:
    (Bash completed with no output)

### Call 63

Command:
    git grep -n "offered_nits\|hold_only\`\|nits_beyond" -- README.md docs plugins/factory/README.md | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 64

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/608-grilling-marks-a-spike/plan.md")
    t = p.read_text()
    old = '''  - `seed_short()`, `seed_question()`, `seed_preview()`: read `start["spikes"]`, unchanged when it
        is empty (R8).'''
    new = '''  - `seed_short()`, `seed_question()`, `seed_preview()`: read `start["spikes"]`, through one
        helper, `spike_days()` (new), unchanged when it is empty (R8).'''
    assert old in t; t = t.replace(old, new)
    old = '''- `plugins/factory/skills/build/seed.md`: S1's `spike_offer` paragraph and `--without-spike` (R9);
      `plugins/factory/skills/build/SKILL.md`'s `argument-hint` names the flag.'''
    new = '''- `plugins/factory/skills/build/seed.md`: S1's `spike_offer` paragraph and `--without-spike` (R9),
      in prose beside S1's block, which stays as `test_the_build_skill_runs_the_same_commands` pins it.
      `SKILL.md`'s `argument-hint` is left as it is: naming the flag there took the skill past its
      byte budget (`test_the_factory_build_and_land_skills_stay_under_their_budgets`).'''
    assert old in t; t = t.replace(old, new)
    old = '''- `tests/test_factory_seed.py`: R2–R8 tests; `NOTES_CODE` gains the new names (R11);'''
    new = '''- `tests/test_factory_seed.py`: R2–R8 tests; `NOTES_CODE` gains `spike_marks`, `notes_by_seed`,
      and `seed_question` and `seed_short`, whose words now name the design notes (R11);'''
    assert old in t; t = t.replace(old, new)
    p.write_text(t)
    Path(".sdlc/work/608-grilling-marks-a-spike/notes.md").write_text('''# Notes

    - [ ] The build skill's `argument-hint` doesn't name `--without-spike`: the skill sits at its byte
      budget, so naming it there needs a cut elsewhere in `plugins/factory/skills/build/SKILL.md`.
    ''', newline="\n")
    EOF
    ls .sdlc/work/608-grilling-marks-a-spike/
Exit: 0
Output:
    checks.md
    intent.md
    notes.md
    plan.md
    runs
    spec.md

### Call 65

Command:
    uv run --quiet --script scripts/sdlc.py vet 2>&1 | grep -n "608\|problem\|error" | head -10
Exit: 0
Output:
    (Bash completed with no output)

### Call 66

Command:
    uv run --quiet --script scripts/sdlc.py vet; echo "exit $?"
Exit: 0
Output:
    ■ Problems: 0
        none ✅
    exit 0

### Call 67

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 608 2>&1 | tail -15
Exit: 75
Output:
    608-grilling-marks-a-spike: the machine's slots stayed short for 300.9s, so the command didn't run

### Call 68

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 608 2>&1 | tail -15
Exit: 0
Output:
    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/608-grilling-marks-a-spike/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 69

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 608
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (8)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/608-grilling-marks-a-spike/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 70

Command:
    uv run --quiet --script scripts/sdlc.py vet
Exit: 0
Output:
    ■ Problems: 0
        none ✅

### Call 71

Command:
    uv run --quiet --script scripts/sdlc.py accept 608 > /dev/null
Exit: 0
Output:
    (Bash completed with no output)


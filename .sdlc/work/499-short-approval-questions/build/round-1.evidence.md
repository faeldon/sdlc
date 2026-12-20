# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 40a445be-2eb7-4d8d-9c65-388353248494
Task: build

### Call 1

Command:
    ls .sdlc/work/499-short-approval-questions && cat .sdlc/work/499-short-approval-questions/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **The notes' example's step lines** (`≤3 rounds, ./check.sh on each build`). The intent says what is the same on every run is left out, and the intent wins. Those terms are in `details`.
    - **The notes' example's `change something` answer, folding the edit answers into one.** It needs a second question the script would have to word and a second choice for every edit. `typed` already exists for overflow (`hold.typed`), and th
    - **The details as the preview of the `show the details` option.** It puts the long text back in the dialog, which is the thing this change takes out. It would also be cut at 40 lines, and it can't be reached on a surface that shows no prev
    - **One structure the skill renders both forms from** (intent's first open question). The skill would then join clauses itself, which is wording a question of its own. Two strings from the script keep every word the script's.
    - **Every WAIT in this change.** There are 21 WAITs, most of them already one short sentence. The factory's build and landing questions are the long ones the person meets most, and the supervisor's view in the notes agrees.

    ## Verification

    - `./check.sh` is green: ruff, the formatter check, the whole suite and `claude plugin validate --strict`.
    - `uv run --group dev pytest -q tests/test_factory_depth.py tests/test_factory_seed.py tests/test_holding.py tests/test_patch_round.py tests/test_land.py tests/test_metrics.py tests/test_skills.py` passes, R1–R7's tests among them.
    - `uv run --quiet --script plugins/factory/scripts/factory.py start <a seed id> --for build` prints a `question` of a few lines ending `Approve, on the full terms show the details prints? (yes / show the details / …)`, a `details` equal to
    - The `checks.md` sections `## show the details in the build and land WAITs` and `## the shape is documented` exit 0 through `factory.py accept`.
    - The person's checks:
      - Run `/sdlc-factory:build` on a seed with an overlap, and a landing with a signal. Each dialog should open with the plain line, show the `⚠ ` line, offer `show the details`, print the old text when that is chosen, and ask the same dialog
      - If `evals/` holds cases for the factory's build or land skill, run them through `sdlc.py run-cases`. It is a paid run, so it is the person's.

    ?? .sdlc/work/499-short-approval-questions/
    292b1bfd File 2026-12-20-37
    e0c937c7 Close 493-escapes-by-approval
    53a473c8 Split the escape rate and rework links by how each change was approved and by plugin version

### Call 2

Command:
    ls -R .sdlc/work/499-short-approval-questions/runs; ls .sdlc/reports 2>/dev/null; cat .sdlc/reports/notes.md 2>/dev/null | head -100; wc -l plugins/factory/scripts/*.py; grep -n "def build_question\|def seed_question\|def patch_question\|def spec_question\|def held_question\|def land_question\|out\[\"question\"\]\|\"question\"\]" plugins/factory/scripts/*.py
Exit: 0
Output:
         886 plugins/factory/scripts/holding.py
        5751 plugins/factory/scripts/landing.py
         446 plugins/factory/scripts/parking.py
         670 plugins/factory/scripts/run_state.py
       27177 total
    plugins/factory/scripts/factory.py:2267:def build_question(start: dict, check: str | None, sensitive: list[str]) -> str:
    plugins/factory/scripts/factory.py:2459:def spec_question(root: Path, change: str) -> str:
    plugins/factory/scripts/factory.py:2672:        out["question"] = spec_question(root, folder.name)
    plugins/factory/scripts/factory.py:2683:        out["question"] = patch_question(folder.name, out["patch"], check)
    plugins/factory/scripts/factory.py:2694:        out["question"] = build_question(out, check, _sensitive(root, base))
    plugins/factory/scripts/factory.py:2700:            out["question"], out["hold"] = holding.held_question(
    plugins/factory/scripts/factory.py:2701:                out["question"], out["waits_on"], folder.name, seed=False, run=run
    plugins/factory/scripts/factory.py:9577:def patch_question(name: str, patch: dict, check: str | None) -> str:
    plugins/factory/scripts/factory.py:11602:                question=upgrade["question"], answer=upgrade["answer"],
    plugins/factory/scripts/factory.py:14387:def seed_question(
    plugins/factory/scripts/factory.py:14651:    out["question"] = seed_question(
    plugins/factory/scripts/factory.py:14660:        out["question"], out["hold"] = holding.held_question(
    plugins/factory/scripts/factory.py:14661:            out["question"], out["waits_on"], f"NNN-{out['slug']}", seed=True,
    plugins/factory/scripts/holding.py:121:def held_question(
    plugins/factory/scripts/landing.py:1535:def land_question(

### Call 3

Command:
    sed -n 2180,2470p plugins/factory/scripts/factory.py
Exit: 0
Output:
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        if _scaffold(text):
            return (
                f"{path.relative_to(root).as_posix()} is still the scaffold upgrade wrote: the "
                "spec-writer's draft holds the requirements"
            )
        return _requirements_preview(text, path.relative_to(root))


    def spec_question(root: Path, change: str) -> str:
        """The spec gate's question, worded here as `build_question()` is, so the skill never words
        its own: the folder its yes writes `spec.md` into, and the stage it moves to."""
        return (
            f"Write this as {work_rel(root)}/{change}/spec.md and advance the change to stage: design? "
            "(yes / revise a requirement)"
        )


    # ---------------------------------------------------------------- what a build waits on (291)
    # The code is `holding.py`'s, its docstring the rules; its constants stay here, for the pins.

### Call 4

Command:
    sed -n 2560,2760p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def opening(lines: list[str], regex: re.Pattern) -> tuple[int, re.Match] | None:
        """A reply's answer line, `(index, match)`, or None: its first line when that matches;
        otherwise the first line that does, when every line that matches names the same answer, the
        prose before it kept where it stands; otherwise (none, or lines that disagree) no answer. The
        one reader of a verdict or a decision: `board.py` and `sdlc.py` read with copies, pinned by
        a shared table of cases (`tests/fixtures/opening-cases.json`)."""
        if lines and (m := regex.match(lines[0])):
            return 0, m
        found = [(i, m) for i, line in enumerate(lines) if (m := regex.match(line))]
        if found and len({m.group(1) for _, m in found}) == 1:
            return found[0]
        return None


    def read_rounds(
        folder: Path, reviewers: list[str], kind: str = "round", unrun: dict[str, str] | None = None
    ) -> tuple[list[dict], list[str]]:
        """Every `reviews/round-<N>/`, in order (the landing's `reviews/land-<n>/` with `kind`
        `land`): each reviewer's verdict, the changes it asks for, the pre-existing problems it found
        and its nits, the arbiter's answer when there is one, and whether the round is complete for

### Call 5

Command:
    sed -n 1,330p plugins/factory/scripts/holding.py
Exit: 0
Output:
                slash, t = "/" in t, t.rstrip("/")
                if not t or (t + "/").startswith(work):
                    continue
                if not slash:
                    # A bare name: only the one tracked path with that basename.
                    if len(by_name.get(t, [])) == 1:
                        files.add(by_name[t][0])
                elif t in have:
                    files.add(t)
                elif any(p.startswith(t + "/") for p in paths):
                    dirs.add(t)
        return files, dirs


    def named_symbols(texts: list[str], tracked: list[str]) -> set[str]:
        """The functions, symbols and section names `texts` name (302 R2): each backticked span that
        is an identifier or a dotted name, maybe ending `()`, as its last dotted part; each backticked
        span starting `#`, its `#`s dropped; each single-asterisk italic, as a section name, which
        may wrap across one line (its whitespace read as one space) and keeps a code span's text, its
        backticks dropped, a `*` inside code opening or closing none. A span `named_paths()` takes as

### Call 6

Command:
    sed -n 9560,9640p plugins/factory/scripts/factory.py && echo ------- && sed -n 14370,14700p plugins/factory/scripts/factory.py
Exit: 0
Output:
            return None
        end = next((i for i, ln in enumerate(lines) if i and ln.strip() == "---"), None)
        if end is None:
            return None
        return lines[: end + 1], "".join(lines[end + 1 :])


    def _numbered(body: str, number: str) -> str:
        """`body` with its first `# NNN` heading given the change's number."""
        return NNN_HEADING_RE.sub(f"# {number}", body, count=1)


    def seeded_intent(scaffold: str, draft: str, values: dict[str, str], number: str) -> str:
        """The change's `intent.md` from the seed's approved draft: the frontmatter `new` scaffolded,
        kept line for line (`id:` as written, never through YAML), each of `values` set in place or
        added before its closing `---`, then the draft's body byte for byte, its first `# NNN` heading
        numbered. No `opened_by:`: the person's yes opened it, as autopilot's `opened_intent()` marks
        its own."""
        split, body = _split_frontmatter(scaffold), _split_frontmatter(draft)
        if split is None or body is None:

### Call 7

Command:
    sed -n 1500,1700p plugins/factory/scripts/landing.py; grep -n "land_question\|\"shown\"\]\|\[\"shown\"\]\|shown=" plugins/factory/scripts/landing.py | head -30
Exit: 0
Output:
                worktree,
                r["decision"],
                cfg,
                pre or {},
                unreviewed=unreviewed,
                kinds=kinds,
                behind=_behind_base(worktree, base) if base else None,
                named=named,
            )
            if pre is None:
                signals = [f"preflight couldn't be read: {said.strip()[-300:]}"]
    653:            part["shown"] = f"filed as a bug, {severity}: {title} ({', '.join(paths)})"
    657:            part["shown"] = f"seed: {title} (proposed as a nit, but {why})"
    662:            part["shown"] = (
    760:        item["shown"] = f"{d['id']}: {d['text']} → {said_as}"
    893:        lines += listed("Agents' nits to file", [n["shown"] for n in c.get("nits") or []])
    901:        lines += listed("Looks filed", [f["shown"] for f in c.get("filed") or []])
    1535:def land_question(
    1670:    question to ask (`land_question()`), the text the dialog shows beside it
    1737:        land_question(batch, base, cfg["land"]["moves"], gated, deploy, cleanup) if batch else None

### Call 8

Command:
    sed -n 1700,1790p plugins/factory/scripts/landing.py
Exit: 0
Output:
    def retire_nits(folder: Path, ids: list[str]) -> None:
        """A `Retire <id>: taken in by <change>` line in the change's `entries.md` for each nit `ids`
        names that it doesn't retire yet, after its title and any earlier ones, before its first
        entry: close deletes each from the register in the `Close` commit, as it does for
        `/sdlc:ship`. The branch's register is never edited."""
        new = [i for i in dict.fromkeys(ids) if i not in retired_ids(folder)]
        if not new:
            return
        lines = held_text(folder).splitlines()
        at = next((n for n, line in enumerate(lines) if line.startswith("## ")), len(lines))
        while at > 1 and not lines[at - 1].strip():
            at -= 1
        retire = [f"Retire {i}: taken in by {folder.name}" for i in new]
        gap = [""] if at > 0 and not RETIRE_RE.match(lines[at - 1].strip()) else []
        rest = lines[at:]
        while rest and not rest[0].strip():
            rest.pop(0)
        out = lines[:at] + gap + retire + ([""] + rest if rest else [])

### Call 9

Command:
    grep -n '\["question"\]\|question\b' tests/test_factory_depth.py tests/test_factory_seed.py tests/test_holding.py tests/test_patch_round.py tests/test_land.py | grep -v "^\s*#" | wc -l; grep -c '"question"\]' tests/*.py | grep -v ":0"
Exit: 0
Output:
         252
    tests/test_autopilot.py:11
    tests/test_factory_agent.py:2
    tests/test_factory_decisions.py:1
    tests/test_factory_depth.py:16
    tests/test_factory_seed.py:11
    tests/test_holding.py:27
    tests/test_land.py:28
    tests/test_metrics.py:6
    tests/test_patch_round.py:4
    tests/test_retro.py:1

### Call 10

Command:
    grep -n 'question' tests/test_factory_depth.py tests/test_factory_seed.py tests/test_patch_round.py tests/test_autopilot.py tests/test_factory_agent.py tests/test_factory_decisions.py | grep -v 'def \|"""' | head -120
Exit: 75
Output:
    499-short-approval-questions: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 11

Command:
    grep -n 'question' tests/test_factory_depth.py tests/test_factory_seed.py tests/test_patch_round.py tests/test_autopilot.py tests/test_factory_agent.py tests/test_factory_decisions.py | grep -v 'def \|"""' | head -120
Exit: 0
Output:
    tests/test_factory_agent.py:1271:    ids=["wrapped-no-questions", "wrapper-never-closed"],
    tests/test_factory_agent.py:1284:    assert "never wrap the spec, or the questions, in a code fence" in returned
    tests/test_factory_agent.py:1298:    assert out["questions"] == f".sdlc/work/{NAME}/runs/spec-questions.md"
    tests/test_factory_agent.py:1301:    questions = (folder / "runs" / "spec-questions.md").read_text(encoding="utf-8")
    tests/test_factory_agent.py:1302:    assert questions == "\n- Resolved: none.\n- Left: none.\n"
    tests/test_factory_agent.py:1306:    # A recheck writes over both; one with no separator leaves no stale questions behind.
    tests/test_factory_agent.py:1309:    assert code == 0 and out["questions"] is None and out["preamble"] is None, out
    tests/test_factory_agent.py:1312:    assert not (folder / "runs" / "spec-questions.md").exists()
    tests/test_factory_agent.py:1959:    round and roles, and its question and preview name each role's reask as one fresh paid
    tests/test_factory_agent.py:1971:    for text in (out["question"], out["preview"]):
    tests/test_factory_agent.py:1974:    assert out["question"].startswith(plain["question"].split(":")[0]), out["question"]
    tests/test_factory_decisions.py:380:# ---------------------------------------------------------------- a question's reason (442)
    tests/test_factory_decisions.py:1001:         "reply": "build/round-1.md", "question": "Page the drafts list at 50?",
    tests/test_factory_decisions.py:1009:         "reply": "reviews/round-1/security.md", "question": "Keep drafts 30 days?",
    tests/test_factory_decisions.py:1097:        {"id": "D2", "source": "security round 1", "question": "Guard the sensitive paths? "
    tests/test_factory_decisions.py:1221:    assert got[0] == {"id": "D1", "source": "builder round 1", "question": "Page at 50?",
    tests/test_factory_decisions.py:2193:        "question": "the drafts page reads oddly at phone width", "options": [], "why": None,
    tests/test_factory_decisions.py:2274:    `restart` then `keep as built`, never a look, and never a question the running build stops
    tests/test_factory_decisions.py:2283:    assert [(i["id"], i["kind"], i["reply"], i["question"]) for i in out["items"]] == [
    tests/test_factory_decisions.py:3047:         "reply": "build/round-1.md", "question": FOUND[0], "options": [], "why": None,

### Call 12

Command:
    grep -n "def test_the_land_skill_passes_a_changed_impact_by_value\|def test_the_script_gates_each_build_before_any_reviewer" -A40 tests/*.py | head -120
Exit: 0
Output:
    tests/test_skills.py-1762-    assert "build/round-N.gate.md" in flat and "never run the gate again yourself" in flat
    tests/test_skills.py-1763-
    tests/test_skills.py-1764-
    tests/test_skills.py-1765-def _evidence_commands(prompt: str) -> list[str]:
    tests/test_skills.py-1766-    """The `$` lines of the fenced `## Evidence` example an agent's prompt shows: its own `$`
    tests/test_skills.py-1767-    lines fenced inside it (402), the example fenced in four backticks around them."""
    tests/test_skills.py-1768-    example = prompt.split("````\n## Evidence\n", 1)[1].split("````", 1)[0]
    tests/test_skills.py-1769-    return [line[2:] for line in example.splitlines() if line.startswith("$ ")]
    tests/test_skills.py-1770-
    tests/test_skills.py-1771-
    tests/test_skills.py-1772-def test_the_builder_leaves_the_whole_suite_to_the_gate() -> None:
    tests/test_skills.py-1773-    """155 R7: the builder runs each slice's tests by name, leaves the whole suite to the gate
    tests/test_skills.py-1774-    that runs next, takes a full run only through the `check` its prompt names, and reports the
    tests/test_skills.py-1775-    named tests it ran, its Evidence example one of them."""
    tests/test_skills.py-1776-    builder = (FACTORY / "agents" / "builder.md").read_text(encoding="utf-8")
    tests/test_skills.py-1777-    flat = " ".join(builder.split())
    tests/test_skills.py-1778-    for phrase in (
    tests/test_skills.py-1779-        "then run the slice's own tests by name, not the whole suite",
    tests/test_skills.py-1780-        "The script's gate runs on your build before any reviewer reads it",
    tests/test_skills.py-1781-        # 321: a build round's gate may be the narrower `round_check`; the landing's is `check`.

### Call 13

Command:
    grep -n "WAIT\|question\|typed" plugins/factory/skills/build/SKILL.md | head -60; ls plugins/factory/skills/build plugins/factory/skills/land
Exit: 0
Output:
    617:overlaps alone, its answers are the question's as printed, `yes` first: `hold.answer` is no
    618:option, and sits on `hold.typed`; the question says which overlap is in the same code.
    619:That answer, chosen or typed, is the hold, never a `yes, <words>` direction: run
    621:me`), typed, holds without approving the run: the next `/sdlc-factory:build NNN` asks again. An answer in `hold.typed` is left out of the dialog, and is still taken when
    622:typed in Other. `hold.answer`, when offered, is a yes option and carries the same preview as
    623:`yes`. A seed's `hold_only` question
    627:Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    633:yet. Only a chosen `yes` (or `yes, …`), or a yes typed in Other, approves; dismissed, empty, timed
    638:`revise a requirement` takes their words to the spec-writer, and the question is asked again on its
    642:there. It is the one write before this WAIT, by a named exception to confirm-before-writing, as
    651:its new `question`.
    655:**After a yes that named Fable** (a question asked with `--model fable`, or `yes, on Fable` on a
    669:**On the hold's answer** (`hold.answer`, chosen or typed, or `hold.plain`, typed), open and hold
    690:changed since it was shown: show the refusal, and run `start` again for the question as it now
    698:question. Then wait for them, with `run_in_background` and `timeout: 7200000` (a background
    plugins/factory/skills/build:
    SKILL.md

    plugins/factory/skills/land:
    SKILL.md

### Call 14

Command:
    sed -n 560,660p plugins/factory/skills/build/SKILL.md; grep -n "WAIT\|question\|Land <n>" plugins/factory/skills/land/SKILL.md | head -40
Exit: 0
Output:
    after `open-seed`, with the change's number:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fable <NNN>
    34:WAIT approved itself, and no `Sdlc-Findings`, so the retrospective never reads a factory review as
    37:question shows and its yes approves: the approver proposed the dispositions and the recovery, and
    93:isn't `pre-existing:`); `over_limit`, those past `batch`; `question`, the batch's question, worded
    94:by the script; `shown`, what that question calls `as shown`, rendered by the script for the dialog
    129:**Then each change's skills' cases, before the question,** so its yes approves what they did
    135:its rerun too), one the sandbox spoiled, or a skipped run is no stop here but a signal the question
    142:`shown` and question carry each result: under a change's cases, each that failed with its graders
    144:that didn't read (its cap unknown), and a skip with why; and the question,
    148:**With `clear` true, the WAIT approves itself.** Say so, `the batch is clear: landing without
    176:## Step 2 — WAIT for explicit approval
    178:Only when the batch isn't clear. Ask `land-check`'s `question` literally, as printed; never word
    182:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when
    186:Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    381:  new question, and the loop takes it. A change ejected for
    427:Say whether the WAIT approved itself or the person approved it, how many times the tip was gated
    442:in the supervisor session waiting on it, or with `/sdlc-factory:build NNN` and no question. One

### Call 15

Command:
    sed -n 170,215p plugins/factory/skills/land/SKILL.md; grep -n "def _reply\|def _ends_with_question\|APPROVE_RE =\|def first_approval\|first_approval" scripts/metrics.py | head
Exit: 0
Output:
    it as plain text. That is not a second approval, and nothing is written until Step 3. Then Step 3,
    with `--by person`.

    ## Step 3 — The train, unattended

    **First, what the yes approved running**, each command named here and never in a rule this skill
    holds, so the harness asks before each run, for each change in the batch in order:

    - for a change with `checks` not `passed` (a change whose checks passed before the yes needs no
      run here: the train runs them again as stacked), its acceptance checks, through `sdlc.py
      accept`, the attempt recorded in `.sdlc/work/NNN-slug/build/land-accept.md`:
      `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py accept <NNN>`
    - for a change with skills' cases in scope, or a host's scope `unread`, whose `cases` still
    293:APPROVE_RE = re.compile(
    352:# first_approval, for the factory's build, whose yes comes before an unattended run: a revise of
    360:    "sdlc-factory:build": "first_approval",
    361:    "sdlc-factory:land": "first_approval",
    463:def _ends_with_question(text: str) -> bool:
    479:def _reply(text: str) -> str:
    1331:        elif placement == "first_approval":

### Call 16

Command:
    sed -n 285,300p scripts/metrics.py; sed -n 455,500p scripts/metrics.py
Exit: 0
Output:
        if APPROVE_RE.match(text):
            return "approve"
        if FIX_RE.match(text):
            return "fix"
        if REVISE_RE.search(text):
            return "revise"
        return "other"


    def artifact(path: str, branch: str) -> str:
        """What a file is, by its path, absolute or relative to the worktree: the change's own
        `intent | spec | plan | notes | decisions` (`artifact` for its other files), `test`, `doc` or
        `code`. Public: whatever reads a change's diff classifies its files the same way. The path is
        dropped after."""
        path = path if path.startswith("/") else f"/{path}"
        # The change folder under `.sdlc/work/` or the old `work/`: both end in this.
        marker = f"/work/{branch}/"
        if marker in path:
            name = path.rsplit("/", 1)[-1].removesuffix(".md")
            return name if name in ("intent", "spec", "plan", "notes", "decisions") else "artifact"

### Call 17

Command:
    grep -n "^FABLE_SPEND\|^def _listed" -A4 plugins/factory/scripts/factory.py | head -14
Exit: 0
Output:
    333:FABLE_SPEND = (
    334-    "Fable draws on your plan's Fable share, then on usage credits, which a headless session "
    335-    "spends without asking"
    336-)
    337-# The stages a factory step moves a change between. `shipped` stays `sdlc ship`'s alone.
    --
    2170:def _listed(names: list[str]) -> str:
    2171-    """`a`, `a and b`, `a, b and c`; `no reviewer` for none, which the config allows."""
    2172-    if not names:
    2173-        return "no reviewer"
    2174-    return names[0] if len(names) == 1 else f"{', '.join(names[:-1])} and {names[-1]}"
    --
    14882:def _listed_value(ids: list[str]) -> str:
    14883-    """A frontmatter value as intent writes it: `[a, b]`."""

### Call 18

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old1 = 'out.update(behind_base(root), warnings=warnings, refusals=[], question=None, preview=None)'
    new1 = ('out.update(behind_base(root), warnings=warnings, refusals=[], question=None, preview=None)\n'
            '    out.update(details=None, typed=None)')
    assert t.count(old1) == 1
    t = t.replace(old1, new1)
    old2 = '''        out["question"] = patch_question(folder.name, out["patch"], check)
            out["preview"]'''
    new2 = '''        out.update(ask_fields(
                patch_question(folder.name, out["patch"], check),
                *patch_short(folder.name, out["patch"], check),
            ))  # fmt: skip
            out["preview"]'''
    assert t.count(old2) == 1
    t = t.replace(old2, new2)
    old3 = '''        out["question"] = build_question(out, check, _sensitive(root, base))
            if out["waits_on"] and fresh and not out.get(REASK):
                run = run_digest(
                    _run_fields(root, tier, folder, fable), check, _sensitive(root, base),
                    _base_command(root, base, "round_check"),
                )  # fmt: skip
                out["question"], out["hold"] = holding.held_question(
                    out["question"], out["waits_on"], folder.name, seed=False, run=run
                )
    '''
    new3 = '''        long = build_question(out, check, _sensitive(root, base))
            opening, eye = build_short(out, check)
            if out["waits_on"] and fresh and not out.get(REASK):
                run = run_digest(
                    _run_fields(root, tier, folder, fable), check, _sensitive(root, base),
                    _base_command(root, base, "round_check"),
                )  # fmt: skip
                long, out["hold"] = holding.held_question(
                    long, out["waits_on"], folder.name, seed=False, run=run
                )
                eye += holding.held_lines(out["waits_on"], out["hold"])
            out.update(ask_fields(long, opening, eye, out["hold"]))
    '''
    assert t.count(old3) == 1
    t = t.replace(old3, new3)
    p.write_text(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 19

Command:
    grep -n "held_question\|HOLDING_ENTRIES\|holding" tests/test_modules.py | head -20
Exit: 75
Output:
    499-short-approval-questions: the machine's slots stayed short for 302.1s, so the command didn't run

### Call 20

Command:
    grep -n "held_question\|holding" tests/test_modules.py | head -20
Exit: 0
Output:
    32:HOLDING_PY = ROOT / "plugins" / "factory" / "scripts" / "holding.py"
    276:    "held", "held_record", "held_approves", "held_question", "wait_text", "_measure_text",
    375:        "holding",
    379:        id="holding",
    449:        pytest.param(FACTORY_PY, HOLDING_PY, HOLDING_NAMES, id="holding"),
    691:def test_the_hold_lives_in_holding() -> None:
    692:    """338 R1, R6, by its own name: every hold and wait name is `holding.py`'s, `factory.py`
    693:    keeps none of them, and the hold's tests are one file, `tests/test_holding.py`, renamed from
    697:    assert (ROOT / "tests" / "test_holding.py").is_file(), "tests/test_holding.py is missing"
    700:def test_holding_defines_no_constant() -> None:
    714:    `factory.py`, none in `holding.py`, and `hold` stays in the registry with its help line and
    719:    assert not taken, f"holding.py took {sorted(taken)}"
    736:def test_the_holding_docstring_holds_the_rules() -> None:
    743:    assert not missing, f"holding.py's docstring lacks {missing}"
    746:def test_the_docs_point_to_the_holding_module() -> None:
    747:    """338 R9: the factory README and AGENTS.md name `holding.py` and leave the hold's rules to
    752:        assert "holding.py" in text, f"{path.name} doesn't name holding.py"
    754:        assert not named, f"{path.name} names {named}: leave them to holding.py's docstring"
    849:    assert factory.holding.factory.__dict__ is vars(factory)
    879:        pytest.param(HOLDING_PY, "factory", id="holding"),

### Call 21

Command:
    sed -n 268,290p tests/test_modules.py; sed -n 430,480p tests/test_modules.py; sed -n 700,760p tests/test_modules.py
Exit: 0
Output:
                 "tests/test_modules.py", "live view")  # fmt: skip
        missing = [rule for rule in rules if rule not in doc]
        assert not missing, f"holding.py's docstring lacks {missing}"


    def test_the_docs_point_to_the_holding_module() -> None:
        """338 R9: the factory README and AGENTS.md name `holding.py` and leave the hold's rules to
        its docstring: neither names a function it defines but `waits_on()` and `spend_hold()`."""
        functions = set(_functions(_tree(HOLDING_PY))) - {"waits_on", "spend_hold"}
        for path in (ROOT / "plugins" / "factory" / "README.md", ROOT / "AGENTS.md"):
            text = path.read_text(encoding="utf-8")
            assert "holding.py" in text, f"{path.name} doesn't name holding.py"
            named = sorted(f for f in functions if re.search(rf"(?<![\w.]){re.escape(f)}\(\)", text))
            assert not named, f"{path.name} names {named}: leave them to holding.py's docstring"


    def test_run_state_defines_no_constant() -> None:
        """171 R4: every constant, regex and path the run's reading uses stays in `factory.py`, where
        `test_every_shared_name_is_the_factorys` compares `factory_records.py`'s copies; the module's
        one top-level assignment is its binding."""

### Call 22

Command:
    grep -n '"land_question"\|"wait_lines",' tests/test_modules.py
Exit: 0
Output:
    277:    "wait_lines",

### Call 23

Command:
    grep -n 'land_question\|LANDING_NAMES = ' tests/test_modules.py | head
Exit: 0
Output:
    132:LANDING_NAMES = {

### Call 24

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    old0 = 'out.update(refusals=[], question=None, preview=None, waits_on=[], hold=None, patch=None)'
    new0 = ('out.update(refusals=[], question=None, preview=None, waits_on=[], hold=None, patch=None)\n'
            '    out.update(details=None, typed=None)')
    assert t.count(old0) == 1
    t = t.replace(old0, new0)
    old = '''    out["question"] = seed_question(
            out, check, _sensitive(main, base), serving, meta.get("origin") or "self", ids_from,
            setup=setup,
        )  # fmt: skip
        out["waits_on"] = waits
        out["warnings"] += warned
        if out["waits_on"]:
            run = run_digest(_run_fields(main, tier, folder, fable), check, _sensitive(main, base),
                             _base_command(main, base, "round_check"))  # fmt: skip
            out["question"], out["hold"] = holding.held_question(
                out["question"], out["waits_on"], f"NNN-{out['slug']}", seed=True,
                spec_on_release=hold_only, run=run,
            )  # fmt: skip
    '''
    new = '''    long = seed_question(
            out, check, _sensitive(main, base), serving, meta.get("origin") or "self", ids_from,
            setup=setup,
        )  # fmt: skip
        opening, eye = seed_short(out, check, ids_from, setup)
        out["waits_on"] = waits
        out["warnings"] += warned
        if out["waits_on"]:
            run = run_digest(_run_fields(main, tier, folder, fable), check, _sensitive(main, base),
                             _base_command(main, base, "round_check"))  # fmt: skip
            long, out["hold"] = holding.held_question(
                long, out["waits_on"], f"NNN-{out['slug']}", seed=True,
                spec_on_release=hold_only, run=run,
            )  # fmt: skip
            eye += holding.held_lines(out["waits_on"], out["hold"])
        out.update(ask_fields(long, opening, eye, out["hold"]))
    '''
    assert t.count(old) == 1
    t = t.replace(old, new)
    p.write_text(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 25

Command:
    echo $SDLC_CPUS && uv run --group dev pytest -q -x -n "${SDLC_CPUS:-2}" tests/test_factory_depth.py tests/test_factory_seed.py tests/test_holding.py tests/test_patch_round.py tests/test_land.py tests/test_modules.py tests/test_factory_agent.py tests/test_autopilot.py 2>&1 | tail -5
Exit: 0
Output:
    1
    =========================== short test summary info ============================
    FAILED tests/test_factory_depth.py::test_build_question_names_the_precheck - ...
    !!!!!!!!!!!!!!!!!!!!!!!!!! stopping after 1 failures !!!!!!!!!!!!!!!!!!!!!!!!!!!
    !!!!!!!!!!!! xdist.dsession.Interrupted: stopping after 1 failures !!!!!!!!!!!!!
    1 failed, 26 passed in 7.02s

### Call 26

Command:
    uv run --group dev pytest -q -n 1 tests/test_factory_depth.py tests/test_factory_seed.py tests/test_holding.py tests/test_patch_round.py tests/test_land.py tests/test_modules.py tests/test_factory_agent.py tests/test_autopilot.py 2>&1 | grep -E "^FAILED|passed|failed" | sed 's/ - .*//'
Exit: 0
Output:
    FAILED tests/test_land.py::test_carried_defaults_keep_the_gate_the_persons
    FAILED tests/test_land.py::test_shown_notes_are_asked_shown_and_committed
    FAILED tests/test_land.py::test_findings_are_listed_and_named_in_the_question
    FAILED tests/test_land.py::test_a_look_answered_file_is_held_for_close_once
    FAILED tests/test_land.py::test_land_check_words_an_ungated_question[no-check]
    FAILED tests/test_land.py::test_a_failed_case_is_a_signal_not_a_refusal
    FAILED tests/test_land.py::test_land_check_shows_an_undone_nit_and_the_question_names_it
    FAILED tests/test_land.py::test_a_landing_files_each_approved_bug_once
    FAILED tests/test_land.py::test_land_check_shows_the_nits_it_would_file
    FAILED tests/test_land.py::test_a_batch_with_checks_a_note_and_an_irreversible_path_lands_through_factory_alone
    FAILED tests/test_land.py::test_a_far_behind_change_is_brought_up_to_date_before_its_first_stack
    FAILED tests/test_land.py::test_a_hosts_cases_show_its_cap_and_an_unread_scope_is_due
    FAILED tests/test_land.py::test_an_unset_probe_runs_nothing_and_land_check_reads_as_before
    FAILED tests/test_land.py::test_a_probe_refusal_is_a_signal_only
    FAILED tests/test_land.py::test_a_deploy_is_a_signal_on_every_change_and_the_question_names_it
    FAILED tests/test_land.py::test_a_change_that_sets_a_close_key_carries_a_signal
    FAILED tests/test_land.py::test_the_bases_cleanup_is_named_only_when_close_runs_it
    FAILED tests/test_factory_agent.py::test_start_names_a_reask_in_its_question
    FAILED tests/test_autopilot.py::test_every_signal_has_a_kind
    52 failed, 999 passed in 555.67s (0:09:15)

### Call 27

Command:
    sed -n 386,530p tests/test_factory_depth.py
Exit: 0
Output:
    def test_start_words_the_spec_question(tmp_path, capsys) -> None:
        """2026-11-18-10: the spec gate's question is the script's, as the build gate's is."""
        _, out = _run(capsys, factory.cmd_start, _change(tmp_path, 2, "plan"), "008", "spec")
        assert out["question"] == (
            f"Write this as .sdlc/work/{NAME}/spec.md and advance the change to stage: design? "
            "(yes / revise a requirement)"
        )


    def test_no_build_question_without_a_base_branch(tmp_path, capsys) -> None:
        """125: the gate and depth clauses are the base branch's, so with none `start` refuses rather
        than word a question saying there is no gate."""
        root = _change(tmp_path, 1, "plan")
        _git(root, "branch", "-q", "-m", "main", "trunk")
        code, out = _run(capsys, factory.cmd_start, root, "008", "build")
        assert code == 1 and out["question"] is None
        assert "no base branch: set [git] base in .sdlc/config.toml" in out["refusals"]


    # ---------------------------------------------------------------- the build gate's preview (210)

### Call 28

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_depth.py")
    t = p.read_text()
    reps = [
    ('''def _question(root: Path, capsys) -> str | None:
        _, out = _run(capsys, factory.cmd_start, root, "008", "build")
        return out["question"]''',
    '''def _question(root: Path, capsys) -> str | None:
        """The build gate's question as its details give it (499 R1): today's text up to its
        answers, which `tests/test_short_questions.py` pins per form."""
        _, out = _run(capsys, factory.cmd_start, root, "008", "build")
        return out["details"]'''),
    ('''        + TAIL
            + " (yes / change the reviewers or rounds / no)"
        )


    def test_the_build_question_names_the_base_branch_s_gate_and_light_depth''',
    '''        + TAIL
        )


    def test_the_build_question_names_the_base_branch_s_gate_and_light_depth'''),
    ('''"diff touches no sensitive path), " + TAIL + " (yes / change the reviewers or rounds / no)"''',
    '''"diff touches no sensitive path), " + TAIL'''),
    ('''        + TAIL
            + " (yes / revise a requirement / change the reviewers or rounds / no)"
        )''', '''        + TAIL
        )'''),
    ('''"asking). (yes, on Fable / yes / change the reviewers or rounds / no)"''', '''"asking)."'''),
    ('''"left uncommitted at stage: test? (yes / revise a requirement / change the reviewers or "
            "rounds / no)"''', '''"left uncommitted at stage: test?"'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t)
    EOF
    sed -n 575,720p tests/test_factory_depth.py; sed -n 925,945p tests/test_factory_depth.py
Exit: 0
Output:
    def test_the_build_question_omits_the_docs_round_when_light_rounds_equal_full(tmp_path, capsys):
        """271 R11: with `[light] rounds` equal to `rounds`, or no sensitive list, neither the
        question nor the preview names a docs round, which can't happen there."""
        config = '[commands]\ncheck = "./check.sh"\n\n[review]\nsensitive = ["src/auth/"]\n'
        root = _change(tmp_path / "equal", 1, "plan", config=config)
        _on_base(root, "rounds = 2\n")
        out = _preview(root, capsys)
        assert "(or code and behaviour in up to 2 rounds when the diff touches no" in out["question"]
        assert "docs-only" not in out["question"] and "docs-only" not in out["preview"]
        out = _preview(_change(tmp_path / "unlisted", 1, "plan"), capsys)
        assert "docs-only" not in out["question"] and "docs-only" not in out["preview"]


    def test_readme_names_the_docs_round() -> None:
        """271 R13: the *Depth follows risk* bullet says when a light run gets its docs round and
        when it exhausts."""
        text = " ".join((ROOT / "plugins" / "factory" / "README.md").read_text("utf-8").split())
        bullet = text.split("**Depth follows risk.**")[1].split("### ")[0]
        assert "one docs-only round" in bullet and "the docs reviewer alone" in bullet

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_depth.py")
    t = p.read_text()
    reps = [
    ('''    assert f", the builder on Fable ({factory.FABLE_SPEND})," in out["question"], out["question"]
        assert out["question"].endswith("(yes / change the reviewers or rounds / no)")''',
    '''    assert f", the builder on Fable ({factory.FABLE_SPEND})," in out["details"], out["details"]
        assert f"the builder on Fable ({factory.FABLE_SPEND})." in out["question"], "499 R4"
        assert out["question"].endswith("(yes / show the details / change the reviewers or rounds / no)")'''),
    ('''OFFERED = "(yes / yes, on Fable / change the reviewers or rounds / no)"
    RECOMMENDED = "(yes, on Fable / yes / change the reviewers or rounds / no)"''',
    '''OFFERED = "(yes / yes, on Fable / show the details / change the reviewers or rounds)"
    RECOMMENDED = "(yes, on Fable / yes / show the details / change the reviewers or rounds)"'''),
    ('''        assert why in out["question"] and out["question"].endswith(RECOMMENDED), out["question"]
        else:
            assert not fable["recommended"] and fable["why"] == [], fable
            assert out["question"].endswith(OFFERED), out["question"]
        assert factory.FABLE_SPEND in out["question"]
    ''',
    '''        assert why in out["details"] and out["details"].endswith("asking)."), out["details"]
            assert f"Recommended: yes, on Fable, the builder on Fable, since {why}" in out["question"]
            assert out["question"].endswith(RECOMMENDED), out["question"]
        else:
            assert not fable["recommended"] and fable["why"] == [], fable
            assert out["question"].endswith(OFFERED), out["question"]
            assert "Or yes, on Fable: the builder on Fable" in out["question"], "499 R4"
        assert factory.FABLE_SPEND in out["question"] and factory.FABLE_SPEND in out["details"]
    '''),
    ('''    assert out["fable"]["offered"] is False and "yes, on Fable" not in out["question"]''',
    '''    assert out["fable"]["offered"] is False and "yes, on Fable" not in out["question"]
        assert "yes, on Fable" not in out["details"]'''),
    ('''    assert "(or code and behaviour in up to 2 rounds when the diff touches no" in out["question"]
        assert "docs-only" not in out["question"] and "docs-only" not in out["preview"]
        out = _preview(_change(tmp_path / "unlisted", 1, "plan"), capsys)
        assert "docs-only" not in out["question"] and "docs-only" not in out["preview"]''',
    '''    assert "(or code and behaviour in up to 2 rounds when the diff touches no" in out["details"]
        assert "docs-only" not in out["details"] and "docs-only" not in out["preview"]
        out = _preview(_change(tmp_path / "unlisted", 1, "plan"), capsys)
        assert "docs-only" not in out["details"] and "docs-only" not in out["preview"]'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 1 tests/test_factory_depth.py 2>&1 | grep -E "^FAILED|^E  |passed|failed" | head -30
Exit: 0
Output:
    75 passed in 34.79s

### Call 30

Command:
    uv run --group dev pytest -q -n 1 tests/test_factory_seed.py 2>&1 | grep -E "^(FAILED|E   |tests/test_factory_seed.py:[0-9]+)" | head -60
Exit: 0
Output:
    E         ⚠ Takes nit 2026-12-10-3 in from the register.
    E         Approve, on the full terms show the details prints? (yes / show the details / edit the intent / change the tier)
    E       assert ', taking in nits 2026-12-10-4 and 2026-12-10-3 from the register' in 'Yes opens 2026-12-10-1 and 2026-12-10-2 as Tier 1 change NNN-keep-drafts in a new worktree and branch off main, and b...ter.\nApprove, on the full terms s
    tests/test_factory_seed.py:1860: AssertionError
    E       AssertionError: Yes opens 2026-12-10-1 and 2026-12-10-2 as Tier 2 change NNN-keep-drafts in a new worktree and branch off main, writes this spec and builds it.
    E         ⚠ No gate configured: nothing checks a build before its reviewers read it.
    E         ⚠ Takes nit 2026-12-10-4 in from the register.
    E         Also, typed: `change the tier`.
    E         Approve, on the full terms show the details prints? (yes / show the details / edit the intent / revise a requirement)
    E       assert ', taking in nit 2026-12-10-4 from the register' in 'Yes opens 2026-12-10-1 and 2026-12-10-2 as Tier 2 change NNN-keep-drafts in a new worktree and branch off main, write...nApprove, on the full terms show the details prints?
    tests/test_factory_seed.py:1860: AssertionError
    FAILED tests/test_factory_seed.py::test_seed_start_writes_only_shown - Assert...
    FAILED tests/test_factory_seed.py::test_seed_start_refuses_a_nit_not_taken_in[1]
    FAILED tests/test_factory_seed.py::test_seed_start_refuses_a_nit_not_taken_in[2]
    FAILED tests/test_factory_seed.py::test_start_by_number_has_no_seed_clause - ...
    FAILED tests/test_factory_seed.py::test_a_held_seed_opens_with_depends_on_and_no_builder_run
    FAILED tests/test_factory_seed.py::test_nothing_public_before_the_yes - Asser...
    FAILED tests/test_factory_seed.py::test_seed_start_offers_the_hold_alone_to_a_tier_2_with_no_spec
    FAILED tests/test_factory_seed.py::test_seed_question_names_the_nits_taken_in_beyond_the_group[1]
    FAILED tests/test_factory_seed.py::test_seed_question_names_the_nits_taken_in_beyond_the_group[2]

### Call 31

Command:
    for r in 678,690 733,762 1218,1230 1286,1293 1600,1615 1850,1862; do echo "== $r"; sed -n ${r}p tests/test_factory_seed.py; done
Exit: 0
Output:
        assert q.startswith("NNN-sync-drafts waits on 009-keep-drafts (depends_on)"), q
        assert "with no spec, held at stage: plan, its spec drafted when the hold is released" in q, q
        assert q.endswith(
            "(yes, draft the spec once 009 land / draft the spec now / edit the intent / change the "
            "tier)"
        ), q
    == 1850,1862
        root, folder = _offer_seeded(tmp_path, capsys, tier, f", {N_HOLDING}, {N_UNDER}")
        if tier == 2:
            (folder / "runs").mkdir()
            taken = f"## Requirements\n\nNits taken in: {N_FILE}, {N_HOLDING}.\n\n"
            (folder / "runs" / "spec-draft.md").write_text(
                DRAFTED_SPEC.replace("## Requirements\n\n", taken), encoding="utf-8"
            )
        code, out = _run(capsys, factory.cmd_seed_start, root, O_IDEA, "build")
        assert code == 0, out
        extra = f"nits {N_HOLDING} and {N_UNDER}" if tier == 1 else f"nit {N_HOLDING}"
        assert f", taking in {extra} from the register" in out["question"], out["question"]
        taken = (
            f"Nits taken in: {N_FILE}, {N_HOLDING}, {N_UNDER}." if tier == 1

### Call 32

Command:
    sed -n 1615,1625p tests/test_factory_seed.py
Exit: 0
Output:
        ), q
        assert "write this spec" not in q and "revise a requirement" not in q
        assert out["preview"].startswith("Waits on: 009-keep-drafts (depends_on)\n")
        assert "## Requirements" not in out["preview"]
        shown = json.loads((folder / "shown").read_text(encoding="utf-8"))
        assert (shown["spec"], shown["hold_only"]) == (None, True), shown

        # A nit in the group: the spec carries it, so the spec is drafted first.
        root, folder = _waiting_seed(tmp_path / "b", capsys, [WAITS, NIT], 2, "[009]")
        code, out = _run(capsys, factory.cmd_seed_start, root, WAITS, "build")
        assert code == 1 and "--task spec" in out["refusals"][0], out

### Call 33

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_seed.py")
    t = p.read_text()
    reps = [
    ('''    assert out["question"] == factory.seed_question(out, None, [], None, "self", "local")
        preview''',
    '''    asked = factory.seed_question(out, None, [], None, "self", "local")
        assert out["details"] == asked.rpartition(" (")[0], "499 R1: the details are today's text"
        preview'''),
    ('''    assert out["question"].startswith(f"Open {IDEA}, {NIT} and {NIT_2} as Tier {tier}")''',
    '''    assert out["details"].startswith(f"Open {IDEA}, {NIT} and {NIT_2} as Tier {tier}")
        assert out["question"].startswith(f"Yes opens {IDEA}, {NIT} and {NIT_2} as Tier {tier}")'''),
    ('''    assert out["question"] == factory.build_question(out, None, [])
        assert out["question"].startswith("Run the factory on 008-reopen-drafts: the builder plans")''',
    '''    assert out["details"] == factory.build_question(out, None, []).rpartition(" (")[0]
        assert out["details"].startswith("Run the factory on 008-reopen-drafts: the builder plans")'''),
    ('''    assert out["question"].startswith("NNN-keep-drafts waits on 007-other-drafts (depends_on)")''',
    '''    assert out["details"].startswith("NNN-keep-drafts waits on 007-other-drafts (depends_on)")
        assert "\\n⚠ Waits on 007-other-drafts (depends_on), not yet closed.\\n" in out["question"]'''),
    ('''    assert code == 0 and "opening its GitHub issue with this title and intent" in out["question"]''',
    '''    assert code == 0 and "opening its GitHub issue with this title and intent" in out["details"]
        assert "NNN-keep-drafts and its GitHub issue" in out["question"], "499 R4"'''),
    ('''    q = out["question"]
        assert q.startswith("NNN-sync-drafts waits on 009-keep-drafts (depends_on)"), q
        assert "with no spec, held at stage: plan, its spec drafted when the hold is released" in q, q
        assert q.endswith(
            "(yes, draft the spec once 009 land / draft the spec now / edit the intent / change the "
            "tier)"
        ), q
        assert "write this spec" not in q and "revise a requirement" not in q''',
    '''    q = out["details"]
        assert q.startswith("NNN-sync-drafts waits on 009-keep-drafts (depends_on)"), q
        assert "with no spec, held at stage: plan, its spec drafted when the hold is released" in q, q
        assert "write this spec" not in q and "revise a requirement" not in q
        # 499 R5: the hold's one yes first, then the details; `change the tier` typed, with the plain
        # hold as `hold.typed` keeps it.
        assert out["question"].endswith(
            "(yes, draft the spec once 009 land / show the details / draft the spec now / edit the "
            "intent)"
        ), out["question"]
        assert out["typed"] == ["change the tier", "hold until 009 land, then ask me"]
        assert "with no spec yet" in out["question"] and "revise" not in out["question"]'''),
    ('''    assert f", taking in {extra} from the register" in out["question"], out["question"]''',
    '''    assert f", taking in {extra} from the register" in out["details"], out["details"]
        assert f"⚠ Takes nit {N_HOLDING} in from the register." in out["question"], "499 R4"'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 1 tests/test_factory_seed.py 2>&1 | grep -E "^(FAILED|E   |tests/test_factory_seed.py:[0-9]+)|passed|failed" | head -30
Exit: 0
Output:
    92 passed in 118.67s (0:01:58)

### Call 34

Command:
    grep -n '\["question"\]\|question ==\|q = \|_question(' tests/test_holding.py | head -60
Exit: 75
Output:
    499-short-approval-questions: the machine's slots stayed short for 302.3s, so the command didn't run

### Call 35

Command:
    grep -n '\["question"\]\|question ==\|q = \|_question(' tests/test_holding.py | head -60
Exit: 0
Output:
    400:    assert out["question"] == factory.build_question(out, None, [])
    581:    assert out["question"].startswith("008-reopen-drafts waits on 288-open-one"), out["question"]
    585:    assert out["question"] == factory.build_question(out, None, [])
    913:    plain = factory.build_question(out, None, [])
    914:    assert _answers(out["question"]) == _answers(plain) and _answers(plain)[0] == "yes"
    918:    assert out["question"].startswith(
    922:    ), out["question"]
    923:    assert "not in the same code" not in out["question"], out["question"]
    926:    seed_plain = factory.seed_question(_seed_start(1), None, [], None, "self", "local")
    927:    question, hold = factory.holding.held_question(seed_plain, [wait], "NNN-keep-drafts", seed=True)
    951:    assert _answers(out["question"])[:2] == ["yes, build once 288 land", "yes"], out["question"]
    952:    clause = out["question"].partition(" Or ")[0]
    964:    clause = out["question"].partition(" Or ")[0]
    986:    plain = factory.build_question(out, None, [])
    987:    assert _answers(out["question"]) == _answers(plain) and _answers(plain)[0] == "yes"
    988:    assert out["question"].endswith(plain), out["question"]
    990:    assert out["question"].startswith(
    994:    ), out["question"]
    997:    seed_plain = factory.seed_question(_seed_start(1), None, [], None, "self", "local")
    998:    question, hold = factory.holding.held_question(seed_plain, [wait], "NNN-keep-drafts", seed=True)

### Call 36

Command:
    grep -n "def _answers" -A6 tests/test_holding.py; sed -n 125,140p tests/test_holding.py; sed -n 236,268p tests/test_holding.py; sed -n 576,588p tests/test_holding.py; sed -n 905,1000p tests/test_holding.py
Exit: 75
Output:
    499-short-approval-questions: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 37

Command:
    grep -n "def _answers" -A6 tests/test_holding.py; sed -n 125,140p tests/test_holding.py; sed -n 236,268p tests/test_holding.py; sed -n 576,588p tests/test_holding.py; sed -n 905,1000p tests/test_holding.py
Exit: 0
Output:
        plain_hold = "hold until 288 land, then ask me"
        run = factory.run_digest(factory._run_fields(tree, 2), None, [])
        assert hold == {"on": ["288"], "answer": "yes, build once 288 land", "plain": plain_hold,
                        "typed": ["yes, build once 288 land", plain_hold], "first": False,
                        "approves": "build", "run": run}, hold  # fmt: skip
        plain = factory.build_question(out, None, [])
        assert _answers(out["question"]) == _answers(plain) and _answers(plain)[0] == "yes"
        assert out["question"].endswith(plain), out["question"]
        measure = factory.holding.wait_text(wait)
        assert out["question"].startswith(
            f"008-reopen-drafts overlaps 288-open-one ({measure}), not yet closed, but not in the "
            "same code: the landing train absorbs that. Typed, `yes, build once 288 land` holds it "
            "instead: the hold sets 288 on its depends_on:; " + APPROVES.format(what="this run") + " "
        ), out["question"]
        assert out["preview"].startswith(f"Waits on: 288-open-one ({measure})\n"), out["preview"]

        seed_plain = factory.seed_question(_seed_start(1), None, [], None, "self", "local")
        question, hold = factory.holding.held_question(seed_plain, [wait], "NNN-keep-drafts", seed=True)
        assert _answers(question) == _answers(seed_plain) and _answers(question)[0] == "yes"
        assert hold["typed"] == [hold["answer"], hold["plain"]] and hold["first"] is False, hold

### Call 38

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_holding.py")
    t = p.read_text()
    reps = [
    ('''def _answers(question: str) -> list[str]:
        return question.rpartition(" (")[2].rstrip(")").split(" / ")
    ''',
    '''def _answers(question: str) -> list[str]:
        return question.rpartition(" (")[2].rstrip(")").split(" / ")


    def _upto(question: str) -> str:
        """A long question up to its answers: what `start`'s `details` holds (499 R1)."""
        return question.rpartition(" (")[0]
    '''),
    ('''    assert out["hold"]["on"] == ["288"] and out["question"].startswith("008-reopen-drafts waits")
        _close(root, "288-open-one")
        out = _waits(capsys, tree)
        assert out["waits_on"] == [] and out.get("hold") is None
        assert out["question"] == factory.build_question(out, None, [])''',
    '''    assert out["hold"]["on"] == ["288"] and out["details"].startswith("008-reopen-drafts waits")
        _close(root, "288-open-one")
        out = _waits(capsys, tree)
        assert out["waits_on"] == [] and out.get("hold") is None
        assert out["details"] == _upto(factory.build_question(out, None, []))'''),
    ('''    assert out["question"].startswith(
            "008-reopen-drafts waits on 288-open-one (depends_on), not yet closed: the hold sets 288 "
            "on its depends_on:; " + APPROVES.format(what="this run") + " Or run the factory on "
            "008-reopen-drafts: the builder plans and builds it"
        ), out["question"]
        assert OLD_HOLD not in out["question"]
        assert _answers(out["question"]) == [
            "yes, build once 288 land", "yes", "change the reviewers or rounds", "no"]  # fmt: skip
    ''',
    '''    assert out["details"].startswith(
            "008-reopen-drafts waits on 288-open-one (depends_on), not yet closed: the hold sets 288 "
            "on its depends_on:; " + APPROVES.format(what="this run") + " Or run the factory on "
            "008-reopen-drafts: the builder plans and builds it"
        ), out["details"]
        assert OLD_HOLD not in out["details"]
        assert _answers(out["question"]) == [
            "yes, build once 288 land", "yes", "show the details", "change the reviewers or rounds"]
        assert out["typed"] == ["no", "hold until 288 land, then ask me"], out["typed"]
    '''),
    ('''    assert out["spec"] and out["question"].startswith("008-reopen-drafts waits on 288"), out
        assert "Or write this spec and run the factory on 008-reopen-drafts" in out["question"]
        assert OLD_HOLD not in out["question"]
        assert _answers(out["question"]) == [
            "yes, build once 288 land",
            "yes",
            "revise a requirement",
            "change the reviewers or rounds",
        ]''',
    '''    assert out["spec"] and out["details"].startswith("008-reopen-drafts waits on 288"), out
        assert "Or write this spec and run the factory on 008-reopen-drafts" in out["details"]
        assert OLD_HOLD not in out["details"]
        assert _answers(out["question"]) == [
            "yes, build once 288 land",
            "yes",
            "show the details",
            "revise a requirement",
        ]
        assert out["typed"] == [
            "change the reviewers or rounds", "no", "hold until 288 land, then ask me"
        ]  # fmt: skip'''),
    ('''    assert out["question"].startswith("008-reopen-drafts waits on 288-open-one"), out["question"]
        _close(tmp_path / "host", "288-open-one")
        out = _waits(capsys, tree)
        assert out["released"] is None and out["hold"] is None, out
        assert out["question"] == factory.build_question(out, None, [])''',
    '''    assert out["details"].startswith("008-reopen-drafts waits on 288-open-one"), out["details"]
        _close(tmp_path / "host", "288-open-one")
        out = _waits(capsys, tree)
        assert out["released"] is None and out["hold"] is None, out
        assert out["details"] == _upto(factory.build_question(out, None, []))'''),
    ('''    plain = factory.build_question(out, None, [])
        assert _answers(out["question"]) == _answers(plain) and _answers(plain)[0] == "yes"
        measure = factory.holding.wait_text(wait)
        assert "same code: named_fn" in measure, measure
        approves = APPROVES.format(what="this run")
        assert out["question"].startswith(
            f"008-reopen-drafts overlaps 288-open-one ({measure}), not yet closed, in the same code "
            "as 288-open-one's named_fn: the landing train absorbs that. Typed, `yes, build once 288 "
            f"land` holds it instead: the hold sets 288 on its depends_on:; {approves} "
        ), out["question"]
        assert "not in the same code" not in out["question"], out["question"]''',
    '''    plain = factory.build_question(out, None, [])
        assert _answers(plain)[0] == "yes"
        assert _answers(out["question"]) == factory.dialog_answers(_answers(plain))[0]
        assert out["typed"][-2:] == [hold["answer"], hold["plain"]], "499 R5: the hold stays typed"
        measure = factory.holding.wait_text(wait)
        assert "same code: named_fn" in measure, measure
        approves = APPROVES.format(what="this run")
        assert out["details"].startswith(
            f"008-reopen-drafts overlaps 288-open-one ({measure}), not yet closed, in the same code "
            "as 288-open-one's named_fn: the landing train absorbs that. Typed, `yes, build once 288 "
            f"land` holds it instead: the hold sets 288 on its depends_on:; {approves} "
        ), out["details"]
        assert "not in the same code" not in out["details"], out["details"]
        assert "in the same code as 288-open-one's named_fn" in out["question"], "499 R4"'''),
    ('''    assert _answers(out["question"])[:2] == ["yes, build once 288 land", "yes"], out["question"]
        clause = out["question"].partition(" Or ")[0]''',
    '''    assert _answers(out["question"])[:2] == ["yes, build once 288 land", "yes"], out["question"]
        clause = out["details"].partition(" Or ")[0]'''),
    ('''    out = _waits(capsys, tree)
        assert out["hold"]["on"] == ["288"] and out["hold"]["first"] is True, out["hold"]
        clause = out["question"].partition(" Or ")[0]''',
    '''    out = _waits(capsys, tree)
        assert out["hold"]["on"] == ["288"] and out["hold"]["first"] is True, out["hold"]
        clause = out["details"].partition(" Or ")[0]'''),
    ('''    plain = factory.build_question(out, None, [])
        assert _answers(out["question"]) == _answers(plain) and _answers(plain)[0] == "yes"
        assert out["question"].endswith(plain), out["question"]
        measure = factory.holding.wait_text(wait)
        assert out["question"].startswith(''',
    '''    plain = factory.build_question(out, None, [])
        assert _answers(plain)[0] == "yes"
        assert _answers(out["question"]) == factory.dialog_answers(_answers(plain))[0]
        assert out["details"].endswith(_upto(plain)), out["details"]
        measure = factory.holding.wait_text(wait)
        assert out["details"].startswith('''),
    ('''        "instead: the hold sets 288 on its depends_on:; " + APPROVES.format(what="this run") + " "
        ), out["question"]''',
    '''        "instead: the hold sets 288 on its depends_on:; " + APPROVES.format(what="this run") + " "
        ), out["details"]'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t)
    EOF
    grep -n 'out\["question"\]' tests/test_holding.py
Exit: 0
Output:
    254:    assert _answers(out["question"]) == [
    268:    assert _answers(out["question"]) == [
    385:    assert out["question"] == factory.build_question(out, None, [])
    393:    assert out["question"] == factory.build_question(out, None, [])
    401:    assert out["question"] == factory.build_question(out, None, [])
    409:    assert out["question"] == factory.build_question(out, None, [])
    924:    assert _answers(out["question"]) == factory.dialog_answers(_answers(plain))[0]
    935:    assert "in the same code as 288-open-one's named_fn" in out["question"], "499 R4"
    963:    assert _answers(out["question"])[:2] == ["yes, build once 288 land", "yes"], out["question"]
    1000:    assert _answers(out["question"]) == factory.dialog_answers(_answers(plain))[0]

### Call 39

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_holding.py")
    t = p.read_text()
    a = '    assert out["question"] == factory.build_question(out, None, [])'
    b = '    assert out["details"] == _upto(factory.build_question(out, None, []))'
    assert t.count(a) == 4
    t = t.replace(a, b)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 1 tests/test_holding.py 2>&1 | grep -E "^(FAILED|E   |tests/test_holding.py:[0-9]+)|passed|failed" | head -30
Exit: 0
Output:
    83 passed in 25.78s

### Call 40

Command:
    sed -n 88,100p tests/test_patch_round.py; sed -n 1955,1980p tests/test_factory_agent.py; grep -n 'test_every_signal_has_a_kind' -A40 tests/test_autopilot.py | grep -n "question" 
Exit: 75
Output:
    499-short-approval-questions: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 41

Command:
    sed -n 88,100p tests/test_patch_round.py; sed -n 1955,1980p tests/test_factory_agent.py; grep -n 'test_every_signal_has_a_kind' -A40 tests/test_autopilot.py | grep -n "question"
Exit: 0
Output:
        root = _change(tmp_path, stage="build")
        _round(root, 1)
        code, plain = _run(capsys, factory.cmd_start, root, "008", "build")
        assert code == 0 and "reask" not in plain, plain
        folder, _ = _spent(root, "behaviour")
        (folder / "reviews" / "round-1" / "code.md").write_text(DISAGREEING, encoding="utf-8")
        with (folder / "runs" / "mended").open("a", encoding="utf-8", newline="\n") as f:
            f.write("code 1\n")
        code, out = _run(capsys, factory.cmd_start, root, "008", "build")
        assert code == 0 and out["reask"] == {"round": 1, "roles": ["behaviour", "code"]}, out
        for text in (out["question"], out["preview"]):
            assert "the behaviour reviewer" in text and "the code reviewer" in text, text
            assert "fresh" in text and "paid" in text, text
        assert out["question"].startswith(plain["question"].split(":")[0]), out["question"]


    def test_start_says_it_cannot_tell_the_shell_on_windows(tmp_path, capsys, monkeypatch) -> None:
        """330 R8: on Windows, `start --for build` warns, in one fixed line that also ends its
        preview, that it can't tell which shell a session gets; elsewhere neither says it, and the
        refusals are the same. `claude` is never run to find out."""

### Call 42

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_patch_round.py")
    t = p.read_text()
    reps = [
    ('''    assert out["question"].startswith(f"Patch {NAME} in patch round 1: the builder, resumed, ")
        assert out["question"].endswith("(yes / yes, <words> / no)"), out["question"]''',
    '''    assert out["details"].startswith(f"Patch {NAME} in patch round 1: the builder, resumed, ")
        assert out["question"].endswith("(yes / yes, <words> / show the details / no)"), out
        assert "patch round 1" in out["question"] and "the answers D1" in out["question"], "499 R4"'''),
    ('''    assert out["patch"]["words_required"] and out["question"].endswith("(yes, <words> / no)")''',
    '''    assert out["patch"]["words_required"]
        assert out["question"].endswith("(yes, <words> / show the details / no)"), out["question"]'''),
    ('''in out["question"]''', '''in out["details"]'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t)
    p = Path("tests/test_factory_agent.py")
    t = p.read_text()
    a = '''    for text in (out["question"], out["preview"]):
            assert "the behaviour reviewer" in text and "the code reviewer" in text, text
            assert "fresh" in text and "paid" in text, text
        assert out["question"].startswith(plain["question"].split(":")[0]), out["question"]'''
    b = '''    for text in (out["question"], out["details"], out["preview"]):
            assert "the behaviour reviewer" in text and "the code reviewer" in text, text
            assert "fresh" in text and "paid" in text, text
        assert out["details"].startswith(plain["details"].split(":")[0]), out["details"]'''
    assert t.count(a) == 1
    p.write_text(t.replace(a, b))
    EOF
    uv run --group dev pytest -q -n 1 tests/test_patch_round.py tests/test_factory_agent.py::test_start_names_a_reask_in_its_question tests/test_autopilot.py::test_every_signal_has_a_kind 2>&1 | grep -E "^(FAILED|E   |tests/[a-z_]+.py:[0-9]+)|passed|failed" | head -30
Exit: 75
Output:
    499-short-approval-questions: the machine's slots stayed short for 302.4s, so the command didn't run

### Call 43

Command:
    git diff --stat -- tests/test_patch_round.py tests/test_factory_agent.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 44

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_patch_round.py")
    t = p.read_text()
    reps = [
    ('''in out["question"]''', '''in out["details"]'''),
    ('''    assert out["question"].startswith(f"Patch {NAME} in patch round 1: the builder, resumed, ")
        assert out["question"].endswith("(yes / yes, <words> / no)"), out["question"]''',
    '''    assert out["details"].startswith(f"Patch {NAME} in patch round 1: the builder, resumed, ")
        assert out["question"].endswith("(yes / yes, <words> / show the details / no)"), out
        assert "patch round 1" in out["question"] and "the answers D1" in out["question"], "499 R4"'''),
    ('''    assert out["patch"]["words_required"] and out["question"].endswith("(yes, <words> / no)")''',
    '''    assert out["patch"]["words_required"]
        assert out["question"].endswith("(yes, <words> / show the details / no)"), out["question"]'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t)
    p = Path("tests/test_factory_agent.py")
    t = p.read_text()
    a = '''    for text in (out["question"], out["preview"]):
            assert "the behaviour reviewer" in text and "the code reviewer" in text, text
            assert "fresh" in text and "paid" in text, text
        assert out["question"].startswith(plain["question"].split(":")[0]), out["question"]'''
    b = '''    for text in (out["question"], out["details"], out["preview"]):
            assert "the behaviour reviewer" in text and "the code reviewer" in text, text
            assert "fresh" in text and "paid" in text, text
        assert out["details"].startswith(plain["details"].split(":")[0]), out["details"]'''
    assert t.count(a) == 1
    p.write_text(t.replace(a, b))
    EOF
    git diff --stat -- tests/test_patch_round.py tests/test_factory_agent.py
Exit: 0
Output:
     tests/test_factory_agent.py |  4 ++--
     tests/test_patch_round.py   | 10 ++++++----
     2 files changed, 8 insertions(+), 6 deletions(-)

### Call 45

Command:
    uv run --group dev pytest -q -n 1 tests/test_patch_round.py tests/test_factory_agent.py::test_start_names_a_reask_in_its_question tests/test_autopilot.py::test_every_signal_has_a_kind 2>&1 | grep -E "^(FAILED|E   |tests/[a-z_]+.py:[0-9]+)|passed|failed" | head -30
Exit: 0
Output:
            cases = {"failed": [{"case": "c1", "graders": []}], "skipped": "over budget"}
                     "checks": [{"name": "c", "command": "x", "passed": False}],
    tests/test_autopilot.py:335:
    tests/factory_helpers.py:133: in _run
    E       KeyError: 'cap_usd'
    FAILED tests/test_autopilot.py::test_every_signal_has_a_kind - KeyError: 'cap...
    1 failed, 14 passed in 9.38s

### Call 46

Command:
    grep -n '"question"\]\|question\b.*==' tests/test_land.py | head -50
Exit: 0
Output:
    1555:        assert "not gated, since main names no [commands] check" in batch["question"]
    1556:        assert "gated once at the tip" not in batch["question"]
    3393:    assert "its failed or skipped skills' cases approved as shown" in batch["question"]
    3977:    assert "its undone notes carried, filed as nits or dropped as shown" in batch["question"]
    4071:    assert "filed as bugs" in batch["question"]
    4134:    assert "its agents' nits filed as shown" in batch["question"]
    4401:    question = batch["question"]
    5015:    question = batch["question"]
    6187:    assert "(at most $2, not counting an unread scope's unknown cap)" in batch["question"]
    6922:    assert "its host probe's refusals approved as shown" in out["question"]
    7097:    assert "deploy" not in unset["question"] and "Deploy" not in unset["shown"]
    7111:    assert clause in out["question"], out["question"]
    7112:    assert out["question"].replace(f", {clause}", "") == unset["question"]
    7187:    assert SETS_CLAUSE in out["question"], out["question"]
    7212:    assert SETS_CLAUSE not in out["question"]
    7233:    assert SETS_CLAUSE not in out["question"] and "What a close runs" not in out["shown"]
    7292:        assert (out["question"], out["shown"], out["batch"]) == (
    7293:            plain["question"],
    7312:    assert "stopping at the first deploy that stops" + clause in out["question"], out["question"]
    7313:    assert out["question"].replace(clause, "") == plain["question"]

### Call 47

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import re
    p = Path("tests/test_land.py")
    t = p.read_text()
    n = len(re.findall(r'\b(batch|out|unset|plain)\["question"\]', t))
    t = re.sub(r'\b(batch|out|unset|plain)\["question"\]', r'\1["details"]', t)
    print(n)
    p.write_text(t)
    EOF
    sed -n 4395,4410p tests/test_land.py; sed -n 5010,5025p tests/test_land.py
Exit: 0
Output:
        # The person's yes; then the train, as the skill's Step 3 runs it: the checks first, each
        # change committed, stacked (each numbered locally conflicts on `.sdlc/last-id` alone, which
        # settles itself), reviewed as stacked, and closed in order.
        readings = drive_train(factory, root, capsys, [checked, deployed], "person", strict=True)
        assert readings[0]["next"] == "commit" and readings[0]["before"] == ["accept"], readings[0]
        root = _repo(tmp_path)
        tree = _ready(root, "stale", "stale's one")
        _behind_by(root, 25)
        code, batch = _run(capsys, L.cmd_land_check, root, [])
        assert code == 0 and batch["batch"][0]["behind"] is True, batch
        question = batch["details"]
        assert "its far-behind changes brought up to date on main before its first stack" in question
        code, out = _run(capsys, L.cmd_train, root, begin=["001"], by="person")
        assert code == 0 and out["state"] == "begun" and out["left_out"] == [], out
        assert list(out["brought_up"]) == [tree.name], out
        assert _git(tree, "merge-base", "HEAD", "main") == _git(root, "rev-parse", "main")
        carried = (tree / "README.md").read_text(encoding="utf-8")
        assert carried == "stale's one\ntwo\nthree, said main\n", "its work carried onto main's"
        code, out = _run(capsys, L.cmd_train, root)
        assert (out["next"], out["change"], out["ejected"]) == ("commit", tree.name, []), out

### Call 48

Command:
    uv run --group dev pytest -q -n 1 tests/test_land.py 2>&1 | grep -E "^(FAILED|E   |tests/test_land.py:[0-9]+)|passed|failed" | head -40
Exit: 0
Output:
    E       AssertionError: assert ['auto', 'bat... 'limit', ...] == ['auto', 'bat...r_limit', ...]
    E
    E         At index 3 diff: 'details' != 'excluded'
    E         Left contains 2 more items, first extra item: 'typed'
    E         Use -v to get more diff
    tests/test_land.py:6873: AssertionError
    FAILED tests/test_land.py::test_an_unset_probe_runs_nothing_and_land_check_reads_as_before
    1 failed, 294 passed in 199.39s (0:03:19)

### Call 49

Command:
    sed -n 6860,6880p tests/test_land.py
Exit: 0
Output:
        kind; a probe that passes leaves its output exactly as it was unset."""
        root = _repo(tmp_path)
        _ready(root, "plain", "plain's one")
        _probe_main(root, "[land]\nbatch = 5\n")

        def never(*a, **k):
            raise AssertionError("no probe runs with the key unset")

        with monkeypatch.context() as m:
            m.setattr(factory.landing, "run_probe", never)
            _, unset = _run(capsys, factory.landing.cmd_land_check, root, [])
        entry = unset["batch"][0]
        assert "probe" not in entry and "probe" not in entry["signal_kinds"], entry
        assert sorted(unset) == ["auto", "batch", "clear", "excluded", "limit", "over_limit",
                                 "question", "shown", "warnings"]  # fmt: skip
        monkeypatch.setenv("PROBE_LOG", str(tmp_path / "probe.log"))
        _probe_main(root, f"[land]\nbatch = 5\nprobe = '{SPLIT_PROBE}'\n")
        _, passed = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert (tmp_path / "probe.log").is_file(), "the probe ran"
        assert passed == unset

### Call 50

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    t = p.read_text()
    a = '''    assert sorted(unset) == ["auto", "batch", "clear", "excluded", "limit", "over_limit",
                                 "question", "shown", "warnings"]  # fmt: skip'''
    b = '''    assert sorted(unset) == ["auto", "batch", "clear", "details", "excluded", "limit",
                                 "over_limit", "question", "shown", "typed", "warnings"]  # fmt: skip'''
    assert t.count(a) == 1
    p.write_text(t.replace(a, b))
    EOF
    git diff tests/test_land.py | grep '^[-+]' | grep -v '"details"\]' | head; uv run --group dev pytest -q -n 1 tests/test_land.py::test_an_unset_probe_runs_nothing_and_land_check_reads_as_before tests/test_land.py::test_the_land_skill_passes_a_changed_impact_by_value 2>&1 | tail -2
Exit: 0
Output:
    --- a/tests/test_land.py
    +++ b/tests/test_land.py
    -    assert "(at most $10)" in batch["question"], "two changes with cases, $5 each"
    -    assert "its assumed decisions confirmed as shown" in batch["question"], batch["question"]
    -    assert "its approver's notes seen as shown" in batch["question"], batch["question"]
    -    assert clauses in batch["question"], batch["question"]
    -    assert "its looks filed as shown" in batch["question"], batch["question"]
    -    assert "Acceptance checks" not in batch["shown"] and "acceptance" not in batch["question"]
    -    assert code == 0 and batch["question"], batch
    -        assert "gated once at the tip" in batch["question"], batch["question"]
    ..                                                                       [100%]
    2 passed in 1.88s

### Call 51

Command:
    sed -n 1,60p tests/test_factory_depth.py | grep -n "import\|^from\|^def \|^[A-Z_]* =" ; grep -n "^def _on_main\|^def _on_base\|^def _escalated\|^def _tier1_run\|^def _upgraded\|^def _commit_on_main\|^def _preview\|^def _change\|^def _run\b\|^def _run(" tests/test_factory_depth.py tests/factory_helpers.py
Exit: 0
Output:
    12:from __future__ import annotations
    14:import json
    15:from pathlib import Path
    17:import pytest
    18:from factory_helpers import (
    46:def test_with_no_sensitive_list_every_run_is_full(tmp_path, capsys) -> None:
    54:def test_a_diff_touching_no_sensitive_path_runs_light(tmp_path, capsys) -> None:
    tests/test_factory_depth.py:147:def _on_base(root: Path, factory_toml: str) -> None:
    tests/test_factory_depth.py:532:def _preview(root: Path, capsys, purpose: str = "build") -> dict:
    tests/factory_helpers.py:104:def _change(
    tests/factory_helpers.py:132:def _run(capsys, fn, *args) -> tuple[int, dict]:
    tests/factory_helpers.py:283:def _on_main(root: Path, factory_toml: str) -> None:
    tests/factory_helpers.py:340:def _escalated(root: Path, rounds: int = 3, decision: str = RECONSIDERED) -> Path:
    tests/factory_helpers.py:360:def _commit_on_main(root: Path, name: str, text: str) -> None:
    tests/factory_helpers.py:389:def _tier1_run(
    tests/factory_helpers.py:404:def _upgraded(root: Path, folder: Path, n: int = 2) -> None:

### Call 52

Command:
    sed -n 18,45p tests/test_factory_depth.py; sed -n 100,140p tests/factory_helpers.py; sed -n 280,300p tests/factory_helpers.py; sed -n 355,420p tests/factory_helpers.py
Exit: 0
Output:
        return root, folder


    def _upgraded(root: Path, folder: Path, n: int = 2) -> None:
        """What `factory.py upgrade` leaves, written by hand for the tests that don't run `sdlc.py`."""
        (folder / "build" / f"round-{n}.upgraded.md").write_text("UPGRADED: D1\n", encoding="utf-8")
        intent = folder / "intent.md"
        text = intent.read_text(encoding="utf-8").replace("tier: 1", "tier: 2")
        intent.write_text(text.replace("stage: build", "stage: plan"), encoding="utf-8")
        spec = (ROOT / "templates" / "spec.md").read_text(encoding="utf-8")
        (folder / "spec.md").write_text(spec, encoding="utf-8")
        plan = (ROOT / "templates" / "plan.md").read_text(encoding="utf-8")
        (folder / "plan.md").write_text(plan, encoding="utf-8")


    # The readings each platform gives, and what each says (237 R6): True for pressure, False for
    # none, None for no reading. `tests/test_factory_gate.py` reads the factory's from it,
    # `tests/test_hand_gate.py` holds sdlc's copy to it.
    PSI = "some avg10={} avg60=0.00 avg300=0.00 total=1\nfull avg10=0.00 avg60=0.00 total=0\n"
    MEMINFO = "MemTotal:       {} kB\nMemFree:          1000 kB\nMemAvailable:   {} kB\n"

### Call 53

Command:
    sed -n 210,225p tests/test_holding.py; grep -n "^def _entry" -A25 tests/test_land.py; grep -n "def test_metrics.*first_approval\|first_approval\|def _dialog\|AskUserQuestion" tests/test_metrics.py | head -20
Exit: 0
Output:
    1371-    assert "as often as main moves while landing, up to 5 times" in moving, "the base's land.moves"
    1372-    check = {"name": "x", "command": "true"}
    1373-    cases = {"scope": ["ship-basic"], "cap_usd": 5}
    1374-    full = factory.landing.land_question(
    311:        asst(3, "m1", [tool("AskUserQuestion", "q1")]),
    552:        asst(1, "m1", [tool("AskUserQuestion", "q1")]), chose(2, "q1", "revise a requirement"),
    553:        asst(3, "m2", [tool("AskUserQuestion", "q2")]), chose(4, "q2", "yes"),  # the WAIT
    554:        asst(5, "m3", [tool("AskUserQuestion", "q3")]), chose(6, "q3", "option b"),  # a decision
    574:    """An `AskUserQuestion` call asking `question`, from the supervisor's session on `main`."""
    575:    call = tool("AskUserQuestion", ident, questions=[{"question": question}])
    641:        asst(1, "m1", [tool("AskUserQuestion", "q1")]), chose(2, "q1", "O3 (Few stops)"),
    642:        asst(3, "m2", [tool("AskUserQuestion", "q2")]), chose(4, "q2", "yes"),  # the WAIT
    662:        asst(1, "m1", [tool("AskUserQuestion", "q1")]),
    671:        asst(1, "m1", [tool("AskUserQuestion", "q1")]), chose(2, "q1", None),  # dismissed
    672:        asst(3, "m2", [tool("AskUserQuestion", "q2")]), chose(4, "q2", "yes", error=True),
    686:        asst(1, "m1", [tool("AskUserQuestion", "q1")]),
    699:        asst(1, "m1", [tool("AskUserQuestion", "q1")]), chose(2, "q1", "revise a requirement"),
    700:        asst(3, "m2", [tool("AskUserQuestion", "q2")]), chose(4, "q2", "yes"),
    711:        asst(111, "m1", [tool("AskUserQuestion", "q1")], branch="main"),
    783:        asst(5, "m3", [tool("AskUserQuestion", "q1", questions=[])]),

### Call 54

Command:
    sed -n 520,570p tests/test_metrics.py; sed -n 690,710p tests/test_metrics.py
Exit: 0
Output:
        assert design["away"] == 40 * 60
        assert design["agent"] == pytest.approx(2 * 60)
        assert design["gate"] == 1


    def test_a_revise_chosen_in_a_dialog_counts_as_rework(tmp_path) -> None:
        events = _events(tmp_path, [
            cmd(0, "sdlc:spec"),
            asst(1, "m1", [tool("AskUserQuestion", "q1")]), chose(2, "q1", "revise a requirement"),
            asst(3, "m2", [tool("AskUserQuestion", "q2")]), chose(4, "q2", "yes"),
            turn(5, 5),
        ])  # fmt: skip
        s = _summary(events)
        assert s["stages"]["design"]["gate"] == 1 and s["stages"]["design"]["question"] == 1
        assert metrics.rework(events, s, None, None, 2)["revise"] == 1


    def test_close_approved_in_a_dialog_ends_its_window_at_what_is_typed_next(tmp_path) -> None:
        events = _events(tmp_path, [
            cmd(110, "sdlc:close", "12", "main"),

### Call 55

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_metrics.py -k show_the_details 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | head
Exit: 0
Output:
    2 passed, 269 deselected in 20.41s

### Call 56

Command:
    sed -n 650,680p tests/test_factory_seed.py; grep -n "^SEED_SHOWN\|SEED_SHOWN =" plugins/factory/scripts/factory.py
Exit: 75
Output:
    499-short-approval-questions: the machine's slots stayed short for 302.7s, so the command didn't run

### Call 57

Command:
    sed -n 650,680p tests/test_factory_seed.py; grep -n "^SEED_SHOWN\|SEED_SHOWN =" plugins/factory/scripts/factory.py
Exit: 0
Output:
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert code == 1 and "--task spec" in out["refusals"][0], "a Tier 2 needs its spec draft"
        assert not (folder / "shown").exists()
        (folder / "runs" / "spec-draft.md").write_text(DRAFTED_SPEC, encoding="utf-8", newline="\n")
        git, files = _git_state(root), _tree(root)
        code, out = _run(capsys, factory.cmd_seed_start, root, IDEA, "build")
        assert code == 0 and out["refusals"] == [], out
        after = _tree(root)
        assert {k for k in after if files.get(k) != after[k]} == {f"{SEEDS}/{IDEA}/shown"}
        assert set(files) <= set(after) and _git_state(root) == git
        shown = json.loads((folder / "shown").read_text(encoding="utf-8"))
        sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()  # noqa: E731
        assert shown == {
            "intent": sha(folder / "intent.md"),
            "spec": sha(folder / "runs" / "spec-draft.md"),
            "ids": [IDEA],
            "setup": None,
            "hold_only": False,
            "notes": None,
        }

### Call 58

Command:
    grep -n "^metrics\|^factory =\|^def _load\|metrics" tests/factory_helpers.py | head -5; uv run --group dev pytest -q -n 1 tests/test_short_questions.py 2>&1 | grep -E "^(FAILED|E   )|passed|failed|rror" | head -40
Exit: 0
Output:
    21:def _load(name: str, path: Path):
    28:factory = _load("factory_under_test", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    ImportError while importing test module '<path-to-clone>/.claude/worktrees/499-short-approval-questions/tests/test_short_questions.py'.
    E   ImportError: cannot import name 'metrics' from 'factory_helpers' (<path-to-clone>/.claude/worktrees/499-short-approval-questions/tests/factory_helpers.py)
    ERROR tests/test_short_questions.py - ImportError while importing test module...
    1 error in 31.23s

### Call 59

Command:
    sed -n 1,30p tests/test_metrics.py | grep -n "metrics\|import\|ROOT"
Exit: 0
Output:
    8:from __future__ import annotations
    10:import hashlib
    11:import importlib.util
    12:import json
    13:import re
    14:import subprocess
    15:from datetime import UTC, datetime, timedelta
    16:from pathlib import Path
    18:import pytest
    20:ROOT = Path(__file__).resolve().parents[1]
    21:_spec = importlib.util.spec_from_file_location("sdlc_metrics_test", ROOT / "scripts" / "metrics.py")
    22:metrics = importlib.util.module_from_spec(_spec)
    23:_spec.loader.exec_module(metrics)

### Call 60

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_short_questions.py")
    t = p.read_text()
    t = t.replace('''from factory_helpers import (
        NAME,
        _change,
        _escalated,
        _on_main,
        _run,
        _tier1_run,
        _upgraded,
        factory,
        metrics,
    )
    ''', '''from factory_helpers import (
        NAME,
        ROOT,
        _change,
        _escalated,
        _load,
        _on_main,
        _run,
        _tier1_run,
        _upgraded,
        factory,
    )

    metrics = _load("short_questions_metrics", ROOT / "scripts" / "metrics.py")
    ''')
    p.write_text(t)
    EOF
    grep -n "^ROOT" tests/factory_helpers.py; uv run --group dev pytest -q -n 1 tests/test_short_questions.py 2>&1 | grep -E "^(FAILED|E   )|passed|failed|rror" | head -40
Exit: 0
Output:
    18:ROOT = Path(__file__).resolve().parents[1]
    E       AssertionError: Yes lands 2 changes in this order, 497-a, 498-b: each committed, stacked on main, gated once at the tip, and closed in order.
    E         ⚠ 497-a: unreviewed: 2 paths; the approver escalated.
    E         ⚠ A paid run: the skills' cases run, at most $8.
    E         Approve, on the full terms show the details prints? (yes / yes, with a change / show the details / leave one out)
    E       assert ('at most $8' in 'Yes lands 2 changes in this order, 497-a, 498-b: each committed, stacked on main, gated once at the tip, and closed i...$8.\nApprove, on the full terms show the details prints? (yes / yes, with a change / sh
    E
    E         '498-b:' is contained here:
    E           Yes lands 2 changes in this order, 497-a, 498-b: each committed, stacked on main, gated once at the tip, and closed in order.
    E         ?                                           ++++++
    E           ⚠ 497-a: unreviewed: 2 paths; the approver escalated.
    E           ⚠ A paid run: the skills' cases run, at most $8.
    E           Approve, on the full terms show the details prints? (yes / yes, with a change / show the details / leave one out))
    tests/test_short_questions.py:320: AssertionError
    FAILED tests/test_short_questions.py::test_a_landings_signals_and_cases_are_in_the_short_form
    1 failed, 88 passed in 1.96s

### Call 61

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_short_questions.py")
    t = p.read_text()
    a = '''assert "at most $8" in question and "498-b:" not in question, question'''
    assert t.count(a) == 1
    p.write_text(t.replace(a, '''assert "at most $8" in question and "⚠ 498-b" not in question, question'''))
    EOF
    uv run --group dev pytest -q -n 1 tests/test_short_questions.py 2>&1 | tail -1
Exit: 0
Output:
    89 passed in 1.77s

### Call 62

Command:
    cd <path-to-clone>/.claude/worktrees/499-short-approval-questions/tests && uv run --group dev python -c "
    import test_short_questions as t
    for f in ['plain','held, hold first','held, overlaps only','seed, Tier 2','landing']:
        print('==', f); print(t.FORMS[f]()['question'])
    "
Exit: 0
Output:
    ⚠ `yes, build once 288 land` sets depends_on: and starts this run once they all close, with no second question.
    ⚠ Overlaps 289-open-two (edits src/run_state.py: src/run_state.py +3 -1 of 90 lines, same code: read), in the same code as 289-open-two's read: the landing train absorbs it.
    Also, typed: `hold until 288 land, then ask me`.
    Approve, on the full terms show the details prints? (yes, build once 288 land / yes / show the details / change the reviewers or rounds)
    == held, overlaps only
    Yes builds 008-reopen-drafts in the factory: the builder plans and builds it, reviewers check it, and it is left uncommitted for you to land.
    ⚠ No gate configured: nothing checks a build before its reviewers read it.
    ⚠ Overlaps 289-open-two (edits src/run_state.py: src/run_state.py +3 -1 of 90 lines, same code: read), in the same code as 289-open-two's read: the landing train absorbs it.
    ⚠ Overlaps 290-open-three (edits src/evidence.py: src/evidence.py +3 -1 of 90 lines, mentioned only), not in the same code: the landing train absorbs it.
    Also, typed: `yes, build once 289 and 290 land`, `hold until 289 and 290 land, then ask me`.
    Approve, on the full terms show the details prints? (yes / show the details / change the reviewers or rounds / no)
    == seed, Tier 2
    Yes opens 2026-12-20-36 as Tier 2 change NNN-keep-drafts in a new worktree and branch off main, writes this spec and builds it.
    ⚠ No gate configured: nothing checks a build before its reviewers read it.
    Also, typed: `change the tier`.
    Approve, on the full terms show the details prints? (yes / show the details / edit the intent / revise a requirement)
    == landing
    Yes lands 2 changes in this order, 497-a, 498-b: each committed, stacked on main, gated once at the tip, and closed in order.
    ⚠ 498-b: the approver escalated.
    Approve, on the full terms show the details prints? (yes / yes, with a change / show the details / leave one out)

### Call 63

Command:
    cd <path-to-clone>/.claude/worktrees/499-short-approval-questions && grep -rn "text before its parentheses\|Tier 1 seed's ends\|change the reviewers or rounds / no)\|edit the intent / revise a requirement / change the tier)\|leave one out / no)\`" tests/ | grep -v "^tests/test_short" | head -20; grep -rn "text before its parentheses" plugins/factory/skills skills | head
Exit: 0
Output:
    tests/test_factory_depth.py:596:    assert out["question"].endswith("(yes / show the details / change the reviewers or rounds / no)")
    tests/test_factory_seed.py:565:        f"{clauses} (yes / edit the intent / revise a requirement / change the tier)"
    plugins/factory/skills/review/SKILL.md:50:Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    plugins/factory/skills/spec/SKILL.md:111:Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    plugins/factory/skills/decide/SKILL.md:132:Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    plugins/factory/skills/land/SKILL.md:186:Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    skills/close/SKILL.md:129:Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    plugins/factory/skills/eval/SKILL.md:57:Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    plugins/factory/skills/autopilot/SKILL.md:131:Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    plugins/factory/skills/build/SKILL.md:627:Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    skills/setup/SKILL.md:81:Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    skills/update/SKILL.md:55:Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them

### Call 64

Command:
    grep -n "def test_every_wait_asks_in_a_dialog" -A45 tests/test_skills.py
Exit: 0
Output:
    291-    "sdlc:bug": ["the entry exactly as it will be appended", "retirement", "the body as rendered"],
    292-    "sdlc:triage": ["entries", "`Issue:`", "`closes:`", "needs-info question"],
    293-    "sdlc:intent": ["frontmatter", "`## Problem`", "`## Outcome`"],
    294-    "sdlc:spec": ["`## Requirements`"],
    295-    "sdlc:close": ["the commit", "`deletes`", "`push.unpushed.ahead`", "`cleanup`"],
    296-    "sdlc:drop": ["`## Dropped`", "paths"],
    297-    "sdlc:setup": ["path", "diff"],
    298-    "sdlc:release": ["notes", "files", "tag"],
    299-    "sdlc:publish": ["`unpushed.ahead`", "tag", "command"],
    300-    "sdlc:retro": ["status changes", "seed's heading line"],
    301-    "sdlc:uninstall": ["`remove`", "`edit`"],
    302-    "sdlc:update": ["`claude plugin`", "numbered", "`cwd`"],
    303-    "sdlc:ship": [
    304-        "the commit message exactly as it will be committed",
    305-        "`preflight <NNN> --preview`",
    306-    ],
    307-    "sdlc-factory:spec": ["`agent`'s `preview`"],
    308-    "sdlc-factory:build": ["`agent`'s `preview`", "`start`'s `preview`"],
    309-    "sdlc-factory:eval": ["bugs", "reviewers"],
    310-    "sdlc-factory:review": ["paths", "`why`"],

### Call 65

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/build/SKILL.md")
    t = p.read_text()
    reps = [
    ('''Ask `start`'s `question` literally, as printed; never word your own. The script words it in the
    form this run takes (a spec draft, none, a `restart`, `upgraded`, a `patch` round), so what the
    yes approves is what the run does. Its fullest form without a spec draft, each clause there only when the base
    branch's config names what it says (a `[commands] check`, `[review] sensitive` paths, a `[ui]`
    with `serve`, `shoot` and `paths`):
    ''',
    '''Ask `start`'s `question` literally, as printed; never word your own. The script words it in the
    form this run takes (a spec draft, none, a `restart`, `upgraded`, a `patch` round), so what the
    yes approves is what the run does. It is the short form: one line saying what the yes does, a `⚠ `
    line for each fact on this run that needs the person's eye (no gate, a role on Fable, a reask's
    paid run, a restart's Fable offer, each wait and overlap, a nit taken in beyond the group, the
    setup command a seed's yes runs), an `Also, typed:` line naming the answers in `typed`, then the
    ask and the dialog's answers:

    > `Yes builds NNN-<slug> in the factory: the builder plans and builds it, reviewers check it, and
    > it is left uncommitted for you to land.`
    > `⚠ No gate configured: nothing checks a build before its reviewers read it.`
    > `Approve, on the full terms show the details prints? (yes / show the details / change the
    > reviewers or rounds / no)`

    `start`'s `details` are the full terms the yes approves, whether or not the person opens them:
    the long question, worded by the script as before, up to its answers. Its fullest form without a
    spec draft, each clause there only when the base branch's config names what it says (a
    `[commands] check`, `[review] sensitive` paths, a `[ui]` with `serve`, `shoot` and `paths`):
    '''),
    ('''> read-only list, at most <max_runs> agent runs, agents in <mode>, all left uncommitted at stage:
    > test? (yes / change the reviewers or rounds / no)`''',
    '''> read-only list, at most <max_runs> agent runs, agents in <mode>, all left uncommitted at stage:
    > test?`'''),
    ('''from, the GitHub issue a yes opens with `ids_from: github`, the worktree and the repo's
    `worktree_setup` command that runs on it, and a Tier 2's spec, then asks the same run:''',
    '''from, the GitHub issue a yes opens with `ids_from: github`, the worktree and the repo's
    `worktree_setup` command that runs on it, and a Tier 2's spec, then names the same run; its
    details:'''),
    ('''> builds it, <the run, as above> (yes / edit the intent / revise a requirement / change the tier)`

    A Tier 1 seed's ends `(yes / edit the intent / change the tier / no)`; a Tier 2's leaves its no to
    a dismissed dialog or a typed no. Its answers are *The seed's answers*, above.''',
    '''> builds it, <the run, as above>`

    A Tier 1 seed's dialog is `(yes / show the details / edit the intent / change the tier)`, its
    `no` typed; a Tier 2's `(yes / show the details / edit the intent / revise a requirement)`, its
    `change the tier` typed, and its no a dismissed dialog or a typed no. Its answers are *The seed's
    answers*, above.

    **`show the details`**, chosen or typed (in Other or in the text fallback), prints `start`'s
    `details` whole, exactly as printed, then asks the same dialog again from the same `start`
    output, never running `start` again. It writes nothing and approves nothing. An answer in `typed`
    (the answers past the dialog's four, a hold's typed answers among them), typed, is taken as that
    answer.'''),
    ('''Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    an option in that order, labelled as written, `header` the skill's name, and `agent`'s `preview`''',
    '''Ask it with `AskUserQuestion`: the text before its last line's parentheses as the question, each
    answer in them an option in that order, labelled as written, `header` the skill's name, and
    `agent`'s `preview`'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t)
    EOF
    grep -n "Ask it with" plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    649:Ask it with `AskUserQuestion`: the text before its last line's parentheses as the question, each

### Call 66

Command:
    sed -n 505,520p plugins/factory/skills/build/SKILL.md; grep -n "(yes /\|(yes, " plugins/factory/skills/build/SKILL.md | head -20
Exit: 0
Output:
    fable` on it is refused: its builder is resumed.

    Show the change's title, then each answer, kept line and carried fix as `start`'s `preview` words
    it, then ask Step 2's question, `start`'s `question` as printed, in its patch form:

    > `Patch NNN-<slug> in patch round <k>: the builder, resumed, builds the answers D4, D6, the base
    > branch's round check (<command>) gates it (up to 2 fixes), reviewed only past <lines> lines or on
    > a sensitive path, the decision and the stage stand, all left uncommitted?
    > (yes / yes, <words> / no)`

    With `words_required` its answers are `(yes, <words> / no)`: a plain yes builds nothing. After a
    yes with words, write them at the end of `decisions.md` (`Write` it with a `# Decisions` heading
    first when it doesn't exist) as `- [x] R<n> (person, patch): <their words, as they gave them>`,
    `<n>` one past the highest `R` there, and pass `--words R<n>`; without words, leave it out. The
    words never go on the command line, only their id. Then open the round (skip this on `running`):
    514:> (yes / yes, <words> / no)`
    516:With `words_required` its answers are `(yes, <words> / no)`: a plain yes builds nothing. After a
    577:> `Approve, on the full terms show the details prints? (yes / show the details / change the
    607:A Tier 1 seed's dialog is `(yes / show the details / edit the intent / change the tier)`, its
    608:`no` typed; a Tier 2's `(yes / show the details / edit the intent / revise a requirement)`, its

### Call 67

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/build/SKILL.md")
    t = p.read_text()
    a = '''it, then ask Step 2's question, `start`'s `question` as printed, in its patch form:

    > `Patch NNN-<slug> in patch round <k>: the builder, resumed, builds the answers D4, D6, the base
    > branch's round check (<command>) gates it (up to 2 fixes), reviewed only past <lines> lines or on
    > a sensitive path, the decision and the stage stand, all left uncommitted?
    > (yes / yes, <words> / no)`

    With `words_required` its answers are `(yes, <words> / no)`: a plain yes builds nothing.'''
    b = '''it, then ask Step 2's question, `start`'s `question` as printed, in its patch form:

    > `Yes opens patch round <k> on NNN-<slug>: the builder, resumed, builds the answers D4, D6, left
    > uncommitted with the decision and stage as they stand.`
    > `Approve, on the full terms show the details prints? (yes / yes, <words> / show the details /
    > no)`

    Its details:

    > `Patch NNN-<slug> in patch round <k>: the builder, resumed, builds the answers D4, D6, the base
    > branch's round check (<command>) gates it (up to 2 fixes), reviewed only past <lines> lines or on
    > a sensitive path, the decision and the stage stand, all left uncommitted?`

    With `words_required` its answers are `(yes, <words> / show the details / no)`: a plain yes builds
    nothing.'''
    assert t.count(a) == 1
    p.write_text(t.replace(a, b))
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 68

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/land/SKILL.md")
    t = p.read_text()
    a = '''Only when the batch isn't clear. Ask `land-check`'s `question` literally, as printed; never word
    your own. Its fullest form, each clause there only when some change in the batch has what it
    names:

    > `Land <n> changes'''
    b = '''Only when the batch isn't clear. Ask `land-check`'s `question` literally, as printed; never word
    your own. It is the short form: one line saying what the yes does, a `⚠ ` line for each fact on
    this batch that needs the person's eye (each change's signals, led by its name, `not gated` and
    why, the skills' cases' total ceiling), an `Also, typed:` line naming the answers in `typed`, then
    the ask and the dialog's answers:

    > `Yes lands <n> changes in this order, <NNN-slug, NNN-slug>: each committed, stacked on <base>, gated once at the tip, and closed in order.`
    > `⚠ <NNN-slug>: <signal>; <signal>.`
    > `Approve, on the full terms show the details prints? (yes / yes, with a change / show the details / leave one out)`

    `no` is typed, or a dismissed dialog. `land-check`'s `details` are the full terms the yes
    approves, whether or not the person opens them: the long question, worded by the script as
    before, up to its answers. Their fullest form, each clause there only when some change in the
    batch has what it names:

    > `Land <n> changes'''
    assert t.count(a) == 1
    t = t.replace(a, b)
    a = '''and closed in order, pushed as git.push says? (yes / yes, with a change / leave one out / no)`

    `<moves>` is `config`'s `land.moves`.

    Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
    an option in that order,'''
    b = '''and closed in order, pushed as git.push says?`

    `<moves>` is `config`'s `land.moves`.

    **`show the details`**, chosen or typed (in Other or in the text fallback), prints `land-check`'s
    `details` whole, exactly as printed, then asks the same dialog again from the same `land-check`
    output, never running `land-check` again. It writes nothing and approves nothing. An answer in
    `typed`, typed, is taken as that answer.

    Ask it with `AskUserQuestion`: the text before its last line's parentheses as the question, each
    answer in them an option in that order,'''
    assert t.count(a) == 1
    t = t.replace(a, b)
    p.write_text(t)
    EOF
Exit: 0
Output:
    (Bash completed with no output)

### Call 69

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    t = p.read_text()
    a = '''    """275 R8: the skill passes each impact the person gave as `--impact <NNN>=<part>`, one of the
        four values, never their words, and its quoted question ends with the script's answers."""
        text = LAND_SKILL.read_text(encoding="utf-8")
        flat = " ".join(text.split())
        assert "--impact <NNN>=<part>" in flat
        assert all(f"`{part}`" in flat for part in factory.IMPACTS), "names the four values"
        answers = factory.landing.land_question([_entry("001-a")], "main").rsplit(" (", 1)[1]
        quoted = [ln for ln in text.splitlines() if ln.startswith("> `Land <n> changes")]
        assert len(quoted) == 1 and quoted[0].endswith(f"({answers}`"), quoted
        assert "yes, with a change" in answers'''
    b = '''    """275 R8: the skill passes each impact the person gave as `--impact <NNN>=<part>`, one of the
        four values, never their words; its quote of the details ends as the script's details do
        (499 R8), and its quote of the short form ends with the script's dialog answers."""
        text = LAND_SKILL.read_text(encoding="utf-8")
        flat = " ".join(text.split())
        assert "--impact <NNN>=<part>" in flat
        assert all(f"`{part}`" in flat for part in factory.IMPACTS), "names the four values"
        long = factory.landing.land_question([_entry("001-a")], "main")
        details = long.rsplit(" (", 1)[0]
        quoted = [ln for ln in text.splitlines() if ln.startswith("> `Land <n> changes")]
        assert len(quoted) == 1 and quoted[0].endswith(f"{details[-30:]}`"), quoted
        short = factory.ask_fields(long, *factory.landing.land_short([_entry("001-a")], "main"))
        ask = short["question"].splitlines()[-1]
        assert f"> `{ask}`" in text.splitlines(), ask
        assert "yes, with a change" in ask'''
    assert t.count(a) == 1
    p.write_text(t.replace(a, b))
    p = Path("tests/test_skills.py")
    t = p.read_text()
    a = '''    `fix`, and the one question names the gate the person's yes lets run, or that there is none.
        The behaviour check reads the gate's record and never runs it again."""'''
    b = '''    `fix`, and the question's details name the gate the person's yes lets run, its short form
        only that there is none (499 R8). The behaviour check reads the gate's record and never runs
        it again."""'''
    assert t.count(a) == 1
    t = t.replace(a, b)
    a = '''    assert clause in wait, "the question's fullest form names the gate"'''
    b = '''    assert clause in wait, "the details' fullest form names the gate"'''
    assert t.count(a) == 1
    t = t.replace(a, b)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 1 tests/test_land.py::test_the_land_skill_passes_a_changed_impact_by_value tests/test_skills.py 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | head -20
Exit: 0
Output:
    E       KeyError: 'signals'
    E       AssertionError: sdlc-factory:build: a question without its answers: ["Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command>\n> runs on each build before any reviewer (up to 2 fixes a round)
    E       assert not ["Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command>\n> runs on each bui...is on the\n> read-only list, at most <max_runs> agent runs, agents in <mode>, all left uncommitted a
    E       AssertionError: sdlc-factory:land: a question without its answers: ["Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, an
    E       assert not ["Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one y...register rebased as each change closes, never gated or reviewed again), and closed in order, pushed
    E       AssertionError: — what a built change doesn't follow yet A change at `stage: test` keeps its decision when an answer changes after its last build round, a landing review keeps a change, or the person wants a small change made: the l
    E       assert ['(yes / yes,...words> / no)'] == []
    E
    E         Left contains 2 more items, first extra item: '(yes / yes, <words> / no)'
    E         Use -v to get more diff
    FAILED tests/test_land.py::test_the_land_skill_passes_a_changed_impact_by_value
    FAILED tests/test_skills.py::test_every_gate_offers_two_to_four_answers[sdlc-factory:build]
    FAILED tests/test_skills.py::test_every_gate_offers_two_to_four_answers[sdlc-factory:land]
    FAILED tests/test_skills.py::test_the_build_skill_runs_the_patch_round - Asse...
    4 failed, 571 passed in 4.36s

### Call 70

Command:
    grep -n "def test_every_gate_offers_two_to_four_answers" -B30 -A25 tests/test_skills.py | grep -v "^\s*$" | head -80; grep -n "def test_the_build_skill_runs_the_patch_round" -A30 tests/test_skills.py | grep -n "yes /\|words" 
Exit: 0
Output:
    439-        assert "Recommended" not in answers, f"{name}: a gate never nudges toward yes"
    440-
    441-
    442-def test_publish_offers_no_first() -> None:
    443-    """Publish's push and upload can't be taken back: a stray tap on its dialog never approves."""
    444-    found = GATE_QUESTION_RE.findall(_wait_section("sdlc:publish"))
    445-    assert found and all(answers == "no / yes" for _, answers in found)
    446-
    447-
    448-@pytest.mark.parametrize("skill", SKILLS, ids=_id)
    449-def test_skills_run_the_script_through_uv(skill: Path) -> None:
    450-    """The script declares its own dependencies, so every call goes through `uv run --script`,
    451-    whatever the host has or lacks. A call through a host's interpreter works only in a host that
    452-    happens to have the libraries, which is how the plugin first failed to be portable. Each
    3:2088-    words as a `(person, patch)` line and passes its id, and steps the round by `patch-verdicts`
    12:2097-        "`- [x] R<n> (person, patch): <their words, as they gave them>`",
    13:2098-        "factory.py patch <NNN> --words <R1>", "factory.py patch-verdicts <NNN>",
    16:2101-        "--task patch-mend --role <role>", "(yes / yes, <words> / no)",
    17:2102-        "(yes, <words> / no)", "Autopilot never opens or steps a patch round",
    26:2111-    words, beside how many times the tip was gated."""

### Call 71

Command:
    grep -n "^GATE_QUESTION_RE\|^def _wait_section" -A8 tests/test_skills.py | head -30; sed -n 2085,2105p tests/test_skills.py
Exit: 0
Output:
    def test_the_build_skill_runs_the_patch_round() -> None:
        """456 R24: the build skill shows a patch round's question and preview, writes the person's
        words as a `(person, patch)` line and passes its id, and steps the round by `patch-verdicts`
        through `gate --patch` and the four patch tasks, recording its end; each command has a rule."""
        build = frontmatter.load(BY_ID["sdlc-factory:build"])
        prefix = 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py '
        rules = _bash_rules(BY_ID["sdlc-factory:build"])
        for cmd in ("patch", "patch-verdicts"):
            assert f"{prefix}{cmd} *)" in rules, cmd
        patch = " ".join(build.content.split("## A patch round")[1].split("\n## ")[0].split())
        said = (
            "`- [x] R<n> (person, patch): <their words, as they gave them>`",
            "factory.py patch <NNN> --words <R1>", "factory.py patch-verdicts <NNN>",
            "patch-verdicts <NNN> --record", "gate <NNN> --patch", "--task patch`",
            "--task patch-fix", "--task patch-review --role <role>",
            "--task patch-mend --role <role>", "(yes / yes, <words> / no)",
            "(yes, <words> / no)", "Autopilot never opens or steps a patch round",
        )  # fmt: skip
        assert [s for s in said if s not in patch] == [], patch
        step2 = build.content.split("## Step 2")[1].split("\n## ")[0]

### Call 72

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/build/SKILL.md")
    t = p.read_text()
    reps = [
    ('''> `Approve, on the full terms show the details prints? (yes / yes, <words> / show the details /
    > no)`''', '''> `Approve, on the full terms show the details prints? (yes / yes, <words> / show the details / no)`'''),
    ('''> `Approve, on the full terms show the details prints? (yes / show the details / change the
    > reviewers or rounds / no)`''', '''> `Approve, on the full terms show the details prints? (yes / show the details / change the reviewers or rounds / no)`'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t)
    p = Path("tests/test_skills.py")
    t = p.read_text()
    reps = [
    ('''        "--task patch-mend --role <role>", "(yes / yes, <words> / no)",
            "(yes, <words> / no)", "Autopilot never opens or steps a patch round",''',
    '''        "--task patch-mend --role <role>", "(yes / yes, <words> / show the details / no)",
            "(yes, <words> / show the details / no)", "Autopilot never opens or steps a patch round",'''),
    ('''# A gate's literal question: backticked, its `?` (a short note may follow: "This can't be taken
    # back."), then the answers it offers in parentheses.
    GATE_QUESTION_RE = re.compile(r"`([^`]*\\?[^`?()]*) \\(([^()`]*)\\)`")
    ''',
    '''# A gate's literal question: backticked, its `?` (a short note may follow: "This can't be taken
    # back."), then the answers it offers in parentheses.
    GATE_QUESTION_RE = re.compile(r"`([^`]*\\?[^`?()]*) \\(([^()`]*)\\)`")
    # The factory skills' quotes of a question's details (499 R8): the full terms `show the details`
    # prints, which no dialog asks, so they carry no answers.
    DETAILS_QUOTES = ("Run the factory on NNN-<slug>", "Patch NNN-<slug> in patch round",
                      "Land <n> changes in this order")  # fmt: skip
    '''),
    ('''    asked = re.findall(r"`([^`…]+\\?)`", wait)
        assert not asked,''',
    '''    asked = [q for q in re.findall(r"`([^`…]+\\?)`", wait) if not q.startswith(DETAILS_QUOTES)]
        assert not asked,'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q -n 1 tests/test_land.py::test_the_land_skill_passes_a_changed_impact_by_value tests/test_skills.py 2>&1 | grep -E "^(FAILED|E   )|passed|failed" | head -20
Exit: 0
Output:
    E       KeyError: 'signals'
    FAILED tests/test_land.py::test_the_land_skill_passes_a_changed_impact_by_value
    1 failed, 574 passed in 3.54s

### Call 73

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py")
    t = p.read_text()
    a = '''    short = factory.ask_fields(long, *factory.landing.land_short([_entry("001-a")], "main"))'''
    b = '''    batch = [_entry("001-a", signals=[])]
        short = factory.ask_fields(long, *factory.landing.land_short(batch, "main"))'''
    assert t.count(a) == 1
    p.write_text(t.replace(a, b))
    EOF
    uv run --group dev pytest -q -n 1 tests/test_land.py::test_the_land_skill_passes_a_changed_impact_by_value 2>&1 | tail -1
Exit: 0
Output:
    1 passed in 0.84s

### Call 74

Command:
    grep -n "question names\|question name\|question says\|question shows\|the question\b" plugins/factory/README.md | head -50
Exit: 0
Output:
    51:builder has started, the question's first answer is `yes, build once <numbers> land`
    54:landing train absorbs it, and the hold is taken only when typed. The question says when an
    56:meanings) can still be held by typing the hold. That answer approves the run the question names (the
    204:  change carries a `deploy` signal so the batch never passes itself, and the question names the
    210:  branch's `close_cleanup_runs` true, the question and what it shows name the cleanup each close
    256:  its one question shows what your yes approves, for each change: each acceptance check's name
    264:  failed to read), run before the question through `factory.py cases`, behind
    267:  inconclusive, and a scope that didn't read (its cap unknown, left out of the question's total),
    660:  and the question adds `its person's steps run or confirmed by you as shown`: you run or confirm
    1002:so in a question that named it: `/sdlc-factory:build NNN --model fable` (the question and preview
    1009:base branch's `[models]` puts on Fable is yours too, and the question names it and what it spends
    1388:the question and `shown` name the goal, so the yes approves it, and another goal is a new
    1492:`open-seed`, which runs `[commands] worktree_setup` once after build's yes, the question naming it,
    1521:landing's question shows them passed, carries no risk signal for them, and runs them only again as

### Call 75

Command:
    sed -n 40,60p plugins/factory/README.md; sed -n 200,215p plugins/factory/README.md; sed -n 252,270p plugins/factory/README.md; sed -n 655,662p plugins/factory/README.md; sed -n 998,1012p plugins/factory/README.md; sed -n 1488,1494p plugins/factory/README.md
Exit: 0
Output:
    **Fable, only on your word.** Fable draws on your plan's Fable share, then on usage credits,
    which a headless session spends without asking, so no factory session runs on it unless you said
    so in a question that named it: `/sdlc-factory:build NNN --model fable` (the question and preview
    show the builder on Fable), or `yes, on Fable` on a restart's question, which the script
    recommends, naming why, when the approver wrote `## Reconsider the approach`, the rounds ran out,
    the run stopped as stuck or untestable, or it would be a second restart, and offers without a
    recommendation otherwise. After that yes, the person-only `factory.py fable NNN` (refused in an
    agent's session and under autopilot) records it, and only that run's new builder sessions start on
    Fable; a resumed builder never switches. Only the builder runs on Fable by your word; a role the
    base branch's `[models]` puts on Fable is yours too, and the question names it and what it spends
    the same way. Autopilot never runs a session on Fable: `--begin` refuses while `[models]` names
    it, and `agent` refuses one under autopilot.

    `upgrade`); the gate itself, the base branch's check run on each build and recorded attempt by
    attempt (`gate`), its `[commands] build` once at a landing train's tip (`gate --land --build`, into
    `build/land-<n>.build.md`), and an agent's full run of the check that records nothing (`check`),
    through one function (`_run_check()`), the only places it runs a host's command (but for
    `open-seed`, which runs `[commands] worktree_setup` once after build's yes, the question naming it,
    and never under autopilot, `_run_setup()`, and `shots`, which starts `[ui] serve` and runs
    `[ui] shoot` for a UI reviewer's screenshots, `shots()`, and `land-check`, which runs the base

### Call 76

Command:
    grep -n "^## \|^### " plugins/factory/README.md | head -30; git grep -n "rounds / no)\|edit the intent / \|leave one out / no\|yes, <words> / no" -- README.md docs plugins/factory/README.md AGENTS.md plugins/factory/skills | head
Exit: 0
Output:
    16:## Where it sits
    311:## Rounds that converge
    718:### The loop's states
    750:### The patch round
    794:## Decisions that are yours
    934:## The agents
    986:### Each agent's effort, and Fable on your word
    1018:## What it leaves in the change's folder
    1207:## Configuration: `.sdlc/factory.toml`
    1346:## Autopilot
    1452:### Why these defaults
    1479:## Mechanism
    1570:## License
    plugins/factory/skills/build/SKILL.md:583:> `Approve, on the full terms show the details prints? (yes / show the details / change the reviewers or rounds / no)`
    plugins/factory/skills/build/SKILL.md:612:A Tier 1 seed's dialog is `(yes / show the details / edit the intent / change the tier)`, its
    plugins/factory/skills/build/SKILL.md:613:`no` typed; a Tier 2's `(yes / show the details / edit the intent / revise a requirement)`, its

### Call 77

Command:
    sed -n 16,39p plugins/factory/README.md
Exit: 0
Output:
    built is a change.

    With the factory enabled for the repo (Claude Code's `enabledPlugins`, at any scope),
    `/sdlc:intent`'s question offers `yes, for the factory` beside `yes, by hand`. That answer creates
    the change, its worktree and its issue as the other does, but starts no plan mode and leaves the
    session in the main checkout, with the change at `stage: plan`, where `/sdlc-factory:build NNN`
    starts it. It starts no run: the supervisor's own WAIT does. A batch (`/sdlc:intent` with
    groups separated by `;`) always does the same, and its report gives each change's
    `/sdlc-factory:build NNN`.

    Or skip `/sdlc:intent`: `/sdlc-factory:build <register id> …` opens one seed, or a group of them
    (ideas, bugs and a theme's nits) as one change, as `/sdlc:intent <id> <id>` does, and builds it
    behind the supervisor's one question. `seed` prepares a private folder for it, named by its first
    id, `.sdlc/reports/seeds/<id>/`,
    which ignores itself; the supervisor drafts the intent there, as `/sdlc:intent` would, the
    spec-writer drafts a Tier 2's spec there, and `start <id> --for build` asks one question showing
    the intent (its tier, `serves:` and `origin:`), the spec, the repo's `commands.worktree_setup`
    when it names one, and the run. Nothing is created, filed, run or committed before the yes: then
    `open-seed` makes the change through `sdlc.py new` (its worktree, branch and issue), runs that
    setup command once from the main checkout, as `/sdlc:intent` does (a failure reported, never a

### Call 78

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    t = p.read_text()
    reps = [
    ('''groups separated by `;`) always does the same, and its report gives each change's
    `/sdlc-factory:build NNN`.

    ''', '''groups separated by `;`) always does the same, and its report gives each change's
    `/sdlc-factory:build NNN`.

    **Short questions, the full terms one answer away.** `start --for build` and `land-check` give
    their question as two texts from the one output, both the script's. `question` is the short form
    the supervisor asks: one line saying what the yes does, a `⚠ ` line for each fact on this run that
    needs your eye (no gate, a role on Fable, a paid reask, each wait and overlap, a nit taken in, a
    seed's setup command, each change's signals, an ungated tip, the skills' cases' ceiling), then the
    ask. `details` is the long question as the script has always worded it: the gate, every reviewer,
    the rounds and the rest. The dialog offers `show the details`, which prints them and asks the same
    question again, writing nothing and approving nothing; an answer past the dialog's four is on
    `typed`, and still taken when typed. Your yes approves the details whether or not you opened them.

    '''),
    ('''That answer approves the run the question names (the
    gate,''', '''That answer approves the run the question's details name (the
    gate,'''),
    ('''carries a `deploy` signal so the batch never passes itself, and the question names the
      command.''', '''carries a `deploy` signal so the batch never passes itself, and the question's details name
      the command.'''),
    ('''branch's `close_cleanup_runs` true, the question and what it shows name the cleanup each close''',
    '''branch's `close_cleanup_runs` true, the question's details and what it shows name the cleanup each close'''),
    ('''and the question adds `its person's steps run or confirmed by you as shown`''',
    '''and the question's details add `its person's steps run or confirmed by you as shown`'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t)
    EOF
    grep -n "allowed-tools\|asks its literal question in an" AGENTS.md | head
Exit: 0
Output:
    336:`allowed-tools`, `check.sh` or CI. A host's `scope`, offline and free by its contract, runs from
    537:  `allowed-tools` are set. Skills that write (`intent`, `spec`, `ship`, `close`, `drop`, `update`,
    540:  `WAIT`, in `SKILL.md`, which asks its literal question in an `AskUserQuestion` dialog (2–4
    558:- **Narrow `allowed-tools`** (`tests/test_skills.py`): a skill's `allowed-tools` *grants* each tool

### Call 79

Command:
    sed -n 536,552p AGENTS.md
Exit: 0
Output:
      description is >80 chars and says when *not* to use it; `disable-model-invocation: true` and
      `allowed-tools` are set. Skills that write (`intent`, `spec`, `ship`, `close`, `drop`, `update`,
      `setup`, `release`, `publish`, `retro`, `uninstall`, `bug`, `triage`, `idea`, and the factory's
      `spec`, `build`, `eval`, `review`, `land` and `decide`) have exactly one heading containing
      `WAIT`, in `SKILL.md`, which asks its literal question in an `AskUserQuestion` dialog (2–4
      answers, publish's `no` first, only a chosen yes approves), its yes options carrying what the yes
      writes as their `preview` (cut past 40 lines to its approving part, naming where the rest is;
      the script's own text where a script renders it, as `preflight --preview`, `start`'s and
      `agent`'s `preview` and `land-check`'s `shown`), and as text, right after the preview's text,
      where none can be shown (`test_every_wait_asks_in_a_dialog`,
      `test_every_wait_names_its_preview`); metrics read a dialog's answer in the WAIT's span as the
      approval. A skill's side files (any other `*.md` in its folder) are part of it: `SKILL.md` names
      each, none holds frontmatter, a WAIT, a commit or `sdlc.py ship`, and the rules below cover
      their commands too. Every call to a script is literally
      `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/<script>`, never a host interpreter,
      where `<script>` is the plugin's own: `sdlc.py`, or `factory.py` for `sdlc-factory`. Each skill
      must run its script's `config` and name the config keys listed in `READS_CONFIG`.

### Call 80

Command:
    sed -n 198,204p plugins/factory/skills/build/SKILL.md; sed -n 453,460p plugins/factory/skills/build/SKILL.md; sed -n 90,96p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    gives `base`, the branch the change lands on, and
    `behind`, how many of its commits the change lacks, and `question`, Step 2's question, and
    `preview`, the run it approves (the gate, each depth's rounds, every role's model, a `restart`'s
    archive or an `upgraded` run's spec), each worded by the script in the form
    this run takes (a spec draft, none, a `restart` or `upgraded`), with the base branch's gate, its

    `start` gives what it gives for a change (the run's reviewers, rounds, light depth, `models_at` for
    the draft's tier, `max_runs`, mode, `ui`, `base`), with `seed` (the lead), `ids`, `tier`, `slug`
    and `spec` (true for a Tier 2), `question` and `preview` in the seed's form (naming every id, and
    the repo's setup command when it has one, which the yes then runs), `hold_only` (true for a
    Tier 2 asked with no spec draft, whose question offers the hold alone), and refusals (no draft, a
    Tier 2 with no spec draft and no `depends_on:` wait, or with a nit in its group, a nit of the
    group missing from the drafts' `Nits taken in:` line, a `depends_on:` that leaves out a number
    when it has one; `excluded`, the changes only
    `/sdlc:ship` can land, and why (an irreversible path with no `- RECOVER:` line in `decision.md`,
    or a bug proposed on a severity that isn't the process doc's, with no paths, or on an item that
    isn't `pre-existing:`); `over_limit`, those past `batch`; `question`, the batch's question, worded
    by the script; `shown`, what that question calls `as shown`, rendered by the script for the dialog
    (each change by its title, then its acceptance checks, `Person's steps`, cases, undone notes with their dispositions, assumed
    decisions, `How to recover:` lines, agents' nits to file, `Shown at landing:`, the approver's

### Call 81

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/build/SKILL.md")
    t = p.read_text()
    reps = [
    ('''`behind`, how many of its commits the change lacks, and `question`, Step 2's question, and
    `preview`,''', '''`behind`, how many of its commits the change lacks, and `question`, Step 2's question in its
    short form, `details`, the full terms its yes approves, `typed`, the answers the dialog leaves
    out, and `preview`,'''),
    ('''and `spec` (true for a Tier 2), `question` and `preview` in the seed's form''',
    '''and `spec` (true for a Tier 2), `question`, `details`, `typed` and `preview` in the seed's form'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t)
    p = Path("plugins/factory/skills/land/SKILL.md")
    t = p.read_text()
    a = '''`question`, the batch's question, worded
    by the script; `shown`,'''
    b = '''`question`, the batch's question in its
    short form, worded by the script, `details`, the full terms its yes approves, and `typed`, the
    answers the dialog leaves out; `shown`,'''
    assert t.count(a) == 1
    p.write_text(t.replace(a, b))
    EOF
    git grep -n "question\` and \`preview\`\|\"question\": \|question, preview" -- README.md docs plugins/factory/README.md | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 82

Command:
    git grep -n '`question`' -- README.md docs plugins/factory/README.md AGENTS.md | head; git grep -n "four answers\|its four answers" -- plugins/factory/README.md docs README.md | head
Exit: 0
Output:
    AGENTS.md:546:  `test_every_wait_names_its_preview`); where the script gives `details` beside its `question`,
    docs/REFERENCE.md:2342:`question`) with its `data`: only the figures of `retro`'s output that pillar is given, its
    plugins/factory/README.md:31:their question as two texts from the one output, both the script's. `question` is the short form

### Call 83

Command:
    uv run --group dev ruff format plugins/factory/scripts/factory.py plugins/factory/scripts/holding.py plugins/factory/scripts/landing.py tests/test_short_questions.py tests/test_factory_depth.py tests/test_factory_seed.py tests/test_holding.py tests/test_land.py tests/test_metrics.py tests/test_skills.py tests/test_patch_round.py tests/test_factory_agent.py tests/test_modules.py && uv run --group dev ruff check plugins/factory/scripts tests/test_short_questions.py tests/test_factory_depth.py tests/test_factory_seed.py tests/test_holding.py tests/test_land.py tests/test_metrics.py tests/test_skills.py tests/test_patch_round.py tests/test_factory_agent.py tests/test_modules.py
Exit: 1
Output:
    F541 [*] f-string without any placeholders
       --> tests/test_short_questions.py:282:37
        |
    280 |     ("Fable chosen", [f"the builder on Fable ({factory.FABLE_SPEND})"]),
    281 |     ("reask", ["A paid run", "the code reviewer and the builder", "round 1's reply"]),
    282 |     ("restart, Fable recommended", [f"Recommended: yes, on Fable", WHY[0], factory.FABLE_SPEND]),
        |                                     ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    283 |     ("restart, Fable offered", ["Or yes, on Fable", factory.FABLE_SPEND]),
    284 |     ("held, hold first", ["⚠ Waits on 288-open-one (depends_on), not yet closed.",
        |
    help: Remove extraneous `f` prefix
        |
    281 |     ("reask", ["A paid run", "the code reviewer and the builder", "round 1's reply"]),
        -     ("restart, Fable recommended", [f"Recommended: yes, on Fable", WHY[0], factory.FABLE_SPEND]),
    282 +     ("restart, Fable recommended", ["Recommended: yes, on Fable", WHY[0], factory.FABLE_SPEND]),
    283 |     ("restart, Fable offered", ["Or yes, on Fable", factory.FABLE_SPEND]),
        |

    Found 2 errors.
    [*] 1 fixable with `--fix`.

### Call 84

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    t = p.read_text()
    a = '''    each role on Fable, a reask's roles as a paid run, and a restart's Fable offer, with
        `Recommended:` and its reasons when recommended. The hold's lines are `holding.held_lines()`'s."""'''
    b = '''    each role on Fable, a reask's roles as a paid run, and a restart's Fable offer, with
        `Recommended:` and its reasons when recommended. The hold's are `holding.held_lines()`'s."""'''
    assert t.count(a) == 1
    p.write_text(t.replace(a, b))
    p = Path("tests/test_short_questions.py")
    t = p.read_text()
    a = '[f"Recommended: yes, on Fable", WHY[0]'
    assert t.count(a) == 1
    p.write_text(t.replace(a, '["Recommended: yes, on Fable", WHY[0]'))
    EOF
    uv run --group dev ruff format --check . && uv run --group dev ruff check .
Exit: 0
Output:
    431 files already formatted
    All checks passed!
    [This command modified 2 files you've previously read: tests/test_short_questions.py, plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 85

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_short_questions.py::test_the_details_are_todays_text_up_to_its_answers" 2>&1 | grep -E "^E  +assert|passed|failed" | head -4
Exit: 0
Output:
    21 failed in 0.61s

### Call 86

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_short_questions.py::test_the_details_are_todays_text_up_to_its_answers" 2>&1 | grep -E "^E   " | head -3
Exit: 0
Output:
    E       AssertionError: assert 'Run the fact... rounds / no)' == 'Run the fact... stage: test?'
    E
    E         Skipping 377 identical leading characters in diff, use -v to show

### Call 87

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_short_questions.py::test_at_most_four_answers_with_show_the_details" 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: (['yes', 'change the reviewers or rounds', 'no', 'show the details'], [])
    E       assert ['yes', 'chan... the details'] == ['yes', 'show...rounds', 'no']
    E
    E         At index 1 diff: 'change the reviewers or rounds' != 'show the details'

### Call 88

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_short_questions.py::test_the_short_form_has_r2s_shape" 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 75
Output:
    499-short-approval-questions: the machine's slots stayed short for 302.2s, so the command didn't run

### Call 89

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_short_questions.py::test_the_short_form_has_r2s_shape" 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Output:
    E   IndexError: list index out of range
    E   IndexError: list index out of range
    E   IndexError: list index out of range
    E   IndexError: list index out of range

### Call 90

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_short_questions.py::test_the_short_form_has_r2s_shape" 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Output:
    E           AssertionError: (['hold until 288 land, then ask me'], 'Yes builds 008-reopen-drafts in the factory: the builder plans and builds it, ...l terms show the details prints? (yes, build once 288 land / yes / show the details / chang
    E           assert False
    E            +  where False = all(<generator object test_the_short_form_has_r2s_shape.<locals>.<genexpr> at 0x10ba8f760>)
    E           AssertionError: (['change the reviewers or rounds', 'hold until 288 land, then ask me'], 'Yes writes this spec for 008-reopen-drafts a...on the full terms show the details prints? (yes, build once 288 land / yes / show the detai

### Call 91

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_short_questions.py::test_each_fact_is_in_the_short_form" 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: (['⚠ Waits on 288-open-one (depends_on), not yet closed.', '`yes, build once 288 land` sets depends_on: and starts thi...l terms show the details prints? (yes, build once 288 land / yes / show the details / change th
    E       assert not ['⚠ Waits on 288-open-one (depends_on), not yet closed.', '`yes, build once 288 land` sets depends_on: and starts this run', "in the same code as 289-open-two's read", 'the landing train absorbs it']
    E       AssertionError: (['Overlaps 290-open-three', 'not in the same code'], 'Yes builds 008-reopen-drafts in the factory: the builder plans ....
    E         Approve, on the full terms show the details prints? (yes / show the details / change the reviewers or rounds / no)')

### Call 92

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_short_questions.py::test_a_build_leaves_out_what_is_the_same_on_every_run" 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Output:
    E           AssertionError: ('./check.sh', 'Yes builds 008-reopen-drafts in the factory: the builder plans and builds it, reviewers check it, and ...h
    E             Approve, on the full terms show the details prints? (yes / show the details / change the reviewers or rounds / no)')
    E           assert './check.sh' not in 'Yes builds ...rounds / no)'
    E

### Call 93

Command:
    grep -n '"notes": _sha(notes) if notes.is_file() else None}' plugins/factory/scripts/factory.py
Exit: 0
Output:
    14834:             "notes": _sha(notes) if notes.is_file() else None}  # fmt: skip

### Call 94

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_factory_seed.py::test_the_seeds_shown_names_its_inputs_never_its_question" 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: {'intent': 'ed02af5f71c5ba2cbe3d0f04de2770c798bbb7e92d48c88b849f4826a097588c', 'spec': 'c528e9b3b3662b5901843c35668565a1500dc40732961884ced531cc055e3579', 'ids': ['2026-12-04-34'], 'setup': None, ...}
    E       assert ['hold_only',... 'setup', ...] == ['hold_only',...etup', 'spec']
    E
    E         At index 4 diff: 'question' != 'setup'

### Call 95

Command:
    uv run --group dev pytest -q -p no:xdist "tests/test_metrics.py::test_show_the_details_is_never_the_approval" 2>&1 | grep -E "^E   |passed|failed" | head -4
Exit: 0
Output:
    E       AssertionError: assert 'approve' != 'approve'
    E        +  where 'approve' = <function _reply at 0x10b04ea20>('show the details')
    E        +    where <function _reply at 0x10b04ea20> = metrics._reply
    E       AssertionError: assert 'approve' != 'approve'

### Call 96

Command:
    git diff --stat -- scripts/metrics.py; git diff plugins/factory/scripts/ | grep -n "check}\"\|and False\|return \[\]$\|\"question\": hashlib\|DETAILS_ANSWER\]$\|\"details\": long" 
Exit: 0
Output:
    (Bash completed with no output)

### Call 97

Command:
    for s in build land; do f=plugins/factory/skills/$s/SKILL.md; tr -s '[:space:]' ' ' < "$f" | grep -qF '**`show the details`**, chosen or typed (in Other or in the text fallback), prints' && tr -s '[:space:]' ' ' < "$f" | grep -qF '`details` whole, exactly as printed, then asks the same dialog again' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'It writes nothing and approves nothing.' && tr -s '[:space:]' ' ' < "$f" | grep -qF 'typed, is taken as that answer' && grep -qF '> `Approve, on the full terms show the details prints? (yes' "$f" || exit 1; done
Exit: 0
Output:
    (Bash completed with no output)

### Call 98

Command:
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '**Short questions, the full terms one answer away.**' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'Your yes approves the details whether or not you opened them.' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'on `typed`, and still taken when typed' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'the dialog offers `show the details`, which prints them and asks again'
Exit: 0
Output:
    (Bash completed with no output)

### Call 99

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-1}" tests/test_short_questions.py tests/test_factory_depth.py tests/test_factory_seed.py tests/test_holding.py tests/test_patch_round.py tests/test_land.py tests/test_metrics.py tests/test_skills.py tests/test_modules.py tests/test_factory_agent.py tests/test_autopilot.py tests/test_nothing_local.py tests/test_feature_map.py
Exit: 1
Output:
    ........................................................................ [ 93%]
    ........................................................................ [ 96%]
    ............................................................F..          [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________
    [gw0] darwin -- Python 3.12.10 <path-to-clone>/.claude/worktrees/499-short-approval-questions/.venv/bin/python

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [548] == []
    E
    E         Left contains one more item: 548
    E         Use -v to get more diff

    tests/test_feature_map.py:362: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [5...
    1 failed, 2006 passed in 450.36s (0:07:30)

### Call 100

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_feature_map.py
Exit: 1
Output:
    ..........F..                                                            [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [548] == []
    E
    E         Left contains one more item: 548
    E         Use -v to get more diff

    tests/test_feature_map.py:362: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [5...
    1 failed, 12 passed in 0.35s

### Call 101

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_feature_map.py
Exit: 1
Output:
    ..........F..                                                            [100%]
    =================================== FAILURES ===================================
    _______________________ test_agents_md_fits_100_columns ________________________

        def test_agents_md_fits_100_columns() -> None:
            """187 R20 (nit 2026-11-19-41): no line of AGENTS.md runs past 100 columns."""
            lines = _text(ROOT / "AGENTS.md").splitlines()
    >       assert [n for n, line in enumerate(lines, 1) if len(line) > 100] == []
    E       assert [549] == []
    E
    E         Left contains one more item: 549
    E         Use -v to get more diff

    tests/test_feature_map.py:362: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_feature_map.py::test_agents_md_fits_100_columns - assert [5...
    1 failed, 12 passed in 5.08s

### Call 102

Command:
    uv run --group dev pytest -q -p no:xdist tests/test_feature_map.py
Exit: 0
Output:
    .............                                                            [100%]
    13 passed in 0.33s

### Call 103

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 499
Exit: 0
Output:
      ❯ agents: sdlc-factory:reviewer-test
      ❯ agents: sdlc-factory:reviewer-ui
      ❯ agents: sdlc-factory:reviewer-ux
      ❯ agents: sdlc-factory:spec-writer

    Hosts not read for: hooks (1), skills (7)
    Hosts not declared: list what these parts reach under "network.hosts" in plugin.json

    Plugin directory checks for <path-to-clone>/.claude/worktrees/499-short-approval-questions/plugins/factory. The plugin directory is the catalog that plugins are submitted to; this is a subset of what it runs.

    ⚠ Found 1 plugin directory warning:

      ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
        Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or a square JPEG at .claude-plugin/icon.jpg with `icon` in plugin.json set to it: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file m

    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed

### Call 104

Command:
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF '**Short questions, the full terms one answer away.**' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'Your yes approves the details whether or not you opened them.' && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'on `typed`, and still taken when typed' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF 'the dialog offers `show the details`, which prints them and asks again'
Exit: 0
Output:
    (Bash completed with no output)

### Call 105

Command:
    ! git grep -n "change the reviewers or rounds / no)\|leave one out / no)\|change the tier / no)" -- README.md docs plugins/factory/README.md AGENTS.md plugins/factory/skills
Exit: 1
Output:
    plugins/factory/skills/build/SKILL.md:584:> `Approve, on the full terms show the details prints? (yes / show the details / change the reviewers or rounds / no)`

### Call 106

Command:
    ! git grep -nF -e "(yes / change the reviewers or rounds / no)" -e "(yes / yes, with a change / leave one out / no)" -e "(yes / edit the intent / change the tier / no)" -e "(yes / yes, <words> / no)" -- README.md docs plugins/factory/README.md AGENTS.md plugins/factory/skills
Exit: 0
Output:
    (Bash completed with no output)

### Call 107

Command:
    git status --short && git log --oneline -1
Exit: 0
Output:
     M AGENTS.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/holding.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/skills/build/SKILL.md
     M plugins/factory/skills/land/SKILL.md
     M tests/test_factory_agent.py
     M tests/test_factory_depth.py
     M tests/test_factory_seed.py
     M tests/test_holding.py
     M tests/test_land.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_patch_round.py
     M tests/test_skills.py
    ?? .sdlc/work/499-short-approval-questions/
    ?? tests/test_short_questions.py
    292b1bfd File 2026-12-20-37

## Run 2

Session: 40a445be-2eb7-4d8d-9c65-388353248494
Task: mend
Replaced: 84f66eeec82e37a7

### Call 1

Command:
    uv run --group dev pytest -q -n 1 tests/test_short_questions.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 80%]
    .................                                                        [100%]
    89 passed in 2.62s


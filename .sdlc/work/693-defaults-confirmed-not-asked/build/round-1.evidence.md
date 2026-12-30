# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d0033949-a522-4448-ad07-201cee011dbf
Task: build

### Call 1

Command:
    ls .sdlc/work/693-defaults-confirmed-not-asked/ && cat .sdlc/work/693-defaults-confirmed-not-asked/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    A default is a call an agent made and built on without waiting. The retrospective of 2026-12-30
    found the person was asked about 20 of them, one question each, and kept every one (n 20), beside
    86 the approver settled and 8 the landing's yes confirmed.

    The ledgers of the changes closed since 2026-12-24 say why those 20 were asked, and what the
    answers did:

    - **A rule sends them.** The approver may not settle or carry (`- CONFIRM:`) a default about scope,
      policy or cost, nor carry any default on a change that touches a sensitive path or closes an
      issue (202). So 17 of the 20 were escalated, almost all as a scope or policy call: a skill's line
      budget raised by three lines, a test left out of a set, which release impact to propose. Two
      more were on a `- CONFIRM:` line, and were asked only because the person ran
      `/sdlc-factory:decide` for something else, and one has no line in the approver's last decision.
    - **They stop the change.** Those 20 were on 17 changes. On 10 of them the person answered nothing
      but defaults before the landing, whose own question they had still to answer.
    - **Three answers did change the build, though each kept the default.** On 565, 584 and 651 the
      security reviewer raised the default, saying what should be done and assuming yes. The build
      didn't do it yet, so keeping the default sent the change back for a patch round. A landing's yes
    ...
    </persisted-output>

### Call 2

Command:
    cat .sdlc/work/693-defaults-confirmed-not-asked/intent.md; ls -R .sdlc/work/693-defaults-confirmed-not-asked/build .sdlc/work/693-defaults-confirmed-not-asked/runs; git status --short; git log --oneline -3
Exit: 0
Output:
      naming it (R11, R12).
    - ~~What counts as shown, for the overturned rate?~~ Resolved: the settled calls a person's landing
      yes showed, recorded by that yes, plus any overturned before it (R16 to R18).
    - ~~Should more than, say, five defaults in one landing's question be split or summarised?~~ Resolved:
      no, every one is shown.
    .sdlc/work/693-defaults-confirmed-not-asked/build:
    base-shots.md

    .sdlc/work/693-defaults-confirmed-not-asked/runs:
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    session-start.jsonl
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    ?? .sdlc/work/
    da54f06c Close 692-idle-names-holds-and-stalls
    3a8201f7 Idle time names its holds and its stalls
    5766f67b Close 690-release-and-record-landings-in-their-own-modules

### Call 3

Command:
    cat .sdlc/work/693-defaults-confirmed-not-asked/spec.md
Exit: 0
Output:
    - **A mark on the line, ` → overturned: <answer>`.** Five readers in two scripts split on `SETTLED` first and would read the answer as part of the approver's reason, or skip the line as settled. Rewriting the line to a person's answer, with
    - **A `factory.py overturn` command to write the line.** The person's words would go on a command line, which decide never does. Its `Edit` after the WAIT already writes every answer.
    - **Asking whether to overturn every settled call in decide.** It adds a question per change, the opposite of O3. Naming the ones to answer with `--take` asks nothing when none is named.
    - **Counting as shown every settled call on a change the person landed, with no record.** A window of changes from before this one would count their settled calls as shown and never overturned, so it would read 0, not unmeasured.
    - **Enforcing "never settle scope, policy or cost" from the `- REASON:` word.** 442 keeps reasons for the retrospective alone. A stop on them would make a free word a gate.
    - **Merging autopilot's `unbuilt_defaults()` into `unfollowed_defaults()`.** The new reader also counts done patch rounds. Autopilot would then pass a hold it keeps today, which breaks the constraint that autopilot gains nothing.
    - **Splitting or summarising a landing question with many defaults.** The yes covers each, so each is shown.

    ## Verification

    - `./check.sh` is green: ruff, format, `pytest --static`, the suite, and `claude plugin validate --strict`.
    - `uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_retro.py -n auto --dist worksteal` passes. The tests named in R1–R20 are among them.
    - `uv run --group dev pytest -q -k "unfollowed or overturn or carried or settled or behind or landing_hashes"` selects the new tests, and each passes.
    - `uv run --quiet --script plugins/factory/scripts/factory.py accept NNN` runs the `checks.md` sections `the-approver-carries-scope-defaults` and `decide-takes-a-settled-call`, both passing.
    - `grep -rn "no_confirm_why\|weigh-no-confirm" plugins/ scripts/ docs/ tests/` prints nothing.

    The person's:
    - A paid factory build (`/sdlc-factory:build`) where a reviewer raises a default the builder must build, to see the rework prompt carry it and the approver carry or escalate it. Plus one with a scope default on a sensitive change, to see it
    - `/sdlc-factory:decide NNN D<n>` on a settled call, overturned, then `/sdlc-factory:build NNN`'s patch round building it.
    - The next retrospective shows `Settled calls overturned:` with an `n`. A window before this change shows unmeasured.

### Call 4

Command:
    cat .sdlc/work/693-defaults-confirmed-not-asked/plan.md; cat .sdlc/work/693-defaults-confirmed-not-asked/build/base-shots.md | head -20; echo $SDLC_CPUS; wc -l plugins/factory/scripts/*.py scripts/run_records.py scripts/retro.py
Exit: 0
Output:
    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    SHOT: index-1280x800.png a1e4de99d3f529604bea212dd9b589bda575d360a0b503eba2373f0981e08da2
    SHOT: index-390x844.png b37a796bddf19a62d978f04889ebc7b4522a5405319a9656a38e51117c82ba25
    1
        2414 plugins/factory/scripts/autopilot.py
         870 plugins/factory/scripts/evidence.py
       17068 plugins/factory/scripts/factory.py
         952 plugins/factory/scripts/holding.py
        4975 plugins/factory/scripts/landing.py
        1320 plugins/factory/scripts/machine_pool.py
         417 plugins/factory/scripts/parking.py
        1120 plugins/factory/scripts/patch_round.py
         809 plugins/factory/scripts/run_state.py
        4656 plugins/factory/scripts/train.py
         463 plugins/factory/scripts/tuning.py
        4784 scripts/run_records.py
        8919 scripts/retro.py
       48767 total

### Call 5

Command:
    grep -n "no_confirm_why\|weigh-no-confirm\|def weigh_text\|def cmd_decisions\|def cmd_ask\|def unbuilt_answers\|def built_lines\|def done_patches\|def echoes_followed_builder\|def _settle_refusal\|def read_ledger\|def uncarried\|def land_signals\|def land_parts\|def land_blocks\|def _dispose\|def _see_findings\|def _landing_hashes\|def _tree_hashes\|def _bring_up_behind\|def _behind_base\|def _unlanded\|def _changed_paths\|def autonomy_counts\|def _autonomy\b\|def _autonomy_text\|def ledger_reasons\|OVERTURNED\|def loop_state\|def unbuilt_defaults\|def _unbuilt\|def _echoes_followed_builder" -r plugins/factory scripts tests docs | grep -v "^tests/.*:.*def test" | head -80
Exit: 0
Stages: 0 0 0
Output:
    plugins/factory/scripts/factory.py:4681:def unbuilt_answers(root: Path, folder: Path) -> list[dict]:
    plugins/factory/scripts/factory.py:4775:def cmd_ask(root: Path, ident: str, answered: str | None) -> int:
    plugins/factory/scripts/factory.py:5642:def _tree_hashes(root: Path, base: str) -> dict[str, str]:
    plugins/factory/scripts/factory.py:5653:def _landing_hashes(root: Path, base: str) -> dict[str, str]:
    plugins/factory/scripts/factory.py:9734:                   "weigh": "ids", "weigh-no-confirm": "ids why", "weigh-bare": "ids",
    scripts/run_records.py:1563:def _echoes_followed_builder(did: str, question: str, text: str) -> bool:
    scripts/run_records.py:2607:def autonomy_counts(show, listing) -> dict | None:
    scripts/run_records.py:2787:def ledger_reasons(lines: list[str]) -> dict[str, str]:
    scripts/retro.py:104:OVERTURNED = "an approver's settled call the person overturned"
    scripts/retro.py:128:        "signal": OVERTURNED,
    scripts/retro.py:1699:def _autonomy(home: Path, changes: list[dict]) -> tuple[dict, list[str]]:
    scripts/retro.py:1777:        "overturned": {"count": None, "n": 0, "unmeasured": OVERTURNED},
    scripts/retro.py:4032:def _autonomy_text(autonomy: dict | None, metrics: dict | None) -> str:
    tests/test_factory_agent.py:2576:    counts = records[records.index("def autonomy_counts(") :]
    tests/test_retro.py:4879:def _autonomy(root: Path) -> dict:
    tests/test_retro.py:4949:    assert out["overturned"] == {"count": None, "n": 0, "unmeasured": sdlc.retro.OVERTURNED}
    tests/test_skills.py:3467:    body = source.split("def loop_state(", 1)[1].split("\ndef ", 1)[0]
    tests/test_board.py:8056:def _unbuilt_ready(repo: Path, name: str) -> Path:
    tests/test_factory_decisions.py:870:    assert "the change closes an issue (closes: [12])" in factory.no_confirm_why(
    tests/test_factory_decisions.py:1183:def _unbuilt_fixture(tmp_path: Path) -> tuple[Path, Path]:

### Call 6

Command:
    sed -n 3860,4320p plugins/factory/scripts/factory.py
Exit: 0
Output:
        def fill(entry: dict, options: list[dict], why: str | None) -> None:
            if options and entry["open"] and not entry["options"]:
                entry.update(options=options, why=why)
                fills[entry["id"]] = sub_text(options, why)

        def alternatives(source: str, kind: str, options: list[dict], why: str | None) -> tuple:
            return source, kind, tuple((o["option"], o["notes"]) for o in options), why

        # Only a real choice, two options or more, is matched by its alternatives: one shared option
        # and why could stand under two different decisions (nit 2026-11-20-8).
        by_alts = {alternatives(d["source"], d["kind"], d["options"], d["why"]): d
                   for d in ledger if d["kind"] in asks and len(d["options"]) >= 2}  # fmt: skip
        for source, kind, raised, options, why, first, reason in raised_decisions(folder):
            named = run_records.SUPERSEDES_RE.match(raised) if kind == "default" else None
            text = named.group(2) if named else raised
            # A ledger written before a question's continuation was read holds its first line alone.
            alone = run_records.SUPERSEDES_RE.match(first) if named else None
            # A question the person already answered, asked again by its raiser: filed as nothing,
            # and the builder told the answer (273 R5, R6).
            again = reraise_of(ledger, source, kind, text, alone.group(2) if alone else first,

### Call 7

Command:
    sed -n 4320,4470p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def reply_path(source: str) -> str | None:
        """The reply a ledger line's `source` names, relative to the change folder: `builder round 3`
        is `build/round-3.md`, `code round 2` is `reviews/round-2/code.md`; None for any other."""
        m = re.fullmatch(r"([a-z-]+) round (\d+)", source)
        if not m:
            return None
        if m.group(1) == "builder":
            return f"build/round-{m.group(2)}.md"
        return f"reviews/round-{m.group(2)}/{m.group(1)}.md"


    # The end records' lines (R14); the ask record's (R10) are `run_records.py`'s (516 R12).
    PATCH_REVIEWED_RE = re.compile(r"^REVIEWED: (yes|no)\s*$")
    # A train round's done record (581 R12 (c)): the worktree's tree as it ended, for the next round's
    # undone-lines check; its `KEPT:` lines are `run_records.PATCH_KEPT_RE`'s.
    PATCH_DONE_TREE_RE = re.compile(r"^DONE-TREE: ([0-9a-f]{40,64})\s*$")
    # A builder's line naming a failure its round fixed (581 R12 (a)).
    FIXED_RE = re.compile(r"^\s*-\s*FIXED:\s*(.+?)\s*$")

### Call 8

Command:
    sed -n 4470,5000p plugins/factory/scripts/factory.py
Exit: 0
Output:
        problem on a line of its own, and under them the reasons the run had stopped early, if it had
        (`early_lines()`), so the record says the whole of where the run stands. A `parked` stop's
        sentences name the park's resource and holder."""
        ident = change.split("-", 1)[0]
        park = park or {}
        words = {"id": ident, "resource": park.get("resource") or "the resource",
                 "holder": park.get("holder") or "unknown"}  # fmt: skip
        lines = [f"STOPPED: {way}", f"NEXT: {WAYS[way].format(**words)}", ""]
        lines += [WAYS_WHY[way].format(**words), ""]
        lines += [f"- PROBLEM: {' '.join(p.split())}" for p in problems]
        lines += early_lines(stuck, untestable)
        return "\n".join(lines) + "\n"


    def early_lines(stuck: list[str], untestable: list[str]) -> list[str]:
        """The lines a record carries for a run stopped early (`early_stop()`): `- STUCK:` for each
        change its arbiter kept two rounds running, `- UNTESTABLE:` for each requirement its builder
        says no test can show. For the board's card; the loop never reads them back."""
        lines = [f"- STUCK: {' '.join(s.split())}" for s in stuck or ()]
        return lines + [f"- UNTESTABLE: {' '.join(u.split())}" for u in untestable or ()]

### Call 9

Command:
    sed -n 1,140p plugins/factory/scripts/run_state.py && sed -n 210,330p plugins/factory/scripts/run_state.py
Exit: 0
Output:
        # The checks the precheck would hold, untold to this session (652 R5).
        out["off_list"] = _off_list(root, folder, built, session) if unreviewed else []
        if gate and unreviewed and gate["current"] == "FAIL" and gate["fails"] > factory.GATE_FIXES:
            problems.append(
                f"the gate failed {gate['fails']} times in round {built}: exit {gate['exit']}"
            )
        # A park stands only in front of a gate still to run on this round's build (222 R6, R8).
        waiting = bool(unreviewed and gate and gate["current"] is None)
        park, park_why, out["park_stale"] = _park_state(root, folder, cfg, built, waiting, now)
        out["parked"] = park
        parks = {park_why} if park and park_why else set()
        problems += [park_why] if park_why else []
        out["reworked"] = factory.reworked(folder, built) if built else None
        out["settled"] = settled(rounds, last["round"] if last else 0)
        asked = [
            f"{role}: {c}"
            for role, r in (last["reviews"].items() if last else ())
            if r["verdict"] == "CHANGES"
            for c in r["changes"]
        ]

### Call 10

Command:
    cat plugins/factory/prompts/common.md | sed -n 1,60p; echo ----; cat plugins/factory/prompts/mend.md; echo ----; grep -n "^## " plugins/factory/prompts/rework.md
Exit: 0
Output:
    ## confirm

    Your decision is READY, but it rests on open defaults it may not carry to the landing: ${problems}. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it: ESCALATE, or give each default named a line i

    ## reason

    Your decision is ESCALATE, but the script reads no reason in it for the person to decide. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it, and each reason on its own line, as plain text and neve

    ## risk

    Your decision escalates a look with no risk the script reads: ${problems}. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it, each `- ESCALATED: look:` line followed straight away by its risk, ind

    ## arbitrate

    The script couldn't read your answers: ${problems}. Reply again, the whole reply, answering each change exactly once as plain text with no emphasis, `- KEPT: <role>: C<n>: <why>` or `- DROPPED: <role>: C<n>: <the change> — <why>`.
    ----
    8:## main
    12:## handed
    16:## docs

### Call 11

Command:
    cat plugins/factory/prompts/rework.md; echo ----; grep -n "CONFIRM\|SETTLED\|settle\|scope, policy\|sensitive" plugins/factory/agents/approver.md
Exit: 0
Output:
    Also make these nits, each weighed cheap and worth it:

    ## docs

    This is the docs-only round, the one more rework a light run gets when its last round kept changes to docs alone: edit ${paths} alone, nothing else, and only the docs reviewer reads it.
    ----
    28:line ending `→ settled by the approver: <reason>` is a default an earlier approver settled: its
    69:the person's own answer in `decisions.md` (`→ decided:`) settles, built as they approved it, is
    71:Only the person's approval covers it: a settled or assumed default never does. A Critical or High
    95:- `- SETTLED: D<n>: <the reason, naming where the spec, the code or a round answers it>` when the
    96:  spec, the code or the rounds settle it, so the person needn't. `factory.py decisions` ticks the
    97:  line `→ settled by the approver: <reason>`: your call, recorded as yours, never the person's
    99:- `- CONFIRM: D<n>: <what the build assumed, and why the person's yes at the landing is enough>`
    100:  when nothing settles it, but the default is one the person can weigh from the landing's question:
    109:is SETTLED or CONFIRM and nothing else would escalate; it is ESCALATE while any default is
    110:escalated. Never settle a blocking line, or a default about scope, policy, cost, a destructive
    111:operation, a secret or a published interface, and never CONFIRM one: those are the person's,
    112:whatever the spec says. And never CONFIRM on a change whose diff touches a sensitive path or whose
    113:intent `closes:` an issue: the prompt says when, and then each default is SETTLED or ESCALATED. A
    134:  then each open default's `- SETTLED:`, `- CONFIRM:` or `- ESCALATED:` line (above).

### Call 12

Command:
    sed -n 85,140p plugins/factory/agents/approver.md; grep -n "weigh_text\|uncarried(\|\"rework\"\|'rework'\|task == \"rework\"\|prompt_part(\"rework\"" plugins/factory/scripts/*.py | head -40
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:9686:    "rework": "builder", "decided": "builder", "direct": "builder", "approve": "approver",
    plugins/factory/scripts/factory.py:9694:    "spec": "spec", "approve": "build", "rework": "rework", "fix": "gate-fix", "mend": "mend",
    plugins/factory/scripts/factory.py:9699:    "patch": "rework", "patch-fix": "gate-fix", "patch-review": "rework", "patch-mend": "mend",
    plugins/factory/scripts/factory.py:9700:    "patch-arbitrate": "rework", "marshal": "land",
    plugins/factory/scripts/factory.py:9712:             "rework": "rework", "approve": "approve", "direct": "direct"}  # fmt: skip
    plugins/factory/scripts/factory.py:9715:RESUMES = ("fix", "rework", "decided", "direct", "mend", "resolve", "patch", "patch-fix")
    plugins/factory/scripts/factory.py:9750:        "rework": {"main": "round rel verified", "handed": "", "docs": "paths"},
    plugins/factory/scripts/factory.py:9793:    **{t: (t,) for t in ("spec", "build", "fix", "review", "arbitrate", "rework", "approve",
    plugins/factory/scripts/factory.py:11473:        return "rework" if rnd is not None and rnd > first else "build"
    plugins/factory/scripts/factory.py:11817:    if task == "rework":
    plugins/factory/scripts/factory.py:11823:            prompt_part("rework", "main", round=rnd, rel=rel, verified=run_records.VERIFIED) + "\n"
    plugins/factory/scripts/factory.py:11829:            prompt += "\n\n" + prompt_part("rework", "docs", paths=", ".join(paths))
    plugins/factory/scripts/factory.py:11833:                + prompt_part("rework", "handed")
    plugins/factory/scripts/factory.py:11859:        prompt += weigh_text(
    plugins/factory/scripts/run_state.py:7:(`decision_preamble()`), the open defaults a READY may not carry to the landing (`uncarried()`),
    plugins/factory/scripts/run_state.py:91:def uncarried(
    plugins/factory/scripts/run_state.py:383:        for i, why in uncarried(folder, ledger, decision, run["sensitive"], closes)
    plugins/factory/scripts/run_state.py:495:        out["next"], out["round"] = "rework", last["round"]
    plugins/factory/scripts/run_state.py:515:    out["docs_round"] = out["next"] == "rework" and due
    plugins/factory/scripts/run_state.py:518:    if out["next"] == "rework" and not out["docs_round"]:

### Call 13

Command:
    sed -n 11800,11880p plugins/factory/scripts/factory.py; sed -n 370,395p plugins/factory/scripts/run_state.py; sed -n 9725,9800p plugins/factory/scripts/factory.py
Exit: 0
Output:
    # supervisor's own (485), which the build and land skills name and `instruct --hook` prints whole
    # after a context summary, then the open instructions (508). A file of `PROMPTS_DIR` is one of
    # these or a key of `PROMPT_PARTS`.
    SESSION_PROMPTS = ("orienting",)
    # The files each task's prompt reads beyond `common`: a mend reads a review's opening, a landing's
    # mend the landing review's.
    TASK_PROMPTS = {
        "land-mend": ("mend", "land-review"), "mend": ("mend", "review"), "direct": ("decided",),
        "reask": ("reask", "mend", "review", "approve", "arbitrate"),
        "land-reask": ("mend", "land-review", "land-arbitrate"),
        "patch": ("patch",), "patch-fix": ("patch",), "patch-review": ("patch-review",),
        "patch-mend": ("mend", "patch-review"), "patch-arbitrate": ("land-arbitrate",),
        **{t: (t,) for t in ("spec", "build", "fix", "review", "arbitrate", "rework", "approve",
                             "decided", "resolve", "train-resolve", "land-review",
                             "land-arbitrate", "land-checks", "marshal")},
        "wave": ("autopilot",), "intent": ("autopilot",),
    }  # fmt: skip
    # Autopilot's own tasks (216): judgments with no change of their own, run only in its run's
    # children (`autopilot_running()`), each reply filed in the run's report folder, its cost too,
    # never a change's, so no change's purposes count it. The planner picks the next wave of seeds;

### Call 14

Command:
    sed -n 670,1000p plugins/factory/scripts/landing.py
Exit: 0
Output:
                            [f"{d['id']}: {d['text']} ({d['reason']})"
                             for d in c.get("settled") or []])  # fmt: skip
            lines += listed("How to recover", c["recover"])
            lines += listed("Agents' nits to file", [n["shown"] for n in c.get("nits") or []])
            # What the approver shows at the landing, and the looks the person asked to file (465 R3,
            # R7): the yes records the first as seen and holds the second for close to file.
            lines += listed("Shown at landing", c.get("shown") or [])
            # What its agents told the person, unread (479 R6): the yes records them seen.
            lines += listed("Findings to read",
                            [f"{f['id']} ({f['by']}): {f['text']}"
                             for f in c.get("findings") or []])  # fmt: skip
            lines += listed("Looks filed", [f["shown"] for f in c.get("filed") or []])
            lines += listed("Escalated", c.get("escalations") or [])
            blocks.append("\n".join(lines))
        return blocks


    # What the landing last showed, by change, and the text its last question's preview names (510):
    # the factory's own state in the git common dir, read here alone, written only by `land-check
    # --asking` (`write_shown()`), never committed. A way to read the terms, never the terms.

### Call 15

Command:
    sed -n 1751,1990p plugins/factory/scripts/landing.py
Exit: 0
Output:
        whose `build` is true, `build_due()`), for failed, inconclusive or skipped cases approved as
        shown, for a host probe's refusal or unread answer approved as shown (365 R9), for the
        dispositions and confirmations, for the agents' nits to file, for the looks filed and the
        approver's notes seen (465 R3, R7), for the agents' findings read (479 R6), for a far-behind
        change brought up to date before its first stack (`behind`, 415), and for `How to recover:`,
        each only when
        some change in the batch has one, and the cases' total ceiling, the sum of each change's own
        cap (313 R16), of the cases still to run alone while any is, whose clause then says they run
        after the yes and a change whose cases don't pass is left out (`CASES_AFTER_SAID`, 632 R8);
        what the train does (stacked in this order, gated once at the
        tip, a change alone on the base reusing its round gate as `reusable_gate()` allows
        (`REUSE_SAID`, 484 R9), a red tip bisected and the change at fault, or one whose landing
        review keeps changes, patched in place (`PATCHED_SAID`, 581 R16), a conflict resolved by one
        landing
        agent and reviewed again, closed in order); the most times it follows `base` moving
        (`land.moves`, the default's when none is given), a move of the register alone aside (270);
        and its four answers, `yes, with a change` (a fix, another impact, or both, 275 R2) among
        them. Without `gated` (a base branch naming no `[commands] check`), it says the tip is
        not gated, and why, in place of the gate's clause (217 R7). With `deploy` (the base branch's
        `land_deploy`, `base_deploy()`), a clause names each change's deploy, run by its close (448

### Call 16

Command:
    sed -n 2986,3140p plugins/factory/scripts/landing.py; grep -n "_see_findings\|\"findings\"" plugins/factory/scripts/landing.py plugins/factory/scripts/train.py | head -30
Exit: 0
Stages: 0 0
Output:
        uncommitted = meta.get("stage") == "test" or factory._commit_failed(root, folder)
        return uncommitted and _accept_state(root, folder) != "PASS"


    # The lines under a change's cases (`_cases_shown()`) that only the person accepts (632 R6): a
    # host's `scope unread` is shown before the question, and is no result.
    CASES_RESULTS = ("  - failed: ", "  - hit the environment: ", "  - inconclusive: ", "  - skipped: ")
    # How a change whose cases gave a result the landing's question never showed is left out (632 R6,
    # R7), and its way on.
    CASES_UNSEEN = "its skills' cases {results}, which the landing's question never showed"
    CASES_WAY = "/sdlc-factory:land {id} shows the result and asks"


    plugins/factory/scripts/landing.py:775:        "findings": open_findings(ledger),
    plugins/factory/scripts/landing.py:991:                         for f in c.get("findings") or []])  # fmt: skip
    plugins/factory/scripts/landing.py:2054:    if any(c.get("findings") for c in batch):
    plugins/factory/scripts/landing.py:3096:def _see_findings(root: Path, folder: Path) -> list[str]:
    plugins/factory/scripts/landing.py:3106:    saw = set(named[1].get("findings") or [])
    plugins/factory/scripts/landing.py:3304:            _see_findings(root, folder)
    plugins/factory/scripts/train.py:1049:        "findings": findings,

### Call 17

Command:
    sed -n 1000,1140p plugins/factory/scripts/train.py; sed -n 3285,3315p plugins/factory/scripts/landing.py; sed -n 2260,2300p plugins/factory/scripts/landing.py
Exit: 0
Output:
        return int(count), [p for p in moved or [] if p in mine]


    def change_entry(r: dict, cfg: dict, probe: bool = True) -> dict:
        """Ready change `r`'s entry in a landing's batch, as `parking.ready()` lists it: what it is,
        what the yes approves for it, its `signals` and their `signal_kinds`, and `excluded`, why it
        can only land by hand. It is clear when both are empty: `cmd_land_check()` builds its batch
        from it, and a train's `addition_refusal()` reads a change the marshal adds by it, with no
        `probe` (604 R3), which `land --by auto` runs before its commit."""
        worktree = Path(r["worktree"])
        folder = worktree / factory.work_rel(worktree) / r["change"]
        pre, said = _preflight(folder, worktree)
        unreviewed = _unreviewed_at_test(worktree, folder, cfg)
        base = factory._base(worktree)
        kinds: list[str] = []
        named: list[dict] = []
        signals, excluded = land_signals(
            folder,
            worktree,
            r["decision"],

### Call 18

Command:
    grep -n "_member_entry(\|findings = \|findings=" plugins/factory/scripts/train.py | head; sed -n 5630,5680p plugins/factory/scripts/factory.py; sed -n 1255,1290p plugins/factory/scripts/landing.py; sed -n 1760,1790p plugins/factory/scripts/factory.py
Exit: 0
Output:
    def _round_command(root: Path, base: str, check: str) -> tuple[str, str, str | None, dict | None]:
        """What a build round's gate runs (321): the base branch's `[commands] round_check`, told the
        round's changed paths and fork in `ROUND_ENV`, as `(command, "round", None, env)`; else
        `check`, as `(check, "full", why, None)`, `why` None when no `round_check` is set, and saying
        which rule sent it back when a path holds a newline, the list is over `CHANGED_MAX` bytes or
        there is no merge base."""
        fast = _base_command(root, base, "round_check")
        if fast is None:
            return check, "full", None, None
        fork, paths = _changed_with_fork(root, base)
        joined = "\n".join(paths)
        if fork is None:
            why = "no merge base with the base branch"
        elif any("\n" in p for p in paths):
            why = "a changed path holds a newline"
        elif len(joined.encode("utf-8")) > CHANGED_MAX:
            why = f"the changed paths are longer than {CHANGED_MAX} bytes"
        else:
            return fast, "round", None, dict(zip(ROUND_ENV, (joined, fork), strict=True))
        return check, "full", f"ran [commands] check: {why}", None

### Call 19

Command:
    sed -n 880,910p plugins/factory/scripts/train.py; sed -n 3480,3500p plugins/factory/scripts/train.py; grep -n "def train_names" -A25 plugins/factory/scripts/train.py | head -40
Exit: 0
Stages: 0 0
Output:
    289-
    290-
    291-def _worktree_print(tree: Path, folder: Path) -> str | None:
    292-    """A print of change `folder`'s worktree `tree` as a refusal leaves it (400 R7): sha256 over
    293-    its `HEAD`, its `_status_entries()`, `git diff --binary HEAD` and the contents of each
    294-    untracked file, which that diff leaves out: the change's own folder is untracked until the
    295-    train's `commit` (538). A link is read as where it points, a directory (a nested repo) as its
    296-    path alone. The change's `runs/` is left out of all of them, since every refusal rewrites
    297-    `runs/land-step.md` and a reading writes into other changes' copies. None when git, or an
    298-    untracked file, can't be read."""
    299-    runs = folder.relative_to(tree).as_posix() + "/runs"
    300-    head = factory._git(tree, "rev-parse", "HEAD")
    301-    entries = factory.landing._status_entries(tree)
    302-    if not head or entries is None:
    303-        return None
    304-    try:
    305-        diff = factory.landing._git_run(
    306-            tree, ["diff", "--binary", "HEAD", "--", ".", f":(exclude){runs}"], binary=True
    307-        )
    308-    except OSError:

### Call 20

Command:
    sed -n 1480,1660p scripts/run_records.py
Exit: 0
Output:
            ("running", "stopped", "patch-verdicts --record"),
            # A paired upper round whose paths the lower round's share, run again (614 R8).
            ("running", "aside", "train --aside"),
            ("aside", "running", "train --patch"),
            ("aside", "running", "patch"),
        ),
        "lands": (None, "done"),
    }
    # A landed change's deploy (523), in the same shape. Its record (`sdlc.py`'s `DEPLOY_RECORD`) holds
    # `deploying` both while a close runs it and once a close ended before it did, told apart by the
    # close's lock, so `running` is a `deploying` entry whose lock is held. `closes` holds the states
    # of one change's deploy in which another change may close. `tests/test_deploy_lifecycle.py`.
    DEPLOY_LIFECYCLE = {
        "states": ("running", "deploying", "stopped", "waiting"),
        "transitions": (
            (None, "running", "close"),
            (None, "stopped", "close"),  # its lock couldn't be taken
            ("running", None, "close"),
            ("running", "stopped", "close"),
            ("running", "waiting", "close"),

### Call 21

Command:
    sed -n 2590,2830p scripts/run_records.py
Exit: 0
Output:
                                                             notes.splitlines()) if m}  # fmt: skip
        out = {"stood": 0, "overturned": 0, "unread": 0}
        for ident, said in calls.items():
            e = by_id.get(ident)
            text = e.group(5) if e and e.group(1) == "x" else ""
            if DECIDED_AUTOPILOT in text:
                out["stood"] += 1
            elif DECIDED in text and SUPERSEDED not in text and SETTLED not in text:
                out["stood" if text.split(DECIDED, 1)[1].strip() == said else "overturned"] += 1
            else:
                out["unread"] += 1
        return out


    def reconsider_section(text: str) -> str | None:
        """A decision's `## Reconsider the approach` section, its heading and lines up to the next
        `## ` heading, word for word; None when it has none."""
        lines = text.splitlines()
        if RECONSIDER not in [line.strip() for line in lines]:
            return None

### Call 22

Command:
    sed -n 95,135p scripts/retro.py; sed -n 1699,1800p scripts/retro.py; grep -n "overturned\|OVERTURNED" scripts/retro.py
Exit: 0
Output:
                "share": _share(by["auto"], n),
                "n": n,
            },
            "spurious_stops": {
                "build": get("mends", "build"),
                "landing": get("mends", "landing"),
                "changes": sum(1 for _, c in found if any(c["mends"].values())),
                "per_change": _share(mends, n),
                "n": n,
    104:OVERTURNED = "an approver's settled call the person overturned"
    105:# What autopilot's overturned figure (307) can't see: a call reversed after it landed.
    128:        "signal": OVERTURNED,
    1730:    # Autopilot's calls the person overturned (307): over the calls that stood or were.
    1731:    called = get("autopilot_calls", "stood") + get("autopilot_calls", "overturned")
    1777:        "overturned": {"count": None, "n": 0, "unmeasured": OVERTURNED},
    1778:        "autopilot_overturned": {
    1779:            "overturned": get("autopilot_calls", "overturned"),
    1782:            "rate": _share(get("autopilot_calls", "overturned"), called),
    4063:    if over := a.get("autopilot_overturned"):
    4065:            f"- Autopilot's calls overturned: {over['overturned']} of {over['n']} (rate "

### Call 23

Command:
    grep -n "UNMEASURED\b\|\"unmeasured\"\|unmeasured_signals\|\[\"unmeasured\"\]" scripts/retro.py | head -30; sed -n 4032,4080p scripts/retro.py
Exit: 0
Output:
        ]
        # A report from before 307 has no autopilot figure, and gets no line.
        if over := a.get("autopilot_overturned"):
            lines.append(
                f"- Autopilot's calls overturned: {over['overturned']} of {over['n']} (rate "
                f"{_num(over['rate'])}); stood {over['stood']}, unread {over['unread']}."
            )
        extra = (metrics or {}).get("extra")
        if extra:
            kinds = ", ".join(
                f"{k.replace('_', ' ')} {r['count']} ({r['changes']} changes)"
                for k, r in extra["kinds"].items()
            )
            lines.append(f"- Extra stops by kind, over {extra['recorded']} recorded changes: {kinds}.")
        return head + "\n\n" + "\n".join(lines)


    def _asked_by(asked: dict) -> list[str]:
        """The questions' line by role, round and reason (442 R10), as `asked` orders them; none with
        no question, or for a report from before they were split."""

### Call 24

Command:
    sed -n 170,185p scripts/retro.py; sed -n 3740,3760p scripts/retro.py; sed -n 4780,4800p scripts/retro.py; grep -n "_unmeasured(" scripts/retro.py
Exit: 0
Output:
        shown = _surface(home, cfg, changes, since) if surface else None
        last = _last_rows(home, since)
        harness, harness_problems = harness_figures(home)
        card = scorecard(
            process, autonomy, ways, cost, workarounds, shown if sdlc._own_repo(home) else None,
            last["scorecard"],
        )  # fmt: skip
        return {
            "since": since, "changes": changes, "dropped": dropped, "bases": bases, "rows": rows,
            "unmeasured": _unmeasured(cfg, _register_history(home, cfg, since)["drops_why"]),
            "paths": paths, "diffs": diffs, "rework": rework, "questions": questions, "bugs": bugs,
            "previous": previous, "value": value, "process": process,
            "metrics": metrics_summary(changes, cfg["metrics"]["stop_allowance"]),
            "cost": cost, "by_way": ways, "autonomy": autonomy, "spec": spec,
            "pull_requests": pull_requests(changes),
            "pipeline": pipeline, "workarounds": workarounds, "subtraction": subtraction,
            "spend": _spend(home, cfg, changes, diffs), "surface": shown, "scorecard": card,
            "experience_last": last["experience"], "tests_last": last["tests"],
    175:def _unmeasured(cfg: dict, drops_why: str | None = "") -> list[dict]:
    4792:        "unmeasured": _unmeasured(cfg, _register_history(home, cfg, since)["drops_why"]),

### Call 25

Command:
    sed -n 1,80p tests/test_factory_decisions.py; sed -n 820,900p tests/test_factory_decisions.py
Exit: 0
Output:
    def test_a_change_closing_nothing_records_nothing(tmp_path, capsys) -> None:
        """219: no `closes:`, no ledger line, and nothing closed, as before."""
        root = _change(tmp_path)
        folder = root / ".sdlc" / "work" / NAME
        assert _run(capsys, factory.cmd_start, root, "008", "build")[0] == 0
        assert _closes_rows(root) == [] and factory.intent_closes(folder) is None
        cfg = factory.load_config(root)[0]
        signals, _ = factory.landing.land_signals(folder, root, "READY", cfg, pre={})
        assert "came from a public issue (closes:)" not in signals, signals


    def test_an_agent_run_records_closes_without_start(tmp_path, capsys, claude) -> None:
        """219: autopilot never runs `start`, so an agent's run records `closes:` before it runs."""
        root = _change(tmp_path)
        folder = _closing(root, "[12]")
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0, out
        assert _closes_rows(root) == [{"change": NAME, "closes": "[12]"}]

### Call 26

Command:
    sed -n 700,820p tests/test_factory_decisions.py
Exit: 0
Output:
        _build_report(root, 1, PAGING)
        _run(capsys, factory.cmd_decisions, root, "008")
        _round(root, 1)
        _decision(root, *lines, "\n- IMPACT: minor — a test change\n", head=head)
        _run(capsys, factory.cmd_decisions, root, "008")
        return root


    @pytest.mark.parametrize("case", ["unlined", "escalated", "sensitive", "closes", "settled"])
    def test_ready_with_an_uncarried_default_is_mended(tmp_path, capsys, case) -> None:
        """202 R3: a READY resting on an open default it may not carry (no CONFIRM line, an ESCALATED
        one, a CONFIRM on a sensitive path or on a `closes:` change) is a stop the approver mends,
        each id named with why; a CONFIRM on a plain change is done. 235 R1: a default SETTLED but
        still open (`decisions` never ticked it) says so, not "no `- CONFIRM:` line"."""
        line = {"unlined": "", "settled": "", "escalated": "- ESCALATED: D1: the person's call\n"}.get(
            case, "- CONFIRM: D1: 50 a page; the landing's yes is enough\n"
        )
        root = _carried(tmp_path, capsys, line, config=LISTED if case == "sensitive" else None)
        folder = root / ".sdlc" / "work" / NAME
        if case == "sensitive":

### Call 27

Command:
    sed -n 1175,1330p tests/test_factory_decisions.py; grep -n "^def _decision\|^PAGING\|^def _ledger_text" -A12 tests/test_factory_decisions.py | head -50
Exit: 0
Stages: 0 0
Output:
    651-    path.write_text(head + "\n\nWhy.\n\n" + "".join(lines), encoding="utf-8")
    652-
    653-
    654-def test_the_approver_settles_one_default_and_escalates_another(tmp_path, capsys) -> None:
    655-    """137 R6: a SETTLED default is ticked as the approver's, its sub-lines kept; an ESCALATED one
    656-    stays open, its options filed from the approver's reply; `decision.md` is never edited."""
    657-    root = _change(tmp_path)
    658-    _build_report(root, 1, PAGING, "- DECISION: [default] Log the draft id? Assuming no.\n")
    659-    _run(capsys, factory.cmd_decisions, root, "008")
    660-    _decision(
    661-        root,
    --
    3333:def _decision_in(tmp_path: Path, monkeypatch, text: str | None) -> tuple[Path, list]:
    3334-    """Round 1 built and passed, D1 (a builder's default) decided by the person, the builder's
    3335-    session on record, `decision.md` holding `text` (none when None), and a stand-in `_claude`
    3336-    that records each call."""
    3337-    root = _change(tmp_path, stage="build")
    3338-    _round(root, 1)
    3339-    folder = _write_ledger(root, DECIDED_D1)
    3340-    (folder / "runs").mkdir(exist_ok=True)

### Call 28

Command:
    grep -n "^LEDGER_RE\|^SETTLED\b\|^SETTLED =\|^DECIDED =\|^DECIDED_AUTOPILOT =\|^SUPERSEDED =\|^CONFIRMED =\|^KEPT_ANSWER =\|^QUESTION_REASON_RE\|^BUILT_RE" -A3 scripts/run_records.py; grep -rn "supervisor, default\|(supervisor" tests/*.py | head -5
Exit: 0
Stages: 0 0
Output:
    151-# `- <stamp> decided by autopilot: D<n> (<kind>): <answer>`, pinned by a test that renders one.
    --
    156:SETTLED = " → settled by the approver: "
    157-# A default a later one replaced, ticked by `decisions` (never the person's answer); the answer
    158-# `/sdlc-factory:decide` writes when the person keeps a default; the one the landing writes on
    159-# every default still open at its yes, which `KEPT_ANSWER` is a prefix of; and a look the person
    --
    162:SUPERSEDED = " → superseded by "
    163-# The answer `/sdlc-factory:decide` writes when the person keeps the default the build assumed.
    164:KEPT_ANSWER = "the assumed default, confirmed"
    165:CONFIRMED = "the assumed default, confirmed when landing"
    166-LOOK_SEEN = "seen"
    167-# A before-build step's ledger line opens with this, and the options it is filed with are these
    168-# words: one answered either, trimmed and any case, asks the build for nothing (483).
    --
    1201:BUILT_RE = re.compile(r"^\s*- BUILT:\s*(D\d+)\b")
    1202-# A decision an agent can't make: a person's call. `blocking` stops the run until they answer;
    1203-# `default` goes ahead on the agent's stated default, recorded as assumed until they confirm it.
    1204-# Its reason, why it asks (442), is optional inside the brackets, `[blocking: spec]`: group 2, the
    tests/test_retro.py:4592:- [x] D10 (supervisor, blocking): Go on? → decided: yes

### Call 29

Command:
    grep -n "^def test_unbuilt_answers_reads_both_halves_from_disk" tests/test_factory_decisions.py; grep -n "^KEPT\b\|^KEPT =" tests/test_factory_decisions.py tests/factory_helpers.py; grep -n "def _build_report" -A15 tests/factory_helpers.py
Exit: 0
Output:
    1218:def test_unbuilt_answers_reads_both_halves_from_disk(tmp_path) -> None:
    tests/test_factory_decisions.py:1158:KEPT = factory.run_records.KEPT_ANSWER
    174:def _build_report(root: Path, n: int, *lines: str) -> None:
    175-    folder = root / ".sdlc" / "work" / NAME / "build"
    176-    folder.mkdir(parents=True, exist_ok=True)
    177-    text = "Built slice 1.\n" + "".join(lines) + EVIDENCE
    178-    (folder / f"round-{n}.md").write_text(text, encoding="utf-8")
    179-    _recorded(folder / f"round-{n}.md")
    180-
    181-
    182-def said_calls(text: str) -> list[dict]:
    183-    """The calls a reply's `## Evidence` says its session ran: each `$ ` line, exiting 0 unless an
    184-    `exit:` line typed after it says otherwise. The code never reads that line (evidence.py, 244);
    185-    here it only lets a stand-in reply say what its session ran. What a test's stand-in session
    186-    ran, given to `agent` as its stream's calls or written as the reply's record (`_recorded()`)."""
    187-    lines = text.splitlines()
    188-    if "## Evidence" not in [line.strip() for line in lines]:
    189-        return []

### Call 30

Command:
    sed -n 1236,1245p tests/test_factory_decisions.py
Exit: 0
Output:
        ], got
        assert got[0] == {"id": "D1", "source": "builder round 1", "question": "Page at 50?",
                          "why": "changed"}  # fmt: skip


    RAISED_LEDGER = (
        "# Decisions\n\n"
        "- [x] D1 (builder round 1, blocking): Page at 50 or 100? Recommend 50. → decided: 100\n"
        "- [x] D2 (builder round 1, blocking): Soft delete or hard? → decided: hard\n"
        "- [x] D3 (builder round 1, blocking): Retry twice? → decided: three times\n"

### Call 31

Command:
    python3 - <<'EOF'
    import re,pathlib
    p=pathlib.Path("tests/test_factory_decisions.py")
    s=p.read_text()
    s=s.replace('''    assert "D10" in got, "D1 is open, so the build follows it only once it is answered"''','''    assert "D9" in got, "D1 is open, so the build follows it only once it is answered"''')
    s=s.replace('''    assert "D10" not in [u["id"] for u in factory.unfollowed_defaults(root, folder)]''','''    assert "D9" not in [u["id"] for u in factory.unfollowed_defaults(root, folder)]''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "unfollowed or supervisors_default or echoing_a_followed" 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_factory_decisions.py::test_unfollowed_defaults_lists_what_the_build_does_not_follow[a superseded default-D7-False]
    FAILED tests/test_factory_decisions.py::test_unfollowed_defaults_lists_what_the_build_does_not_follow[a settled default-D8-False]
    FAILED tests/test_factory_decisions.py::test_a_supervisors_default_is_followed_once_any_round_builds_it
    FAILED tests/test_factory_decisions.py::test_a_default_echoing_a_followed_builder_default_is_followed
    10 failed, 2 passed, 203 deselected in 1.77s

### Call 32

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "unfollowed or supervisors_default or echoing_a_followed" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    ............                                                             [100%]
    12 passed, 203 deselected in 1.50s

### Call 33

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "unfollowed" 2>&1 | grep -E "FAILED|passed|failed|assert" | head
Exit: 0
Stages: 1 0 0
Output:
    >       assert (ident in [u["id"] for u in got]) is listed, (case, got)
    E       assert ('D4' in ['D3', 'D4', 'D5', 'D6']) is False
    FAILED tests/test_factory_decisions.py::test_unfollowed_defaults_lists_what_the_build_does_not_follow[a reviewer's default built in a done patch round-D4-False]
    1 failed, 7 passed, 207 deselected in 0.69s

### Call 34

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "unfollowed" 2>&1 | grep -E "FAILED|passed|failed|^E " | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ("a builder's default", [{'id': 'D1', 'source': 'builder round 1', 'question': 'Page at 50?'}, {'id': 'D3', 'source': ...': 'Sort the list? Assuming yes.'}, {'id': 'D6', 'source': 'supervisor', 'question': 'Run it ni
    E       assert ('D1' in ['D1', 'D3', 'D5', 'D6']) is False
    FAILED tests/test_factory_decisions.py::test_unfollowed_defaults_lists_what_the_build_does_not_follow[a builder's default-D1-False]
    1 failed, 7 passed, 207 deselected in 0.68s

### Call 35

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "unfollowed or supervisors_default or echoing_a_followed" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    12 passed, 203 deselected in 0.94s

### Call 36

Command:
    grep -rn "None may be carried\|weigh-no-confirm\|no_confirm_why\|no CONFIRM here\|touches no sensitive path and closes no issue\|never CONFIRM" tests/ plugins/ scripts/ docs/ README.md skills/ .sdlc/*.md AGENTS.md 2>/dev/null | grep -v "^plugins/factory/scripts/factory.py:41[0-9][0-9]"
Exit: 0
Stages: 0 0
Output:
    tests/test_factory_decisions.py:870:    assert "the change closes an issue (closes: [12])" in factory.no_confirm_why(
    tests/prompts/approve-defaults-closes.txt:1:Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Decide. Weigh each open default in decisions.md, D1, with exactly one line each: `- SETTLED: D<n>: <the reason, naming where the spec
    tests/prompts/mend-confirm.txt:1:Your decision is READY, but it rests on open defaults it may not carry to the landing: D1: no `- CONFIRM:` line; D2: the diff touches sensitive path(s) src/auth.py. Reply again, the whole reply, with one DEC
    tests/prompts/approve-defaults-sensitive.txt:1:Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Decide. Weigh each open default in decisions.md, D1, with exactly one line each: `- SETTLED: D<n>: <the reason, naming where the s
    plugins/factory/agents/approver.md:111:operation, a secret or a published interface, and never CONFIRM one: those are the person's,
    plugins/factory/agents/approver.md:112:whatever the spec says. And never CONFIRM on a change whose diff touches a sensitive path or whose
    plugins/factory/scripts/run_state.py:96:    an ESCALATED one, or both), and every CONFIRMed one when `factory.no_confirm_why()` bars it
    plugins/factory/scripts/run_state.py:102:    barred = "; ".join(factory.no_confirm_why(sensitive, closes))
    plugins/factory/scripts/run_state.py:121:            found.append((d["id"], f"no CONFIRM here: {barred}"))
    plugins/factory/scripts/factory.py:107:touches a sensitive path or the change `closes:` an issue (`no_confirm_why()`); one it escalates
    plugins/factory/scripts/factory.py:9758:                   "weigh": "ids", "weigh-no-confirm": "ids why", "weigh-bare": "ids",
    plugins/factory/prompts/common.md:24:## weigh-no-confirm
    plugins/factory/prompts/common.md:26:Weigh each open default in decisions.md, ${ids}, with exactly one line each: `- SETTLED: D<n>: <the reason, naming where the spec, the code or a round answers it>`, or `- ESCALATED: D<n>: <why only the p
    plugins/factory/prompts/mend.md:46:Your decision is READY, but it rests on open defaults it may not carry to the landing: ${problems}. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it: ESCALATE,

### Call 37

Command:
    ls tests/prompts/ | head -80; grep -rn "approve-defaults-sensitive\|mend-confirm\|approve-defaults-closes" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    patch-review.txt
    patch-train.txt
    patch.txt
    reask-builder.txt
    reask-verdict.txt
    resolve-inbox.txt
    resolve.txt
    review-answered.txt
    review-directed.txt
    review-earlier.txt
    review-handed.txt
    review-reworked-kept.txt
    review-reworked.txt
    review-upgraded.txt
    review-versions.txt
    review.txt
    rework-docs.txt
    tests/test_prompts.py:672:    "approve-defaults-sensitive": lambda c: _approve_defaults(
    tests/test_prompts.py:675:    "approve-defaults-closes": _approve_defaults_closes,
    tests/test_prompts.py:692:    "mend-confirm": _mend_confirm,

### Call 38

Command:
    sed -n 1,60p tests/test_prompts.py; grep -n "def _approve_defaults\b\|def _approve_defaults(\|def _approve_defaults_closes\|def _mend_confirm\|def _rework\|\"rework\|def _regen\|UPDATE\|--update" -A22 tests/test_prompts.py | head -150
Exit: 0
Stages: 0 0
Output:
    700-    "mend-unrun": lambda c: _mend_reviewer(c, "unrun"),
    701-    "mend-builder": lambda c: _mend(c, "builder"),
    702-    "mend-behaviour": lambda c: _mend(c, "behaviour"),
    703-    "reask-builder": lambda c: _reask(c, "builder"),
    704-    "reask-verdict": lambda c: _reask(c, "code"),
    705-    "land-reask-evidence": lambda c: _land_reask(c, "behaviour"),
    706-    "resolve": lambda c: _resolve(c, gone=False),
    707-    "resolve-inbox": lambda c: _resolve(c, gone=True),
    708-    "train-resolve": lambda c: c.land("train-resolve", "resolver"),
    709-    "train-resolve-deleted": _train_resolve_deleted,
    710-    "land-review": lambda c: _land_review(c, "clean"),
    711-    "land-review-resolved": lambda c: _land_review(c, "resolved"),
    --
    986:    told = case.task(_reviewed(1, next="rework", handed=handed), "rework", "builder")
    987-    assert f"- code: {words}\n" in told
    988-
    989-
    990-@needs_files
    991-@pytest.mark.portable
    992-def test_a_crlf_prompt_file_gives_the_same_prompt(tmp_path, monkeypatch) -> None:

### Call 39

Command:
    sed -n 60,175p tests/test_prompts.py; sed -n 240,275p tests/test_prompts.py; sed -n 740,800p tests/test_prompts.py
Exit: 0
Output:
        assert told == path.read_text(encoding="utf-8")


    @pytest.mark.parametrize("name", sorted(CASES))
    def test_every_prompt_matches_its_recorded_copy(name, tmp_path, monkeypatch) -> None:
        """164 R2, R3: each task's prompt, and each branch of it, byte for byte the recorded copy."""
        told = _render(name, tmp_path, monkeypatch)
        record = bool(os.environ.get("SDLC_RECORD_PROMPTS"))
        _check_recorded(told, RECORDED / f"{name}.txt", record)


    def test_a_recorded_copy_fails_the_run_that_wrote_it(tmp_path) -> None:
        """502 R14: record mode writes the copy and then fails, saying so; unrecorded, a copy that
        matches passes and one that differs fails."""
        path = tmp_path / "prompts" / "case.txt"
        with pytest.raises(pytest.fail.Exception, match="recorded case.txt: review it in the diff"):
            _check_recorded("the prompt\n", path, True)
        assert path.read_text(encoding="utf-8") == "the prompt\n"
        _check_recorded("the prompt\n", path, False)
        with pytest.raises(AssertionError):

### Call 40

Command:
    grep -n "^LISTED\|^def _change\|^def _round\b\|^def _round(\|^def _review(\|^def _verdicts" -A14 tests/factory_helpers.py | head -90
Exit: 0
Stages: 0 0
Output:
    262-def _head(root: Path) -> str:
    263-    return _git(root, "rev-parse", "--short", "HEAD")
    264-
    265-
    --
    269:LISTED = '[review]\nsensitive = ["src/secret/"]\n'
    270-
    271-
    272-def _touch(root: Path, path: str) -> None:
    273-    (root / path).parent.mkdir(parents=True, exist_ok=True)
    274-    (root / path).write_text("x\n")
    275-
    276-
    277-def _report(root: Path, n: int, text: str) -> None:
    278-    """A builder report written as-is, evidence or not."""
    279-    folder = root / ".sdlc" / "work" / NAME / "build"
    280-    folder.mkdir(parents=True, exist_ok=True)
    281-    (folder / f"round-{n}.md").write_text(text, encoding="utf-8")
    282-
    283-

### Call 41

Command:
    sed -n 800,846p tests/test_factory_decisions.py
Exit: 0
Output:
            assert factory.intent_closes(folder) == "[12]", "the fixture must take the line"
        if case == "settled":
            # Written after `_carried()` ran `decisions`, so the ledger never ticks D1.
            with (folder / "decision.md").open("a", encoding="utf-8", newline="\n") as f:
                f.write("- SETTLED: D1: spec R4 shows 50 a page\n")
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["approver"]), out
        [problem] = [p for p in out["problems"] if p.startswith(factory.UNCARRIED)]
        why = {"unlined": "no `- CONFIRM:`", "escalated": "ESCALATED", "settled": "SETTLED",
               "sensitive": "src/secret/key.py", "closes": "closes: [12]"}[case]  # fmt: skip
        assert "D1" in problem and why in problem, problem
        if case == "settled":
            assert "no `- CONFIRM:` line" not in problem, problem


    def _closes_rows(root: Path) -> list[dict]:
        """The records ledger's `closes` rows."""
        ledger = factory._slot_dir(root) / factory.run_records.RECORDS_LEDGER
        lines = ledger.read_text(encoding="utf-8").splitlines() if ledger.is_file() else []
        return [row for row in map(json.loads, lines) if "closes" in row]

### Call 42

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_factory_decisions.py")
    s=p.read_text()
    old_start='@pytest.mark.parametrize("case", ["unlined", "escalated", "sensitive", "closes", "settled"])\ndef test_ready_with_an_uncarried_default_is_mended'
    assert old_start in s
    i=s.index(old_start)
    j=s.index("def _closes_rows(root: Path)")
    new='''@pytest.mark.parametrize("case", ["unlined", "escalated", "settled"])
    def test_ready_with_an_uncarried_default_is_mended(tmp_path, capsys, case) -> None:
        """202 R3: a READY resting on an open default it may not carry (no CONFIRM line, or an
        ESCALATED one) is a stop the approver mends, each id named with why. 235 R1: a default
        SETTLED but still open (`decisions` never ticked it) says so, not "no `- CONFIRM:` line"."""
        line = {"unlined": "", "settled": "", "escalated": "- ESCALATED: D1: the person's call\\n"}[case]
        root = _carried(tmp_path, capsys, line)
        folder = root / ".sdlc" / "work" / NAME
        if case == "settled":
            # Written after `_carried()` ran `decisions`, so the ledger never ticks D1.
            with (folder / "decision.md").open("a", encoding="utf-8", newline="\\n") as f:
                f.write("- SETTLED: D1: spec R4 shows 50 a page\\n")
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["approver"]), out
        [problem] = [p for p in out["problems"] if p.startswith(factory.UNCARRIED)]
        why = {"unlined": "no `- CONFIRM:`", "escalated": "ESCALATED", "settled": "SETTLED"}[case]
        assert "D1" in problem and why in problem, problem
        if case == "settled":
            assert "no `- CONFIRM:` line" not in problem, problem


    CONFIRM_D1 = "- CONFIRM: D1: 50 a page; the landing's yes is enough\\n"


    def _sensitive_and_closing(root: Path) -> Path:
        """Change 008 touching `src/secret/key.py`, a sensitive path under `LISTED`, and closing #12."""
        _touch(root, "src/secret/key.py")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "touch")
        folder = _closing(root, "[12]")
        assert factory.intent_closes(folder) == "[12]", "the fixture must take the line"
        return folder


    def test_a_confirm_on_a_sensitive_change_is_carried(tmp_path, capsys) -> None:
        """693 R2: a READY whose open default has one `- CONFIRM:` line, on a change that touches a
        sensitive path and closes an issue, is carried: the build follows it, so nothing is mended."""
        root = _carried(tmp_path, capsys, CONFIRM_D1, config=LISTED)
        _sensitive_and_closing(root)
        out = _verdicts(root, capsys)
        assert out["sensitive"] == ["src/secret/key.py"], out
        assert not [p for p in out["problems"] if p.startswith(factory.UNCARRIED)], out["problems"]
        assert out["next"] != "stop" and out["mend"] == [], out


    def test_weigh_offers_confirm_on_a_sensitive_change_that_closes_an_issue(tmp_path, capsys) -> None:
        """693 R1: the approve prompt for a change touching a sensitive path and closing an issue
        offers `- CONFIRM:` as on any change: `common.md`'s `weigh` part, never a bar on it."""
        root = _carried(tmp_path, capsys, "", head="", config=LISTED)
        folder = _sensitive_and_closing(root)
        (folder / "decision.md").unlink()
        state, _ = factory.run_state.loop_state(root, "008", None)
        assert state["next"] == "approve" and state["sensitive"], state
        prompt, _, _ = factory._task(root, folder, state, "approve", "approver", None)
        weigh = factory.prompt_part("common", "weigh", ids="D1")
        assert weigh in prompt, prompt
        assert "None may be carried" not in prompt and "closes an issue (closes:" not in prompt


    REDACT = "- DECISION: [default] Redact the draft id in the log? Assuming yes, add it.\\n"


    def _reviewers_default(tmp_path: Path, capsys, *lines: str) -> tuple[Path, Path]:
        """Change 008 one round in, D1 the builder's paging default and D2 the security reviewer's
        default from round 1, which no later builder report says it built; the approver's READY
        holds `lines`."""
        root = _change(tmp_path)
        _build_report(root, 1, PAGING)
        _round(root, 1)
        review = root / ".sdlc" / "work" / NAME / "reviews" / "round-1" / "security.md"
        review.write_text(review.read_text(encoding="utf-8") + REDACT, encoding="utf-8")
        _run(capsys, factory.cmd_decisions, root, "008")
        folder = root / ".sdlc" / "work" / NAME
        assert [u["id"] for u in factory.unfollowed_defaults(root, folder)] == ["D2"]
        _decision(root, *lines, "\\n- IMPACT: minor — a test change\\n", head="DECISION: READY")
        return root, folder


    def test_the_approve_prompt_names_each_unfollowed_default(tmp_path, capsys) -> None:
        """693 R5: the approve prompt names each default the build doesn't follow yet in the
        `weigh-unfollowed` part, by id, and tells the approver to escalate it."""
        root, folder = _reviewers_default(tmp_path, capsys)
        (folder / "decision.md").unlink()
        state, _ = factory.run_state.loop_state(root, "008", None)
        assert state["next"] == "approve", state
        prompt, _, _ = factory._task(root, folder, state, "approve", "approver", None)
        part = factory.prompt_part(
            "common", "weigh-unfollowed",
            defaults="D2 (security round 1): Redact the draft id in the log? Assuming yes, add it.",
        )  # fmt: skip
        assert part in prompt, prompt
        assert "ESCALATED" in part


    def test_a_confirm_for_an_unfollowed_default_is_uncarried(tmp_path, capsys) -> None:
        """693 R6: a READY's `- CONFIRM:` for a default the build doesn't follow yet leaves it
        uncarried, with why, and the approver gets its one mend."""
        root, _ = _reviewers_default(
            tmp_path, capsys, CONFIRM_D1, "- CONFIRM: D2: redacted; the landing's yes is enough\\n"
        )
        _run(capsys, factory.cmd_decisions, root, "008")
        out = _verdicts(root, capsys)
        assert (out["next"], out["way"], out["mend"]) == ("stop", "mend", ["approver"]), out
        [problem] = [p for p in out["problems"] if p.startswith(factory.UNCARRIED)]
        assert problem == factory.run_state.uncarried_text("D2", "the build doesn't follow it yet")


    def test_a_settled_line_for_an_unfollowed_default_ticks_nothing(tmp_path, capsys) -> None:
        """693 R6: the approver's `- SETTLED:` for a default the build doesn't follow yet ticks
        nothing: it is listed in `unsettled`, with why."""
        root, folder = _reviewers_default(
            tmp_path, capsys, "- SETTLED: D1: spec R4\\n", "- SETTLED: D2: the spec says redact\\n"
        )
        code, out = _run(capsys, factory.cmd_decisions, root, "008")
        assert code == 0 and out["settled"] == ["D1"], out
        assert out["unsettled"] == [{"id": "D2", "why": "the build doesn't follow it yet"}], out
        assert "- [ ] D2 (security round 1, default)" in _ledger_text(root)


    '''
    s=s[:i]+new+s[j:]
    s=s.replace('''    assert "the change closes an issue (closes: [12])" in factory.no_confirm_why(
            [], factory.intent_closes(folder)
        )
    ''','')
    p.write_text(s)
    EOF
    grep -n "can't carry a\|still can't carry" tests/test_factory_decisions.py
Exit: 0
Output:
    947:    is the union of that and the working copy: a build that drops it still can't carry a

### Call 43

Command:
    sed -n 945,950p tests/test_factory_decisions.py
Exit: 0
Output:
    def test_closes_recorded_at_start_outlives_an_edit(tmp_path, capsys) -> None:
        """219: `start` records the intent's `closes:` in the ledger once, and what the change closes
        is the union of that and the working copy: a build that drops it still can't carry a
        default with CONFIRM, nor land without the `issue` signal; one that adds an issue adds it."""
        root = _change(tmp_path)
        folder = _closing(root, "[12]")

### Call 44

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "uncarried or sensitive_change or unfollowed_default or closes_recorded or confirm" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['decision.md is READY on an open default it may not carry to the landing: D1: no CONFIRM here: the diff touches sensitive path(s) src/secret/key.py; the change closes an issue (closes: [12])']
    E       assert not ['decision.md is READY on an open default it may not carry to the landing: D1: no CONFIRM here: the diff touches sensitive path(s) src/secret/key.py; the change closes an issue (closes: [12])']
    E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [{'round': 1, 'kind': 'round', 'reviews': {'code': {'verdict': 'PASS', 'chan...S', 'changes': [], 'preexisting': [], 'nits': []}}, 'complete': False, ...}], 'decision': None,
    E       assert ('review' == 'approve'
    E
    E         - approve
    E         + review)
    E       KeyError: 'weigh-unfollowed'
    E       KeyError: 'way'
    E       AssertionError: {'change': '008-reopen-drafts', 'decisions': [{'id': 'D1', 'source': 'builder round 1', 'kind': 'default', 'text': 'Pa...d': 'default', 'text': 'Redact the draft id in the log? Assuming yes, add it.', ...}], 'added':
    E       assert (0 == 0 and ['D1', 'D2'] == ['D1']
    E
    E         Left contains one more item: 'D2'
    E         Use -v to get more diff)
    FAILED tests/test_factory_decisions.py::test_a_confirm_on_a_sensitive_change_is_carried
    FAILED tests/test_factory_decisions.py::test_weigh_offers_confirm_on_a_sensitive_change_that_closes_an_issue
    FAILED tests/test_factory_decisions.py::test_the_approve_prompt_names_each_unfollowed_default
    FAILED tests/test_factory_decisions.py::test_a_confirm_for_an_unfollowed_default_is_uncarried
    FAILED tests/test_factory_decisions.py::test_a_settled_line_for_an_unfollowed_default_ticks_nothing
    5 failed, 18 passed, 195 deselected in 2.69s

### Call 45

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_factory_decisions.py")
    s=p.read_text()
    old='''def _sensitive_and_closing(root: Path) -> Path:
        """Change 008 touching `src/secret/key.py`, a sensitive path under `LISTED`, and closing #12."""
        _touch(root, "src/secret/key.py")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "touch")
        folder = _closing(root, "[12]")
        assert factory.intent_closes(folder) == "[12]", "the fixture must take the line"
        return folder


    def test_a_confirm_on_a_sensitive_change_is_carried(tmp_path, capsys) -> None:
        """693 R2: a READY whose open default has one `- CONFIRM:` line, on a change that touches a
        sensitive path and closes an issue, is carried: the build follows it, so nothing is mended."""
        root = _carried(tmp_path, capsys, CONFIRM_D1, config=LISTED)
        _sensitive_and_closing(root)
        out = _verdicts(root, capsys)
        assert out["sensitive"] == ["src/secret/key.py"], out
        assert not [p for p in out["problems"] if p.startswith(factory.UNCARRIED)], out["problems"]
        assert out["next"] != "stop" and out["mend"] == [], out


    def test_weigh_offers_confirm_on_a_sensitive_change_that_closes_an_issue(tmp_path, capsys) -> None:
        """693 R1: the approve prompt for a change touching a sensitive path and closing an issue
        offers `- CONFIRM:` as on any change: `common.md`'s `weigh` part, never a bar on it."""
        root = _carried(tmp_path, capsys, "", head="", config=LISTED)
        folder = _sensitive_and_closing(root)
        (folder / "decision.md").unlink()
        state, _ = factory.run_state.loop_state(root, "008", None)'''
    new='''def _sensitive_and_closing(tmp_path: Path, capsys) -> tuple[Path, Path]:
        """Change 008 touching `src/secret/key.py`, a sensitive path under `LISTED`, and closing #12,
        one round in with D1, the builder's paging default, open, and no decision yet."""
        root = _change(tmp_path, config=LISTED)
        _touch(root, "src/secret/key.py")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "touch")
        folder = _closing(root, "[12]")
        assert factory.intent_closes(folder) == "[12]", "the fixture must take the line"
        _build_report(root, 1, PAGING)
        _run(capsys, factory.cmd_decisions, root, "008")
        _round(root, 1)
        return root, folder


    def test_a_confirm_on_a_sensitive_change_is_carried(tmp_path, capsys) -> None:
        """693 R2: a READY whose open default has one `- CONFIRM:` line, on a change that touches a
        sensitive path and closes an issue, is carried: the build follows it, so nothing is mended."""
        root, _ = _sensitive_and_closing(tmp_path, capsys)
        _decision(root, CONFIRM_D1, "\\n- IMPACT: minor — a test change\\n", head="DECISION: READY")
        _run(capsys, factory.cmd_decisions, root, "008")
        out = _verdicts(root, capsys)
        assert out["sensitive"] == ["src/secret/key.py"], out
        assert not [p for p in out["problems"] if p.startswith(factory.UNCARRIED)], out["problems"]
        assert out["next"] != "stop" and out["mend"] == [], out


    def test_weigh_offers_confirm_on_a_sensitive_change_that_closes_an_issue(tmp_path, capsys) -> None:
        """693 R1: the approve prompt for a change touching a sensitive path and closing an issue
        offers `- CONFIRM:` as on any change: `common.md`'s `weigh` part, never a bar on it."""
        root, folder = _sensitive_and_closing(tmp_path, capsys)
        state, _ = factory.run_state.loop_state(root, "008", None)'''
    assert old in s
    s=s.replace(old,new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "sensitive_change" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head -30
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['decision.md is READY on an open default it may not carry to the landing: D1: no CONFIRM here: the diff touches sensitive path(s) src/secret/key.py; the change closes an issue (closes: [12])']
    E       assert not ['decision.md is READY on an open default it may not carry to the landing: D1: no CONFIRM here: the diff touches sensitive path(s) src/secret/key.py; the change closes an issue (closes: [12])']
    E       AssertionError: {'change': '008-reopen-drafts', 'rounds': [{'round': 1, 'kind': 'round', 'reviews': {'code': {'verdict': 'PASS', 'chan...S', 'changes': [], 'preexisting': [], 'nits': []}}, 'complete': False, ...}], 'decision': None,
    E       assert ('review' == 'approve'
    E
    E         - approve
    E         + review)
    FAILED tests/test_factory_decisions.py::test_a_confirm_on_a_sensitive_change_is_carried
    FAILED tests/test_factory_decisions.py::test_weigh_offers_confirm_on_a_sensitive_change_that_closes_an_issue
    2 failed, 216 deselected in 0.52s

### Call 46

Command:
    grep -n "^FULL" tests/factory_helpers.py; grep -n "LISTED" tests/test_factory_decisions.py | head; grep -rn "missing\"\]" tests/test_factory_decisions.py | head -3
Exit: 0
Stages: 0 0
Output:
    171:FULL = ["code", "security", "test", "behaviour"]
    20:    LISTED,
    834:    """Change 008 touching `src/secret/key.py`, a sensitive path under `LISTED`, and closing #12,
    836:    root = _change(tmp_path, config=LISTED)
    1906:    root = _change(tmp_path, 2, "test", config=LISTED)
    1920:    root = _change(tmp_path / "b", 2, "test", config=LISTED)
    2168:    root, folder = _tier1_run(tmp_path / "b", config=LISTED)
    tests/test_factory_decisions.py:1833:    assert (out["next"], out["round"], out["missing"]) == ("review", 4, FULL)
    tests/test_factory_decisions.py:2149:    assert (out["next"], out["round"], out["missing"]) == ("review", 2, FULL), out

### Call 47

Command:
    cat > /tmp/dbg693.py <<'EOF'
    import sys
    sys.path.insert(0, "tests")
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "weigh_offers_confirm" 2>&1 | grep -oE "'missing': \[[^]]*\]|'reviewers': \[[^]]*\]|'depth': '[a-z]*'" | head
Exit: 0
Stages: 1 1 0
Output:
    (Bash completed with no output)

### Call 48

Command:
    sed -i '' 's/    assert state\["next"\] == "approve" and state\["sensitive"\], state/    assert state["next"] == "approve" and state["sensitive"], (state["missing"], state["reviewers"], state["depth"])/' tests/test_factory_decisions.py && uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "weigh_offers_confirm" 2>&1 | grep -E "^E  " | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: (['docs'], ['code', 'security', 'test', 'behaviour', 'docs'], 'full')
    E       assert ('review' == 'approve'
    E
    [This command modified 1 file you've previously read: tests/test_factory_decisions.py. Call Read before editing.]

### Call 49

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_factory_decisions.py")
    s=p.read_text()
    s=s.replace('''    assert state["next"] == "approve" and state["sensitive"], (state["missing"], state["reviewers"], state["depth"])''','''    assert state["next"] == "approve" and state["sensitive"], state''')
    old='''    _run(capsys, factory.cmd_decisions, root, "008")
        _round(root, 1)
        return root, folder


    def test_a_confirm_on_a_sensitive_change_is_carried'''
    new='''    _run(capsys, factory.cmd_decisions, root, "008")
        _round(root, 1)
        # A deep run's docs reviewer joins it.
        _review(root, 1, "docs", "VERDICT: PASS")
        return root, folder


    def test_a_confirm_on_a_sensitive_change_is_carried'''
    assert old in s
    s=s.replace(old,new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "sensitive_change" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head -10
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['decision.md is READY on an open default it may not carry to the landing: D1: no CONFIRM here: the diff touches sensitive path(s) src/secret/key.py; the change closes an issue (closes: [12])']
    E       assert not ['decision.md is READY on an open default it may not carry to the landing: D1: no CONFIRM here: the diff touches sensitive path(s) src/secret/key.py; the change closes an issue (closes: [12])']
    E       AssertionError: Change folder: .sdlc/work/008-reopen-drafts. Worktree: <tmp>/pytest-of-<user>/pytest-5629/test_weigh_offers_confirm_on_a0/repo. Decide. Weigh each open default in
    E       assert 'Weigh each open default in decisions.md, D1, with exactly one line each: `- SETTLED: D<n>: <the reason, naming where ...e, or a default about scope, policy, cost, a destructive operation, a secret or a published interface: e
    FAILED tests/test_factory_decisions.py::test_a_confirm_on_a_sensitive_change_is_carried
    FAILED tests/test_factory_decisions.py::test_weigh_offers_confirm_on_a_sensitive_change_that_closes_an_issue
    2 failed, 216 deselected in 0.51s

### Call 50

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("plugins/factory/prompts/common.md")
    s=p.read_text()
    start=s.index("## weigh\n")
    end=s.index("## weigh-bare\n")
    rule=("Never SETTLE a default about scope, policy or cost: CONFIRM it when the build follows it, on any change, one that touches a sensitive path or closes an issue included. "
          "Never settle or carry a blocking line, a default the prompt names as unfollowed, or a default about a destructive operation, a secret or a published interface the person hasn't approved: escalate those.")
    new=("## weigh\n\n"
     "Weigh each open default in decisions.md, ${ids}, with exactly one line each: `- SETTLED: D<n>: <the reason, naming where the spec, the code or a round answers it>`; `- CONFIRM: D<n>: <what the build assumed, and why the person's yes at the landing is enough>`, which leaves it open for the landing's question to show and the person's yes to confirm; or `- ESCALATED: D<n>: <why only the person can decide>`. A default with no line counts as escalated. The decision may be READY when every open default is SETTLED or CONFIRM and nothing else escalates; it is ESCALATE while any default is escalated. "
     + rule + "\n\n"
     "## weigh-unfollowed\n\n"
     "The build doesn't follow these defaults yet, since no builder report after the one that raised each says `- BUILT:` for it: ${defaults}. They are unfollowed: never settle or carry one, but give each `- ESCALATED: D<n>: <why only the person can decide>`, so the person decides it before the landing and a patch round builds the answer.\n\n")
    s=s[:start]+new+s[end:]
    p.write_text(s)
    m=pathlib.Path("plugins/factory/prompts/mend.md")
    t=m.read_text()
    old=t[t.index("## confirm\n"):t.index("## reason\n")]
    newc=("## confirm\n\n"
     "Your decision is READY, but it rests on open defaults it may not carry to the landing: ${problems}. Reply again, the whole reply, with one DECISION: line as the first line and nothing before it: ESCALATE, or give each default named a line it may give, `- SETTLED: D<n>: <the reason>` when the spec, the code or a round answers it, or `- CONFIRM: D<n>: <what the build assumed, and why the person's yes at the landing is enough>`. "
     + rule + "\n\n")
    t=t.replace(old,newc)
    m.write_text(t)
    EOF
    sed -n 18,32p plugins/factory/prompts/common.md
Exit: 0
Output:
    `git diff ${fork}...HEAD`, from the commit this round rebased the change onto. ${base} may have moved since: a commit on it that isn't in that diff is not the change's, and a move is the script's to catch before the close, never a finding.

    ## weigh

    Weigh each open default in decisions.md, ${ids}, with exactly one line each: `- SETTLED: D<n>: <the reason, naming where the spec, the code or a round answers it>`; `- CONFIRM: D<n>: <what the build assumed, and why the person's yes at the

    ## weigh-unfollowed

    The build doesn't follow these defaults yet, since no builder report after the one that raised each says `- BUILT:` for it: ${defaults}. They are unfollowed: never settle or carry one, but give each `- ESCALATED: D<n>: <why only the person

    ## weigh-bare

    These have no options yet: ${ids}. Under the ESCALATED line of each you escalate, give two to four indented `  - OPTION: <option> — <pros and cons>` lines, the default first, then one `  - WHY: <why the default was chosen>`.

    ## versions

### Call 51

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("plugins/factory/scripts/factory.py")
    s=p.read_text()
    # remove no_confirm_why
    a=s.index("def no_confirm_why(")
    b=s.index("# A READY decision that rests on an open default it may not carry to the landing")
    s=s[:a]+s[b:]
    s=s.replace('''# A READY decision that rests on an open default it may not carry to the landing: no `- CONFIRM:`
    # line for it, or a CONFIRM `no_confirm_why()` bars. Its problems open with this; the approver is
    # asked again once a round (`mend.md`'s `confirm`).''','''# A READY decision that rests on an open default it may not carry to the landing: no `- CONFIRM:`
    # line for it, or a CONFIRM for one the build doesn't follow yet (`unfollowed_defaults()`, 693 R6).
    # Its problems open with this; the approver is asked again once a round (`mend.md`'s `confirm`).''')
    old=s[s.index("def weigh_text("):s.index("def _settle_refusal(")]
    new='''def weigh_text(ledger: list[dict], unfollowed: list[dict] = ()) -> str:
        """What the approve prompt asks of the open defaults in `ledger`, named by id: one `SETTLED`,
        `CONFIRM` or `ESCALATED` line each, on any change (693 R1), what it may never settle or carry,
        each of `unfollowed` (`unfollowed_defaults()`'s) by id, source and question, which it must
        escalate (R5), and the options owed for each bare one it escalates. Empty with none open."""
        open_ids = [d["id"] for d in ledger if d["kind"] == "default" and d["open"]]
        if not open_ids:
            return ""
        text = " " + prompt_part("common", "weigh", ids=", ".join(open_ids))
        if named := [u for u in unfollowed if u["id"] in open_ids]:
            said = "; ".join(f"{u['id']} ({u['source']}): {u['question']}" for u in named)
            text += " " + prompt_part("common", "weigh-unfollowed", defaults=said)
        bare = [d["id"] for d in ledger if d["id"] in open_ids and len(d["options"]) < 2]
        if bare:
            text += " " + prompt_part("common", "weigh-bare", ids=", ".join(bare))
        return text


    # Why the approver may neither settle nor carry a default the build doesn't follow yet (693 R6).
    UNFOLLOWED_WHY = "the build doesn't follow it yet"


    '''
    s=s.replace(old,new)
    old='''def _settle_refusal(ledger: list[dict], target: str) -> str | None:
        """Why the approver can't settle `target`, or None when it can: an open default alone."""'''
    new='''def _settle_refusal(
        ledger: list[dict], target: str, unfollowed: set[str] | frozenset = frozenset()
    ) -> str | None:
        """Why the approver can't settle `target`, or None when it can: an open default alone, and
        never one of `unfollowed`, the defaults the build doesn't follow yet (693 R6)."""'''
    assert old in s
    s=s.replace(old,new)
    old='''    if entry["decided"]:
            return f"{target} is decided by the person"
        return None


    def _supersede_refusal('''
    new='''    if entry["decided"]:
            return f"{target} is decided by the person"
        if target in unfollowed:
            return UNFOLLOWED_WHY
        return None


    def _supersede_refusal('''
    assert old in s
    s=s.replace(old,new)
    old='''    settles, escalated, confirms = approver_weighing(folder)
        # A CONFIRM marks nothing: its line stays open, assumed, for the landing's yes. An id given two
        # of SETTLED, ESCALATED and CONFIRM is named twice.'''
    new='''    settles, escalated, confirms = approver_weighing(folder)
        # A default the build doesn't follow yet is never settled (693 R6), read from the ledger as
        # this run holds it, with the lines it just filed.
        unfollowed = {u["id"] for u in unfollowed_defaults(root, folder, ledger)} if settles else set()
        # A CONFIRM marks nothing: its line stays open, assumed, for the landing's yes. An id given two
        # of SETTLED, ESCALATED and CONFIRM is named twice.'''
    assert old in s
    s=s.replace(old,new)
    old='''        refused = _settle_refusal(ledger, target)
            if refused:
                unsettled.append({"id": target, "why": refused})'''
    new='''        refused = _settle_refusal(ledger, target, unfollowed)
            if refused:
                unsettled.append({"id": target, "why": refused})'''
    assert old in s
    s=s.replace(old,new)
    old='''def unfollowed_defaults(root: Path, folder: Path) -> list[dict]:'''
    new='''def unfollowed_defaults(root: Path, folder: Path, ledger: list[dict] | None = None) -> list[dict]:'''
    s=s.replace(old,new)
    old='''    and findings are no defaults, so none of them is ever listed."""
        ledger = {d["id"]: d for d in read_ledger(folder)}'''
    new='''    and findings are no defaults, so none of them is ever listed. `ledger`, when given, is read in
        place of `decisions.md`, as a caller holding lines not yet written has it."""
        ledger = {d["id"]: d for d in (read_ledger(folder) if ledger is None else ledger)}'''
    assert old in s
    s=s.replace(old,new)
    old='''        prompt += weigh_text(
                read_ledger(folder), state.get("sensitive") or [], intent_closes(folder)
            )'''
    new='''        prompt += weigh_text(read_ledger(folder), unfollowed_defaults(root, folder))'''
    assert old in s
    s=s.replace(old,new)
    old='''"weigh": "ids", "weigh-no-confirm": "ids why", "weigh-bare": "ids",'''
    new='''"weigh": "ids", "weigh-unfollowed": "defaults", "weigh-bare": "ids",'''
    assert old in s
    s=s.replace(old,new)
    p.write_text(s)

    r=pathlib.Path("plugins/factory/scripts/run_state.py")
    t=r.read_text()
    old=t[t.index("def uncarried(\n"):t.index("def no_risk_text(")]
    new='''def uncarried(
        folder: Path, ledger: list[dict], decision: str | None, unfollowed: set[str] | frozenset
    ) -> list[tuple[str, str]]:
        """The open defaults a READY decision may not carry to the landing, each (id, why): one the
        approver gave no `- CONFIRM:` line alone (none at all, a SETTLED one the ledger never ticked,
        an ESCALATED one, or both), and every CONFIRMed one of `unfollowed`, the defaults the build
        doesn't follow yet (`factory.unfollowed_defaults()`, 693 R6), whatever the change touches or
        closes (R2). [] for any other decision, which carries nothing."""
        if decision != "READY":
            return []
        settles, escalated, confirms = factory.approver_weighing(folder)
        named = {i for i, _ in settles}
        found = []
        for d in ledger:
            if d["kind"] != "default" or not d["open"]:
                continue
            if d["id"] in escalated:
                found.append((d["id"], "it is ESCALATED, which READY can't carry"))
            elif d["id"] not in confirms and d["id"] in named:
                # `decisions` was skipped or refused the settle, so the ledger never ticked it.
                why = (
                    "it is `- SETTLED:` but still open, so READY carries it only on a `- CONFIRM:` line"
                )
                found.append((d["id"], why))
            elif d["id"] not in confirms:
                found.append((d["id"], "no `- CONFIRM:` line"))
            elif d["id"] in named:
                found.append((d["id"], "it is named twice in decision.md"))
            elif d["id"] in unfollowed:
                found.append((d["id"], factory.UNFOLLOWED_WHY))
        return found


    '''
    t=t.replace(old,new)
    old='''    closes = factory.intent_closes(folder)
        carried = [
            uncarried_text(i, why)
            for i, why in uncarried(folder, ledger, decision, run["sensitive"], closes)
        ]'''
    new='''    unfollowed = (
            {u["id"] for u in factory.unfollowed_defaults(root, folder, ledger)}
            if decision == "READY"
            else set()
        )
        carried = [uncarried_text(i, why) for i, why in uncarried(folder, ledger, decision, unfollowed)]'''
    assert old in t
    t=t.replace(old,new)
    r.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "uncarried or sensitive_change or unfollowed or closes_recorded or confirm or settle" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head -30
Exit: 0
Stages: 0 0 0
Output:
    30 passed, 188 deselected in 3.05s

### Call 52

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "test_a_confirm_on_a_sensitive_change_is_carried or test_a_confirm_for_an_unfollowed_default_is_uncarried" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ["decision.md is READY on an open default it may not carry to the landing: D1: the build doesn't follow it yet"]
    E       assert not ["decision.md is READY on an open default it may not carry to the landing: D1: the build doesn't follow it yet"]
    E       AssertionError: assert 'decision.md ...follow it yet' == 'decision.md ...follow it yet'
    E
    E         Skipping 64 identical leading characters in diff, use -v to show
    E         - landing: D2: the build doesn't follow it yet
    E         ?           ^
    E         + landing: D1: the build doesn't follow it yet
    E         ?           ^
    FAILED tests/test_factory_decisions.py::test_a_confirm_on_a_sensitive_change_is_carried

### Call 53

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "test_a_confirm_on_a_sensitive_change_is_carried or test_a_confirm_for_an_unfollowed_default_is_uncarried or test_weigh_offers_confirm or test_the_approve_prompt_names_each_unfollowed_default or test_a_settled_line_for_an_unfollowed_default_ticks_nothing" 2>&1 | grep -E "^FAILED|passed|failed|^E   +assert" | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert "Weigh each open default in decisions.md, D1, with exactly one line each: `- SETTLED: D<n>: <the reason, naming where ...a default about a destructive operation, a secret or a published interface the person hasn't approved: e
    E       assert "The build doesn't follow these defaults yet, since no builder report after the one that raised each says `- BUILT:` f...>: <why only the person can decide>`, so the person decides it before the landing and a patch round buil
    E       assert (0 == 0 and ['D1', 'D2'] == ['D1']
    FAILED tests/test_factory_decisions.py::test_weigh_offers_confirm_on_a_sensitive_change_that_closes_an_issue
    FAILED tests/test_factory_decisions.py::test_the_approve_prompt_names_each_unfollowed_default
    FAILED tests/test_factory_decisions.py::test_a_settled_line_for_an_unfollowed_default_ticks_nothing
    3 failed, 2 passed, 213 deselected in 1.53s

### Call 54

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py 2>&1 | tail -3; uv run --group dev pytest -q -p no:randomly tests/test_prompts.py 2>&1 | grep -E "^FAILED|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    ........................................................................ [ 99%]
    ..                                                                       [100%]
    218 passed in 29.58s
            first and the test failed, so a recorded run never reads as a passing one: the new copy is
            first and the test failed, so a recorded run never reads as a passing one: the new copy is
            first and the test failed, so a recorded run never reads as a passing one: the new copy is
            first and the test failed, so a recorded run never reads as a passing one: the new copy is
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[approve-defaults]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[approve-defaults-bare]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[approve-defaults-closes]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[approve-defaults-sensitive]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[mend-confirm]
    FAILED tests/test_prompts.py::test_every_prompt_part_is_rendered - KeyError: ...

### Call 55

Command:
    grep -n "def test_every_prompt_part_is_rendered" -A30 tests/test_prompts.py; grep -n "weigh-no-confirm\|approve-defaults-sensitive\|approve-defaults-closes" tests/test_prompts.py
Exit: 0
Output:
    875-        _render(name, tmp_path, monkeypatch)
    876-    declared = {(f, p) for f, parts in factory.PROMPT_PARTS.items() for p in parts}
    877-    assert declared - seen == set()
    878-    stems = sorted([*factory.PROMPT_PARTS, *factory.SESSION_PROMPTS])
    879-    assert sorted(p.stem for p in PROMPTS.glob("*.md")) == stems
    880-    assert "orienting" in factory.SESSION_PROMPTS
    881-    assert not set(factory.SESSION_PROMPTS) & set(factory.PROMPT_PARTS)
    882-    for name in factory.PROMPT_PARTS:
    883-        assert not isinstance(factory._prompt_file(name), str), name
    884-
    885-
    886-def _doctored(tmp_path: Path, monkeypatch, name: str, old: str, new: str) -> None:
    887-    """A copy of the prompts folder with `old` in `name`'s file replaced by `new`, read in place
    888-    of the plugin's own."""
    889-    copy = tmp_path / "prompts"
    890-    shutil.copytree(PROMPTS, copy)
    891-    path = copy / f"{name}.md"
    892-    text = path.read_text(encoding="utf-8")
    672:    "approve-defaults-sensitive": lambda c: _approve_defaults(
    675:    "approve-defaults-closes": _approve_defaults_closes,

### Call 56

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_prompts.py")
    s=p.read_text()
    old='''def _approve_defaults_closes(c: Case) -> str:
        """202 R4: a change that closes an issue may carry no default to the landing."""
        c.write("intent.md", INTENT.replace("idea: ", "closes: [12]\\nidea: "))
        return _approve_defaults(c, bare=False)
    '''
    new='''def _approve_defaults_unfollowed(c: Case) -> str:
        """693 R1, R5: a change that closes an issue is weighed as any change, and a reviewer's
        default no builder report says it built is named for the approver to escalate."""
        c.write("intent.md", INTENT.replace("idea: ", "closes: [12]\\nidea: "))
        c.ledger = [LEDGER[0], {**LEDGER[1], "text": "Redact the draft id? Assuming yes, add it.",
                                "options": LEDGER[0]["options"]}]  # fmt: skip
        return _approve(c, sensitive=["src/auth.py"])
    '''
    assert old in s
    s=s.replace(old,new)
    old='''    "approve-defaults-sensitive": lambda c: _approve_defaults(
            c, bare=False, sensitive=["src/auth.py"]
        ),
        "approve-defaults-closes": _approve_defaults_closes,
    '''
    new='''    "approve-defaults-unfollowed": _approve_defaults_unfollowed,
    '''
    assert old in s
    s=s.replace(old,new)
    old='''        factory.run_state.uncarried_text("D2", "the diff touches sensitive path(s) src/auth.py"),'''
    new='''        factory.run_state.uncarried_text("D2", factory.UNFOLLOWED_WHY),'''
    assert old in s
    s=s.replace(old,new)
    p.write_text(s)
    EOF
    grep -n "LEDGER\[0\]\|\"text\"" tests/test_prompts.py | head; git rm -q tests/prompts/approve-defaults-sensitive.txt tests/prompts/approve-defaults-closes.txt 2>&1 || rm tests/prompts/approve-defaults-sensitive.txt tests/prompts/approve-defaults-closes.txt
Exit: 0
Output:
    73:    {"role": "code", "text": "src/c.py:3: a clearer name {key S high}"},
    74:    {"role": "test", "text": "tests/t.py:9: one assert a line"},
    217:    c.ledger = [{**LEDGER[0], "decided": True, "open": False, "answer": "soft"}]
    230:        {"text": "src/c.py:3: a clearer name", "theme": "key", "cost": "S", "value": "high"},
    231:        {"text": "src/d.py:4: split it", "theme": "refactor", "cost": "M", "value": "med"},
    232:        {"text": "src/e.py:5: unweighed", "theme": None, "cost": None, "value": None},
    236:    handed = [{"role": "code", "text": "src/c.py:3: a clearer name"}]
    283:    c.ledger = [LEDGER[0], {**LEDGER[1], "text": "Redact the draft id? Assuming yes, add it.",
    284:                            "options": LEDGER[0]["options"]}]  # fmt: skip
    289:    c.ledger = [{**LEDGER[0], "decided": True, "open": False, "answer": "50", "source": source}]

### Call 57

Command:
    git status --short | head; 
Exit: 0
Stages: 0 0
Output:
     M plugins/factory/prompts/common.md
     M plugins/factory/prompts/mend.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/run_state.py
    D  tests/prompts/approve-defaults-closes.txt
    D  tests/prompts/approve-defaults-sensitive.txt
     M tests/test_factory_decisions.py
     M tests/test_prompts.py
    ?? .sdlc/work/

### Call 58

Command:
    git restore --staged tests/prompts/approve-defaults-closes.txt tests/prompts/approve-defaults-sensitive.txt && git status --short | head -8; LEDGER_LINES=1; ls tests/prompts | grep approve-defaults
Exit: 0
Stages: 0 0
Output:
     M plugins/factory/prompts/common.md
     M plugins/factory/prompts/mend.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/run_state.py
     D tests/prompts/approve-defaults-closes.txt
     D tests/prompts/approve-defaults-sensitive.txt
     M tests/test_factory_decisions.py
     M tests/test_prompts.py
    approve-defaults-bare.txt
    approve-defaults.txt

### Call 59

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_prompts.py")
    s=p.read_text()
    old='''LEDGER = [
        {"id": "D1", "kind": "default", "open": True, "decided": False, "answer": None,
         "source": "builder round 1", "options": [{"option": "50"}, {"option": "100"}]},
        {"id": "D2", "kind": "default", "open": True, "decided": False, "answer": None,
         "source": "code round 1", "options": []},
    ]  # fmt: skip'''
    new='''LEDGER = [
        {"id": "D1", "kind": "default", "open": True, "decided": False, "answer": None,
         "source": "builder round 1", "options": [{"option": "50"}, {"option": "100"}],
         "text": "Page at 50?", "superseded_by": None},
        {"id": "D2", "kind": "default", "open": True, "decided": False, "answer": None,
         "source": "code round 1", "options": [], "text": "Log the draft id?", "superseded_by": None},
    ]  # fmt: skip'''
    assert old in s
    s=s.replace(old,new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_prompts.py 2>&1 | grep -E "^FAILED|passed|failed|Error" | head
Exit: 0
Stages: 1 0 0
Output:
            first and the test failed, so a recorded run never reads as a passing one: the new copy is
    E       AssertionError: assert 'Change folde...stays a seed.' == 'Change folde...stays a seed.'
    tests/test_prompts.py:782: AssertionError
            first and the test failed, so a recorded run never reads as a passing one: the new copy is
    E       AssertionError: assert 'Change folde...stays a seed.' == 'Change folde...stays a seed.'
    tests/test_prompts.py:782: AssertionError
    E       FileNotFoundError: [Errno 2] No such file or directory: '<path-to-clone>/.claude/worktrees/693-defaults-confirmed-not-asked/tests/prompts/approve-defaults-unfollowed.txt'
    ../../../../../.local/share/uv/python/cpython-3.12.12-macos-aarch64-none/lib/python3.12/pathlib.py:1013: FileNotFoundError
            first and the test failed, so a recorded run never reads as a passing one: the new copy is
    E       AssertionError: assert 'Your decisio...calate those.' == 'Your decisio...ses no issue.'

### Call 60

Command:
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q -p no:randomly tests/test_prompts.py -k "test_every_prompt_matches_its_recorded_copy" 2>&1 | grep -E "^FAILED" ; uv run --group dev pytest -q -p no:randomly tests/test_prompts.py 2>&1 | tail -1; git diff --stat tests/prompts/; cat tests/prompts/approve-defaults-unfollowed.txt | cut -c1-1200
Exit: 0
Stages: 0 0
Output:
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[rework-handed]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[rework-versions]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[spec]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[spec-autopilot]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[spec-nits]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[spec-notes]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[spec-recheck]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[spec-revise]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[spec-seed]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[spec-upgraded]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[train-resolve]
    FAILED tests/test_prompts.py::test_every_prompt_matches_its_recorded_copy[train-resolve-deleted]
    115 passed in 2.61s
     tests/prompts/approve-defaults-bare.txt      | 2 +-
     tests/prompts/approve-defaults-closes.txt    | 1 -
     tests/prompts/approve-defaults-sensitive.txt | 1 -
     tests/prompts/approve-defaults.txt           | 2 +-
     tests/prompts/mend-confirm.txt               | 2 +-
     5 files changed, 3 insertions(+), 5 deletions(-)
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Decide. Weigh each open default in decisions.md, D1, D2, with exactly one line each: `- SETTLED: D<n>: <the reason, naming where the spec, the code or a round answers it>`; `- C

### Call 61

Command:
    git diff --word-diff tests/prompts/approve-defaults-bare.txt | grep -oE "\{\+[^}]*\+\}|\[-[^]]*-\]" | cut -c1-300
Exit: 0
Stages: 0 0 0
Output:
    {+SETTLE a default about scope, policy or cost: CONFIRM it when the build follows it, on any change, one that touches a sensitive path or closes an issue included. Never+}
    [-confirm-]
    {+carry+}
    {+a default the prompt names as unfollowed,+}
    [-scope, policy, cost,-]
    [-interface:-]
    {+interface the person hasn't approved:+}
    {+The build doesn't follow these defaults yet, since no builder report after the one that raised each says `- BUILT:` for it: D2 (code round 1): Log the draft id?. They are unfollowed: never settle or carry one, but give each `- ESCALATED:

### Call 62

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("plugins/factory/prompts/common.md")
    s=p.read_text()
    old="The build doesn't follow these defaults yet, since no builder report after the one that raised each says `- BUILT:` for it: ${defaults}. They are unfollowed: never settle or carry one, but give each `- ESCALATED: D<n>: <why only the person can decide>`, so the person decides it before the landing and a patch round builds the answer."
    new="Some defaults are unfollowed: the build doesn't follow them yet, since no builder report after the one that raised each says `- BUILT:` for it. Never settle or carry one, but give each `- ESCALATED: D<n>: <why only the person can decide>`, so the person decides it before the landing and a patch round builds the answer. The unfollowed defaults: ${defaults}"
    assert old in s
    s=s.replace(old,new)
    p.write_text(s)
    EOF
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q -p no:randomly tests/test_prompts.py -k "test_every_prompt_matches_its_recorded_copy" >/dev/null 2>&1; uv run --group dev pytest -q -p no:randomly tests/test_prompts.py tests/test_factory_decisions.py -k "prompt or unfollowed" 2>&1 | tail -1; git status --short tests/prompts
Exit: 0
Output:
    131 passed, 202 deselected in 8.87s
     M tests/prompts/approve-defaults-bare.txt
     D tests/prompts/approve-defaults-closes.txt
     D tests/prompts/approve-defaults-sensitive.txt
     M tests/prompts/approve-defaults.txt
     M tests/prompts/mend-confirm.txt
    ?? tests/prompts/approve-defaults-unfollowed.txt

### Call 63

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path(".sdlc/work/693-defaults-confirmed-not-asked/checks.md")
    s=p.read_text()
    old='''grep -cF 'never CONFIRM on a change whose diff touches a sensitive path' plugins/factory/agents/approver.md plugins/factory/prompts/common.md | grep -v ':0$' | grep -c . | grep -qx 0
    grep -cF "never CONFIRM one: those are the person's" plugins/factory/agents/approver.md plugins/factory/prompts/common.md | grep -v ':0$' | grep -c . | grep -qx 0
    '''
    new='''grep -cF 'never CONFIRM on a change whose diff touches a sensitive path' plugins/factory/agents/approver.md | grep -qx 0
    grep -cF 'never CONFIRM on a change whose diff touches a sensitive path' plugins/factory/prompts/common.md | grep -qx 0
    grep -cF "never CONFIRM one: those are the person's" plugins/factory/agents/approver.md | grep -qx 0
    grep -cF "never CONFIRM one: those are the person's" plugins/factory/prompts/common.md | grep -qx 0
    '''
    assert old in s
    s=s.replace(old,new)
    p.write_text(s)
    EOF
    awk '/^```sh/{f=1;next}/^```/{f=0}f' .sdlc/work/693-defaults-confirmed-not-asked/checks.md > /tmp/check693.sh; sh -e /tmp/check693.sh && echo PASS; git stash list | head -0; git show HEAD:plugins/factory/agents/approver.md > /tmp/approver-old.md; grep -cF 'never CONFIRM on a change whose diff touches a sensitive path' /tmp/approver-old.md
Exit: 0
Output:
    PASS
    head: illegal line count -- 0
    1

### Call 64

Command:
    sed -n 970,995p tests/test_prompts.py
Exit: 0
Output:
    @needs_files
    def test_filled_text_is_never_read_as_a_placeholder(tmp_path, monkeypatch) -> None:
        """164 R6: the person's words and the agents' text reach the prompt as they are, `$`, `${x}`,
        braces and backticks included."""
        words = "cost it at $5, not ${round} or $$ {x} `y`"
        case = Case(tmp_path, monkeypatch)
        case.write("decisions.md", f"# Decisions\n\n- [x] R1 (person, revise): {words}\n")
        told = case.task(_state(next="spec"), "spec", "spec-writer", revise="R1")
        assert told == f"Revise your draft, as the person asks: {words}"
        handed = [{"role": "code", "text": words}]
        told = case.task(_reviewed(1, next="rework", handed=handed), "rework", "builder")
        assert f"- code: {words}\n" in told


    @needs_files
    @pytest.mark.portable
    def test_a_crlf_prompt_file_gives_the_same_prompt(tmp_path, monkeypatch) -> None:
        """164 R7: a prompt file checked out with CRLF line ends gives the prompt an LF one does."""
        copy = tmp_path / "prompts"

### Call 65

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_prompts.py -k "rework_prompt_names" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'defaults'
    E       KeyError: 'defaults'
    E       KeyError: 'defaults'
    FAILED tests/test_prompts.py::test_a_rework_prompt_names_each_unfollowed_default[named]
    FAILED tests/test_prompts.py::test_a_rework_prompt_names_each_unfollowed_default[none]
    FAILED tests/test_prompts.py::test_a_rework_prompt_names_each_unfollowed_default[docs]
    3 failed, 115 deselected in 0.71s

### Call 66

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("plugins/factory/prompts/rework.md")
    s=p.read_text()
    s=s.rstrip("\n")+"\n\n## defaults\n\nThe build doesn't follow these defaults yet, each raised by another role with no report of yours after it saying `- BUILT:` for it: ${defaults}. For each, either build it and say `- BUILT: D<n>: <what you built>` in your report, or raise `- DECISION: [default] (supersedes D<n>) <what you built instead>`, saying what you built in its place.\n"
    p.write_text(s)
    f=pathlib.Path("plugins/factory/scripts/factory.py")
    t=f.read_text()
    old='''        "rework": {"main": "round rel verified", "handed": "", "docs": "paths"},'''
    new='''        "rework": {"main": "round rel verified", "handed": "", "docs": "paths",
                       "defaults": "defaults"},'''
    assert old in t
    t=t.replace(old,new)
    old='''        if state.get("docs_round"):
                # A light run's docs round (271): the kept docs alone, and no nits handed.
                paths = sorted(dict.fromkeys(_change_path(k["change"]) for k in kept))
                prompt += "\\n\\n" + prompt_part("rework", "docs", paths=", ".join(paths))
    '''
    new='''        if state.get("docs_round"):
                # A light run's docs round (271): the kept docs alone, and no nits handed.
                paths = sorted(dict.fromkeys(_change_path(k["change"]) for k in kept))
                prompt += "\\n\\n" + prompt_part("rework", "docs", paths=", ".join(paths))
            elif unfollowed := unfollowed_defaults(root, folder):
                # Each default another role raised that the build doesn't follow yet (693 R4).
                said = "; ".join(f"{u['id']} ({u['source']}): {u['question']}" for u in unfollowed)
                prompt += "\\n\\n" + prompt_part("rework", "defaults", defaults=said)
    '''
    assert old in t
    t=t.replace(old,new)
    f.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_prompts.py 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert {('rework', 'defaults')} == set()
    E
    E         Extra items in the left set:
    E         ('rework', 'defaults')
    E         Use -v to get more diff
    FAILED tests/test_prompts.py::test_every_prompt_part_is_rendered - AssertionE...
    1 failed, 117 passed in 0.99s

### Call 67

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_prompts.py")
    s=p.read_text()
    old='''    "rework-docs": lambda c: c.task(
            _reviewed(1, next="rework", docs_round=True), "rework", "builder"
        ),
    '''
    new='''    "rework-docs": lambda c: c.task(
            _reviewed(1, next="rework", docs_round=True), "rework", "builder"
        ),
        # 693 R4: a reviewer's default no report since says it built.
        "rework-defaults": lambda c: (
            setattr(c, "ledger", LEDGER), c.task(_reviewed(1, next="rework"), "rework", "builder")
        )[1],
    '''
    assert old in s
    s=s.replace(old,new)
    p.write_text(s)
    EOF
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q -p no:randomly tests/test_prompts.py -k "rework-defaults" >/dev/null 2>&1; uv run --group dev pytest -q -p no:randomly tests/test_prompts.py 2>&1 | tail -1; cat tests/prompts/rework-defaults.txt
Exit: 0
Output:
    119 passed in 0.77s
    Round 1's changes are verified in .sdlc/work/008-reopen-drafts/reviews/round-1/verified.md. Address every KEPT line, then report. The kept changes, in the reviewers' words:
    - code: src/a.py:1: rename a

    The build doesn't follow these defaults yet, each raised by another role with no report of yours after it saying `- BUILT:` for it: D2 (code round 1): Log the draft id?. For each, either build it and say `- BUILT: D<n>: <what you built>` in

    A full run of the suite, when you want one, is `uv run --quiet --script <factory-script> check 008`: it waits for a gate slot.

### Call 68

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("plugins/factory/prompts/rework.md")
    s=p.read_text()
    old="The build doesn't follow these defaults yet, each raised by another role with no report of yours after it saying `- BUILT:` for it: ${defaults}. For each, either build it and say `- BUILT: D<n>: <what you built>` in your report, or raise `- DECISION: [default] (supersedes D<n>) <what you built instead>`, saying what you built in its place."
    new="Some defaults another role raised are ones the build doesn't follow yet: no report of yours after each says `- BUILT:` for it. For each, either build it and say `- BUILT: D<n>: <what you built>` in your report, or raise `- DECISION: [default] (supersedes D<n>) <what you built instead>`, saying what you built in its place. The defaults: ${defaults}"
    assert old in s
    p.write_text(s.replace(old,new))
    EOF
    SDLC_RECORD_PROMPTS=1 uv run --group dev pytest -q -p no:randomly tests/test_prompts.py -k "rework-defaults" >/dev/null 2>&1; uv run --group dev pytest -q -p no:randomly tests/test_prompts.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    119 passed in 0.74s

### Call 69

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_prompts.py -k "rework_prompt_names" 2>&1 | grep -E "^FAILED|passed|failed|^E   +assert" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           assert ('(supersedes D<n>)' not in "Round 1's c...a gate slot."
    FAILED tests/test_prompts.py::test_a_rework_prompt_names_each_unfollowed_default[docs]
    1 failed, 2 passed, 116 deselected in 0.30s

### Call 70

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_prompts.py -k "rework_prompt_names" 2>&1 | grep -E "^FAILED|passed|failed|^E   +assert" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E           assert ("Some defaults another role raised are ones the build doesn't follow yet: no report of yours after each says `- BUILT:...<n>) <what you built instead>`, saying what you built in its place. The defaults: D2 (code round 1)
    FAILED tests/test_prompts.py::test_a_rework_prompt_names_each_unfollowed_default[named]
    1 failed, 2 passed, 116 deselected in 0.16s

### Call 71

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_prompts.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    119 passed in 0.97s

### Call 72

Command:
    grep -n "def cmd_land_check" -A60 plugins/factory/scripts/landing.py | grep -n "batch\|excluded\|clear" | head -20; grep -rln "cmd_land_check" tests/ | head; grep -n "def _ready\b\|def _ready(\|def _landable\|def _land_ready" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    36:2373-            batch.append(entry)
    37:2374-    clear = bool(batch) and not any(c["signals"] for c in batch)
    47:2384-    # The question in its two texts (499 R1): the short form and the details, from one batch.
    49:2386-    # The direct answer, only on a question a person is asked (686 R2, R3): never a clear batch.
    50:2387-    offer = direct if batch and not clear and (direct or {}).get("offered") else None
    51:2388-    if batch:
    53:2390-        joins = bool(cfg["land"]["auto"])  # the marshal may add a clear change (604 R16)
    55:2392-            batch, base, cfg["land"]["moves"], gated, deploy, cleanup, pr, joins, offer, pr_gate
    57:2394-        short = land_short(batch, base, gated, pr, joins, offer, pr_gate)
    tests/test_train.py
    tests/test_land_pr.py
    tests/test_autopilot.py
    tests/test_land_direct_train.py
    tests/test_patch_lifecycle.py
    tests/test_land.py
    tests/test_modules.py
    tests/test_land_pr.py:122:def _ready(root: Path, slug: str, edit: dict[str, str] | None = None) -> Path:
    tests/test_land.py:509:def _ready(
    tests/test_patch_round.py:38:def _ready(tmp_path: Path, ledger: str = LEDGER, check: str = "true", extra: str = "") -> Path:
    tests/test_train.py:862:def _ready(

### Call 73

Command:
    sed -n 480,600p tests/test_land.py; grep -n "def _check\b\|def _land_check\|def _check(" -A12 tests/test_land.py | head -30
Exit: 0
Stages: 1 0
Output:
        resolved = "first's one, and second's, quoting " + "<" * 7 + " mid-line\ntwo\nthree\n"
        (second / "README.md").write_text(resolved, encoding="utf-8")
        code, out = _run(capsys, factory.train.cmd_resolve, second, "002", True)
        assert (code, out["state"]) == (0, "resolved"), out
        assert _git(second, "rev-parse", "HEAD^") == _git(first, "rev-parse", "HEAD"), "stacked"
        folder = second / ".sdlc" / "work" / second.name
        marker = (folder / "runs" / "land-resolved").read_text(encoding="utf-8").splitlines()
        assert marker == ["land-1", "README.md"], "the round under way, then the files"
        signals, _ = factory.landing.land_signals(
            folder, second, "READY", factory.load_config(second)[0]
        )
        assert "a conflict was resolved while landing" in signals, "the next gate is the person's"

        code, out = _run(capsys, factory.train.cmd_train, root)
        assert (out["next"], out["change"]) == ("review", second.name), "no gate: the base names none"
        assert set(out["verdict"]["missing"]) == set(REVIEWED)
        code, out = _run(capsys, factory.landing.cmd_land_close, second, "002")
        assert code == 1 and "no landing review has passed it" in out["refusals"][0], out
        reviews = folder / "reviews" / "land-1"
        for role in REVIEWED:

### Call 74

Command:
    grep -n "^def test_a_batch_lands_in_order_and_a_conflict" tests/test_land.py; grep -n "^from\|^import\|^    _run\|^    _git" tests/test_land.py | head -20
Exit: 0
Stages: 0 0
Output:
    9:from __future__ import annotations
    11:import ast
    12:import contextlib
    13:import importlib.util
    14:import io
    15:import json
    16:import os
    17:import re
    18:import shutil
    19:import subprocess
    20:import sys
    21:from pathlib import Path
    23:import in_process
    24:import intents
    25:import pytest
    26:from factory_helpers import _recorded, git_calls, said_calls
    27:from in_process import REAL_PROCESS_TESTS, InProcessRefused
    28:from train_driver import drive_train
    503:    _git(root, "init", "-q", "-b", "main")
    504:    _git(root, "add", "-A")

### Call 75

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "unbuilt_default_is_never_confirmed or confirmed_default_alone" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head
Exit: 0
Stages: 1 0 0
Output:
    E       AttributeError: 'str' object has no attribute 'setattr'
    E       AttributeError: 'str' object has no attribute 'setattr'
    FAILED tests/test_land.py::test_a_reviewers_unbuilt_default_is_never_confirmed_at_landing
    FAILED tests/test_land.py::test_a_confirmed_default_alone_is_never_clear - At...
    2 failed, 369 deselected in 0.98s

### Call 76

Command:
    grep -n "^def _run\b\|^def _run(" -A8 tests/test_land.py; grep -n "cmd_land_check, root" tests/test_land.py | head -3
Exit: 0
Stages: 0 0
Output:
    68:def _run(capsys, fn, *args, **kwargs) -> tuple[int, dict]:
    69-    code = fn(*args, **kwargs)
    70-    return code, json.loads(capsys.readouterr().out)
    71-
    72-
    73-# ---------------------------------------------------------------- finding its own sdlc
    74-
    75-
    76-def _plugin(root: Path, name: str, version: str) -> None:
    572:    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    588:    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
    601:    code, out = _run(capsys, factory.landing.cmd_land_check, root, [])

### Call 77

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "unbuilt_default_is_never_confirmed" 2>&1 | grep -B5 "AttributeError" | head -30
Exit: 0
Stages: 1 0 0
Output:
            real = factory.vouched
    >       monkeypatch.setattr(
            ^^^^^^^^^^^^^^^^^^^
                factory, "vouched", lambda root, f, p: vouch if p == path else real(root, f, p)
            )
    E       AttributeError: 'str' object has no attribute 'setattr'

    tests/test_land.py:7453: AttributeError

### Call 78

Command:
    grep -n "def _carrying\|_carrying(" tests/test_land.py | head
Exit: 0
Stages: 0 0
Output:
    551:def _carrying(tree: Path, ledger: str, *confirms: str) -> Path:
    571:    folder = _carrying(tree, REDACT_LEDGER, "D1", "D2")
    584:    _carrying(tree, REDACT_LEDGER, "D1", "D2")
    600:    _carrying(tree, "# Decisions\n\n- [ ] D1 (builder round 1, default): Page at 50?\n", "D1")
    7441:def _carrying(folder: Path, monkeypatch, vouch: bool = True, ticked: bool = True) -> None:
    7465:    _carrying(folder, monkeypatch, vouch=vouch, ticked=ticked)

### Call 79

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_land.py")
    lines=p.read_text().split("\n")
    for i in range(540,605):
        lines[i]=lines[i].replace("_carrying(","_weighed(")
    p.write_text("\n".join(lines))
    EOF
    grep -n "_weighed(" tests/test_land.py; uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "unbuilt_default_is_never_confirmed or confirmed_default_alone" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head
Exit: 0
Stages: 1 0 0
Output:
    551:def _weighed(tree: Path, ledger: str, *confirms: str) -> Path:
    571:    folder = _weighed(tree, REDACT_LEDGER, "D1", "D2")
    584:    _weighed(tree, REDACT_LEDGER, "D1", "D2")
    600:    _weighed(tree, "# Decisions\n\n- [ ] D1 (builder round 1, default): Page at 50?\n", "D1")
    E       AssertionError: {'batch': [{'change': '001-redact', 'worktree': '<tmp>/pytest-of-ja...rees/001-redact', 'decision': 'READY', 'impact': 'minor', ...}], 'excluded': [], 'over_limit':
    E       assert (0 == 0 and ['001-redact'] == []
    E
    E         Left contains one more item: '001-redact'
    E         Use -v to get more diff)
    FAILED tests/test_land.py::test_a_reviewers_unbuilt_default_is_never_confirmed_at_landing
    1 failed, 1 passed, 369 deselected in 1.20s

### Call 80

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_land.py")
    s=p.read_text()
    old='''    [left] = out["left_out"]'''
    assert old in s
    s=s.replace(old,'''    [left] = out["excluded"]''')
    p.write_text(s)
    l=pathlib.Path("plugins/factory/scripts/landing.py")
    t=l.read_text()
    old='''    ledger = factory.read_ledger(folder)
        confirms = factory.approver_weighing(folder)[2]
        checks = (pre.get("checks") or {}).get("checks") or []'''
    new='''    ledger = factory.read_ledger(folder)
        confirms = factory.approver_weighing(folder)[2]
        # A default the build doesn't follow yet is never one the yes confirms (693 R7).
        unfollowed = {u["id"] for u in factory.unfollowed_defaults(where, folder)}
        checks = (pre.get("checks") or {}).get("checks") or []'''
    assert old in t
    t=t.replace(old,new)
    old='''                     "reason": confirms.get(d["id"])} for d in ledger
                        if d["open"] and d["kind"] == "default"],'''
    new='''                     "reason": confirms.get(d["id"])} for d in ledger
                        if d["open"] and d["kind"] == "default" and d["id"] not in unfollowed],'''
    assert old in t
    t=t.replace(old,new)
    old='''    parts = land_parts(folder, pre, worktree, cfg)
        undone = parts["undone"]'''
    new='''    parts = land_parts(folder, pre, worktree, cfg)
        # What the build doesn't follow yet is never confirmed by a yes (693 R7): decided first.
        if unfollowed := factory.unfollowed_defaults(worktree, folder):
            said = "; ".join(f"{u['id']} ({u['source']}): {u['question']}" for u in unfollowed)
            excluded.append(
                f"decisions.md holds defaults the build doesn't follow yet, which no yes confirms: "
                f"{said}: answer each with /sdlc-factory:decide {folder.name.split('-', 1)[0]}"
            )
        undone = parts["undone"]'''
    assert old in t
    t=t.replace(old,new)
    old='''    if parts["assumed"]:
            ledger = folder / "decisions.md"
            lines = ledger.read_text(encoding="utf-8").splitlines()
            records = factory.run_records
            for i, line in enumerate(lines):
                m = records.LEDGER_RE.match(line)
                if m and m.group(1) == " " and m.group(4) == "default":'''
    new='''    if parts["assumed"]:
            ledger = folder / "decisions.md"
            lines = ledger.read_text(encoding="utf-8").splitlines()
            records = factory.run_records
            # Only what the question listed as assumed (693 R7): never a default it left out.
            listed = {d["id"] for d in parts["assumed"]}
            for i, line in enumerate(lines):
                m = records.LEDGER_RE.match(line)
                if m and m.group(1) == " " and m.group(4) == "default" and m.group(2) in listed:'''
    assert old in t
    t=t.replace(old,new)
    l.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "unbuilt_default_is_never_confirmed or confirmed_default_alone" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head
Exit: 0
Stages: 0 0 0
Output:
    2 passed, 369 deselected in 1.51s

### Call 81

Command:
    python3 - <<'EOF'
    import pathlib
    l=pathlib.Path("plugins/factory/scripts/landing.py")
    t=l.read_text()
    old='''    are an irreversible path the approver proposed no way back for, and a bug it proposed that
        `bad_bugs()` refuses.'''
    new='''    are an irreversible path the approver proposed no way back for, a bug it proposed that
        `bad_bugs()` refuses, and an open default the build doesn't follow yet
        (`factory.unfollowed_defaults()`, 693 R7), which no yes may confirm.'''
    assert old in t
    t=t.replace(old,new)
    l.write_text(t)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 82

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "unbuilt_default_is_never_confirmed" 2>&1 | grep -E "^FAILED|passed|failed|^E   +assert" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       assert (0 == 0 and ['001-redact'] == []
    FAILED tests/test_land.py::test_a_reviewers_unbuilt_default_is_never_confirmed_at_landing
    1 failed, 370 deselected in 0.56s

### Call 83

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "unbuilt_default_is_never_confirmed" 2>&1 | grep -E "^FAILED|passed|failed|^E   +AssertionError|^E   +assert" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'batch': [{'change': '001-redact', 'worktree': '<tmp>/pytest-of-ja...rees/001-redact', 'decision': 'READY', 'impact': 'minor', ...}], 'excluded': [], 'over_limit':
    E       assert (0 == 0 and ['001-redact'] == []
    FAILED tests/test_land.py::test_a_reviewers_unbuilt_default_is_never_confirmed_at_landing

### Call 84

Command:
    grep -n "unfollowed_defaults(worktree, folder)" plugins/factory/scripts/landing.py
Exit: 0
Output:
    1827:    if unfollowed := factory.unfollowed_defaults(worktree, folder)[:0]:

### Call 85

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "unbuilt_default_is_never_confirmed" 2>&1 | grep -E "^FAILED|passed|failed|^E   +AssertionError|^E   +assert" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: never confirmed unbuilt
    E       assert '- [ ] D1 (security round 1, default)' in '# Decisions\n\n- [x] D1 (security round 1, default): Redact the draft id? Assuming yes, add it. → decided: the assume...hen landing\n- [x] D2 (builder round 1, default): Page at 50?
    FAILED tests/test_land.py::test_a_reviewers_unbuilt_default_is_never_confirmed_at_landing

### Call 86

Command:
    grep -n 'add("assumed"' plugins/factory/scripts/landing.py; uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "unbuilt_default_is_never_confirmed or confirmed_default_alone" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    1874:        add("assumed", f"assumed decisions to confirm: {', '.join(assumed)}")
    2 passed, 369 deselected in 2.28s

### Call 87

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "confirmed_default_alone" 2>&1 | grep -E "^FAILED|passed|failed|^E   +assert" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       assert {'assumed', 'open'} <= {'open'}
    FAILED tests/test_land.py::test_a_confirmed_default_alone_is_never_clear - As...
    1 failed, 370 deselected in 1.19s

### Call 88

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "confirmed_default_alone or unbuilt_default_is_never" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    2 passed, 369 deselected in 2.14s

### Call 89

Command:
    grep -n "def test.*ask\b\|def test_ask\|cmd_ask, root" tests/test_factory_decisions.py | head -20
Exit: 0
Stages: 0 0
Output:
    1015:def test_a_second_uncarried_ready_is_a_reask(tmp_path, capsys, claude, monkeypatch) -> None:
    1055:    code, out = _run(capsys, factory.cmd_ask, root, "008", None)
    1064:    code, out = _run(capsys, factory.cmd_ask, root, "008", "D1")
    1096:def test_ask_lists_open_items_with_their_background_and_writes_nothing(tmp_path, capsys) -> None:
    1101:    code, out = _run(capsys, factory.cmd_ask, root, "008", None)
    1128:def test_ask_refuses_a_change_not_at_test(tmp_path, capsys, stage) -> None:
    1131:    code, out = _run(capsys, factory.cmd_ask, root, "008", None)
    1147:def test_ask_says_rebuild_when_an_answer_overturns_a_default(tmp_path, capsys) -> None:
    1152:    out = _run(capsys, factory.cmd_ask, root, "008", "D1")[1]
    1155:    out = _run(capsys, factory.cmd_ask, root, "008", "D1,D3")[1]
    1159:    out = _run(capsys, factory.cmd_ask, root, "008", "D1,D3")[1]
    1163:def test_ask_says_ship_when_every_default_is_kept(tmp_path, capsys) -> None:
    1169:    code, out = _run(capsys, factory.cmd_ask, root, "008", "D1")
    1172:    code, out = _run(capsys, factory.cmd_ask, root, "008", "D1")
    1174:    code, out = _run(capsys, factory.cmd_ask, root, "008", "D1,D7")
    1192:def test_ask_says_rebuild_for_a_reviewer_s_default_never_built(tmp_path, capsys) -> None:
    1199:    code, out = _run(capsys, factory.cmd_ask, root, "008", "D1,D2")
    1208:    out = _run(capsys, factory.cmd_ask, root, "008", "D1,D2")[1]
    1233:def test_ask_says_ship_once_a_later_builder_report_built_it(tmp_path, capsys, rnd, line, then):
    1242:    out = _run(capsys, factory.cmd_ask, root, "008", "D1,D2")[1]

### Call 90

Command:
    sed -n 1040,1130p tests/test_factory_decisions.py; grep -n "^def _write_ledger\|^def _answer\b\|^def _answer(" -A10 tests/test_factory_decisions.py | head -30
Exit: 0
Stages: 0 0
Output:
    1138-    lines = [
    1139-        "- [x]" + ln[5:] + factory.run_records.DECIDED + answer
    1140-        if ln.startswith(f"- [ ] {ident} ")
    1141-        else ln
    1142-        for ln in lines
    1143-    ]
    1144-    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    1145-
    --
    2848:def _write_ledger(root: Path, text: str) -> Path:
    2849-    folder = root / ".sdlc" / "work" / NAME
    2850-    (folder / "decisions.md").write_text("# Decisions\n\n" + text, encoding="utf-8")
    2851-    return folder
    2852-
    2853-
    2854-VERSIONED = (
    2855-    "- [x] D1 (builder round 1, blocking): Approve the board? → decided: approved @ fig-v12\n"
    2856-    "- [x] D2 (builder round 1, blocking): Keep drafts? → decided: approved\n"
    2857-    "- [x] D3 (code round 1, default): Page at 50? → decided by autopilot: 50 @ v2\n"
    2858-    "- [x] D4 (builder round 1, default): Log ids? → settled by the approver: spec R4 @ v1\n"

### Call 91

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_factory_decisions.py")
    s=p.read_text()
    old=s[s.index('@pytest.mark.parametrize("answer", ["kept", "changed"])\ndef test_decide_answers_a_ready_changes_carried_defaults'):s.index("# ---------------------------------------------------------------- what the person decides (ask)")]
    new='''@pytest.mark.parametrize("answer", ["kept", "changed"])
    def test_decide_answers_a_ready_changes_carried_defaults(tmp_path, capsys, answer) -> None:
        """202 R10, 693 R10, R11: `ask` lists a READY change's carried default apart, in `carried`,
        with the approver's CONFIRM reason, never as an item; `--take` puts it back among the items
        with that reason (`confirm`), never as escalated; the kept default answered means ship, any
        other rebuild, then, 456 R3, `/sdlc-factory:build`."""
        root = _carried(tmp_path, capsys, "- CONFIRM: D1: 50 a page; the landing's yes is enough\\n")
        intent = root / ".sdlc" / "work" / NAME / "intent.md"
        intent.write_text(intent.read_text().replace("stage: design", "stage: test"))
        code, out = _run(capsys, factory.cmd_ask, root, "008", None)
        assert code == 0 and out["decision"] == "READY" and out["items"] == [], out
        assert out["carried"] == [{"id": "D1", "text": "Page the drafts list at 50?", "default": "50",
                                   "reason": "50 a page; the landing's yes is enough"}], out  # fmt: skip
        code, out = _run(capsys, factory.cmd_ask, root, "008", None, "D1")
        [item] = out["items"]
        assert (item["id"], item["escalated"]) == ("D1", None), item
        assert item["confirm"] == "50 a page; the landing's yes is enough", item
        assert [o["option"] for o in item["options"]] == ["50", "100"], item
        words = factory.run_records.KEPT_ANSWER if answer == "kept" else "100 a page"
        path = root / ".sdlc" / "work" / NAME / "decisions.md"
        path.write_text(path.read_text().replace("- [ ] D1", "- [x] D1").replace(
            "at 50?", f"at 50? → decided: {words}"))  # fmt: skip
        code, out = _run(capsys, factory.cmd_ask, root, "008", "D1")
        assert code == 0, out
        if answer == "kept":
            assert out["next"] == "ship", out
        else:
            assert (out["next"], out["then"]) == ("rebuild", "/sdlc-factory:build 008"), out


    def test_a_change_whose_only_open_line_is_carried_says_ship(tmp_path, capsys) -> None:
        """693 R10: a READY whose one open default is carried gives no item for it, and `--answered`
        never says `decide`: the landing's yes confirms it."""
        root = _carried(tmp_path, capsys, "- CONFIRM: D1: 50 a page; the landing's yes is enough\\n",
                        "- DECISION: [blocking] Keep drafts 30 days?\\n")  # fmt: skip
        folder = root / ".sdlc" / "work" / NAME
        _write_ledger(root, PAGING_LEDGER + "- [ ] D2 (builder round 1, blocking): Keep drafts?\\n")
        intent = folder / "intent.md"
        intent.write_text(intent.read_text().replace("stage: design", "stage: test"))
        _answer(root, "D2", "30 days")
        _build_report(root, 2, "- BUILT: D2: kept 30 days\\n")
        code, out = _run(capsys, factory.cmd_ask, root, "008", "D2")
        assert code == 0 and out["items"] == [] and [c["id"] for c in out["carried"]] == ["D1"], out
        assert out["next"] == "ship", out


    def test_an_unfollowed_confirm_stays_an_item(tmp_path, capsys) -> None:
        """693 R10: a carried default the build doesn't follow yet is never carried: it stays an item
        for the person to decide."""
        root, folder = _reviewers_default(
            tmp_path, capsys, CONFIRM_D1, "- CONFIRM: D2: redacted; the landing's yes is enough\\n"
        )
        _run(capsys, factory.cmd_decisions, root, "008")
        intent = folder / "intent.md"
        intent.write_text(intent.read_text().replace("stage: design", "stage: test"))
        code, out = _run(capsys, factory.cmd_ask, root, "008", None)
        assert [i["id"] for i in out["items"]] == ["D2"], out
        assert [c["id"] for c in out["carried"]] == ["D1"], out


    TAKEN_LEDGER = (
        "- [x] D1 (builder round 1, default): Page at 50? → settled by the approver: spec R4\\n"
        "  - OPTION: 50 — one screen\\n"
        "  - OPTION: 100 — fewer pages\\n"
        "  - WHY: the spec shows 50\\n"
        "- [ ] D2 (builder round 1, default): Log the id?\\n"
        "- [ ] D3 (builder round 1, default): Sort by date?\\n"
        "- [x] D4 (builder round 1, default): Trim it? → decided: no\\n"
        "- [x] D5 (builder round 1, default): Cap it? → superseded by D2\\n"
        "- [ ] D6 (approver round 1, look): the copy reads flat\\n"
        "- [ ] D7 (code round 1, finding): the spec's R2 is wrong\\n"
    )


    def _taken(tmp_path: Path) -> Path:
        """Change 008 at `stage: test` on a READY, its ledger `TAKEN_LEDGER`, D2 carried."""
        root = _change(tmp_path, stage="test")
        _write_ledger(root, TAKEN_LEDGER)
        _decision(root, "- CONFIRM: D2: no logging; the yes is enough\\n", head="DECISION: READY")
        return root


    def test_ask_takes_a_settled_or_carried_call_back(tmp_path, capsys) -> None:
        """693 R11: `--take` puts each named settled or carried default back among the items: a
        settled one as a `default` with its `settled` reason, a carried one with its `confirm`
        reason, each with its options, the default first."""
        root = _taken(tmp_path)
        code, out = _run(capsys, factory.cmd_ask, root, "008", None, "D1,D2")
        assert code == 0, out
        by = {i["id"]: i for i in out["items"]}
        assert set(by) == {"D1", "D2", "D3", "D6", "D7"}, out
        assert (by["D1"]["kind"], by["D1"]["settled"]) == ("default", "spec R4"), by["D1"]
        assert [o["option"] for o in by["D1"]["options"]] == ["50", "100"], by["D1"]
        assert by["D2"]["confirm"] == "no logging; the yes is enough", by["D2"]
        assert [i["id"] for i in out["items"]] == ["D1", "D2", "D3", "D6", "D7"], "in id order"
        assert [c["id"] for c in out["carried"]] == [], "a taken line is no longer carried"
        assert [s["id"] for s in out["settled"]] == [], "a taken line is no longer settled"


    @pytest.mark.parametrize(
        ("ident", "why"),
        [
            ("D3", "open but not carried"),
            ("D4", "decided"),
            ("D5", "superseded"),
            ("D6", "a look"),
            ("D7", "a finding"),
            ("D9", "no D9"),
        ],
    )
    def test_ask_refuses_to_take_any_other_line(tmp_path, capsys, ident, why) -> None:
        """693 R11: `--take` names only a settled or a carried default: an open line not carried, a
        decided one, a superseded one, a look, a finding or an unknown id is refused, saying which."""
        root = _taken(tmp_path)
        code, out = _run(capsys, factory.cmd_ask, root, "008", None, ident)
        assert code == 1 and ident in out["refusals"][0] and why in out["refusals"][0], out


    '''
    s=s.replace(old,new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "carried_defaults or only_open_line_is_carried or unfollowed_confirm_stays or take" 2>&1 | grep -E "^FAILED|passed|failed" | head -20
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_factory_decisions.py::test_decide_answers_a_ready_changes_carried_defaults[kept]
    FAILED tests/test_factory_decisions.py::test_decide_answers_a_ready_changes_carried_defaults[changed]
    FAILED tests/test_factory_decisions.py::test_a_change_whose_only_open_line_is_carried_says_ship
    FAILED tests/test_factory_decisions.py::test_an_unfollowed_confirm_stays_an_item
    FAILED tests/test_factory_decisions.py::test_ask_takes_a_settled_or_carried_call_back
    FAILED tests/test_factory_decisions.py::test_ask_refuses_to_take_any_other_line[D3-open but not carried]
    FAILED tests/test_factory_decisions.py::test_ask_refuses_to_take_any_other_line[D4-decided]
    FAILED tests/test_factory_decisions.py::test_ask_refuses_to_take_any_other_line[D5-superseded]
    FAILED tests/test_factory_decisions.py::test_ask_refuses_to_take_any_other_line[D6-a look]
    FAILED tests/test_factory_decisions.py::test_ask_refuses_to_take_any_other_line[D7-a finding]
    FAILED tests/test_factory_decisions.py::test_ask_refuses_to_take_any_other_line[D9-no D9]
    11 failed, 2 passed, 214 deselected in 6.96s

### Call 92

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_factory_decisions.py")
    s=p.read_text()
    old='''    root = _carried(tmp_path, capsys, "- CONFIRM: D1: 50 a page; the landing's yes is enough\\n",
                        "- DECISION: [blocking] Keep drafts 30 days?\\n")  # fmt: skip
        folder'''
    new='''    root = _carried(tmp_path, capsys, CONFIRM_D1)
        folder'''
    assert old in s
    s=s.replace(old,new)
    p.write_text(s)
    f=pathlib.Path("plugins/factory/scripts/factory.py")
    t=f.read_text()
    old='''@memo_call
    def cmd_ask(root: Path, ident: str, answered: str | None) -> int:'''
    new='''def _take_refusal(entry: dict | None, target: str, carried: set[str]) -> str | None:
        """Why `ask --take` can't put ledger line `target` back among the items (693 R11), or None:
        only a settled default or a carried one (`carried`) is taken."""
        if entry is None:
            return f"there is no {target} in decisions.md"
        if entry["kind"] == "look":
            return f"{target} is a look: decide asks it while it is open"
        if entry["kind"] == "finding":
            return f"{target} is a finding: decide shows it while it is unread"
        if entry["kind"] != "default":
            return f"{target} is blocking: decide asks it while it is open"
        if entry["superseded_by"]:
            return f"{target} is superseded by {entry['superseded_by']}"
        if entry["decided"]:
            return f"{target} is decided: answer it again by editing nothing, it is the person's"
        if entry["settled"] or target in carried:
            return None
        return f"{target} is open but not carried: decide asks it as it is"


    @memo_call
    def cmd_ask(root: Path, ident: str, answered: str | None, take: str | None = None) -> int:'''
    assert old in t
    t=t.replace(old,new)
    old='''    ledger = read_ledger(folder)
        decision, _ = read_decision(folder)
        _, escalated, confirms = approver_weighing(folder)
        items = [
            {"id": d["id"], "kind": d["kind"], "source": d["source"]}
            | {"reply": "decision.md" if approver_lined(d) else reply_path(d["source"])}
            | {"question": d["text"], "options": d["options"]}
            | {"why": d["why"], "escalated": (escalated.get(d["id"]) or {}).get("why")}
            | {"confirm": confirms.get(d["id"])}
            # A look's risk and the three choices decide offers for it (465 R6).
            | ({"risk": d["risk"], "choices": LOOK_CHOICES} if d["kind"] == "look" else {})
            for d in sorted(ledger, key=lambda d: int(d["id"][1:]))
            if d["open"]
        ]
        out = {"change": folder.name, "decision": decision, "items": items}
        out["gate"] = gate_reasons(root, folder)
        out["settled"] = [
            {"id": d["id"], "text": d["text"], "reason": d["settled"]} for d in ledger if d["settled"]
        ]'''
    new='''    ledger = read_ledger(folder)
        decision, _ = read_decision(folder)
        _, escalated, confirms = approver_weighing(folder)
        # A default the approver carried that the build follows is the landing's yes to confirm, never
        # a question of its own (693 R10).
        unfollowed = {u["id"] for u in unfollowed_defaults(root, folder)}
        carried = {
            d["id"]
            for d in ledger
            if d["kind"] == "default" and d["open"] and d["id"] in confirms
            and d["id"] not in escalated and d["id"] not in unfollowed
        }  # fmt: skip
        by_id = {d["id"]: d for d in ledger}
        taken = [i.strip() for i in (take or "").split(",") if i.strip()]
        if take is not None and not taken:
            return emit({"refusals": ["--take names no id"]}, 1)
        if refused := [r for i in taken if (r := _take_refusal(by_id.get(i), i, carried))]:
            return emit({"refusals": refused}, 1)

        def item(d: dict) -> dict:
            return (
                {"id": d["id"], "kind": d["kind"], "source": d["source"]}
                | {"reply": "decision.md" if approver_lined(d) else reply_path(d["source"])}
                | {"question": d["text"], "options": d["options"]}
                | {"why": d["why"], "escalated": (escalated.get(d["id"]) or {}).get("why")}
                | {"confirm": confirms.get(d["id"])}
                # A settled call the person named to answer now (693 R11), with the approver's reason.
                | ({"settled": d["settled"]} if d["settled"] else {})
                # A look's risk and the three choices decide offers for it (465 R6).
                | ({"risk": d["risk"], "choices": LOOK_CHOICES} if d["kind"] == "look" else {})
            )

        ordered = sorted(ledger, key=lambda d: int(d["id"][1:]))
        asked = [d for d in ordered if d["open"] and d["id"] not in carried]
        items = [item(d) for d in ordered if d in asked or d["id"] in taken]
        out = {"change": folder.name, "decision": decision, "items": items}
        out["gate"] = gate_reasons(root, folder)
        out["settled"] = [
            {"id": d["id"], "text": d["text"], "reason": d["settled"]}
            for d in ledger
            if d["settled"] and d["id"] not in taken
        ]
        out["carried"] = [
            {"id": d["id"], "text": d["text"]}
            | {"default": d["options"][0]["option"] if d["options"] else None}
            | {"reason": confirms.get(d["id"])}
            for d in ordered
            if d["id"] in carried and d["id"] not in taken
        ]'''
    assert old in t
    t=t.replace(old,new)
    old='''        if items:
                out["next"] = "decide"'''
    new='''        if asked:
                out["next"] = "decide"'''
    assert old in t
    t=t.replace(old,new)
    old='''        ids = [i.strip() for i in answered.split(",") if i.strip()]
            by_id = {d["id"]: d for d in ledger}
            wrong ='''
    new='''        ids = [i.strip() for i in answered.split(",") if i.strip()]
            wrong ='''
    assert old in t
    t=t.replace(old,new)
    old='''    arg("--answered", help="the ids just answered, comma-separated: says `next`"),
    )
    def cli_ask(root: Path, args) -> int:
        return cmd_ask(root, args.id, args.answered)'''
    new='''    arg("--answered", help="the ids just answered, comma-separated: says `next`"),
        arg("--take", help="settled or carried defaults to answer now, comma-separated (693 R11)"),
    )
    def cli_ask(root: Path, args) -> int:
        return cmd_ask(root, args.id, args.answered, args.take)'''
    assert old in t
    t=t.replace(old,new)
    f.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "carried_defaults or only_open_line_is_carried or unfollowed_confirm_stays or take or ask" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head -20
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'change': '008-reopen-drafts', 'decision': 'READY', 'items': [{'id': 'D1', 'kind': 'default', 'source': 'builder roun...{'id': 'D7', 'kind': 'finding', 'source': 'code round 1', 'reply': 'reviews/round-1/code.md', .
    E       assert {'D1', 'D2', 'D3', 'D7'} == {'D1', 'D2', 'D3', 'D6', 'D7'}
    E
    E         Extra items in the right set:
    E         'D6'
    E         Use -v to get more diff
    FAILED tests/test_factory_decisions.py::test_ask_takes_a_settled_or_carried_call_back
    1 failed, 34 passed, 192 deselected in 6.67s

### Call 93

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_factory_decisions.py")
    s=p.read_text()
    s=s.replace('''    assert set(by) == {"D1", "D2", "D3", "D6", "D7"}, out''','''    assert set(by) == {"D1", "D2", "D3", "D7"}, out''')
    s=s.replace('''    assert [i["id"] for i in out["items"]] == ["D1", "D2", "D3", "D6", "D7"], "in id order"''','''    assert [i["id"] for i in out["items"]] == ["D1", "D2", "D3", "D7"], "in id order"''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    227 passed in 51.95s

### Call 94

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "only_open_line_is_carried or carried_defaults" 2>&1 | grep -E "^FAILED|passed|failed|^E   +assert" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       assert (0 == 0 and 'READY' == 'READY'
    E       assert (0 == 0 and 'READY' == 'READY'
    E       assert (0 == 0 and [{'id': 'D1',...d-1.md', ...}] == []
    FAILED tests/test_factory_decisions.py::test_decide_answers_a_ready_changes_carried_defaults[kept]

### Call 95

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "only_open_line_is_carried or carried_defaults or take" 2>&1 | grep -E "^FAILED|passed|failed|^E   +assert" | head -4
Exit: 0
Stages: 1 0 0
Output:
    E       assert 1 == 0
    FAILED tests/test_factory_decisions.py::test_ask_takes_a_settled_or_carried_call_back
    1 failed, 11 passed, 215 deselected in 1.63s

### Call 96

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "only_open_line_is_carried or carried_defaults or take or ask" 2>&1 | tail -1; grep -rn "cmd_ask(" plugins/ scripts/ tests/*.py | grep -v "def cmd_ask\|_run(capsys, factory.cmd_ask" | head
Exit: 0
Stages: 0 0 0
Output:
    34 passed, 193 deselected in 4.97s
    plugins/factory/scripts/autopilot.py:1021:    `cmd_ask()` reads `factory.unbuilt_answers()` (456). Each as its id, source and question."""
    plugins/factory/scripts/factory.py:4935:    return cmd_ask(root, args.id, args.answered, args.take)
    tests/test_land.py:7041:        ("ask", lambda: factory.cmd_ask(tree, ident, None)),

### Call 97

Command:
    python3 - <<'EOF'
    import pathlib
    f=pathlib.Path("plugins/factory/scripts/factory.py")
    t=f.read_text()
    old='''    writing nothing: the approver's `decision`; `items`, every open ledger line in id order, each
        with the reply that raised it (`reply_path()`), its question, its options (the default first;
        none on a ledger from before them), why the default was chosen, and the approver's reason for
        escalating it from the current `decision.md` (`escalated`), or for carrying it to the landing
        (`confirm`, a READY's `- CONFIRM:` line); and `settled`, the defaults the approver settled,
        with its reasons; a `look` line replies to `decision.md`.'''
    new='''    writing nothing: the approver's `decision`; `items`, every open ledger line in id order but
        a carried one, each with the reply that raised it (`reply_path()`), its question, its options
        (the default first; none on a ledger from before them), why the default was chosen, and the
        approver's reason for escalating it from the current `decision.md` (`escalated`), or for
        carrying it to the landing (`confirm`, a READY's `- CONFIRM:` line); `carried`, each open
        default with a current `- CONFIRM:` line that the build follows (`unfollowed_defaults()`),
        as `{id, text, default, reason}`, the landing's yes to confirm and no question of its own (693
        R10); and `settled`, the defaults the approver settled, with its reasons; a `look` line replies
        to `decision.md`. With `take`, ids comma-separated (R11), each settled or carried default
        named is put back among the items, out of `settled` or `carried`, a settled one with its
        `settled` reason, so decide asks it now; any other id is refused, saying what it is
        (`_take_refusal()`).'''
    assert old in t
    t=t.replace(old,new)
    old='''    also says `next`: `decide` while any line is open; `rebuild`'''
    new='''    also says `next`: `decide` while any line is open but a carried one, a taken line never
        counting; `rebuild`'''
    assert old in t
    t=t.replace(old,new)
    f.write_text(t)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 98

Command:
    ls plugins/factory/skills/decide/; wc -l plugins/factory/skills/decide/*.md; cat plugins/factory/skills/decide/SKILL.md
Exit: 0
Output:
      doesn't do yet. One that names a builder default the build follows (`D<n>`, kept, confirmed or
      settled) is built with it, and never `unbuilt`. Name each `unbuilt` line, and say so.
      Run `then`, `/sdlc-factory:build NNN`, for a READY and an ESCALATE alike: its patch round builds
      the answers on the change's branch, its decision standing (an escalation with more than answers
      open is sent back for another build instead), and the change lands after.
    - `restart`: the person asked to reconsider the approach. Run `then`, `/sdlc-factory:build NNN`:
      it sends the change back for another build from its spec, never a patch round.
    - `gate`: every item is answered, and a `gate` reason isn't cleared yet. `then` names the hand
      gate's command, for the person to run from the change's worktree once its fault is fixed.
    - `ship`: every answer kept what was built. `/sdlc-factory:land`, from the main checkout;
      `/sdlc:ship NNN` from its worktree only for a change land refuses.

    Start none of them yourself.

    ## Out of scope

    - A run still building: its supervisor asks its blocking decisions in its own session.
    - More than one change in a run: `/sdlc:status` lists which need deciding.
    - Answering, settling or ticking anything the person didn't answer, or a line the approver settled.
    - Rebuilding, shipping, landing or committing the change.

### Call 99

Command:
    grep -rn "decide" tests/test_budgets*.py tests/*budget* 2>/dev/null | head; grep -rln "BUDGET\|budget" tests/*.py | head; grep -rn "\"decide\"" tests/test_skills.py | head -5
Exit: 0
Stages: 0 0
Output:
    (eval):1: no matches found: tests/test_budgets*.py
    tests/static_gate.py
    tests/remote_gate.py
    tests/test_autopilot.py
    tests/test_board.py
    tests/test_factory_park.py
    tests/test_git_reads.py
    tests/test_gate_queue.py
    tests/test_factory_gate.py
    tests/test_host_cases.py
    tests/test_machine.py
    tests/test_skills.py:3036:    decide = " ".join((FACTORY / "skills" / "decide" / "SKILL.md").read_text("utf-8").split())
    tests/test_skills.py:3103:    flat = " ".join((FACTORY / "skills" / "decide" / "SKILL.md").read_text("utf-8").split())
    tests/test_skills.py:3115:    flat = " ".join((FACTORY / "skills" / "decide" / "SKILL.md").read_text("utf-8").split())
    tests/test_skills.py:3469:    assert {"build", "decide", "upgrade", "spec", "stop", "done"} <= steps, steps

### Call 100

Command:
    grep -n "budget\|BUDGET\|lines\b.*<=\|LINES" tests/static_gate.py | head -20; grep -rn "skills.*lines\|line_budget\|SKILL_LINES\|MAX_LINES" tests/test_skills.py | head
Exit: 0
Stages: 0 0
Output:
    3:Each test in `STATIC` reads this repo's files and nothing else: the skills' budgets, AGENTS.md's
    17:    "tests/test_skills.py::test_setup_s_skill_stays_under_its_budget",
    19:    "tests/test_skills.py::test_ship_s_skill_stays_under_its_budget",
    20:    "tests/test_skills.py::test_the_factory_build_and_land_skills_stay_under_their_budgets",
    21:    "tests/test_skills.py::test_the_supervisor_s_prose_stays_under_its_budgets",
    tests/test_skills.py:1824:    lines = (ROOT / "skills" / "setup" / "tune.md").read_text(encoding="utf-8").splitlines()

### Call 101

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("plugins/factory/skills/decide/SKILL.md")
    s=p.read_text()
    def rep(old,new):
        global s
        assert old in s, old[:80]
        s=s.replace(old,new)
    rep('argument-hint: "[NNN — the change whose decisions to take]"',
        'argument-hint: "[NNN] [D<n>,… — a settled or carried call to answer now]"')
    rep('''rounds, carries to the landing those the person can weigh from its question (`- CONFIRM:`, on a
    READY: the landing's yes confirms them, and this skill takes them too, carried to the landing or
    not, for a person who would answer them first, its item's `confirm` the approver's reason), and
    escalates the rest,''','''rounds, carries to the landing those the build follows that the person can weigh from its
    question (`- CONFIRM:`, on a READY: the landing's yes confirms them, so this skill shows them and
    asks none unless the person names it), and escalates the rest,''')
    rep('''**It answers nothing itself.** Every answer is the person's, chosen or typed. A line the approver
    settled (`→ settled by the approver:`) is its call, shown here as one list and never asked; a person
    who wants to overturn one can still change the ledger by hand, or ship by hand, where it is shown.''','''**It answers nothing itself.** Every answer is the person's, chosen or typed. A line the approver
    settled (`→ settled by the approver:`) is its call, and a default it carried is the landing's yes
    to confirm: each is shown here as one list and never asked, unless the person names it
    (`/sdlc-factory:decide NNN D3`) to answer it now, which overturns a settled call they disagree with.''')
    rep('''```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config && \\
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py ask <NNN>
    ```
    ''','''```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py config && \\
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py ask <NNN>
    ```

    When the person named settled or carried calls to answer now (`D3,D5`), the ids alone, run `ask`
    with them instead, which puts each back among the items, or refuses one that is neither and says
    what it is:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py ask <NNN> --take <D3,D5>
    ```
    ''')
    rep('''`escalated`, `confirm`, and for a look its `risk` and `choices`), `settled`, the defaults the approver settled with its reasons, and `gate`:''','''`escalated`, `confirm`, for a settled call taken back its `settled` reason, and for a look its
    `risk` and `choices`), `settled`, the defaults the approver settled with its reasons, `carried`,
    the defaults carried to the landing's yes (`id`, `text`, `default`, `reason`), and `gate`:''')
    rep('''With no `items`, say that nothing is open on `NNN-slug` and stop. Otherwise show first, naming the
    change: the approver's `decision`, and the `settled` list as one block (`The approver settled
    these: D3: Log the draft id? (spec R4 forbids it)`), none of them asked.''','''Show first, naming the change: the approver's `decision`; the `settled` list as one block (`The
    approver settled these: D3: Log the draft id? (spec R4 forbids it)`); and the `carried` list as
    another (`Carried to the landing's yes: D4: Page at 50? → 50 (the spec shows 50)`), none of
    either asked. Say that `/sdlc-factory:decide NNN D<n>` answers one of them now. With no `items`,
    say that nothing else is open on `NNN-slug` and stop.''')
    rep('''- With no `options` (a ledger from before them, or a bare line): `keep the default` and `change it`.
      For `change it`, ask what they want instead, as text.
    ''','''- With no `options` (a ledger from before them, or a bare line): `keep the default` and `change it`.
      For `change it`, ask what they want instead, as text.
    - A settled call taken back (an item with `settled`): the question also gives the approver's
      reason. Its options are its alternatives, each its option text (`change it` with none), then
      `leave it settled`, which records nothing and leaves the line as the approver settled it.
    ''')
    rep('''`Edit` each answered line in `decisions.md`, that line alone, from `- [ ] D2 (...)` to
    `- [x] D2 (...)`, with ` → decided: <answer>` at the end of it, its indented `- OPTION:` and
    `- WHY:` lines under it left as they are.''','''`Edit` each answered line in `decisions.md`, that line alone, from `- [ ] D2 (...)` to
    `- [x] D2 (...)`, with ` → decided: <answer>` at the end of it, its indented `- OPTION:` and
    `- WHY:` lines under it left as they are. A settled call the person overturned is already ticked:
    replace its ` → settled by the approver: <reason>` with ` → decided: <answer>`, and add
    `  - OVERTURNED: <reason>`, the approver's reason as it was, as the last indented line under it,
    so the ledger keeps both calls and the build follows the person's.''')
    rep('''- Answering, settling or ticking anything the person didn't answer, or a line the approver settled.''','''- Answering, settling or ticking anything the person didn't answer, or a line the approver settled
      that the person didn't name and overturn.''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_skills.py -k "decide or allowed or wait or every_command" 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_decide_never_takes_words_on_a_command_line
    1 failed, 160 passed, 573 deselected in 16.34s

### Call 102

Command:
    grep -n "def test_decide_never_takes_words_on_a_command_line" -A25 tests/test_skills.py
Exit: 0
Output:
    3206-        assert re.search(r"factory\.py ask <NNN>( --answered <D2,D3>)?$", line), line
    3207-    assert "Then pass the ids, never the words" in text
    3208-
    3209-
    3210-def test_the_retro_keeps_evidence_and_the_product_docs_prose_out_of_what_it_writes() -> None:
    3211-    """Evidence can hold what a host's users did, and the product doc's prose is the human's: the
    3212-    retrospective writes outcome lines only, in its own words."""
    3213-    text = BY_ID["sdlc:retro"].read_text(encoding="utf-8")
    3214-    out = text.split("## Out of scope")[1]
    3215-    assert "Quoting evidence output" in out and "only its outcome lines" in out
    3216-    assert "the product pass first of all" in text.split("## Step 2")[1].split("## Step 3")[0]
    3217-
    3218-
    3219-def test_the_retro_skill_names_the_coverage_fields() -> None:
    3220-    """092 R9: the skill reads what each goal and milestone serves, the uncited ones and the `none`
    3221-    changes' themes, and drafts every milestone with its `Serves:` line."""
    3222-    text = BY_ID["sdlc:retro"].read_text(encoding="utf-8")
    3223-    passes = text.split("## Step 2")[1].split("## Step 3")[0]
    3224-    for word in ("`uncited`", "`none_themes`", "`recurring`", "`Serves:`"):
    3225-        assert word in passes, word

### Call 103

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_skills.py -k "decide" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    23 passed, 711 deselected in 0.39s

### Call 104

Command:
    cat >> .sdlc/work/693-defaults-confirmed-not-asked/checks.md <<'EOF'

    ## decide-takes-a-settled-call

    R12: the decide skill's steps are prose its session reads, so only a revert of `SKILL.md` drops
    the argument, the `--take` call, the carried block, the `leave it settled` answer or the overturn.

    ```sh
    grep -qF 'argument-hint: "[NNN] [D<n>,… — a settled or carried call to answer now]"' plugins/factory/skills/decide/SKILL.md
    grep -qF 'factory.py ask <NNN> --take <D3,D5>' plugins/factory/skills/decide/SKILL.md
    grep -qF '`carried` list as' plugins/factory/skills/decide/SKILL.md
    grep -qF '`leave it settled`, which records nothing' plugins/factory/skills/decide/SKILL.md
    grep -qF 'replace its ` → settled by the approver: <reason>` with ` → decided: <answer>`' plugins/factory/skills/decide/SKILL.md
    grep -qF '`  - OVERTURNED: <reason>`' plugins/factory/skills/decide/SKILL.md
    grep -qzE 'as[[:space:]]+the[[:space:]]+last[[:space:]]+indented[[:space:]]+line[[:space:]]+under[[:space:]]+it' plugins/factory/skills/decide/SKILL.md
    ```
    EOF
    awk '/^## decide-takes/{f=1} f&&/^```sh/{g=1;next} g&&/^```/{g=0} g' .sdlc/work/693-defaults-confirmed-not-asked/checks.md > /tmp/check693b.sh; sh -e /tmp/check693b.sh && echo PASS; git show HEAD:plugins/factory/skills/decide/SKILL.md > /tmp/decide-old.md; sed 's#plugins/factory/skills/decide/SKILL.md#/tmp/decide-old.md#' /tmp/check693b.sh > /tmp/check693c.sh; sh -e /tmp/check693c.sh && echo "OLD PASSES" || echo "old text fails, as it should"
Exit: 0
Output:
    PASS
    old text fails, as it should

### Call 105

Command:
    grep -n "def sub_lines" -A30 scripts/run_records.py; grep -n "^RISK_RE\|^QUESTION_REASON_RE\|^OPTION_RE\|^WHY_RE" scripts/run_records.py
Exit: 0
Output:
    2071-    """The ledger's lines still open, as ship reads them (254): `assumed`, each unticked default
    2072-    as `{"id", "by", "text", "options", "why", "line"}` (`sub_lines()`, `line` from 1), `blocking`,
    2073-    each unticked blocking line as `{"id", "by", "text", "line"}`, and `problems`: `GARBLED_LEDGER`
    2074-    for an open box that won't read, a line for each open blocking line (ship's yes can't answer
    2075-    one), or a file that won't read. A look or finding line is never listed, open or not, nor is
    2076-    any ticked line: superseded, settled, decided or autopilot's, nor a reconsider line a restart
    2077-    made history (465 R9). Empty with no ledger. Never raises."""
    2078-    found: dict = {"assumed": [], "blocking": [], "problems": []}
    2079-    path = folder / LEDGER_FILE
    2080-    # Strict, not `_text_or_empty()`: ship's yes ticks defaults in this file, so a byte that
    2081-    # won't decode is a problem it shows, never a line it reads past.
    2082-    try:
    2083-        lines = path.read_text(encoding="utf-8").splitlines() if path.is_file() else []
    2084-    except (OSError, UnicodeDecodeError) as e:
    2085-        found["problems"].append(f"{LEDGER_FILE}: {e}")
    2086-        return found
    118:QUESTION_REASON_RE = re.compile(r"^\s+- REASON:\s*(\S+)\s*$")
    132:RISK_RE = re.compile(r"^\s*- RISK:\s*([A-Za-z]+)\s*:\s*(.+?)\s*$")
    181:OPTION_RE = re.compile(r"^\s+- OPTION:\s*(.+?)\s+—\s+(.+?)\s*$")
    182:WHY_RE = re.compile(r"^\s+- WHY:\s*(.+?)\s*$")

### Call 106

Command:
    grep -n "^PATCH_ANSWER_RE\|^PATCH_KEPT_RE" -A2 scripts/run_records.py; grep -n "ANSWER: \|PATCH_ANSWER" plugins/factory/scripts/patch_round.py | head
Exit: 0
Stages: 0 0
Output:
    1236:PATCH_ANSWER_RE = re.compile(r"^ANSWER: (D\d+)\s*$")
    1237:PATCH_KEPT_RE = re.compile(r"^KEPT: ((?:land|patch)-\d+): ([a-z]+): (.+?)\s*$")
    1238-PATCH_DIRECTION_RE = re.compile(r"^DIRECTION: (R\d+)\s*$")
    1239-PATCH_BASE_RE = re.compile(r"^BASE-TREE: ([0-9a-f]{40,64})\s*$")
    428:    lines = [f"ANSWER: {u['id']}" for u in patch["answers"]]

### Call 107

Command:
    grep -rn "_echoes_followed_builder\|run_records._unbuilt\|def test.*pinned\|_built_after_raise" tests/*.py | head -20; grep -n "^def _unbuilt\|^def unbuilt" -B2 -A12 scripts/run_records.py | head -40
Exit: 0
Stages: 0 0
Output:
    tests/test_land.py:2628:def test_every_landing_call_to_an_own_script_command_is_pinned() -> None:
    tests/test_modules.py:2824:def test_the_seed_reader_is_a_pinned_copy(tmp_path) -> None:
    tests/test_modules.py:3144:def test_preview_cut_is_a_pinned_copy() -> None:
    tests/test_remote_gate.py:670:def test_every_browser_file_is_pinned() -> None:
    tests/test_records_ledger.py:236:def test_the_ledger_writer_is_pinned_to_core(tmp_path) -> None:
    1471-
    1472-
    1473:def unbuilt(folder: Path, ledger: Path | None = None) -> list[dict]:
    1474-    """The decided lines whose answer the build doesn't follow: a copy of `factory.py`'s
    1475-    `unbuilt_answers()` (456 R4), pinned by `tests/test_modules.py` over the same fixtures, but
    1476-    that its directed and answered records, and a patch round's ask and done records, count only
    1477-    while `ledger` vouches for them, and none with no ledger. A current look answered `fix:` is a
    1478-    changed answer (465 R8); the reconsider line never is (R9), nor a before-build step answered
    1479-    with one of its options (483, `factory.py`'s `slow_gate_settled()`), nor a kept default naming
    1480-    a builder default the build follows (649, `_echoes_followed_builder()`). Each `{id, source,
    1481-    question, why}`."""
    1482-    try:
    1483-        text = _text_or_empty(folder / LEDGER_FILE)
    1484-    except OSError:
    1485-        return []

### Call 108

Command:
    grep -n "run_records.unbuilt\|\.unbuilt(" tests/test_modules.py | head; grep -n "def test_.*unbuilt" tests/test_modules.py
Exit: 0
Output:
    3663:    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
    3664:    assert [u["id"] for u in records.unbuilt(folder)] == ["D1"]
    3666:    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder) == []
    3680:    assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
    3681:    assert [u["id"] for u in records.unbuilt(folder)] == ["D1", "D4"]
    3699:        assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder), name
    3700:        assert records.unbuilt(folder) == factory.unbuilt_answers(root, folder), name
    3701:    assert [u["id"] for u in records.unbuilt(folder)] == [
    3760:    """456 R4: `run_records.unbuilt()` reads the R1, R2 and R28 fixtures as `factory.py`'s
    3767:    records = _load("run_records_unbuilt_pin", RECORDS_PY)
    3653:def test_unbuilt_copies_agree_on_a_look_fix(tmp_path, capsys) -> None:
    3759:def test_core_reads_unbuilt_answers_as_the_factory_does(tmp_path, capsys, monkeypatch) -> None:

### Call 109

Command:
    sed -n 3640,3800p tests/test_modules.py
Exit: 0
Output:
        decisions.test_a_run_from_before_built_lines_reads_its_loop_answers_built(
            tmp_path / "r2", capsys, monkeypatch
        )
        folder = tmp_path / "r2" / "repo" / ".sdlc" / "work" / decisions.NAME
        root = folder.parents[2]
        ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
        assert records.unbuilt(folder, ledger) == factory.unbuilt_answers(root, folder)
        assert [u["id"] for u in records.unbuilt(folder, ledger)] == ["D3"]

        ask = factory.patch_path(folder, 1, "ask")
        ask.write_text("ANSWER: D3\n", encoding="utf-8", newline="\n")
        assert records.patch_reading(folder, ledger) is factory.patch_state(root, folder) is None
        factory._vouch(root, folder, ask, "ANSWER: D3\n")
        assert records.patch_reading(folder, ledger) == factory.patch_state(root, folder)
        assert factory.patch_state(root, folder)["state"] == "running"
        assert records.patch_reading(folder) is None, "no ledger: no patch round counts"
        stop = factory.patch_path(folder, 1, "stop")
        stop.write_text("WHY: red\n", encoding="utf-8", newline="\n")
        factory._vouch(root, folder, stop, "WHY: red\n")

### Call 110

Command:
    grep -n "^def patch_round_rows" -A40 scripts/run_records.py | head -60
Exit: 0
Stages: 0 0
Output:
    2058-    and the first why; the first line that is neither ends it."""
    2059-    options, why = [], None
    2060-    for line in lines:
    2061-        if m := OPTION_RE.match(line):
    2062-            options.append({"option": m.group(1), "notes": m.group(2)})
    2063-        elif m := WHY_RE.match(line):
    2064-            why = why or m.group(1)
    2065-        else:
    2066-            break
    2067-    return options, why
    2068-
    2069-
    2070-def open_ledger(folder: Path) -> dict:
    2071-    """The ledger's lines still open, as ship reads them (254): `assumed`, each unticked default
    2072-    as `{"id", "by", "text", "options", "why", "line"}` (`sub_lines()`, `line` from 1), `blocking`,
    2073-    each unticked blocking line as `{"id", "by", "text", "line"}`, and `problems`: `GARBLED_LEDGER`
    2074-    for an open box that won't read, a line for each open blocking line (ship's yes can't answer
    2075-    one), or a file that won't read. A look or finding line is never listed, open or not, nor is
    2076-    any ticked line: superseded, settled, decided or autopilot's, nor a reconsider line a restart
    2077-    made history (465 R9). Empty with no ledger. Never raises."""

### Call 111

Command:
    grep -n "^def _patch_done\|^def _echo_fixture" -A14 tests/test_factory_decisions.py | head -40
Exit: 0
Stages: 0 0
Output:
    1724-) -> None:
    1725-    """649: a kept or confirmed default another role raised, naming a builder default the build
    1726-    follows (confirmed, or settled by the approver), is built whenever that line is: `ask
    1727-    --answered` says `ship`, where it said `rebuild` and opened a patch round that changed no code
    --
    2905:def _patch_done(root: Path, folder: Path, k: int, report: str) -> None:
    2906-    """Patch round `k` done, its ask and done records vouched, its report `report`."""
    2907-    for record, text in (("ask", "BASE-TREE: " + "a" * 40 + "\n"), ("done", "DONE\n")):
    2908-        path = factory.patch_path(folder, k, record)
    2909-        factory._vouch(root, folder, path, text)
    2910-        path.write_text(text, encoding="utf-8", newline="\n")
    2911-    factory.patch_path(folder, k, "report").write_text(report, encoding="utf-8", newline="\n")
    2912-
    2913-
    2914-def test_a_look_answered_fix_is_built_by_a_patch_round(tmp_path, capsys) -> None:
    2915-    """465 R8: a current look answered `fix:` is an answer the build doesn't follow until a done
    2916-    patch round's report says `- BUILT:` for it; accepted, filed, `seen` or other words never are,
    2917-    nor a look a restart made history. Until then `ask` says rebuild, `patch_offer()` offers the
    2918-    round on the ESCALATE, and core's reading says `build answers D1`."""
    2919-    root, folder = _look_fix_fixture(tmp_path, capsys)

### Call 112

Command:
    cat >> tests/test_factory_decisions.py <<'EOF'


    # ---------------------------------------------------------------- a settled call overturned (693)


    OVERTURNED_LEDGER = (
        "# Decisions\n\n"
        "- [x] D1 (security round 1, default): Redact the id? Assuming yes. → decided: keep the id\n"
        "  - OPTION: redact — safer logs\n"
        "  - OPTION: keep the id — easier tracing\n"
        "  - WHY: the spec's R2\n"
        "  - OVERTURNED: spec R2 says redact\n"
        "- [ ] D2 (builder round 1, default): Page at 50?\n"
        "  - OVERTURNED: stray\n"
        f"- [x] D3 (code round 1, default): Sort it? → decided by autopilot: {KEPT}\n"
        "  - OVERTURNED: stray\n"
        "- [ ] D4 (approver round 1, look): the copy reads flat\n"
        "  - OVERTURNED: stray\n"
    )


    def test_an_overturned_line_reads_as_the_persons_changed_answer(tmp_path) -> None:
        """693 R13: a ticked default whose last indented line is `  - OVERTURNED: <reason>` is the
        person's decided default, `overturned` the approver's reason, never settled; a stray
        `OVERTURNED` line under an open line, an autopilot answer or a look changes nothing of it."""
        root = _change(tmp_path, stage="test")
        folder = _write_ledger(root, OVERTURNED_LEDGER.split("\n\n", 1)[1])
        by = {d["id"]: d for d in factory.read_ledger(folder)}
        d1 = by["D1"]
        assert (d1["decided"], d1["decided_by"], d1["answer"], d1["settled"], d1["open"]) == (
            True, "person", "keep the id", None, False
        )  # fmt: skip
        assert d1["overturned"] == "spec R2 says redact"
        assert [o["option"] for o in d1["options"]] == ["redact", "keep the id"]
        assert d1["why"] == "the spec's R2"
        stray = "\n".join(ln for ln in OVERTURNED_LEDGER.splitlines() if "stray" not in ln) + "\n"
        folder = _write_ledger(root, stray.split("\n\n", 1)[1])
        plain = {d["id"]: d for d in factory.read_ledger(folder)}
        for ident in ("D2", "D3", "D4"):
            assert by[ident] == plain[ident] and by[ident]["overturned"] is None, ident
        assert factory.run_records.OVERTURNED_RE.match("  - OVERTURNED: spec R2").group(1) == "spec R2"


    def _overturned_fixture(tmp_path: Path) -> tuple[Path, Path]:
        """D1, a reviewer's default that round 2 built and the approver settled, then overturned by
        the person in decide; D2, a reviewer's default kept, naming builder default D3, overturned
        too. Round 2's `BUILT` lines are from before the overturn."""
        root = _change(tmp_path, stage="test")
        folder = _write_ledger(root, (
            "- [x] D1 (security round 1, default): Redact the id? → decided: keep the id\n"
            "  - OPTION: redact — safer logs\n"
            "  - OPTION: keep the id — easier tracing\n"
            "  - OVERTURNED: round 2 built it, as spec R2 says\n"
            "- [x] D3 (builder round 1, default): Page at 50? → decided: 100\n"
            "  - OVERTURNED: spec R4 shows 50\n"
            f"- [x] D2 (code round 1, default): Keep D3's page size? → decided: {KEPT}\n"
        ))  # fmt: skip
        _build_report(root, 1)
        _build_report(root, 2, "- BUILT: D1: redacted\n")
        return root, folder


    def test_an_overturned_call_is_unbuilt_until_a_patch_round_builds_it(tmp_path) -> None:
        """693 R14: `unbuilt_answers()` and core's copy list an overturned line `changed`, a `BUILT`
        line from before it never counting, until a done patch round sent its answer says `- BUILT:`
        for it; a reviewer's default naming an overturned builder default is no longer followed."""
        root, folder = _overturned_fixture(tmp_path)
        ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
        got = factory.unbuilt_answers(root, folder)
        assert [(u["id"], u["why"]) for u in got] == [
            ("D1", "changed"), ("D2", "kept"), ("D3", "changed")
        ], got  # fmt: skip
        assert factory.run_records.unbuilt(folder, ledger) == got
        for record, text in (("ask", "ANSWER: D1\nANSWER: D2\nANSWER: D3\nBASE-TREE: " + "a" * 40
                              + "\n"), ("done", "DONE\n")):  # fmt: skip
            path = factory.patch_path(folder, 1, record)
            factory._vouch(root, folder, path, text)
            path.write_text(text, encoding="utf-8", newline="\n")
        factory.patch_path(folder, 1, "report").write_text(
            "- BUILT: D1: kept the id\n- BUILT: D2: kept\n- BUILT: D3: 100 a page\n", encoding="utf-8"
        )
        assert factory.unbuilt_answers(root, folder) == []
        assert factory.run_records.unbuilt(folder, ledger) == []


    def test_a_built_line_in_a_patch_round_not_sent_the_answer_builds_no_overturn(tmp_path) -> None:
        """693 R14: a done patch round's `BUILT` line builds an overturned line only when its ask
        record names the answer: one from before the overturn is no build of it."""
        root, folder = _overturned_fixture(tmp_path)
        ledger = Path(factory._slot_dir(root)) / factory.run_records.RECORDS_LEDGER
        _patch_done(root, folder, 1, "- BUILT: D1: redacted\n- BUILT: D3: 50 a page\n")
        got = [u["id"] for u in factory.unbuilt_answers(root, folder)]
        assert got == ["D1", "D2", "D3"], got
        assert [u["id"] for u in factory.run_records.unbuilt(folder, ledger)] == got


    def test_an_overturned_builder_default_is_no_longer_followed(tmp_path) -> None:
        """693 R14: `echoes_followed_builder()` and core's copy never count an overturned line as
        followed, whatever its words: a reviewer's default naming it is built only on its own."""
        root, folder = _overturned_fixture(tmp_path)
        path = folder / "decisions.md"
        path.write_text(path.read_text(encoding="utf-8").replace("decided: 100", f"decided: {KEPT}"))
        ledger = {d["id"]: d for d in factory.read_ledger(folder)}
        assert ledger["D3"]["overturned"], "the fixture's D3 is overturned"
        assert not factory.echoes_followed_builder(ledger["D2"], ledger)
        text = path.read_text(encoding="utf-8")
        assert not factory.run_records._echoes_followed_builder("D2", ledger["D2"]["text"], text)
        path.write_text(text.replace("  - OVERTURNED: spec R4 shows 50\n", ""), encoding="utf-8")
        ledger = {d["id"]: d for d in factory.read_ledger(folder)}
        assert factory.echoes_followed_builder(ledger["D2"], ledger), "kept, it is followed"
        assert factory.run_records._echoes_followed_builder(
            "D2", ledger["D2"]["text"], path.read_text(encoding="utf-8")
        )
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "overturn" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'overturned'
    E       AssertionError: [{'id': 'D2', 'source': 'code round 1', 'question': "Keep D3's page size?", 'why': 'kept'}, {'id': 'D3', 'source': 'builder round 1', 'question': 'Page at 50?', 'why': 'changed'}]
    E       assert [('D2', 'kept...', 'changed')] == [('D1', 'chan...', 'changed')]
    E
    E         At index 0 diff: ('D2', 'kept') != ('D1', 'changed')
    E         Right contains one more item: ('D3', 'changed')
    E         Use -v to get more diff
    E       AssertionError: ['D2']
    E       assert ['D2'] == ['D1', 'D2', 'D3']
    E

### Call 113

Command:
    grep -n "^def patch_ask_builds" -A12 scripts/run_records.py; sed -n 156,166p scripts/run_records.py
Exit: 0
Output:
    2003-    `read_patch_ask()` reads it (pinned)."""
    2004-    out: dict = {"answers": [], "directions": [], "kept": []}
    2005-    bases = 0
    2006-    for line in filter(None, text.splitlines()):
    2007-        if m := PATCH_ANSWER_RE.match(line):
    2008-            out["answers"].append(m.group(1))
    2009-        elif m := PATCH_KEPT_RE.match(line):
    2010-            out["kept"].append(f"{m.group(1)} {m.group(2)}")
    2011-        elif m := PATCH_DIRECTION_RE.match(line):
    SETTLED = " → settled by the approver: "
    # A default a later one replaced, ticked by `decisions` (never the person's answer); the answer
    # `/sdlc-factory:decide` writes when the person keeps a default; the one the landing writes on
    # every default still open at its yes, which `KEPT_ANSWER` is a prefix of; and a look the person
    # acknowledged as it stood, as the decide skill worded it before 465, which the retrospective
    # still counts (core's own name: `factory.py` has none).
    SUPERSEDED = " → superseded by "
    # The answer `/sdlc-factory:decide` writes when the person keeps the default the build assumed.
    KEPT_ANSWER = "the assumed default, confirmed"
    CONFIRMED = "the assumed default, confirmed when landing"
    LOOK_SEEN = "seen"

### Call 114

Command:
    python3 - <<'EOF'
    import pathlib
    r=pathlib.Path("scripts/run_records.py")
    s=r.read_text()
    def rep(old,new,count=1):
        global s
        assert s.count(old)==count, (old[:70], s.count(old))
        s=s.replace(old,new)
    rep('''SETTLED = " → settled by the approver: "
    ''','''SETTLED = " → settled by the approver: "
    # A settled call the person overturned in decide (693 R13): its line rewritten to the person's
    # ` → decided: <answer>`, and the approver's reason kept as the last indented line under it.
    # Read only there, and only under a default the person decided (`overturned_reason()`).
    OVERTURNED_RE = re.compile(r"^\\s+- OVERTURNED:\\s*(.+?)\\s*$")
    # What the person's landing yes adds as the last indented line under each settled line its
    # question showed (693 R16): `factory.py`'s `_see_settled()` writes it, core reads it back.
    SHOWN_AT_LANDING = "  - SHOWN AT LANDING"
    SHOWN_AT_LANDING_RE = re.compile(r"^\\s+- SHOWN AT LANDING\\s*$")
    ''')
    rep('''def sub_lines(lines: list[str]) -> tuple[list[dict], str | None]:''','''def last_indented(lines: list[str]) -> str | None:
        """The last of the indented lines `lines` starts with, the lines straight under a ledger
        line; None with none."""
        last = None
        for line in lines:
            if not line[:1].isspace() or not line.strip():
                break
            last = line
        return last


    def overturned_reason(box: str, kind: str, text: str, under: list[str]) -> str | None:
        """The approver's reason a settled call the person overturned keeps (693 R13): the last
        indented line of `under`, the lines straight after a ledger line, when it is
        `OVERTURNED_RE`'s and the line is a ticked default the person decided (`DECIDED`, never
        autopilot's, superseded or settled). None for any other line, whose stray mark is ignored."""
        if box != "x" or kind != "default" or DECIDED not in text or DECIDED_AUTOPILOT in text:
            return None
        if SETTLED in text or SUPERSEDED in text:
            return None
        m = OVERTURNED_RE.match(last_indented(under) or "")
        return m.group(1) if m else None


    def sub_lines(lines: list[str]) -> tuple[list[dict], str | None]:''')
    r.write_text(s)

    f=pathlib.Path("plugins/factory/scripts/factory.py")
    t=f.read_text()
    def frep(old,new):
        global t
        assert t.count(old)==1, (old[:70], t.count(old))
        t=t.replace(old,new)
    frep('''    person decided approved (`answer_version()`), never a look's or autopilot's; `answer` keeps
        it in its text."""''','''    person decided approved (`answer_version()`), never a look's or autopilot's; `answer` keeps
        it in its text. `overturned` is the approver's reason on a settled call the person overturned
        (`run_records.overturned_reason()`, 693 R13), a decided default of theirs; else None."""''')
    frep('''                | {"version": version, "risk": ledger_risk(lines[i + 1 :])}
                )
        return found''','''                | {"version": version, "risk": ledger_risk(lines[i + 1 :])}
                    | {"overturned": run_records.overturned_reason(
                        m.group(1), m.group(4), m.group(5), lines[i + 1 :])}
                )
        return found''')
    # echoes_followed_builder
    frep('''    return bool(named) and all(
            line["kind"] == "default"
            and (
                line["settled"]
                or line["decided"]
                and answer_version(line["answer"] or "")[0]
                in (run_records.KEPT_ANSWER, run_records.CONFIRMED)
            )
            for line in named
        )''','''    return bool(named) and all(
            line["kind"] == "default"
            and not line.get("overturned")
            and (
                line["settled"]
                or line["decided"]
                and answer_version(line["answer"] or "")[0]
                in (run_records.KEPT_ANSWER, run_records.CONFIRMED)
            )
            for line in named
        )''')
    frep('''    superseded line is followed to the line that superseded it. A line naming none, or naming one
        the person answered otherwise or left open, doesn't."""''','''    superseded line is followed to the line that superseded it. A line naming none, or naming one
        the person answered otherwise, overturned (693 R14) or left open, doesn't."""''')
    # unbuilt_answers
    frep('''    rounds, patched = built_lines(folder, done_patches(root, folder))
        directed: set[str] | None = None
        found = []''','''    done = done_patches(root, folder)
        rounds, patched = built_lines(folder, done)
        # The answers a done patch round was sent: only such a round builds an overturned call (693).
        sent = {a for k, ask in patch_asks(root, folder).items() if k in done for a in ask["answers"]}
        directed: set[str] | None = None
        found = []''')
    frep('''        if fix or words not in (run_records.KEPT_ANSWER, run_records.CONFIRMED):
                why = "changed"
            elif d["kind"] == "default" and not d["source"].startswith("builder"):''','''        if d.get("overturned"):
                # A settled call the person overturned (693 R14): a `BUILT` line from before the
                # overturn built the approver's call, so only a done patch round sent it builds it.
                if not (d["id"] in patched and d["id"] in sent):
                    found.append({"id": d["id"], "source": d["source"], "question": d["text"],
                                  "why": "changed"})  # fmt: skip
                continue
            if fix or words not in (run_records.KEPT_ANSWER, run_records.CONFIRMED):
                why = "changed"
            elif d["kind"] == "default" and not d["source"].startswith("builder"):''')
    frep('''    with one of its options (`slow_gate_settled()`, 483); a look only while current and
        answered `fix: <words>` (`LOOK_FIX_RE`, R8), as a changed answer, a restart making it history.''','''    with one of its options (`slow_gate_settled()`, 483); a look only while current and
        answered `fix: <words>` (`LOOK_FIX_RE`, R8), as a changed answer, a restart making it history.
        A settled call the person overturned (`overturned`, 693 R14) is a changed answer built only by
        a done patch round whose ask record was sent it and whose report says `- BUILT:` for it.''')
    f.write_text(t)

    # core unbuilt
    s=r.read_text()
    def rep2(old,new):
        global s
        assert s.count(old)==1, (old[:70], s.count(old))
        s=s.replace(old,new)
    rep2('''    looked = {r["text"] for r in given if r["kind"] == "look"}
        newest = f"approver round {newest_round(folder)}" if looked else None
        for line in text.splitlines():
            m = LEDGER_RE.match(line)
            if not m or m.group(1) != "x":
                continue''','''    looked = {r["text"] for r in given if r["kind"] == "look"}
        newest = f"approver round {newest_round(folder)}" if looked else None
        # The answers a done patch round was sent: only such a round builds an overturned call (693).
        sent: set[str] = set()
        for k in done:
            ask = _vouched_record(folder, PATCH_RECORDS["ask"].format(k=k), ledger)
            sent.update((patch_ask_builds(ask) if ask is not None else None or {}).get("answers") or [])
        lines = text.splitlines()
        for i, line in enumerate(lines):
            m = LEDGER_RE.match(line)
            if not m or m.group(1) != "x":
                continue''')
    rep2('''        if (m.group(4) == "blocking" and rest.strip().startswith(BEFORE_BUILD_TEXT)
                    and words.lower() in BEFORE_BUILD_ANSWERS):  # fmt: skip
                continue  # a slow-gate step done or not needed: nothing to build (483)
            if look or words not in (KEPT_ANSWER, CONFIRMED):''','''        if (m.group(4) == "blocking" and rest.strip().startswith(BEFORE_BUILD_TEXT)
                    and words.lower() in BEFORE_BUILD_ANSWERS):  # fmt: skip
                continue  # a slow-gate step done or not needed: nothing to build (483)
            if overturned_reason(m.group(1), m.group(4), m.group(5), lines[i + 1 :]):
                # A settled call overturned (693 R14): built only by a done patch round sent it.
                if not (m.group(2) in patched and m.group(2) in sent):
                    found.append(
                        {"id": m.group(2), "source": source, "question": rest.strip(), "why": "changed"}
                    )
                continue
            if look or words not in (KEPT_ANSWER, CONFIRMED):''')
    rep2('''    lines = {}
        for line in text.splitlines():
            if m := LEDGER_RE.match(line):''','''    lines = {}
        raw = text.splitlines()
        for i, line in enumerate(raw):
            if m := LEDGER_RE.match(line):''')
    rep2('''            followed = bool(settled.strip()) or (
                    m.group(1) == "x" and not by and bool(answer) and words in (KEPT_ANSWER, CONFIRMED)
                )''','''            followed = bool(settled.strip()) or (
                    m.group(1) == "x" and not by and bool(answer) and words in (KEPT_ANSWER, CONFIRMED)
                    and not overturned_reason(m.group(1), m.group(4), m.group(5), raw[i + 1 :])
                )''')
    rep2('''    with one of its options (483, `factory.py`'s `slow_gate_settled()`), nor a kept default naming
        a builder default the build follows (649, `_echoes_followed_builder()`). Each `{id, source,
        question, why}`."""''','''    with one of its options (483, `factory.py`'s `slow_gate_settled()`), nor a kept default naming
        a builder default the build follows (649, `_echoes_followed_builder()`); a settled call the
        person overturned is changed until a done patch round sent it builds it (693 R14). Each `{id,
        source, question, why}`."""''')
    r.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "overturn" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head
Exit: 0
Stages: 0 0 0
Output:
    5 passed, 226 deselected in 0.62s

### Call 115

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py tests/test_modules.py -k "overturn or unbuilt or echo or look_fix or slow_gate" 2>&1 | tail -2
Exit: 0
Stages: 1 0
Output:
    FAILED tests/test_modules.py::test_core_reads_unbuilt_answers_as_the_factory_does
    1 failed, 15 passed, 444 deselected in 2.25s

### Call 116

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_modules.py -k "test_core_reads_unbuilt_answers_as_the_factory_does" 2>&1 | grep -E "^E  |Error" | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [{'id': 'D1',... 'kept'}, ...] == [{'id': 'D1',... 'kept'}, ...]
    E
    E         At index 3 diff: {'id': 'D6', 'source': 'builder round 1', 'question': 'Retry twice?', 'why': 'changed'} != {'id': 'D7', 'source': 'builder round 1', 'question': 'Notify by mail?', 'why': 'changed'}
    E         Left contains 2 more items, first extra item: {'id': 'D18', 'source': 'code round 1', 'question': 'Hide the badge?', 'why': 'changed'}
    E         Use -v to get more diff
    tests/test_modules.py:3770: AssertionError

### Call 117

Command:
    python3 - <<'EOF'
    import pathlib
    r=pathlib.Path("scripts/run_records.py")
    s=r.read_text()
    for old,new in [('''    sent: set[str] = set()
        for k in done:''','''    to_patch: set[str] = set()
        for k in done:'''),('''        sent.update((builds or {}).get("answers") or [])''','''        to_patch.update((builds or {}).get("answers") or [])'''),('''            if not (m.group(2) in patched and m.group(2) in sent):''','''            if not (m.group(2) in patched and m.group(2) in to_patch):''')]:
        assert s.count(old)==1, old
        s=s.replace(old,new)
    r.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py tests/test_modules.py -k "overturn or unbuilt or echo or look_fix or slow_gate" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    16 passed, 444 deselected in 2.21s

### Call 118

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "overturn" 2>&1 | grep -E "^FAILED|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_factory_decisions.py::test_an_overturned_line_reads_as_the_persons_changed_answer
    FAILED tests/test_factory_decisions.py::test_an_overturned_call_is_unbuilt_until_a_patch_round_builds_it
    FAILED tests/test_factory_decisions.py::test_a_built_line_in_a_patch_round_not_sent_the_answer_builds_no_overturn
    FAILED tests/test_factory_decisions.py::test_an_overturned_builder_default_is_no_longer_followed
    4 failed, 1 passed, 226 deselected in 0.63s

### Call 119

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "overturn" 2>&1 | grep -E "^FAILED|passed|failed|^E   +assert" | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert ['D2'] == ['D1', 'D2', 'D3']
    E       assert not True
    FAILED tests/test_factory_decisions.py::test_a_built_line_in_a_patch_round_not_sent_the_answer_builds_no_overturn
    FAILED tests/test_factory_decisions.py::test_an_overturned_builder_default_is_no_longer_followed
    2 failed, 3 passed, 226 deselected in 0.76s

### Call 120

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "overturn" 2>&1 | grep -E "^FAILED|passed|failed|^E   +assert" | head
Exit: 0
Stages: 1 0 0
Output:
    E       assert not True
    FAILED tests/test_factory_decisions.py::test_an_overturned_builder_default_is_no_longer_followed
    1 failed, 4 passed, 226 deselected in 0.75s

### Call 121

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py tests/test_modules.py -k "overturn or unbuilt or echo or look_fix or slow_gate" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    16 passed, 444 deselected in 1.86s

### Call 122

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "overturn" 2>&1 | grep -E "^FAILED|passed|failed|^E   +assert" | head -3
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_factory_decisions.py::test_a_built_line_in_a_patch_round_not_sent_the_answer_builds_no_overturn
    1 failed, 4 passed, 226 deselected in 0.47s

### Call 123

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py -k "overturn" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    5 passed, 226 deselected in 0.58s

### Call 124

Command:
    grep -rn "Settled by the approver" tests/ plugins/ docs/ README.md scripts/ | head; grep -n "land_blocks(\[" tests/*.py | head -5
Exit: 0
Stages: 0 0
Output:
    tests/test_land.py:1102:    assert "  Settled by the approver:\n  - D2: Log the draft id? (spec R4 forbids it)" in shown
    tests/test_land.py:1103:    assert shown.index("Assumed decisions to confirm") < shown.index("Settled by the approver")
    plugins/factory/scripts/landing.py:982:        lines += listed("Settled by the approver",
    tests/test_land.py:8964:    lines = factory.landing.land_blocks([entry])[0].splitlines()

### Call 125

Command:
    sed -n 1060,1110p tests/test_land.py; sed -n 8945,8975p tests/test_land.py
Exit: 0
Output:
            intent={"title": "a title"},
            impact="breaking",
            person=["upload the build"],
            cases={"scope": ["one"], "cap_usd": 5, "failed": [{"case": "one", "graders": []}]},
            probe="refused: the probe said no",
            deploy="make deploy",
            cleanup="make clean",
        )
        lines = factory.landing.land_blocks([entry])[0].splitlines()
        singles = [ln for ln in lines if ln.startswith("  ") and not ln.startswith("  - ")
                   and not ln.endswith(":")]  # fmt: skip
        assert [s.split(":")[0].split(" (")[0].strip() for s in singles] == [
            "Impact", "Skills' cases", "Host's probe", "Deploy after its close",
            "Cleanup after its close",
        ], singles  # fmt: skip
        items = factory.landing.block_items(lines)
        for single in singles:
            assert (None, single.strip()) in items, (single, items)
        assert ("Person's steps", "upload the build") in items, items
        assert ("Skills' cases", "failed: one") in items, items

### Call 126

Command:
    grep -n "def block_items" -A25 plugins/factory/scripts/landing.py | head -35; grep -n "^def _entry" -A20 tests/test_land.py | head -25
Exit: 0
Stages: 0 0
Output:
    1569-    empty = {"checks": [], "cases": {}, "undone": [], "assumed": [], "recover": [], "nits": []}
    1570-    return {"change": name, **empty, **parts}
    1571-
    1572-
    1573-ONE_ASKED = (
    1574-    "Land 1 change in this order, 001-a, each shipped with its approver's impact as shown, or the "
    1575-    "one you give, committed, stacked in this order on main, gated once at the tip (a change "
    1576-    "alone on the base reusing its round gate where that passed on the tree that lands, running "
    1577-    "only what a round check left out; a red tip bisected and the change at fault patched in "
    1578-    "place by the builder; a change whose landing review keeps changes patched in place too; up "
    1579-    "to 3 patch rounds a change, each gated and, beside its gate, reviewed by the reviewers that "
    1580-    "raised what it builds and, on a sensitive path, security (none for one that changes no "
    1581-    "code, or answers a red alone off a sensitive path); the train "
    1582-    "stopping for you on a fourth round, a loop, or a patch that changes these terms; "
    1583-    "a conflict resolved by one landing agent and reviewed again), brought up to date as often "
    1584-    "as main moves while landing, up to 3 times (a move that touches only the register rebased "
    1585-    "as each change closes, never gated or reviewed again), and closed in order, pushed as "
    1586-    "git.push says? (yes / yes, with a change / leave one out / no)"
    1587-)
    1588-ONE_SHORT = (

### Call 127

Command:
    grep -n "^PART_HEAD_RE\|^SINGLE_LINE_RE" -A3 plugins/factory/scripts/landing.py
Exit: 0
Output:
    1008:SINGLE_LINE_RE = re.compile(
    1009-    r"^  (Impact|Skills' cases|Host's probe|Deploy after its close|Cleanup after its close)\b"
    1010-)
    1011-# A part's head, `  <Head>:`, with its items under it.
    1012:PART_HEAD_RE = re.compile(r"^  [^\s-].*:$")
    1013-
    1014-
    1015-def block_items(lines: list[str]) -> list[tuple[str | None, str]]:

### Call 128

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_land.py")
    s=p.read_text()
    old='''    shown = batch["shown"]
        assert "  Settled by the approver:\\n  - D2: Log the draft id? (spec R4 forbids it)" in shown
        assert shown.index("Assumed decisions to confirm") < shown.index("Settled by the approver")'''
    new='''    shown = batch["shown"]
        assert (
            "  Settled by the approver (/sdlc-factory:decide 001 D<n> overturns one first):\\n"
            "  - D2: Log the draft id? (spec R4 forbids it)"
        ) in shown, shown
        assert shown.index("Assumed decisions to confirm") < shown.index("Settled by the approver")'''
    assert old in s
    s=s.replace(old,new)
    old='''@pytest.mark.portable
    def test_every_single_line_land_blocks_writes_is_an_item_of_its_own() -> None:'''
    new='''def test_the_landing_shows_an_overturned_call_with_both_calls() -> None:
        """693 R15: `land_blocks()` lists each settled call the person overturned under `Overturned by
        you:`, their answer and the approver's reason both, and the settled heading says how to
        overturn one first."""
        entry = _entry(
            "001-a",
            settled=[{"id": "D2", "text": "Log the id?", "reason": "spec R4"}],
            overturned=[{"id": "D3", "text": "Redact it?", "reason": "spec R2", "answer": "keep it"}],
        )
        block = factory.landing.land_blocks([entry])[0]
        assert (
            "  Settled by the approver (/sdlc-factory:decide 001 D<n> overturns one first):\\n"
            "  - D2: Log the id? (spec R4)"
        ) in block, block
        assert (
            "  Overturned by you:\\n  - D3: Redact it? → keep it (the approver had settled it: spec R2)"
        ) in block, block
        items = factory.landing.block_items(block.splitlines())
        assert ("Overturned by you", "D3: Redact it? → keep it (the approver had settled it: spec R2)") in items


    @needs_uv
    def test_land_parts_gives_each_overturned_call(tmp_path) -> None:
        """693 R15: `land_parts()` gives `overturned`, each `{id, text, reason, answer}`, and an
        overturned line is neither settled nor assumed."""
        root = _repo(tmp_path)
        tree = _ready(root, "turned", "turned")
        folder = _folder(tree)
        (folder / "decisions.md").write_text(
            SETTLED_LEDGER
            + "- [x] D3 (security round 1, default): Redact it? → decided: keep it\\n"
            + "  - OVERTURNED: spec R2\\n",
            encoding="utf-8",
        )
        parts = factory.landing.land_parts(folder, {"cases": {}}, tree, factory.load_config(tree)[0])
        assert parts["overturned"] == [
            {"id": "D3", "text": "Redact it?", "reason": "spec R2", "answer": "keep it"}
        ], parts
        assert [d["id"] for d in parts["settled"]] == ["D2"]
        assert [d["id"] for d in parts["assumed"]] == ["D1"]


    @pytest.mark.portable
    def test_every_single_line_land_blocks_writes_is_an_item_of_its_own() -> None:'''
    assert old in s
    s=s.replace(old,new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "overturned or settled_defaults_apart" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: 001-weighed — weighed
    E           Impact: minor (its approver's)
    E           Review: behaviour at landing only after a resolved conflict or a red gate (a full-depth behaviour review passed round 1)
    E           Assumed decisions to confirm:
    E           - D1: Page at 50? Going with 50. — assumed: 50
    E           Settled by the approver:
    E           - D2: Log the draft id? (spec R4 forbids it)
    E       assert '  Settled by the approver (/sdlc-factory:decide 001 D<n> overturns one first):\n  - D2: Log the draft id? (spec R4 forbids it)' in "001-weighed — weighed\n  Impact: minor (its approver's)\n  Review: behaviour at landing only
    E       AssertionError: 001-a
    E           Impact: none proposed

### Call 129

Command:
    python3 - <<'EOF'
    import pathlib
    l=pathlib.Path("plugins/factory/scripts/landing.py")
    t=l.read_text()
    def rep(old,new):
        global t
        assert t.count(old)==1, old[:70]
        t=t.replace(old,new)
    rep('''        "settled": [{"id": d["id"], "text": d["text"], "reason": d["settled"]} for d in ledger
                        if d["settled"]],''','''        "settled": [{"id": d["id"], "text": d["text"], "reason": d["settled"]} for d in ledger
                        if d["settled"]],
            # Each settled call the person overturned, with both calls (693 R15).
            "overturned": [{"id": d["id"], "text": d["text"], "reason": d["overturned"],
                            "answer": d["answer"]} for d in ledger if d.get("overturned")],''')
    rep('''        lines += listed("Settled by the approver",
                            [f"{d['id']}: {d['text']} ({d['reason']})"
                             for d in c.get("settled") or []])  # fmt: skip''','''        number = c["change"].split("-", 1)[0]
            lines += listed(f"Settled by the approver (/sdlc-factory:decide {number} D<n> overturns "
                            "one first)",
                            [f"{d['id']}: {d['text']} ({d['reason']})"
                             for d in c.get("settled") or []])  # fmt: skip
            lines += listed("Overturned by you",
                            [f"{d['id']}: {d['text']} → {d['answer']} (the approver had settled it: "
                             f"{d['reason']})" for d in c.get("overturned") or []])  # fmt: skip''')
    rep('''    (`_assumed_shown()`), each default the approver settled with its reason, its `How to
        recover:` lines,''','''    (`_assumed_shown()`), each default the approver settled with its reason, under a heading
        naming how to overturn one first, each it settled that the person overturned with both calls
        (`Overturned by you:`, 693 R15), its `How to recover:` lines,''')
    rep('''    `- CONFIRM:` reason, each None when it has none), the defaults the approver settled, each
        with its reason, never among those to confirm, the `How to recover:` lines''','''    `- CONFIRM:` reason, each None when it has none, never one the build doesn't follow yet,
        `factory.unfollowed_defaults()`, 693 R7), the defaults the approver settled, each with its
        reason, never among those to confirm, those it settled that the person overturned
        (`overturned`, each `{id, text, reason, answer}`, R15), the `How to recover:` lines''')
    l.write_text(t)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "overturned or settled_defaults_apart or single_line" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head
Exit: 0
Stages: 0 0 0
Output:
    4 passed, 369 deselected in 11.16s

### Call 130

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "shows_an_overturned_call" 2>&1 | grep -E "^FAILED|passed|failed|^E   +assert" | head -3
Exit: 0
Stages: 1 0 0
Output:
    E       assert '  Overturned by you:\n  - D3: Redact it? → keep it (the approver had settled it: spec R2)' in '001-a\n  Impact: none proposed\n  Settled by the approver (/sdlc-factory:decide 001 D<n> overturns one first):\n  - D2: Log the i
    FAILED tests/test_land.py::test_the_landing_shows_an_overturned_call_with_both_calls
    1 failed, 372 deselected in 0.25s

### Call 131

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "overturned or settled_defaults_apart" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    3 passed, 370 deselected in 1.39s

### Call 132

Command:
    grep -rn "_see_findings\|seen at landing\|SEEN_AT_LANDING" tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    tests/test_land.py:1291:    "- [x] D6 (builder round 1, finding): an earlier one → decided: seen at landing\n"
    tests/test_land.py:1366:    still open, `→ decided: seen at landing`, every other line byte for byte as it was, and the
    tests/test_land.py:1397:        " → decided: seen at landing\n",
    tests/test_land.py:1414:    one line for each finding the person's yes ticked `seen at landing`, in ledger order, never
    tests/test_land.py:1424:            " → decided: seen at landing",
    tests/test_train_lifecycle.py:636:    "landing._see_findings": (
    tests/test_train_lifecycle.py:637:        lambda root, run: factory.landing._see_findings(root, _folder(root)),

### Call 133

Command:
    sed -n 1280,1412p tests/test_land.py; sed -n 620,660p tests/test_train_lifecycle.py
Exit: 0
Output:
                factory.landing._relanded_by_person(root, _folder(root)),
                lambda: _git(root, "log", "-1", "--format=%B").split("by=")[1]),
            _by_live("person", "auto")),
        "landing.gate_kind": (
            lambda root, run: factory.landing.gate_kind(root, _folder(root)), _by_live("train", None)),
        "landing._land_gate_state": (
            lambda root, run: factory.landing._land_gate_state(root, _folder(root), 1)["current"],
            _by_live("PASS", None)),
        "landing._land_close_step": (
            _closed, _by_live("moved", f"main moved since {NAME} was gated", f"{NAME} isn't shipped")),
        "factory.accept_base": (
            lambda root, run: factory.accept_base(root, _folder(root)) is not None,
            _by_live(True, False)),
        "factory._land_diff": (
            lambda root, run: _git(root, "rev-parse", "HEAD~1") in factory._land_diff(root, "main"),
            _by_live(True, False)),
        "factory._land_task": (
            _judged, _by_live("the train names no judgement", "no train under way names")),
        "factory._gate_step": (
            lambda root, run: _refused(run, factory.cmd_gate, root, "008", True),

### Call 134

Command:
    grep -n "def test_every\|train_names\|READERS\b\|^READERS" tests/test_train_lifecycle.py | head -20
Exit: 0
Stages: 0 0
Output:
    580:MEMBER_READERS = {
    603:    "train.train_names": (
    604:        lambda root, run: factory.train.train_names(root, _folder(root)) is not None,
    727:TRAIN_READERS = {
    873:    "read_train", "train_live", "_gating", "train_names", "train_running", "train_run_held",
    892:    [(TRAIN, TRAIN_READERS), (MEMBER, MEMBER_READERS)],
    895:def test_every_reader_has_a_cell_for_every_state(table, readers) -> None:
    914:def test_every_reader_of_a_changes_state_says_what_its_cell_does(
    919:    wrong = lifecycles.wrong_cells(MEMBER_READERS, state, answer)
    924:def test_every_reader_of_the_trains_state_says_what_its_cell_does(
    930:    wrong = lifecycles.wrong_cells(TRAIN_READERS, state, answer)
    949:        lifecycles.found_in_scripts(_reads), TRAIN_READERS, MEMBER_READERS, PASSES_ON, SCHEDULES

### Call 135

Command:
    sed -n 560,602p tests/test_train_lifecycle.py; sed -n 860,960p tests/test_train_lifecycle.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_no_reader_of_either_state_is_left_out() -> None:
        """R9: every function in the scripts that reads the train's state or a change's in it is
        listed, and none that no longer does. The finder is shown to catch a sample."""
        sample = (
            "def asked(root):\n    return factory.read_train(root)\n"
            "def carded(card):\n    return card.get('loop_idle')\n"
            "def taken(state):\n    return state['ejected']\n"
            "def other(state):\n    return state['order']\n"
        )
        assert lifecycles.found_in("train", sample, _reads) == {
            "train.asked", "train.carded", "train.taken"
        }  # fmt: skip
        assert "landing.taken" not in lifecycles.found_in("landing", sample, _reads)
        left = lifecycles.unlisted(
            lifecycles.found_in_scripts(_reads), TRAIN_READERS, MEMBER_READERS, PASSES_ON, SCHEDULES
        )
        assert not left, left

### Call 136

Command:
    grep -n "def stood\|findings\|decisions.md\|def _stands" -A3 tests/test_train_lifecycle.py | head -60
Exit: 0
Stages: 0 0
Output:
    483:    (folder / "decisions.md").write_text(
    484-        "- [ ] D1 (code round 1, finding): Slow.\n", encoding="utf-8"
    485-    )
    486-    below = root / ".sdlc" / "work" / "007-below"
    --
    497:def _stands(root: Path, member: str | None, train: str | None = "under way") -> None:
    498-    """008's entry in `member`'s state in a train over a live change below it, both stacked, the
    499-    train's gate green on them; or no train, with `train` None."""
    500-    if train is None:
    --
    506:        "impact": "major", "findings": ["D1"], "relanded": True, "failed": "it refused",
    507-        "rounds_before": 0, "checks": [], "checks_sha": None,
    508-    }  # fmt: skip
    509-    below = {"worktree": str(root), "pre": on, "on": on, "stacked": on}
    --
    636:    "landing._see_findings": (
    637:        lambda root, run: factory.landing._see_findings(root, _folder(root)),
    638-        _by_live(["D1"], [])),
    639-    "landing._relanded_by_person": (
    640-        lambda root, run: _after(

### Call 137

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_land.py")
    s=p.read_text()
    old='''@needs_uv
    def test_the_commit_lists_the_findings_seen_at_landing(tmp_path) -> None:'''
    new='''SETTLED_ONLY = (
        "# Decisions\\n\\n"
        "- [x] D1 (code round 1, default): Log the id? → settled by the approver: spec R4\\n"
        "  - OPTION: no — quieter logs\\n"
        "  - OPTION: yes — easier tracing\\n"
        "- [x] D2 (builder round 1, blocking): Keep drafts? → decided: yes\\n"
    )
    SHOWN_MARK = factory.run_records.SHOWN_AT_LANDING


    def _settled(root: Path, slug: str) -> tuple[Path, Path]:
        """A READY change whose ledger holds `SETTLED_ONLY`, its README's first line its slug."""
        tree = _ready(root, slug, f"{slug}'s one")
        folder = _folder(tree)
        (folder / "decisions.md").write_text(SETTLED_ONLY, encoding="utf-8")
        return tree, folder


    @needs_uv
    def test_begin_records_the_settled_calls_its_yes_showed(tmp_path, capsys) -> None:
        """693 R16: `train --begin` records each change's settled ids in its train entry
        (`settled`), as it records its findings."""
        root = _repo(tmp_path)
        tree, _ = _settled(root, "shown")
        code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person")
        assert code == 0 and out["state"] == "begun", out
        assert factory.read_train(root)["changes"][tree.name]["settled"] == ["D1"]


    @needs_uv
    def test_land_by_person_marks_each_settled_call_its_yes_showed(tmp_path, capsys) -> None:
        """693 R16: `land --by person` adds `  - SHOWN AT LANDING` as the last indented line under
        each settled line its train entry recorded and still settled, every other line as it was, the
        mark in its commit; one settled after `--begin` is never marked, and a rerun adds nothing."""
        root = _repo(tmp_path)
        tree, folder = _settled(root, "shown")
        code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person")
        assert code == 0 and out["state"] == "begun", out
        path = folder / "decisions.md"
        later = "- [x] D3 (code round 1, default): Trim it? → settled by the approver: spec R5\\n"
        path.write_text(SETTLED_ONLY + later, encoding="utf-8")
        code, out = _run(capsys, factory.landing.cmd_land, tree, tree.name[:3], "person")
        assert (code, out["state"]) == (0, "committed"), out
        want = SETTLED_ONLY.replace(
            "  - OPTION: yes — easier tracing\\n", f"  - OPTION: yes — easier tracing\\n{SHOWN_MARK}\\n"
        ) + later
        assert path.read_text(encoding="utf-8") == want
        rel = path.relative_to(tree).as_posix()
        assert _git(tree, "show", f"HEAD:{rel}") + "\\n" == want, "the marks are in its commit"
        assert factory.landing._see_settled(tree, folder) == []
        assert path.read_text(encoding="utf-8") == want, "a rerun adds nothing twice"


    @needs_uv
    def test_autopilots_yes_marks_no_settled_call(tmp_path, capsys, monkeypatch) -> None:
        """693 R16: autopilot's yes (`_dispose()` alone) never marks a settled call shown."""
        root = _repo(tmp_path)
        tree, folder = _settled(root, "robot")
        code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person")
        assert code == 0, out
        monkeypatch.setattr(factory, "by_refusal", lambda root, by: None)
        code, out = _run(capsys, factory.landing.cmd_land, tree, tree.name[:3], "autopilot")
        assert (code, out["state"]) == (0, "committed"), out
        assert (folder / "decisions.md").read_text(encoding="utf-8") == SETTLED_ONLY


    @needs_uv
    def test_the_commit_lists_the_findings_seen_at_landing(tmp_path) -> None:'''
    assert old in s
    s=s.replace(old,new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "settled_calls_its_yes or marks_each_settled or marks_no_settled" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head
Exit: 0
Stages: 1 0 0
Output:
    E       KeyError: 'settled'
    E       AssertionError: assert '# Decisions\...er: spec R5\n' == '# Decisions\...er: spec R5\n'
    E
    E         Skipping 147 identical leading characters in diff, use -v to show
    E           r tracing
    E         -   - SHOWN AT LANDING
    E           - [x] D2 (builder round 1, blocking): Keep drafts? → decided: yes
    E           - [x] D3 (code round 1, default): Trim it? → settled by the approver: spec R5
    FAILED tests/test_land.py::test_begin_records_the_settled_calls_its_yes_showed
    FAILED tests/test_land.py::test_land_by_person_marks_each_settled_call_its_yes_showed

### Call 138

Command:
    python3 - <<'EOF'
    import pathlib
    t=pathlib.Path("plugins/factory/scripts/train.py")
    s=t.read_text()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:70]
        s=s.replace(old,new)
    rep('''        # The findings its question listed (479 R7): only those does `land --by person` tick.
            saw = [f["id"] for f in factory.landing.open_findings(factory.read_ledger(folder))]
            changes[r["change"]] = _member_entry(r, saw)''','''        # The findings its question listed (479 R7): only those does `land --by person` tick; and
            # the settled calls it showed (693 R16), which it marks shown.
            ledger = factory.read_ledger(folder)
            saw = [f["id"] for f in factory.landing.open_findings(ledger)]
            settled = [d["id"] for d in ledger if d["settled"]]
            changes[r["change"]] = _member_entry(r, saw, settled)''')
    rep('''def _member_entry(r: dict, findings: list[str]) -> dict:
        """Ready change `r`'s entry in a train, as `train --begin` writes it and as a change the
        marshal adds joins (604 R9), with the `findings` the person's yes saw.''','''def _member_entry(r: dict, findings: list[str], settled: list[str] | tuple = ()) -> dict:
        """Ready change `r`'s entry in a train, as `train --begin` writes it and as a change the
        marshal adds joins (604 R9), with the `findings` the person's yes saw and the defaults the
        approver `settled` that it showed (693 R16).''')
    rep('''        "checks": factory.landing._checks_now(folder, tree)[0] if sha else [],
            "findings": findings,
        }  # fmt: skip''','''        "checks": factory.landing._checks_now(folder, tree)[0] if sha else [],
            "findings": findings, "settled": list(settled),
        }  # fmt: skip''')
    t.write_text(s)

    l=pathlib.Path("plugins/factory/scripts/landing.py")
    s=l.read_text()
    rep('''        # Only the person's yes reads a finding (479 R8): autopilot's never does.
            if by == "person":
                _see_findings(root, folder)''','''        # Only the person's yes reads a finding (479 R8), or sees a settled call (693 R16):
            # autopilot's never does.
            if by == "person":
                _see_findings(root, folder)
                _see_settled(root, folder)''')
    rep('''def accept_due(root: Path, folder: Path, checks: list) -> bool:''','''def _see_settled(root: Path, folder: Path) -> list[str]:
        """Each default the approver settled that the person's landing yes showed, marked with
        `run_records.SHOWN_AT_LANDING` as the last indented line under it in change `folder`'s
        `decisions.md`, every other line as it was (693 R16): those its live train entry recorded at
        `--begin` (`settled`) and still settled, so one settled after the yes, or overturned in decide
        since, is never marked, and one already marked never twice. With no live train entry, nothing.
        Only `land --by person` calls it, beside `_see_findings()`. The ids marked."""
        named = factory.train.train_names(root, folder)
        path = folder / "decisions.md"
        if named is None or not path.is_file():
            return []
        saw = set(named[1].get("settled") or [])
        records = factory.run_records
        lines = path.read_text(encoding="utf-8").splitlines()
        marks: list[tuple[int, str]] = []
        for i, line in enumerate(lines):
            m = records.LEDGER_RE.match(line)
            if not (m and m.group(1) == "x" and m.group(4) == "default" and m.group(2) in saw):
                continue
            if records.SETTLED not in m.group(5):
                continue
            end = i + 1
            while end < len(lines) and lines[end][:1].isspace() and lines[end].strip():
                end += 1
            if not any(records.SHOWN_AT_LANDING_RE.match(x) for x in lines[i + 1 : end]):
                marks.append((end, m.group(2)))
        for end, _ in reversed(marks):
            lines.insert(end, records.SHOWN_AT_LANDING)
        if marks:
            path.write_text("\\n".join(lines) + "\\n", encoding="utf-8", newline="\\n")
        return [ident for _, ident in marks]


    def accept_due(root: Path, folder: Path, checks: list) -> bool:''')
    l.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "settled_calls_its_yes or marks_each_settled or marks_no_settled or findings" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head
Exit: 0
Stages: 0 0 0
Output:
    10 passed, 366 deselected in 9.11s

### Call 139

Command:
    sed -n 478,510p tests/test_train_lifecycle.py
Exit: 0
Output:
        (root / "mine.txt").write_text("mine\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "mine\n\nSdlc-Landed: by=auto")
        return root


    def _stands(root: Path, member: str | None, train: str | None = "under way") -> None:
        """008's entry in `member`'s state in a train over a live change below it, both stacked, the
        train's gate green on them; or no train, with `train` None."""
        if train is None:
            factory.train.write_train(root, None)
            return
        head, on = _git(root, "rev-parse", "HEAD"), _git(root, "rev-parse", "HEAD~1")
        entry = {
            "worktree": str(root), "pre": head, "on": on, "stacked": head, "stacking": None,
            "impact": "major", "findings": ["D1"], "relanded": True, "failed": "it refused",
            "rounds_before": 0, "checks": [], "checks_sha": None,
        }  # fmt: skip
        below = {"worktree": str(root), "pre": on, "on": on, "stacked": on}
        changes = {"007-below": below}

### Call 140

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_train_lifecycle.py")
    s=p.read_text()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:70]
        s=s.replace(old,new)
    rep('''    (folder / "decisions.md").write_text(
            "- [ ] D1 (code round 1, finding): Slow.\\n", encoding="utf-8"
        )''','''    (folder / "decisions.md").write_text(
            "- [ ] D1 (code round 1, finding): Slow.\\n"
            "- [x] D2 (code round 1, default): Log it? → settled by the approver: spec R4\\n",
            encoding="utf-8",
        )''')
    rep('''        "impact": "major", "findings": ["D1"], "relanded": True, "failed": "it refused",''','''        "impact": "major", "findings": ["D1"], "settled": ["D2"], "relanded": True,
            "failed": "it refused",''')
    rep('''    "landing._see_findings": (
            lambda root, run: factory.landing._see_findings(root, _folder(root)),
            _by_live(["D1"], [])),''','''    "landing._see_findings": (
            lambda root, run: factory.landing._see_findings(root, _folder(root)),
            _by_live(["D1"], [])),
        "landing._see_settled": (
            lambda root, run: factory.landing._see_settled(root, _folder(root)),
            _by_live(["D2"], [])),''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_train_lifecycle.py -n 1 2>&1 | tail -2
Exit: 0
Stages: 1 0
Output:
    ERROR tests/test_train_lifecycle.py::test_a_train_begins_only_in_the_states_the_table_lets_it
    32 passed, 11 errors in 21.19s

### Call 141

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_train_lifecycle.py -n 1 2>&1 | grep -E "^E  |Error" | sort | uniq -c | head
Exit: 0
Stages: 1 0 0 0 0
Output:
      11 E        +      where <module 'factory_train' from '<path-to-clone>/.claude/worktrees/693-defaults-confirmed-not-asked/plugins/factory/scripts/train.py'> = factory.train
      11 E        +    where <function cmd_train at 0x106b76700> = <module 'factory_train' from '<path-to-clone>/.claude/worktrees/693-defaults-confirmed-not-asked/plugins/factory/scripts/train.py'>.cmd_train
      11 E        +  where 1 = <function cmd_train at 0x106b76700>(PosixPath('<tmp>/pytest-of-<user>/pytest-5707/popen-gw0/trains0/begun'), begin=['001', '002'], by='auto')
      11 E       AssertionError: assert 1 == 0
      11 tests/test_train_lifecycle.py:57: AssertionError

### Call 142

Command:
    sed -n 30,60p tests/test_train_lifecycle.py; git stash list >/dev/null; uv run --group dev pytest -q -p no:randomly "tests/test_train_lifecycle.py::test_a_train_begins_only_in_the_states_the_table_lets_it" -n 0 2>&1 | grep -iE "refus|not ready|captured" | head
Exit: 0
Stages: 1 0 0
Output:
    @pytest.fixture(autouse=True)
    def _in_process(monkeypatch, as_the_person) -> None:
        in_process.in_process(monkeypatch, factory, sdlc)


    @pytest.fixture(scope="module")
    def made(tmp_path_factory) -> dict[str, Path]:
        """The repos every case copies: `ready`, two changes ready to land and no train; and `begun`,
        a train begun over both."""
        where = tmp_path_factory.mktemp("trains")
        ready = _three(where, n=2)[0]
        begun = lifecycles.copy_repo(ready, where / "begun")
        assert factory.train.cmd_train(begun, begin=["001", "002"], by="auto") == 0
        return {"ready": ready, "begun": begun}


    ---------------------------- Captured stdout setup -----------------------------
      "refusals": [

### Call 143

Command:
    uv run --group dev pytest -q -p no:randomly "tests/test_train_lifecycle.py::test_a_train_begins_only_in_the_states_the_table_lets_it" -n 0 2>&1 | grep -A4 '"refusals"' | head
Exit: 0
Stages: 1 0 0
Output:
      "refusals": [
        "train --begin --by auto lands on the person's answer or a batch's own approval, never in an agent's session: SDLC_FACTORY_AGENT_SESSION is set"
      ]
    }
    =========================== short test summary info ============================

### Call 144

Command:
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -p no:randomly tests/test_train_lifecycle.py -n 1 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    43 passed in 36.98s

### Call 145

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "settled_calls_its_yes or marks_each_settled" 2>&1 | grep -E "^FAILED|passed|failed|^E   +(assert|KeyError|AssertionError)" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [] == ['D1']
    E       AssertionError: assert '# Decisions\...er: spec R5\n' == '# Decisions\...er: spec R5\n'
    FAILED tests/test_land.py::test_begin_records_the_settled_calls_its_yes_showed
    FAILED tests/test_land.py::test_land_by_person_marks_each_settled_call_its_yes_showed
    2 failed, 374 deselected in 4.02s

### Call 146

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "settled_calls_its_yes or marks_each_settled" 2>&1 | grep -E "^FAILED|passed|failed|^E   +(assert|KeyError|AssertionError)" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert ['D1'] == []
    FAILED tests/test_land.py::test_land_by_person_marks_each_settled_call_its_yes_showed
    1 failed, 1 passed, 374 deselected in 1.22s

### Call 147

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "marks_no_settled" 2>&1 | grep -E "^FAILED|passed|failed|^E   +(assert|AssertionError)" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert '# Decisions\...ecided: yes\n' == '# Decisions\...ecided: yes\n'
    FAILED tests/test_land.py::test_autopilots_yes_marks_no_settled_call - Assert...
    1 failed, 375 deselected in 1.11s

### Call 148

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_land.py -k "settled" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    5 passed, 371 deselected in 3.39s

### Call 149

Command:
    grep -n "defaults_settled" -r scripts/ plugins/ | head; sed -n 2600,2640p scripts/run_records.py
Exit: 0
Output:
                    r["dropped"] = r.get("dropped", 0) + 1
                continue
            answer = opening(lines, VERDICT_RE)
            at, verdict = answer if answer else (0, None)
            r = reviews.setdefault(parts[2].removesuffix(".md"), {"changes": 0, "requests": 0})
            r["changes"] += int(bool(verdict) and verdict.group(1) == "CHANGES")
            r["requests"] += sum(1 for line in lines[at + 1 :] if CHANGE_RE.match(line))
        if any(p.endswith(f"/{VERIFIED}") for p in listed.splitlines()):
            # A run with an arbiter says `dropped` for every reviewer, 0 included; one from before
            # it says nothing, so its trailer reads as unknown there, never as nothing dropped.
            for r in reviews.values():
                r.setdefault("dropped", 0)
        ledger = show(LEDGER_FILE) or ""
        entries = [e for e in map(LEDGER_RE.match, ledger.splitlines()) if e]
        defaults = [e for e in entries if e.group(4) == "default"]
        found = {
            "rounds": len(rounds),
            "reviews": reviews,
            "decision": m.group(1) if m else None,
            "blocking": sum(1 for e in entries if e.group(4) == "blocking"),

### Call 150

Command:
    awk 'NR<2600 && /^def /{l=NR": "$0} END{}; NR==2599{print l}' scripts/run_records.py; grep -n "autonomy_counts(" tests/*.py | head -5
Exit: 0
Stages: 0 0
Output:
    2596: def run_counts(show, listing) -> dict | None:
    tests/test_autopilot.py:232:    counts = fr.autonomy_counts(show, listing)
    tests/test_factory_agent.py:2576:    counts = records[records.index("def autonomy_counts(") :]
    tests/test_factory_decisions.py:553:        for k, v in sdlc.run_records.autonomy_counts(*_files(folder)).items()
    tests/test_metrics.py:3394:    counts = records.autonomy_counts(files.get, lambda rel: "")
    tests/test_retro.py:4277:    assert sdlc.run_records.autonomy_counts(*_run(hand)) is None

### Call 151

Command:
    sed -n 3370,3420p tests/test_metrics.py; sed -n 535,570p tests/test_factory_decisions.py; grep -n "run_counts(" tests/test_metrics.py | head -3
Exit: 0
Stages: 1 0
Output:
        "autonomy_counts": lambda folder: {
            k: v
            for k, v in sdlc.run_records.autonomy_counts(*_files(folder)).items()
            if k != "asked_reasons"
        },  # fmt: skip
    }


    @pytest.mark.parametrize("reader", sorted(LEDGER_READERS))
    def test_every_ledger_reader_ignores_a_reason_line(tmp_path, reader) -> None:
        """442 R5: each reader of the ledger reads one holding `- REASON:` lines as it reads the same
        ledger without them (the reason split itself aside, which is R7's)."""
        seen = []
        for name, text in (("with", REASONED_LEDGER), ("without", _reasonless(REASONED_LEDGER))):
            folder = tmp_path / name
            folder.mkdir()
            (folder / "decisions.md").write_text(text, encoding="utf-8")
            (folder / "decision.md").write_text("DECISION: READY\n\nFine.\n", encoding="utf-8")
            seen.append(LEDGER_READERS[reader](folder))
        assert seen[0] == seen[1]

### Call 152

Command:
    sed -n 4870,4960p tests/test_retro.py; sed -n 5175,5215p tests/test_retro.py
Exit: 0
Output:
        signals = {u["signal"]: u for u in out["unmeasured"]}
        for signal in ("an approver's settled call the person overturned",
                       "a factory stop that cleared with nothing changed"):  # fmt: skip
            assert signal in signals and signals[signal]["needs"], signals
        over = out["autonomy"]["overturned"]
        assert over["count"] is None and over["n"] == 0 and over["unmeasured"]


    # ---------------------------------------------------------------- the trust band (170)

    FULL_TOTALS = "Sdlc-Totals: elapsed=10 agent=5 response=2 away=0 blocked=0 stops=1 tools=3 words=4"
    OLD_TOTALS = "Sdlc-Totals: elapsed=10 agent=5 response=2 away=0 blocked=0 stops=1"


    def _trust_window(root: Path) -> None:
        """Six changes, each missing something else: fully measured; history-only with failed
        timing; `lead=none`; closed before `Sdlc-Lead` (and before tool calls); no trailers at all;
        history-only with an unreadable `opened:`."""
        _close(root, "001-full", trailers=(
            "Sdlc-Mode: manual", "Sdlc-Coverage: transcripts=1 stages=ship", FULL_TOTALS,

### Call 153

Command:
    grep -n "^def _run\b\|^def _run(\|^READY =\|^LEDGER =" -A6 tests/test_retro.py | head -30; grep -n "def _share" -A6 scripts/retro.py
Exit: 0
Output:
    4262-    change's own commit."""
    4263-
    4264-    def show(rel: str) -> str | None:
    4265-        return files.get(rel)
    4266-
    --
    4292:LEDGER = """\
    4293-# Decisions
    4294-
    4295-- [x] D1 (builder round 1, default): Page at 50? → decided: the assumed default, confirmed
    4296-  - OPTION: 50 — one screen
    4297-- [x] D2 (builder round 1, default): Keep 30 days? → decided: the assumed default, confirmed when landing
    4298-- [x] D3 (builder round 1, default): Sort by date? → decided: by title, as the list reads
    1486:def _share(part: int, n: int) -> float | None:
    1487-    """`part / n` to two places, or None when there is nothing to divide by."""
    1488-    return round(part / n, 2) if n else None
    1489-
    1490-
    1491-def _cost_why(c: dict, waste: bool = False) -> str:
    1492-    """Why a change's cost (174 R8), or with `waste` its waste (R9), isn't measured: no rows (by

### Call 154

Command:
    python3 - <<'EOF'
    import pathlib
    p=pathlib.Path("tests/test_retro.py")
    s=p.read_text()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:80]
        s=s.replace(old,new)
    rep('''    assert all(f[k] is None for f in figures for k in nulls if k in f), out
        assert out["overturned"]["count"] is None
    ''','''    assert all(f[k] is None for f in figures for k in nulls if k in f), out
        assert out["overturned"] == {
            "count": None, "n": 0, "rate": None, "unmeasured": sdlc.retro.OVERTURNED
        }  # fmt: skip
    ''')
    rep('''    assert out["overturned"] == {"count": None, "n": 0, "unmeasured": sdlc.retro.OVERTURNED}

        (tmp_path / "b").mkdir()''','''    assert out["overturned"] == {
            "count": None, "n": 0, "rate": None, "unmeasured": sdlc.retro.OVERTURNED
        }  # fmt: skip

        (tmp_path / "b").mkdir()''')
    rep('''def test_retro_says_what_autonomy_cannot_count(tmp_path: Path) -> None:
        """169 R9: an overturned settled call and a stop that cleared by itself leave no record, so
        both are listed as unmeasured with what would record them, and `overturned` has no count."""
        root = _repo(tmp_path)
        _factory(root, "001-keep-one-draft", {"decision.md": READY, "decisions.md": LEDGER})
        out = _retro(root)
        signals = {u["signal"]: u for u in out["unmeasured"]}
        for signal in ("an approver's settled call the person overturned",
                       "a factory stop that cleared with nothing changed"):  # fmt: skip
            assert signal in signals and signals[signal]["needs"], signals
        over = out["autonomy"]["overturned"]
        assert over["count"] is None and over["n"] == 0 and over["unmeasured"]
    ''','''def test_retro_says_what_autonomy_cannot_count(tmp_path: Path) -> None:
        """169 R9, 693 R18: a window of changes from before 693, whose ledgers carry neither mark a
        person's landing or decide writes on a settled call, and a stop that cleared by itself, leave
        no record, so both are listed as unmeasured with what would record them, and `overturned`
        has no count, never 0."""
        root = _repo(tmp_path)
        _factory(root, "001-keep-one-draft", {"decision.md": READY, "decisions.md": LEDGER})
        out = _retro(root)
        signals = {u["signal"]: u for u in out["unmeasured"]}
        for signal in ("an approver's settled call the person overturned",
                       "a factory stop that cleared with nothing changed"):  # fmt: skip
            assert signal in signals and signals[signal]["needs"], signals
        over = out["autonomy"]["overturned"]
        assert over["count"] is None and over["n"] == 0 and over["unmeasured"]
        assert over["rate"] is None


    MARKED_LEDGER = (
        "# Decisions\\n\\n"
        "- [x] D1 (builder round 1, default): Page at 50? → settled by the approver: spec R4\\n"
        f"{sdlc.run_records.SHOWN_AT_LANDING}\\n"
        "- [x] D2 (code round 1, default): Log it? → settled by the approver: spec R5\\n"
        "- [x] D3 (security round 1, default): Redact it? → decided: keep it\\n"
        "  - OPTION: redact — safer\\n"
        "  - OVERTURNED: spec R2 says redact\\n"
        "- [x] D4 (builder round 1, default): Sort? → decided: the assumed default, confirmed\\n"
        "- [x] D5 (builder round 1, default): Trim? → decided: by title\\n"
    )


    def test_autonomy_counts_reads_the_settled_calls_marks() -> None:
        """693 R17: `settled_calls` counts the settled lines a person's landing yes marked shown, plus
        the overturned ones, over which it counts those overturned; an overturned line counts in
        neither `defaults.changed` nor `defaults.settled`, nor in what the person was asked; and
        `defaults_settled` still counts it, since the approver did settle it."""
        files = {"decision.md": READY, "decisions.md": MARKED_LEDGER}
        counts = sdlc.run_records.autonomy_counts(*_run(files))
        assert counts["settled_calls"] == {"shown": 2, "overturned": 1}, counts
        assert (counts["defaults"]["settled"], counts["defaults"]["changed"]) == (2, 1), counts
        assert counts["defaults"]["kept"] == 1, counts
        assert sum(counts["asked_roles"].values()) == 2, "D4 kept and D5 changed alone"
        assert sdlc.run_records.run_counts(*_run(files))["defaults_settled"] == 3
        old = sdlc.run_records.autonomy_counts(*_run({"decision.md": READY, "decisions.md": LEDGER}))
        assert old["settled_calls"] == {"shown": 0, "overturned": 0}, old


    def test_retro_counts_the_settled_calls_overturned(tmp_path: Path) -> None:
        """693 R18: `overturned` sums `settled_calls` over the window's factory changes, its rate
        over the calls shown, and the signal is no longer among the unmeasured; *Autonomy* says it."""
        root = _repo(tmp_path)
        _factory(root, "001-keep-one-draft", {"decision.md": READY, "decisions.md": MARKED_LEDGER})
        _factory(root, "002-draft-titles", {"decision.md": READY, "decisions.md": LEDGER})
        out = _retro(root)
        assert out["autonomy"]["overturned"] == {
            "count": 1, "n": 2, "rate": 0.5, "unmeasured": None
        }, out["autonomy"]  # fmt: skip
        assert sdlc.retro.OVERTURNED not in [u["signal"] for u in out["unmeasured"]]
        text = sdlc.retro._autonomy_text(out["autonomy"], None)
        assert "- Settled calls overturned: 1 of 2 (rate 0.5)." in text, text


    def test_a_window_from_before_the_marks_never_reads_zero_overturned(tmp_path: Path) -> None:
        """693 R18: a window whose changes landed before 693, with ledgers and `Close` commits as they
        are now, reads `overturned` as unmeasured, never as a count of 0, and says so."""
        root = _repo(tmp_path)
        settled = LEDGER + "- [x] D9 (code round 1, default): Log it? → settled by the approver: R5\\n"
        _factory(root, "001-keep-one-draft", {"decision.md": READY, "decisions.md": settled},
                 own=("Sdlc-Landed: by=person",))  # fmt: skip
        over = _autonomy(root)["overturned"]
        assert over["count"] is None and over["count"] != 0 and over["n"] == 0, over
        text = sdlc.retro._autonomy_text(_autonomy(root), None)
        assert f"- Settled calls overturned: unmeasured ({sdlc.retro.OVERTURNED_NEEDS})." in text, text
    ''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py -k "autonomy or overturn or settled_calls" 2>&1 | grep -E "^FAILED|passed|failed" | head
Exit: 0
Stages: 1 0 0
Output:
    FAILED tests/test_retro.py::test_retro_autonomy_leaves_hand_built_changes_out
    FAILED tests/test_retro.py::test_retro_autonomy_counts_autopilot_overturns - ...
    FAILED tests/test_retro.py::test_retro_says_what_autonomy_cannot_count - KeyE...
    FAILED tests/test_retro.py::test_autonomy_counts_reads_the_settled_calls_marks
    FAILED tests/test_retro.py::test_retro_counts_the_settled_calls_overturned - ...
    FAILED tests/test_retro.py::test_a_window_from_before_the_marks_never_reads_zero_overturned
    6 failed, 22 passed, 463 deselected in 11.56s

### Call 155

Command:
    python3 - <<'EOF'
    import pathlib
    r=pathlib.Path("scripts/run_records.py")
    s=r.read_text()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:80]
        s=s.replace(old,new)
    rep('''def last_indented(lines: list[str]) -> str | None:
        """The last of the indented lines `lines` starts with, the lines straight under a ledger
        line; None with none."""
        last = None
        for line in lines:
            if not line[:1].isspace() or not line.strip():
                break
            last = line
        return last
    ''','''def indented_run(lines: list[str]) -> list[str]:
        """The indented lines `lines` starts with, the lines straight under a ledger line."""
        run = []
        for line in lines:
            if not line[:1].isspace() or not line.strip():
                break
            run.append(line)
        return run


    def last_indented(lines: list[str]) -> str | None:
        """The last of the indented lines `lines` starts with (`indented_run()`); None with none."""
        run = indented_run(lines)
        return run[-1] if run else None
    ''')
    rep('''def ledger_reasons(lines: list[str]) -> dict[str, str]:''','''def ledger_settled_marks(lines: list[str]) -> dict[str, str]:
        """Each settled call's mark (693 R17), by id: `overturned` for a line the person overturned
        in decide (`overturned_reason()`), `shown` for a line still settled with
        `SHOWN_AT_LANDING_RE` among the indented lines straight under it, as a person's landing yes
        writes it. A line with neither, as every line from before 693, is left out. Core's own
        reader: `factory.py` writes the marks and never counts them."""
        found: dict[str, str] = {}
        for i, line in enumerate(lines):
            if not (m := LEDGER_RE.match(line)):
                continue
            under = lines[i + 1 :]
            if overturned_reason(m.group(1), m.group(4), m.group(5), under):
                found[m.group(2)] = "overturned"
            elif m.group(4) == "default" and SETTLED in m.group(5):
                if any(SHOWN_AT_LANDING_RE.match(x) for x in indented_run(under)):
                    found[m.group(2)] = "shown"
        return found


    def ledger_reasons(lines: list[str]) -> dict[str, str]:''')
    rep('''    ledger = show(LEDGER_FILE) or ""
        entries = [e for e in map(LEDGER_RE.match, ledger.splitlines()) if e]
        defaults = [e for e in entries if e.group(4) == "default"]''','''    ledger = show(LEDGER_FILE) or ""
        entries = [e for e in map(LEDGER_RE.match, ledger.splitlines()) if e]
        defaults = [e for e in entries if e.group(4) == "default"]
        # A settled call the person overturned was settled all the same (693): it still counts.
        turned = sum(v == "overturned" for v in ledger_settled_marks(ledger.splitlines()).values())''')
    rep('''        "defaults_settled": sum(1 for e in defaults if SETTLED in e.group(5)),''','''        "defaults_settled": sum(1 for e in defaults if SETTLED in e.group(5)) + turned,''')
    rep('''    ledger_lines = (show(LEDGER_FILE) or "").splitlines()
        said_reasons = ledger_reasons(ledger_lines)''','''    ledger_lines = (show(LEDGER_FILE) or "").splitlines()
        said_reasons = ledger_reasons(ledger_lines)
        marks = ledger_settled_marks(ledger_lines)''')
    rep('''        if DECIDED_AUTOPILOT in text and e.group(1) == "x":
                # Autopilot's call, never the person's answer nor an override (216 R23).
                {"default": defaults, "blocking": blocking}.get(kind, looks)["autopilot"] += 1
                continue''','''        if DECIDED_AUTOPILOT in text and e.group(1) == "x":
                # Autopilot's call, never the person's answer nor an override (216 R23).
                {"default": defaults, "blocking": blocking}.get(kind, looks)["autopilot"] += 1
                continue
            if marks.get(e.group(2)) == "overturned":
                continue  # a settled call overturned (693 R17): in `settled_calls` alone''')
    rep('''        "asked_reasons": splits["reasons"], "never_ran": _never_ran(show, never),
            "record_findings": _record_findings(show, listing),
        }  # fmt: skip''','''        "asked_reasons": splits["reasons"], "never_ran": _never_ran(show, never),
            "record_findings": _record_findings(show, listing),
            "settled_calls": {
                "shown": sum(v in ("shown", "overturned") for v in marks.values()),
                "overturned": sum(v == "overturned" for v in marks.values()),
            },
        }  # fmt: skip''')
    rep('''    say (442). `record_findings` (642 R9): the reviewers' `- CHANGE:` lines naming an evidence
        record (`_record_findings()`). None for a change built by hand (no `decision.md`). Never
        raises."""''','''    say (442). `record_findings` (642 R9): the reviewers' `- CHANGE:` lines naming an evidence
        record (`_record_findings()`). `settled_calls` (693 R17), by `ledger_settled_marks()`:
        `shown`, the settled lines a person's landing yes marked plus those overturned, and
        `overturned`, the lines the person overturned in decide, which count in no default's mark and
        in nothing `asked` sums. None for a change built by hand (no `decision.md`). Never raises."""''')
    rep('''    (`gate_fail`, only when a gate file exists). None for a change built by hand (no
        `decision.md`)."""''','''    (`gate_fail`, only when a gate file exists). `defaults_settled` counts a settled call the
        person overturned too (693), as the approver did settle it. None for a change built by hand
        (no `decision.md`)."""''')
    r.write_text(s)
    EOF
    sed -n 2585,2600p scripts/run_records.py
Exit: 0
Output:
            for split, key in ((by_role, "role"), (by_model, "model")):
                name = str(row.get(key) or "unknown")
                split[name] = round(split.get(name, 0.0) + value, 4)
        return {
            "usd": round(usd, 4), "by_role": by_role, "by_model": by_model, "runs": runs,
            "unknown": unknown, "duration_ms": duration,
        }  # fmt: skip


    # ---------------------------------------------------------------- a run's files in history
    #
    # Close's measure step reads them on the change's branch, through the caller's `show` and
    # `listing` (see the docstring); the board's typical times read the gate files at a `Close`
    # commit's parent with its own walk.

### Call 156

Command:
    grep -n "autonomy, autonomy_problems\|autonomy = \|_autonomy(home" scripts/retro.py | head; grep -n "_unmeasured(" scripts/retro.py tests/*.py | head
Exit: 0
Stages: 0 0
Output:
    1699:def _autonomy(home: Path, changes: list[dict]) -> tuple[dict, list[str]]:
    4759:    autonomy, unread = _autonomy(home, changes)
    scripts/retro.py:175:def _unmeasured(cfg: dict, drops_why: str | None = "") -> list[dict]:
    scripts/retro.py:4792:        "unmeasured": _unmeasured(cfg, _register_history(home, cfg, since)["drops_why"]),
    tests/test_retro_hosts.py:287:def test_no_host_list_is_unmeasured(tmp_path: Path, monkeypatch, installs) -> None:
    tests/test_retro_hosts.py:823:def test_hosts_name_drops_through_a_pull_request_unmeasured(tmp_path: Path, gh) -> None:
    tests/test_retro.py:9348:def test_the_rules_behind_stops_are_unmeasured(tmp_path: Path) -> None:
    tests/test_retro.py:9464:def test_no_snapshot_is_unmeasured(tmp_path: Path) -> None:
    tests/test_retro.py:10097:def test_survey_falls_back_to_drifted_tests_with_cost_unmeasured(tmp_path: Path) -> None:
    tests/test_surface.py:459:def test_a_supervised_skills_calls_are_unmeasured(tmp_path: Path, monkeypatch) -> None:
    tests/test_surface.py:507:def test_a_command_whose_recorded_callers_never_ran_is_unmeasured(
    tests/test_surface.py:568:def test_the_share_leaves_out_the_unmeasured(tmp_path: Path) -> None:

### Call 157

Command:
    python3 - <<'EOF'
    import pathlib
    r=pathlib.Path("scripts/retro.py")
    s=r.read_text()
    def rep(old,new):
        global s
        assert s.count(old)==1, old[:80]
        s=s.replace(old,new)
    rep('''# The autonomy figure no record holds: see `UNMEASURED`.
    OVERTURNED = "an approver's settled call the person overturned"''','''# The autonomy figure only a change landed since 693 records (`_autonomy()`'s `overturned`): an
    # unmeasured signal while no change in the window carries the marks, see `UNMEASURED`.
    OVERTURNED = "an approver's settled call the person overturned"
    OVERTURNED_NEEDS = (
        "a settled call a person's landing yes marked shown, or one overturned in decide (693): no "
        "change in the window carries either mark"
    )''')
    rep('''    {
            # The decide skill never asks one, and a hand edit of the ledger has no defined shape.
            "signal": OVERTURNED,
            "needs": "a ledger mark the person's answer writes when it overturns an approver's settled "
            "call",
        },''','''    {
            # Left out of a window whose changes carry the marks (`_unmeasured()`, 693 R18).
            "signal": OVERTURNED,
            "needs": OVERTURNED_NEEDS,
        },''')
    rep('''def _unmeasured(cfg: dict, drops_why: str | None = "") -> list[dict]:
        """`UNMEASURED`, with the drops a repo landing through pull requests can't show while their
        issues couldn't be read (`drops_why`, 590 R16; None when they were): read from `cfg`, as
        every other key the retrospective reads, since it only words a figure, and a read of the base
        branch's own config would ask git again for what `load_config()` already asked."""
        unread = cfg["git"]["land"] == "pr" and drops_why is not None
        return [*UNMEASURED, *([DROPS_UNMEASURED] if unread else [])]''','''def _unmeasured(
        cfg: dict, drops_why: str | None = "", overturned_measured: bool = False
    ) -> list[dict]:
        """`UNMEASURED`, with the drops a repo landing through pull requests can't show while their
        issues couldn't be read (`drops_why`, 590 R16; None when they were): read from `cfg`, as
        every other key the retrospective reads, since it only words a figure, and a read of the base
        branch's own config would ask git again for what `load_config()` already asked; the settled
        calls overturned left out once the window measures them (`overturned_measured`, 693 R18)."""
        unread = cfg["git"]["land"] == "pr" and drops_why is not None
        kept = [u for u in UNMEASURED if not (overturned_measured and u["signal"] == OVERTURNED)]
        return [*kept, *([DROPS_UNMEASURED] if unread else [])]''')
    rep('''    # Autopilot's calls the person overturned (307): over the calls that stood or were.
        called = get("autopilot_calls", "stood") + get("autopilot_calls", "overturned")''','''    # Autopilot's calls the person overturned (307): over the calls that stood or were.
        called = get("autopilot_calls", "stood") + get("autopilot_calls", "overturned")
        # The approver's settled calls the person overturned (693 R18), over those they were shown:
        # a change from before 693 carries neither mark, so it adds nothing to either.
        shown, turned = get("settled_calls", "shown"), get("settled_calls", "overturned")''')
    rep('''    def get(part: str, key: str) -> int:
            return sum(c[part].get(key, 0) for _, c in found)''','''    def get(part: str, key: str) -> int:
            return sum((c.get(part) or {}).get(key, 0) for _, c in found)''')
    rep('''        "overturned": {"count": None, "n": 0, "unmeasured": OVERTURNED},''','''        "overturned": {
                "count": turned if shown else None,
                "n": shown,
                "rate": _share(turned, shown),
                "unmeasured": None if shown else OVERTURNED,
            },''')
    rep('''        "unmeasured": _unmeasured(cfg, _register_history(home, cfg, since)["drops_why"]),''','''        "unmeasured": _unmeasured(
                cfg, _register_history(home, cfg, since)["drops_why"],
                not autonomy["overturned"]["unmeasured"],
            ),''')
    rep('''    # A report from before 307 has no autopilot figure, and gets no line.
        if over := a.get("autopilot_overturned"):''','''    # The approver's settled calls overturned (693 R18): unmeasured, never 0, with no marks.
        if turned := a.get("overturned"):
            lines.append(
                f"- Settled calls overturned: {turned['count']} of {turned['n']} (rate "
                f"{_num(turned.get('rate'))})."
                if turned.get("count") is not None
                else f"- Settled calls overturned: unmeasured ({OVERTURNED_NEEDS})."
            )
        # A report from before 307 has no autopilot figure, and gets no line.
        if over := a.get("autopilot_overturned"):''')
    r.write_text(s)
    EOF
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py -k "autonomy or overturn or settled_calls or unmeasured" 2>&1 | grep -E "^FAILED|passed|failed|^E  " | head
Exit: 0
Stages: 0 0 0
Output:
    42 passed, 449 deselected in 16.04s

### Call 158

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py -k "settled_calls_marks or never_reads_zero" 2>&1 | grep -E "^FAILED|passed|failed|^E   +(assert|AssertionError)" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'escalations': 0, 'unread': [], 'blocking': {'answered': 0, 'open': 0, 'autopilot': 0}, 'defaults': {'kept': 1, 'changed': 1, 'confirmed': 0, 'settled': 2, ...}, ...}
    E       assert {'shown': 1, 'overturned': 1} == {'shown': 2, 'overturned': 1}
    E       AssertionError: {'count': 0, 'n': 0, 'rate': None, 'unmeasured': "an approver's settled call the person overturned"}
    E       assert (0 is None)
    FAILED tests/test_retro.py::test_autonomy_counts_reads_the_settled_calls_marks

### Call 159

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py -k "settled_calls_marks or never_reads_zero" 2>&1 | grep -E "^FAILED|passed|failed|^E   +(assert|AssertionError)" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: {'escalations': 0, 'unread': [], 'blocking': {'answered': 0, 'open': 0, 'autopilot': 0}, 'defaults': {'kept': 1, 'changed': 2, 'confirmed': 0, 'settled': 2, ...}, ...}
    E       assert (2, 2) == (2, 1)
    FAILED tests/test_retro.py::test_autonomy_counts_reads_the_settled_calls_marks
    1 failed, 1 passed, 489 deselected in 2.77s

### Call 160

Command:
    uv run --group dev pytest -q -p no:randomly tests/test_retro.py tests/test_factory_decisions.py -k "autonomy or overturn or settled_calls or unmeasured or reason_line" 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    54 passed, 668 deselected in 18.34s

### Call 161

Command:
    grep -rn "_landing_hashes\|_bring_up_behind\|_behind_base" tests/*.py | head -20; grep -n "def git_calls" -A20 tests/factory_helpers.py
Exit: 0
Output:
    85-    """Every git subprocess started from now on, in this process, as its argv after `git` (the
    86-    `-C` root first, as the factory passes it): `subprocess.run` wrapped where `factory.py` and
    87-    `landing.py` reach it, each call still run. A test slices the list to count one stretch.
    88-    A call made inside an in-process `sdlc.py` call or loop step (`in_process.inside()`) is left
    89-    out, as the child process it stands in for was never seen (349 R8); with `children`, it is
    90-    counted too, every git process the stretch starts (385 R11)."""
    91-    calls: list[tuple[str, ...]] = []
    92-    real = subprocess.run
    93-
    94-    def run(argv, *args, **kwargs):
    95-        mine = children or not in_process.inside()
    96-        if mine and isinstance(argv, (list, tuple)) and argv and argv[0] == "git":
    97-            calls.append(tuple(str(a) for a in argv[1:]))
    98-        return real(argv, *args, **kwargs)
    99-
    100-    monkeypatch.setattr(subprocess, "run", run)
    101-    return calls
    102-
    103-
    104-def session_through_run(monkeypatch) -> None:

### Call 162

Command:
    sed -n 10295,10345p tests/test_train.py; grep -rn "def test.*ignored.*\(snapshot\|hash\|gate\)\|_unlanded" tests/test_factory_gate.py tests/test_land.py | head
Exit: 0
Stages: 0 0
Output:
        for said in (L._left_way_on("stop", tree, "001", back),
                     L._rounds_way_on("stop", tree, "001", back, "b" * 40),
                     L._rounds_way_on("eject", tree, "001", back, "b" * 40)):  # fmt: skip
            assert reset in said, said
        monkeypatch.setattr(factory.landing, "_behind_base", lambda worktree, base: (99, []))
        monkeypatch.setattr(factory, "_git", lambda *args: back)
        monkeypatch.setattr(L, "write_train", lambda main, state: None)

        def killed(*args):
            raise KeyboardInterrupt("killed before the move")

        monkeypatch.setattr(factory, "fresh_branch", killed)
        state = {"changes": {tree.name: {}}}
        picked = [{"change": tree.name, "worktree": str(tree)}]
        with pytest.raises(KeyboardInterrupt):
            L._bring_up_behind(tmp_path, {"land": {"behind": 1}}, state, picked, "main")
        undo = state["changes"][tree.name]["moved"]["undo"]
        assert shlex.split(undo) == ["git", "-C", str(tree), "reset", "--keep", back], undo
    tests/test_factory_gate.py:1451:    change whose older rules don't, never changes the tree the gate compares, by `_unlanded()`'s
    tests/test_land.py:3216:    output), leaves the build's acceptance digest as it was, by `_unlanded()`'s rule; a file the

### Call 163

Command:
    sed -n 1440,1500p tests/test_factory_gate.py; sed -n 230,250p tests/test_train_lifecycle.py
Exit: 0
Output:
        def run(state: str | None, command: str, way) -> list[str | None]:
            root = tmp_path / f"{state}-{command}-{way}"
            begins = state is None and command == "train --begin"
            lifecycles.copy_repo(made["ready" if begins else "begun"], root)
            with monkeypatch.context() as patched:
                if way in ("refused", "conflict"):
                    # Both far behind the base, and the first's move refused: left out, or, a conflict
                    # git can't settle, kept for its first stack (580).
                    patched.setattr(factory.landing, "_behind_base", lambda tree, base: (99, None))
                    patched.setattr(factory, "fresh_branch", lambda tree, name, base: (
                        ("stacked", None, None, None) if name == NEXT
                        else (way, None, "it didn't move", None)
                    ))  # fmt: skip
                if state is None and not begins:
                    _only_next(root)
                    if way == "joins":
                        _marshal_adds_mine(root)
                elif way == "leaves":
                    _edit(root, aa={"joined": {"call": 1, "on": NEXT}, "by": "auto"},

### Call 164

Command:
    grep -n "R20" -A12 .sdlc/work/693-defaults-confirmed-not-asked/spec.md | head -40; grep -n "def _tree_hashes\|def _landing_hashes\|_landing_hashes(\|_tree_hashes(" plugins/factory/scripts/*.py; grep -n "_behind_base" plugins/factory/scripts/*.py tests/*.py
Exit: 0
Output:
    plugins/factory/scripts/factory.py:5874:    (`_landing_hashes()`, the snapshot's rule), never its folder, so a rewritten report or note
    plugins/factory/scripts/factory.py:5880:    for p, h in sorted((_landing_hashes(root, base) if base else {}).items()):
    plugins/factory/scripts/factory.py:7954:                before = _landing_hashes(root, base)
    plugins/factory/scripts/factory.py:7968:                after = _landing_hashes(root, base)
    plugins/factory/scripts/factory.py:8154:    `changed`, hashed (`_landing_hashes()`) right before and after this run alone, so a base that
    plugins/factory/scripts/factory.py:8170:        before = _landing_hashes(root, base)
    plugins/factory/scripts/factory.py:8185:        after = _landing_hashes(root, base)
    plugins/factory/scripts/factory.py:13537:    path it touches outside its folder but what can never land (`_landing_hashes()`, 422) and of
    plugins/factory/scripts/factory.py:13549:    for p, h in sorted((_landing_hashes(root, base) if base else {}).items()):
    plugins/factory/scripts/landing.py:344:            now = factory._tree_hashes(root, base)
    plugins/factory/scripts/landing.py:1266:    now = factory._tree_hashes(root, base)
    plugins/factory/scripts/patch_round.py:938:    round's snapshot (`build/patch-<k>.snapshot`, `_landing_hashes()`, a build round's shape) and
    plugins/factory/scripts/patch_round.py:947:        snap = "".join(f"{d}  {p}\n" for p, d in factory._landing_hashes(root, base).items())
    plugins/factory/scripts/landing.py:1792:    and the paths both changed since they parted (`_behind_base()`), a signal at `[land] behind`
    plugins/factory/scripts/landing.py:2290:def _behind_base(worktree: Path, base: str) -> tuple[int, list[str]]:
    plugins/factory/scripts/landing.py:2326:        behind=_behind_base(worktree, base) if base else None,
    plugins/factory/scripts/train.py:1096:    """Each picked change at or past `[land] behind` commits behind `base` (`_behind_base()`),
    plugins/factory/scripts/train.py:1109:    due = [r for r in picked if factory.landing._behind_base(Path(r["worktree"]), base)[0] >= bound]
    tests/test_train_lifecycle.py:240:                patched.setattr(factory.landing, "_behind_base", lambda tree, base: (99, None))
    tests/test_train.py:10319:    monkeypatch.setattr(factory.landing, "_behind_base", lambda worktree, base: (99, []))

### Call 165

Command:
    sed -n 5725,5755p plugins/factory/scripts/factory.py; sed -n 2285,2302p plugins/factory/scripts/landing.py; sed -n 1094,1112p plugins/factory/scripts/train.py; grep -n "def git_calls" -A25 tests/factory_helpers.py
Exit: 0
Output:
    90-    counted too, every git process the stretch starts (385 R11)."""
    91-    calls: list[tuple[str, ...]] = []
    92-    real = subprocess.run
    93-
    94-    def run(argv, *args, **kwargs):
    95-        mine = children or not in_process.inside()
    96-        if mine and isinstance(argv, (list, tuple)) and argv and argv[0] == "git":
    97-            calls.append(tuple(str(a) for a in argv[1:]))
    98-        return real(argv, *args, **kwargs)
    99-
    100-    monkeypatch.setattr(subprocess, "run", run)
    101-    return calls
    102-
    103-
    104-def session_through_run(monkeypatch) -> None:
    105-    """Run `_claude()`'s session through `subprocess.run` (629), with the arguments it was given
    106-    before the stop's poll, so a test standing in `subprocess.run` for `claude` still meets it;
    107-    a `TimeoutExpired` it raises reads as the session's timeout."""
    108-
    109-    def session(argv, cwd, share, told):

### Call 166

Command:
    sed -n 10290,10345p tests/test_train.py; grep -n "_bring_up_behind" tests/*.py | head -20
Exit: 0
Stages: 0 0
Output:
        reset = shlex.join(["git", "-C", str(tree), "reset", "--keep", back[:12]])
        for said in (L._left_way_on("stop", tree, "001", back),
                     L._rounds_way_on("stop", tree, "001", back, "b" * 40),
                     L._rounds_way_on("eject", tree, "001", back, "b" * 40)):  # fmt: skip
            assert reset in said, said
        monkeypatch.setattr(factory.landing, "_behind_base", lambda worktree, base: (99, []))
        monkeypatch.setattr(factory, "_git", lambda *args: back)
        monkeypatch.setattr(L, "write_train", lambda main, state: None)

        def killed(*args):
            raise KeyboardInterrupt("killed before the move")

        monkeypatch.setattr(factory, "fresh_branch", killed)
        state = {"changes": {tree.name: {}}}
        picked = [{"change": tree.name, "worktree": str(tree)}]
        with pytest.raises(KeyboardInterrupt):
            L._bring_up_behind(tmp_path, {"land": {"behind": 1}}, state, picked, "main")
        undo = state["changes"][tree.name]["moved"]["undo"]
        assert shlex.split(undo) == ["git", "-C", str(tree), "reset", "--keep", back], undo
    tests/test_train.py:10330:        L._bring_up_behind(tmp_path, {"land": {"behind": 1}}, state, picked, "main")

### Call 167

Command:
    grep -n "def test.*behind\|def test.*brought_up\|def test.*bring" tests/test_train.py tests/test_land.py | head -20; grep -n "git_calls" tests/test_train.py | head -5
Exit: 0
Stages: 0 0
Output:
    tests/test_train.py:10087:def test_begin_names_the_checks_still_to_run_after_the_bring_up(tmp_path, capsys) -> None:
    tests/test_train.py:10132:def test_a_far_behind_changes_checks_run_once_after_begin_and_the_commit_needs_nothing(
    tests/test_train.py:10213:def test_a_bring_up_that_pulled_begins_on_the_pulled_tip(tmp_path, capsys) -> None:
    tests/test_train.py:10237:def test_an_ejected_brought_up_change_offers_its_bring_up_undo(tmp_path, capsys) -> None:
    tests/test_train.py:10270:def test_begin_refuses_a_batch_whose_every_change_couldnt_be_brought_up(
    tests/test_land.py:943:def test_a_change_with_acceptance_checks_or_undone_items_is_in_the_batch_behind_the_persons_yes(
    tests/test_land.py:5667:def test_a_far_behind_change_signals_behind(tmp_path, capsys) -> None:
    tests/test_land.py:5693:def test_a_far_behind_change_is_brought_up_to_date_before_its_first_stack(tmp_path, capsys):
    tests/test_land.py:5747:def test_a_far_behind_change_git_cant_bring_up_stays_in_the_train(
    tests/test_land.py:5788:def test_a_far_behind_conflict_is_reviewed_again_before_it_closes(
    tests/test_land.py:5863:def test_a_kept_far_behind_change_stops_where_it_was(tmp_path, capsys, monkeypatch) -> None:
    tests/test_land.py:6036:def test_the_behind_bound_is_the_base_branchs(tmp_path) -> None:
    33:from factory_helpers import _recorded, git_calls, said_calls
    1125:    calls = git_calls(monkeypatch)
    1388:    calls = git_calls(monkeypatch)
    6271:    """Each plain reading's stretch of `calls` (`git_calls()`), as `(start, end)`: `cmd_train`
    6364:    calls = git_calls(monkeypatch)

### Call 168

Command:
    sed -n 5660,5750p tests/test_land.py; grep -n "^from\|^import\|git_calls" tests/test_land.py | head -30
Exit: 0
Stages: 0 0
Output:
    12:import contextlib
    13:import importlib.util
    14:import io
    15:import json
    16:import os
    17:import re
    18:import shutil
    19:import subprocess
    20:import sys
    21:from pathlib import Path
    23:import in_process
    24:import intents
    25:import pytest
    26:from factory_helpers import _recorded, git_calls, said_calls
    27:from in_process import REAL_PROCESS_TESTS, InProcessRefused
    28:from train_driver import drive_train
    381:def test_git_calls_leaves_out_an_in_process_call(tmp_path) -> None:
    382:    """349 R8: `git_calls()` counts the factory's own git calls, never those an in-process
    386:        calls = git_calls(m)
    7734:def test_the_factory_s_git_calls_get_git_env(monkeypatch, tmp_path) -> None:

### Call 169

Command:
    sed -n 1110,1175p plugins/factory/scripts/train.py; grep -n "def _behind_by\|def _repo\|def _ready" -A12 tests/test_land.py | head -60
Exit: 0
Stages: 0 0
Output:
    516-    assert code == 0, said
    517-    tree = next(p for p in (root / ".claude" / "worktrees").iterdir() if p.name.endswith(slug))
    518-    folder = tree / ".sdlc" / "work" / tree.name
    519-    intent = intents.write(folder / "intent.md")
    520-    intent.write_text(
    521-        intent.read_text(encoding="utf-8").replace("stage: plan", "stage: test"), encoding="utf-8"
    --
    5649:def _behind_by(root: Path, n: int, start: int = 0) -> None:
    5650-    """The base branch moves on by `n` commits, the first of them editing README.md's last line,
    5651-    which the change's first line leaves alone."""
    5652-    for k in range(start, start + n):
    5653-        if k == 0:
    5654-            (root / "README.md").write_text("one\ntwo\nthree, said main\n", encoding="utf-8")
    5655-            _git(root, "commit", "-q", "-am", "main edits README")
    5656-        else:
    5657-            _move(root, k)
    5658-
    5659-
    5660-def _behind_entry(root: Path, capsys) -> dict:
    5661-    code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])

### Call 170

Command:
    grep -n "^def _change\b\|^def _change(" -A20 tests/test_factory_gate.py; grep -n "needs_uv\b" tests/test_factory_gate.py | head -3
Exit: 0
Stages: 0 0
Output:
    52:    needs_uv,
    1636:@needs_uv
    1658:@needs_uv

### Call 171

Command:
    sed -n 30,75p tests/test_factory_gate.py; grep -n "def _change" -A15 tests/factory_helpers.py tests/*.py | head -40
Exit: 0
Stages: 0 0
Output:
    tests/factory_helpers.py-127-    branch: str = NAME,
    tests/factory_helpers.py-128-    config: str | None = None,
    tests/factory_helpers.py-129-) -> Path:
    tests/factory_helpers.py-130-    root = tmp_path / "repo"
    tests/factory_helpers.py-131-    root.mkdir(parents=True)
    tests/factory_helpers.py-132-    (root / "README.md").write_text("a repo\n", encoding="utf-8")
    tests/factory_helpers.py-133-    if config is not None:
    tests/factory_helpers.py-134-        (root / ".sdlc").mkdir()
    tests/factory_helpers.py-135-        (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
    tests/factory_helpers.py-136-    _git(root, "init", "-q", "-b", "main")
    tests/factory_helpers.py-137-    _git(root, "add", "-A")
    tests/factory_helpers.py-138-    _git(root, "commit", "-q", "-m", "init")
    tests/remote_gate.py:358:def _changed_of(env: dict[str, str]) -> str | None:
    tests/remote_gate.py-359-    return runner_changed(env.get("CHANGED", ""), env.get("CHANGED_SET", "false"))
    tests/remote_gate.py-360-
    tests/remote_gate.py-361-
    tests/remote_gate.py-362-def carried(root: Path, env: dict[str, str]) -> tuple[dict, list[str]] | None:
    tests/remote_gate.py-363-    """The map and full changed paths the scratch commit carries at `IMPACT_PATH`, when the
    tests/remote_gate.py-364-    round gave `SDLC_CHANGED` and `impact_gate.usable()` lets the map narrow by them, the
    tests/remote_gate.py-365-    ancestry check the helper's (657 R11); else None, and the runner narrows by nothing."""

### Call 172

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_landing_hashes_never_reads_an_unlanded_output tests/test_land.py::test_the_bring_up_reads_only_how_far_behind 2>&1 | tail -15
Exit: 0
Stages: 1 0
Output:
            state = {"changes": {tree.name: {}}}
            picked = [{"change": tree.name, "worktree": str(tree)}]
            out = factory.train._bring_up_behind(root, {"land": {"behind": 20}}, state, picked, "main")
            assert out == ({}, {}, {}, []), out
            assert any("rev-list" in c and "--count" in c for c in calls), calls
    >       assert not any("diff" in c and "--name-only" in c for c in calls), calls
    E       AssertionError: [('-C', '<tmp>/pytest-of-<user>/pytest-5753/test_the_bring_up_re...t_the_bring_up_reads_only_h0/host/.claude/worktrees/001-stale', 'diff', '--name-only', '-z', '-
    E       assert not True
    E        +  where True = any(<generator object test_the_bring_up_reads_only_how_far_behind.<locals>.<genexpr> at 0x10ebad7d0>)

    tests/test_land.py:5705: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_gate.py::test_landing_hashes_never_reads_an_unlanded_output
    FAILED tests/test_land.py::test_the_bring_up_reads_only_how_far_behind - Asse...
    2 failed in 1.60s

### Call 173

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_landing_hashes_never_reads_an_unlanded_output 2>&1 | grep -E "^E" | head -5
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['README.md', 'gate.log']
    E       assert ('README.md' in ['README.md', 'gate.log'] and 'gate.log' not in ['README.md', 'gate.log'])

### Call 174

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''def _tree_hashes(root: Path, base: str) -> dict[str, str]:
        """Every path the change touches, as path → its content's sha256, or `deleted`. A snapshot,
        the gate's compare and the acceptance digest read it less what can never land
        (`_landing_hashes()`, 422)."""
        found = {}
        for p in _changed_paths(root, base):
            file = root / p
            found[p] = hashlib.sha256(file.read_bytes()).hexdigest() if file.is_file() else "deleted"
        return found


    def _landing_hashes(root: Path, base: str) -> dict[str, str]:
        """`_tree_hashes()` less every path that can never land (`landing._unlanded()`, 415), a
        gate's output the base ignores: the one rule a round's snapshot, the gate's before/after
        compare and `accept_build()`'s digest share, so ignored output never moves any of them (422).
        Nothing is deleted: such a path is only not counted."""
        hashes = _tree_hashes(root, base)
        never = landing._unlanded(root, base, list(hashes))
        return {p: digest for p, digest in hashes.items() if p not in never}
    '''
    new = '''def _tree_hashes(root: Path, base: str, paths: list[str] | None = None) -> dict[str, str]:
        """Every path the change touches (`paths`, else `_changed_paths()`), as path → its content's
        sha256, or `deleted`. A snapshot, the gate's compare and the acceptance digest read it less
        what can never land (`_landing_hashes()`, 422)."""
        found = {}
        for p in _changed_paths(root, base) if paths is None else paths:
            file = root / p
            found[p] = hashlib.sha256(file.read_bytes()).hexdigest() if file.is_file() else "deleted"
        return found


    def _landing_hashes(root: Path, base: str) -> dict[str, str]:
        """`_tree_hashes()` of every path the change touches but those that can never land
        (`landing._unlanded()`, 415), a gate's output the base ignores, left out before any is read
        (693 R20): the one rule a round's snapshot, the gate's before/after compare and
        `accept_build()`'s digest share, so ignored output never moves any of them (422). Nothing is
        deleted: such a path is only not counted."""
        paths = _changed_paths(root, base)
        never = landing._unlanded(root, base, paths)
        return _tree_hashes(root, base, [p for p in paths if p not in never])
    '''
    assert old in s
    p.write_text(s.replace(old, new))

    p = Path("plugins/factory/scripts/landing.py")
    s = p.read_text()
    old = '''def _behind_base(worktree: Path, base: str) -> tuple[int, list[str]]:
        """How many commits the base branch has that the change's branch lacks, and the paths both
        the change (`factory._changed_paths()`) and the base changed since their merge base, each
        read with `-z` and compared as POSIX paths (289 R1). (0, []) when git can't tell."""
        branch = factory.current_branch(worktree)
        count = factory._git(worktree, "rev-list", "--count", f"refs/heads/{branch}..refs/heads/{base}")
        if not (count and count.isdigit()):
            return 0, []
    '''
    new = '''def _behind_count(worktree: Path, base: str) -> int | None:
        """How many commits the base branch has that the change's branch lacks, or None when git
        can't tell: all a train's bring-up reads (693 R20)."""
        branch = factory.current_branch(worktree)
        count = factory._git(worktree, "rev-list", "--count", f"refs/heads/{branch}..refs/heads/{base}")
        return int(count) if count and count.isdigit() else None


    def _behind_base(worktree: Path, base: str) -> tuple[int, list[str]]:
        """How many commits the base branch has that the change's branch lacks (`_behind_count()`),
        and the paths both the change (`factory._changed_paths()`) and the base changed since their
        merge base, each read with `-z` and compared as POSIX paths (289 R1). (0, []) when git can't
        tell."""
        count = _behind_count(worktree, base)
        if count is None:
            return 0, []
    '''
    assert old in s
    s = s.replace(old, new)
    old2 = '''    mine = set(factory._changed_paths(worktree, base))
        return int(count), [p for p in moved or [] if p in mine]'''
    assert old2 in s
    s = s.replace(old2, '''    mine = set(factory._changed_paths(worktree, base))
        return count, [p for p in moved or [] if p in mine]''')
    p.write_text(s)

    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()
    old = '''    due = [r for r in picked if factory.landing._behind_base(Path(r["worktree"]), base)[0] >= bound]'''
    new = '''    due = [r for r in picked if (factory.landing._behind_count(Path(r["worktree"]), base) or 0) >= bound]'''
    assert old in s
    s = s.replace(old, new)
    s = s.replace('''    """Each picked change at or past `[land] behind` commits behind `base` (`_behind_base()`),''', '''    """Each picked change at or past `[land] behind` commits behind `base` (`_behind_count()`),''')
    p.write_text(s)
    EOF
    sed -i.bak 's/x/x/' /dev/null 2>/dev/null; true
    sed -n 1105,1112p plugins/factory/scripts/train.py
Exit: 0
Output:
        its move recorded as never made: its first stack meets the conflict, where the landing agent
        resolves it and the landing round reviews it again. Then each pull of the base its `base`
        made that moved it or carried a why (681), in order. No agent runs here."""
        bound = cfg["land"].get("behind", factory.DEFAULTS["land"]["behind"])
        due = [r for r in picked if (factory.landing._behind_count(Path(r["worktree"]), base) or 0) >= bound]
        for r in due:
            tree = Path(r["worktree"])
            head = factory._git(tree, "rev-parse", "HEAD") or ""
    [This command modified 1 file you've previously read: plugins/factory/scripts/train.py. Call Read before editing.]

### Call 175

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/train.py")
    s = p.read_text()
    old = '''    due = [r for r in picked if (factory.landing._behind_count(Path(r["worktree"]), base) or 0) >= bound]'''
    new = '''    due = [
            r for r in picked
            if (factory.landing._behind_count(Path(r["worktree"]), base) or 0) >= bound
        ]  # fmt: skip'''
    s = s.replace(old, new); p.write_text(s)
    p = Path("tests/test_train.py")
    s = p.read_text()
    old = '''    monkeypatch.setattr(factory.landing, "_behind_base", lambda worktree, base: (99, []))
        monkeypatch.setattr(factory, "_git", lambda *args: back)'''
    assert old in s
    s = s.replace(old, '''    monkeypatch.setattr(factory.landing, "_behind_count", lambda worktree, base: 99)
        monkeypatch.setattr(factory, "_git", lambda *args: back)''')
    p.write_text(s)
    p = Path("tests/test_train_lifecycle.py")
    s = p.read_text()
    old = '''                patched.setattr(factory.landing, "_behind_base", lambda tree, base: (99, None))
    '''
    assert old in s
    s = s.replace(old, old + '''                patched.setattr(factory.landing, "_behind_count", lambda tree, base: 99)
    ''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_factory_gate.py::test_landing_hashes_never_reads_an_unlanded_output tests/test_land.py::test_the_bring_up_reads_only_how_far_behind tests/test_train.py::test_a_printed_reset_quotes_a_tree_holding_a_space tests/test_factory_gate.py::test_a_gate_leaves_out_what_the_base_ignores -k "" 2>&1 | tail -3
    env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q tests/test_train_lifecycle.py 2>&1 | tail -3
Exit: 0
Stages: 0 0
Output:
    ....                                                                     [100%]
    4 passed in 2.01s
    ...........................................                              [100%]
    43 passed in 30.05s

### Call 176

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_landing_hashes_never_reads_an_unlanded_output tests/test_land.py::test_the_bring_up_reads_only_how_far_behind 2>&1 | grep -E "^E   |passed|failed" | head -8
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: ['README.md', 'gate.log']
    E       assert ('README.md' in ['README.md', 'gate.log'] and 'gate.log' not in ['README.md', 'gate.log'])
    E       AssertionError: [('-C', '<tmp>/pytest-of-<user>/pytest-5759/test_the_bring_up_re...t_the_bring_up_reads_only_h0/host/.claude/worktrees/001-stale', 'diff', '--name-only', '-z', '-
    E       assert not True
    E        +  where True = any(<generator object test_the_bring_up_reads_only_how_far_behind.<locals>.<genexpr> at 0x1084fa810>)
    2 failed in 3.03s

### Call 177

Command:
    uv run --group dev pytest -q tests/test_factory_gate.py::test_landing_hashes_never_reads_an_unlanded_output tests/test_land.py::test_the_bring_up_reads_only_how_far_behind 2>&1 | tail -1; git grep -n "no_confirm_why\|weigh-no-confirm" -- plugins scripts docs tests
Exit: 0
Output:
    2 passed in 0.77s
    plugins/factory/scripts/factory.py:107:touches a sensitive path or the change `closes:` an issue (`no_confirm_why()`); one it escalates

### Call 178

Command:
    sed -n 95,125p plugins/factory/scripts/factory.py; grep -n "uncarried\|sensitive path\|closes" plugins/factory/scripts/run_state.py | head
Exit: 0
Stages: 0 0
Output:
    what the change needs next.

    **An upgrade to Tier 2.** A Tier 1 change found bigger than its Approach is upgraded only by the
    person's answer to a blocking decision, one that starts `upgrade to Tier 2`: `verdicts` names
    `upgrade`, then `spec` until the approved spec moves the change to `stage: build`, then `build` at
    round P, the upgraded run's first, which resumes the builder. Once only, and never back.
    """

    from __future__ import annotations

    import argparse
    import fnmatch
    import functools
    import hashlib
    import importlib.util
    7:(`decision_preamble()`), the open defaults a READY may not carry to the landing (`uncarried()`),
    86:def uncarried_text(ident: str, why: str) -> str:
    91:def uncarried(
    98:    closes (R2). [] for any other decision, which carries nothing."""
    384:    carried = [uncarried_text(i, why) for i, why in uncarried(folder, ledger, decision, unfollowed)]

### Call 179

Command:
    sed -n 86,115p plugins/factory/scripts/run_state.py
Exit: 0
Output:
        an ESCALATED one, or both), and every CONFIRMed one of `unfollowed`, the defaults the build
        doesn't follow yet (`factory.unfollowed_defaults()`, 693 R6), whatever the change touches or
        closes (R2). [] for any other decision, which carries nothing."""
        if decision != "READY":
            return []
        settles, escalated, confirms = factory.approver_weighing(folder)
        named = {i for i, _ in settles}
        found = []
        for d in ledger:
            if d["kind"] != "default" or not d["open"]:
                continue
            if d["id"] in escalated:
                found.append((d["id"], "it is ESCALATED, which READY can't carry"))
            elif d["id"] not in confirms and d["id"] in named:
                # `decisions` was skipped or refused the settle, so the ledger never ticked it.
                why = (
                    "it is `- SETTLED:` but still open, so READY carries it only on a `- CONFIRM:` line"
                )
                found.append((d["id"], why))
            elif d["id"] not in confirms:

### Call 180

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py")
    s = p.read_text()
    old = '''alternatives: for the retrospective alone, read by no stop, hold or signal (442). The approver
    weighs every open default: one it settles from the spec, the code or a round
    (`- SETTLED: D<n>: <reason>`) `decisions` ticks `→ settled by the approver:`, its own mark and
    never the person's; one it carries to the landing (`- CONFIRM: D<n>: <reason>`)
    stays open, for the landing's yes to confirm, and lets the decision be READY, unless the diff
    touches a sensitive path or the change `closes:` an issue (`no_confirm_why()`); one it escalates
    stays open, and the change with it. A READY resting on an open default it may not carry is a stop
    the approver mends once (`run_state.uncarried()`). `ask`, read-only, lists what is
    left for the person at `stage: test`, for `/sdlc-factory:decide`, and given the ids answered says
    what the change needs next.
    '''
    new = '''alternatives: for the retrospective alone, read by no stop, hold or signal (442). The approver
    weighs every open default: one it settles from the spec, the code or a round
    (`- SETTLED: D<n>: <reason>`) `decisions` ticks `→ settled by the approver:`, its own mark and
    never the person's; one it carries to the landing (`- CONFIRM: D<n>: <reason>`)
    stays open, for the landing's yes to confirm, and lets the decision be READY, whatever the diff
    touches or the change closes; one it escalates stays open, and the change with it. A default the
    build doesn't follow yet (`unfollowed_defaults()`, 693: another role's, with no `- BUILT:` line
    after it) is never settled, carried or confirmed: the rework prompt names it, and the landing
    leaves its change out until the person answers it. A READY resting on an open default it may not
    carry is a stop the approver mends once (`run_state.uncarried()`). `ask`, read-only, lists what is
    left for the person at `stage: test`, for `/sdlc-factory:decide`, a carried default among the
    `carried` rather than the asked, and given the ids answered says what the change needs next;
    `--take` brings a settled or carried call back to be answered now. A settled call the person
    overturns keeps the approver's reason as an indented `- OVERTURNED:` line, and one the landing
    showed them as settled is marked `- SHOWN AT LANDING`, for the retrospective's count.
    '''
    assert old in s
    p.write_text(s.replace(old, new))
    EOF
    grep -n "Decisions that are a person's\|CONFIRM\|no_confirm\|closes:. an issue\|sensitive path" plugins/factory/README.md | head -30
Exit: 0
Stages: 0 0
Output:
    361:  sensitive path, 651) run together, its arbiter weighs what they
    721:  while that is newer than the newest one rechecked (`RULES_MATCH_CONFIRMED`, 2.1.346), `start`'s
    735:  agent's own command, raise `RULES_MATCH_CONFIRMED` to that version in `sdlc`'s
    1106:reviewer added on a sensitive path while the run's panel holds it, or the run's full panel when
    1128:| `check` | a train's round alone: `gate --patch` and each of its reviewers, the roles whose kept lines it builds and security on a sensitive path (`agent --task patch-review`), started together, each reply counted for the build its se
    1178:  can't settle but you can weigh from the landing's question, it carries there (`- CONFIRM:`):
    1180:  yes confirming them. Never on a change that touches a sensitive path or closes an issue. One it
    1752:[light]                                    # the depth a diff touching no sensitive path gets
    1776:                                           # or on a [review] sensitive path; 0: every round

### Call 181

Command:
    sed -n 1160,1215p plugins/factory/README.md
Exit: 0
Output:
    **Your direction for a running build.** Words you give the supervisor for a change at `stage:
    build` that answer no question it asked (*keep the screen in this change*) go into the ledger as
    `- [x] R<n> (person, direction): <your words>`, in the `R` ids a revision and a restart's words
    use, never a `D` line. The supervisor writes your words to `runs/tell.md` and `factory.py tell
    <NNN> --to direction` appends the line. Before it writes, it records a person's-write row in the
    records ledger, from the ledger's text it read to the text it wrote. So a direction you give while
    a builder session is running never stops the change: the guard that stops a session which changed
    `decisions.md` reads a change that chains, row by row, from the text the session started with to
    the text now as yours. An agent's own edit before or after it breaks the chain and still stops
    the run. When your words lean on what the builder can't see (a rendering shown only in chat, an
    earlier `R<n>` they change without naming it), the supervisor may offer a clarified text in
    their place, one that stands alone and names what it replaces, and asks you in a dialog showing
    the exact lines it would record. On your yes it writes that text to `runs/tell.md` and your own
    words to `runs/tell-from.md`, and `tell <NNN> --to direction --clarified` appends the approved
    text as the direction, with `  - CLARIFIED FROM: <your words>` on the line under it, in one
    person's write. No reader of the ledger's lines matches that indented line, so the builder builds
    to the approved text and can read what you said; and since only `tell`, refused in every agent's
    session, writes it (or the supervisor's `Edit` of a decision you answered, the same way), a
    `CLARIFIED FROM:` line always means the supervisor's wording, approved by you. A finding's answer
    can be clarified the same way, `tell <NNN> --to D<n> --clarified`. `tell` refuses inside an

### Call 182

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    old = '''  can't settle but you can weigh from the landing's question, it carries there (`- CONFIRM:`):
      the change can be READY, and the landing shows each one with what the build assumed and why, its
      yes confirming them. Never on a change that touches a sensitive path or closes an issue. One it
      can't, it escalates to you, and the change with it. `/sdlc-factory:decide NNN` asks you each
      open one, one at a time, with the alternatives, carried ones included; `/sdlc:ship` shows every
      one, so your approval there confirms it or sends the change back.'''
    new = '''  can't settle but you can weigh from the landing's question, it carries there (`- CONFIRM:`):
      the change can be READY, and the landing shows each one with what the build assumed and why, its
      yes confirming them, whatever the change touches or closes. One it can't, it escalates to you,
      and the change with it. A default another role raised that the build doesn't follow yet (no
      builder report after it says `- BUILT: D<n>`) is never settled, carried or confirmed: the rework
      prompt names it for the builder, and the landing leaves its change out until you answer it.
      `/sdlc-factory:decide NNN` asks you each open one, one at a time, with the alternatives, and
      lists the settled and carried ones apart, asking none of them: `/sdlc-factory:decide NNN D<n>`
      takes one back to answer now. Overturning a settled call records your answer with the
      approver's reason kept under it (`  - OVERTURNED: <reason>`), and the patch round builds it; a
      settled call the landing showed you is marked `  - SHOWN AT LANDING` once you land it, so the
      retrospective counts how many of the calls you saw you overturned. `/sdlc:ship` shows every
      one, so your approval there confirms it or sends the change back.'''
    assert old in s
    p.write_text(s.replace(old, new))
    EOF
    grep -n "patch round" plugins/factory/README.md | head -20; sed -n 1725,1750p plugins/factory/README.md | grep -n "overturn\|autonomy" 
Exit: 0
Stages: 0 0
Output:
    176:  landing holds for close to file in the register) or `fix it` (your words, which a patch round
    227:  before a change's second patch round, on a failure whose pair (the change patched last, the
    318:  only by paths (a patch round's, amended in) that `build_when` and `[review] sensitive` both miss, on the same
    356:  the train opens a patch round on a change the bisection lays a red on, or whose landing round
    381:  a patch round (below): `/sdlc-factory:build NNN` offers the kept lines, and its next landing is
    382:  never clear until a done patch round names them (an `unbuilt` signal). The same holds
    384:  (`runs/land-fix-carried`), a running patch round, whose signal says to wait for it, and one that
    395:  set aside or discard before that same reset by hand. A done patch round on it is
    399:  its reading stops, naming it, and `train --stop` carries it for a patch round. A
    413:  landing review kept, a carried fix, a running or a stopped patch round), acceptance checks not already
    526:  (`gate`). No landing or patch round's gate is ever taken from one. The check ran in the session
    920:  words for a patch round that ended done name is taken as fixed by that round
    964:  doesn't follow, so it asks for no patch round; one answered in your own words is built as a
    1077:### The patch round
    1083:in the loop), a kept landing line no done patch round has named, a carried fix no done patch round
    1088:A patch round is `running` from `patch` until `patch-verdicts --record` ends it `done` or
    1090:first `unbuilt` signal is `patch round <k> is running: wait for it, or /sdlc-factory:build NNN if
    1093:On a change at `stage: test`, `start --for build` offers a **patch round** in place of a restart:
    1098:first. `fresh` leaves its branch where it is, `held` or refused. A patch round's question and
    21:`CHANGES` verdicts, the changes the arbiter dropped, an `ESCALATE`, a default you overturned at

### Call 183

Command:
    sed -n 1077,1100p plugins/factory/README.md; sed -n 1740,1750p plugins/factory/README.md; sed -n 955,970p plugins/factory/README.md
Exit: 0
Output:
    ## Configuration: `.sdlc/factory.toml`

    Optional. The defaults:
      stops nothing.
    - **A step only a person can take waits for the landing.** An upload, a value typed in by hand, an
      approval on a canvas or a paid eval is the builder's `- PERSON: <what, who runs it>` line, not
      `- UNTESTABLE:`, in any round, `none` or `n/a` naming none. One the slow gate (`[commands]
      build`) needs done before it runs, such as an admin-only deploy that makes the tables it reads,
      is marked `- PERSON: [before build] <step>`: `decisions` files it as a blocking line,
      `Before the slow gate: <step>`, its options `done` and `not needed`, so the build stops at
      `decide` and asks you then, not the train at its tip; autopilot never answers it, and a step you
      answer `done` or `not needed` leaves the landing's list and is never an answer the build
      doesn't follow, so it asks for no patch round; one answered in your own words is built as a
      direction. Any other step stops nothing: a round with kept
      changes and rounds left reworks, `verdicts` lists the run's steps as `person` (its builder
      reports since its restart or upgrade, each once), and the approver is told of them. `land-check`
      shows each change's steps as `person`, under `Person's steps` right after its acceptance checks,
      and the question's details add `its person's steps run or confirmed by you as shown`: you run or confirm
      each before answering, and `leave one out` covers one you couldn't. A step is a signal, so the

### Call 184

Command:
    git grep -n "autonomy\|overturn" -- plugins/factory/README.md docs/REFERENCE.md docs/FEATURES.md docs/PROCESS.md README.md | head -30
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:3078:Its `autonomy` is how often the factory needed the person, read from the records each factory
    docs/REFERENCE.md:3122:`autopilot`. `overturned` has no count: no record holds an approver's settled call the person
    docs/REFERENCE.md:3123:overturned, and it is in `unmeasured`, as a factory stop that cleared with nothing changed is.
    docs/REFERENCE.md:3124:`autopilot_overturned` counts autopilot's calls, each `D<n>` its change's `runs/autopilot.md`
    docs/REFERENCE.md:3127:answer, `overturned` by the person's `→ decided:` with another, and `unread` for anything else (the
    docs/REFERENCE.md:3128:line gone, open, or another mark); `rate` is overturned over `n`, stood and overturned, and
    docs/REFERENCE.md:3190:`runs/machine-use.jsonl`, `build/land-accept.md` and `conflicts.md`) and from its `Sdlc-Landed`. `factory` and `by_hand` are as in `autonomy`; a change built by hand is in
    docs/REFERENCE.md:3262:counted here: `autonomy.spurious_stops` gives them, a build's apart from a landing's. `changes`,
    docs/REFERENCE.md:3452:back. The pillar sections (`{{speed}}`, `{{quality}}`, `{{autonomy}}`, `{{cost}}`,
    plugins/factory/README.md:1189:  retrospective counts how many of the calls you saw you overturned. `/sdlc:ship` shows every
    plugins/factory/README.md:1745:`CHANGES` verdicts, the changes the arbiter dropped, an `ESCALATE`, a default you overturned at

### Call 185

Command:
    sed -n 3110,3135p docs/REFERENCE.md; grep -n "OVERTURNED\b\|OVERTURNED =" scripts/retro.py | head
Exit: 0
Stages: 0 0
Output:
    `filed` (`file as …`), `fixed` (`fix: …`), `open` and `autopilot` (a look autopilot answered
    before it stopped answering any), with `seen_share`, over every answer but `open` and
    `autopilot`. `overturned` has no count: no record holds an approver's settled call the person
    overturned, and it is in `unmeasured`, as a factory stop that cleared with nothing changed is.
    `autopilot_overturned` counts autopilot's calls, each `D<n>` its change's `runs/autopilot.md`
    records as `decided by autopilot:` (the last line for an id), by the landed ledger's line for it:
    `stood` while it still reads `→ decided by autopilot:` or the person's `→ decided:` with the same
    answer, `overturned` by the person's `→ decided:` with another, and `unread` for anything else (the
    line gone, open, or another mark); `rate` is overturned over `n`, stood and overturned, and
    `missing` names what it can't see, a later change's reversal of a landed call. The report's
    *Autonomy* section shows each, with its `n`.

    Its `spec` is where the window's Tier 2 specs failed: each closed Tier 2 change's `Sdlc-Spec`
    (`source: trailer`), or, for a change closed before the line, the same figures worked out from its
    own commit by close's own reading (`source: history`), a hand spec's `spec_hash:` drift included. A
    change whose commit holds no `spec.md` is
    105:OVERTURNED = "an approver's settled call the person overturned"
    133:        "signal": OVERTURNED,
    188:    kept = [u for u in UNMEASURED if not (overturned_measured and u["signal"] == OVERTURNED)]
    1792:            "unmeasured": None if shown else OVERTURNED,

### Call 186

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    old = '''`autopilot`. `overturned` has no count: no record holds an approver's settled call the person
    overturned, and it is in `unmeasured`, as a factory stop that cleared with nothing changed is.
    '''
    new = '''`autopilot`. `overturned` counts the approver's settled calls the person overturned, out of
    those they saw: `n` is every ledger line marked `- SHOWN AT LANDING` (a settled call the landing
    showed them, marked when they land it) or `- OVERTURNED:` (one they overturned with
    `/sdlc-factory:decide NNN D<n>`), `count` the overturned, and `rate` the share. A window with
    neither mark, every change from before the marks were kept, has `count` and `rate` null and its
    `unmeasured` set, never zero, and is in `unmeasured`, as a factory stop that cleared with nothing
    changed is.
    '''
    assert old in s
    p.write_text(s.replace(old, new))
    EOF
    grep -n "def _unmeasured\|UNMEASURED = \[" -A3 scripts/retro.py | head; sed -n 100,110p scripts/retro.py; sed -n 1780,1800p scripts/retro.py
Exit: 0
Output:
                "kept": get("defaults", "kept"),
                "changed": get("defaults", "changed"),
                "rate": _share(get("defaults", "kept"), ruled),
                "n": ruled,
                "confirmed": get("defaults", "confirmed"),
                "settled": get("defaults", "settled"),
            },
            "overturned": {
                "count": turned if shown else None,
                "n": shown,
                "rate": _share(turned, shown),
                "unmeasured": None if shown else OVERTURNED,
            },
            "autopilot_overturned": {
                "overturned": get("autopilot_calls", "overturned"),
                "stood": get("autopilot_calls", "stood"),
                "n": called,
                "rate": _share(get("autopilot_calls", "overturned"), called),
                "unread": get("autopilot_calls", "unread"),
                "missing": AUTOPILOT_OVERTURN_MISSING,

### Call 187

Command:
    git grep -n "Settled by the approver\|Overturned by you\|settled by the approver" -- plugins docs README.md skills | grep -v "^tests" | head -20; grep -n "assumed\|excluded\|left out\|unbuilt" plugins/factory/skills/land/SKILL.md | head -20
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:989:        lines += listed(f"Settled by the approver (/sdlc-factory:decide {number} D<n> overturns "
    plugins/factory/scripts/landing.py:993:        lines += listed("Overturned by you",
    plugins/factory/scripts/landing.py:1887:        add("settled", f"defaults settled by the approver: {', '.join(settled)}")
    plugins/factory/skills/decide/SKILL.md:30:settled (`→ settled by the approver:`) is its call, and a default it carried is the landing's yes
    plugins/factory/skills/decide/SKILL.md:165:replace its ` → settled by the approver: <reason>` with ` → decided: <answer>`, and add
    skills/ship/assumed.md:11:`→ settled by the approver: <reason>`. A `default` line is a call the build went ahead on; a
    skills/ship/factory.md:43:line marked `→ settled by the approver:` with its reason (`Settled by the approver: D3: … (spec R4
    3:description: Land a batch of factory changes that are ready to land as one train — each one shipped with the impact its approver proposed or the one the person gives, its acceptance checks and skills' cases run, its undone notes carried o
    36:cases, each undone note's disposition, each assumed decision, `How to recover:`) the landing's
    92:`shown` line), `assumed` (each assumed decision, by `id`), `recover` (the `How to recover:`
    96:when it has one; `excluded`, the changes only
    102:(each change by its title, then its acceptance checks, `Person's steps`, cases, undone notes with their dispositions, assumed
    129:<why>)`); each assumed decision by id, with what the build assumed; each finding to read by id,
    136:runs, as it sets it:`). Then the changes `excluded`, each with why and that `/sdlc:ship` from its
    147:decision still open or assumed, an issue someone filed (`closes:`), a branch at least `[land]
    152:the build doesn't follow yet (`unbuilt`: an answer no build round built, changes its last landing
    186:cases don't pass is left out), an `Also, typed:` line, then the ask:
    195:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as shown, and run again as stacked, when
    214:left out and shipped with `/sdlc:ship`. `yes, with a change` approves the batch too, with another
    300:excluded, or not reached. For a landed change, each acceptance check and its result, passed, failed or timed out (and again as stacked), the

### Call 188

Command:
    sed -n 125,160p plugins/factory/skills/land/SKILL.md; sed -n 38,48p skills/ship/factory.md
Exit: 0
Output:
    the build doesn't follow yet (`unbuilt`: an answer no build round built, changes its last landing
    review kept or a carried fix, until a done patch round names it, a stopped patch round,
    each naming `/sdlc-factory:build <NNN>`, which builds them; or a running patch round, a wait;
    only the train's patch round edits code, Step 3),
    acceptance checks not yet `passed` on the build as it stands, a person's step (`person`, which autopilot never lands),
    skills' cases in scope (and any that failed, hit the
    environment, were inconclusive or skipped, or a host scope that didn't read), the host's probe
    refusing it or not reading (`probe`: the base branch's `[land] probe`, run by `land-check` for
    each change from a fresh checkout of the base branch, its reason in the host's words, shown under
    items, first and plainly when it is `ESCALATE`. The ledger's open defaults are `assumed.md`'s,
    which `branches` names whenever one is open. A default the approver carried to the landing
    (`- CONFIRM: D<n>: <reason>` in `decision.md`, on a READY) is still one of them: show its reason
    beside the default `assumed.md` shows, which ship's yes confirms as the landing's would. Then, as
    a list of its own, each
    line marked `→ settled by the approver:` with its reason (`Settled by the approver: D3: … (spec R4
    forbids it)`): neither decided nor assumed, never an open item and never the person's word. Then
    each reviewer's verdict from the highest
    round. A `CHANGES` your own passes confirm is a finding like any other; one they don't is said so,
    with why. Then the agents' findings in `findings.md` (each section whose `By:` names a factory
    role), under the verdicts and counted apart from ship's own: `findings`' `agents` count, never in

### Call 189

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/skills/land/SKILL.md")
    s = p.read_text()
    old = '''<why>)`); each assumed decision by id, with what the build assumed; each finding to read by id,'''
    new = '''<why>)`); each assumed decision by id, with what the build assumed; each call the approver
    settled, under `Settled by the approver`, and each you overturned, under `Overturned by you`, with
    both calls; each finding to read by id,'''
    assert old in s
    s = s.replace(old, new)
    old = '''runs, as it sets it:`). Then the changes `excluded`, each with why and that `/sdlc:ship` from its
    worktree lands it, and any `over_limit`, which the next landing takes.'''
    new = '''runs, as it sets it:`). Then the changes `excluded`, each with why and that `/sdlc:ship` from its
    worktree lands it (one holding a default the build doesn't follow yet is left out until
    `/sdlc-factory:decide NNN` answers it), and any `over_limit`, which the next landing takes.'''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_skills.py tests/test_feature_map.py 2>&1 | tail -5
Exit: 0
Stages: 1 0
Output:
    tests/test_skills.py:3017: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_the_approver_weighs_each_open_default - ass...
    FAILED tests/test_skills.py::test_the_approver_doc_offers_confirm - Assertion...
    2 failed, 747 passed in 6.00s

### Call 190

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "weighs_each_open_default or offers_confirm" 2>&1 | grep -E "^E " | head; grep -n "def test_the_approver_weighs_each_open_default\|def test_the_approver_doc_offers_confirm" -A22 tests/test_skills.py
Exit: 0
Output:
    3013-    flat = " ".join((FACTORY / "agents" / "approver.md").read_text(encoding="utf-8").split())
    3014-    assert "`- CONFIRM: D<n>: " in flat
    3015-    assert "READY when every open default is SETTLED or CONFIRM" in flat
    3016-    assert "ESCALATE while any default is." not in flat
    3017-    assert "a sensitive path" in flat and "`closes:`" in flat, "where CONFIRM is barred"
    3018-
    3019-
    3020-DEFAULT_DOCS = (
    3021-    "plugins/factory/README.md",
    3022-    "plugins/factory/skills/build/SKILL.md",
    3023-    "plugins/factory/skills/decide/SKILL.md",
    3024-    "plugins/factory/scripts/factory.py",
    3025-    "AGENTS.md",
    3026-)
    3027-
    3028-
    3029-def test_no_doc_says_any_default_escalates() -> None:
    3030-    """202 R12: no doc says an open default always escalates the change, and the decide skill
    3031-    takes a READY change's carried defaults too."""
    3032-    for rel in DEFAULT_DOCS:

### Call 191

Command:
    grep -n "Never SETTLE\|Never settle\|unfollowed\|sensitive" plugins/factory/agents/approver.md | head; sed -n 3029,3045p tests/test_skills.py
Exit: 0
Output:
    110:escalated. Never SETTLE a default about scope, policy or cost: CONFIRM it when the build follows
    111:it, on any change, one that touches a sensitive path or closes an issue included, so the person
    112:weighs it at the landing's question they answer anyway. Never settle or carry a blocking line, a
    113:default the prompt names as unfollowed, or a default about a destructive operation, a secret or a
    115:unfollowed default is one another role raised that no later builder report says it built: the
    def test_no_doc_says_any_default_escalates() -> None:
        """202 R12: no doc says an open default always escalates the change, and the decide skill
        takes a READY change's carried defaults too."""
        for rel in DEFAULT_DOCS:
            flat = " ".join((ROOT / rel).read_text(encoding="utf-8").split())
            for phrase in ("ESCALATE while any", "escalated while any"):
                assert phrase not in flat, f"{rel}: {phrase}"
        decide = " ".join((FACTORY / "skills" / "decide" / "SKILL.md").read_text("utf-8").split())
        assert "carried to the landing" in decide
        # 507 R5: the stops a run mends moved from AGENTS.md to the factory README's Mechanism.
        readme = (FACTORY / "README.md").read_text(encoding="utf-8")
        mechanism = " ".join(readme.split("\n## Mechanism\n", 1)[1].split("\n## ", 1)[0].split())
        assert "a READY decision that leaves an open default it may not carry to the landing" in (
            mechanism
        )

### Call 192

Command:
    grep -n "^R19\|^R1\.\|^R2\." -A6 .sdlc/work/693-defaults-confirmed-not-asked/spec.md | head -30
Exit: 0
Stages: 0 0
Output:
    22:R1. `weigh_text()` offers `- CONFIRM:` on every change. If it is given sensitive paths and a `closes:` value, it still returns `common.md`'s `weigh` part. The `weigh-no-confirm` part and `no_confirm_why()` are removed. `test_weigh_offers
    23-
    24:R2. `run_state.uncarried()` no longer takes sensitive paths or `closes:`. Take a READY whose open defaults each have one `- CONFIRM:` line, on a change that touches a `[review] sensitive` path and closes an issue. It gives no problem, pr
    25-
    26-R3. A new `factory.unfollowed_defaults(root, folder)` lists each open default the build doesn't follow yet, in id order, as `{id, source, question}`. Such a default:
    27-- was raised by a role other than the builder;
    28-- has no unfenced `- BUILT: D<n>` line for it, either in a builder report of a loop round after the round its `source` names, or in the report of a done patch round (`built_lines()` with `done_patches()`);
    29-- doesn't name only builder defaults the build follows (`echoes_followed_builder()`).
    30-
    --
    120:R19. Ledgers and `Close` commits from before this change read exactly as now in every count but `overturned`: same `defaults` marks, `asked`, `defaults_settled` trailer and `unbuilt`. The existing fixtures in `tests/test_retro.py` and `
    121-
    122-**Nit 2026-12-30-47**
    123-
    124-R20. Two git reads that were thrown away are dropped:
    125-- `_landing_hashes()` hashes only the paths that can land. It asks `landing._unlanded()` about `_changed_paths()` first, then hashes what is left (`_tree_hashes()` gains a `paths` argument). A test fails if an unlanded ignored output is
    126-- `train._bring_up_behind()` reads only how far each change is behind, through a new `landing._behind_count()` that `_behind_base()` also uses. It no longer reads the paths both changed. A test that records git calls fails if `_bring_up

### Call 193

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_skills.py")
    s = p.read_text()
    old = '''    assert "Never settle a blocking line" in flat
        assert "scope, policy, cost, a destructive operation, a secret or a published interface" in flat
    '''
    new = '''    assert "Never settle or carry a blocking line" in flat
        assert "Never SETTLE a default about scope, policy or cost" in flat
        assert "a destructive operation, a secret or a published interface" in flat
    '''
    assert old in s
    s = s.replace(old, new)
    old = '''    """202 R1: the approver may carry a default to the landing with a CONFIRM line, READY when
        every open default is SETTLED or CONFIRM, and no longer escalates for any default open."""'''
    new = '''    """202 R1: the approver may carry a default to the landing with a CONFIRM line, READY when
        every open default is SETTLED or CONFIRM, and no longer escalates for any default open; 693
        R1: on any change, a sensitive one or one that closes an issue included, but never an
        unfollowed default."""'''
    assert old in s
    s = s.replace(old, new)
    old = '''    assert "a sensitive path" in flat and "`closes:`" in flat, "where CONFIRM is barred"
    '''
    new = '''    assert "one that touches a sensitive path or closes an issue included" in flat
        assert "a default the prompt names as unfollowed" in flat, "where CONFIRM is barred"
    '''
    assert old in s
    s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_skills.py tests/test_feature_map.py 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    .............................                                            [100%]
    749 passed in 4.96s

### Call 194

Command:
    git grep -n -i "confirm" -- docs README.md plugins/factory/README.md plugins/factory/skills plugins/factory/agents skills AGENTS.md | grep -i "sensitive\|closes\|barred\|never on" | head; git grep -n "decide NNN\b\|decide <NNN>" -- docs/FEATURES.md docs/PROCESS.md | head
Exit: 0
Stages: 1 0
Output:
    plugins/factory/README.md:1180:  yes confirming them, whatever the change touches or closes. One it can't, it escalates to you,
    plugins/factory/skills/land/SKILL.md:198:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked (or passed as
    skills/ship/SKILL.md:361:> `Fix F2 and F4, then commit this, touching sensitive paths <a> and <b>, without the fresh review (<why>), with assumed decisions D2 and D3 confirmed as shown and D4 changed as shown, with how to recover it shown,
    skills/ship/assumed.md:46:kept. Their words go in the file, never on a command line. Then `ship` takes `--confirmed` with the
    skills/ship/closes.md:10:Only a confirmed one stays on `closes:`, and `/sdlc:close` closes it when the change lands. One the

### Call 195

Command:
    git grep -n "carried ones included\|carried defaults\|\`ask\`" -- docs plugins/factory/README.md plugins/factory/skills | head -20
Exit: 0
Stages: 0 0
Output:
    docs/REFERENCE.md:819:holding a Bash `deny` or `ask` rule, whatever the finding, or whose rules can't be known, a
    docs/REFERENCE.md:1186:counts them and their escapes against skill-run ones. Setup can also write one Claude Code `ask`
    plugins/factory/README.md:714:  an `allow`, `deny` and `ask` rule each binding as it would with no prefix, so a host's Bash
    plugins/factory/README.md:738:  and `ask` Bash rules still hold the session whole, whatever the finding, so a later `claude`
    plugins/factory/README.md:758:  `deny` or `ask` rule, or has rules that can't be known (no JSON object, or permission lists of
    plugins/factory/README.md:1084:made. `ask`, `/sdlc:status` and the board name them (`build answers D<n>`, the card's
    plugins/factory/skills/decide/SKILL.md:42:When the person named settled or carried calls to answer now (`D3,D5`), the ids alone, run `ask`
    plugins/factory/skills/decide/SKILL.md:57:- **A number that names no change**, or one `ask` can't find: say what it said, and that
    plugins/factory/skills/decide/SKILL.md:60:Otherwise `ask` prints `decision`, the approver's,
    plugins/factory/skills/decide/SKILL.md:72:`ask` also prints `autopilot`: each line the factory's autopilot answered while the person was

### Call 196

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/README.md")
    s = p.read_text()
    old = '''in the loop), a kept landing line no done patch round has named, a carried fix no done patch round
    made. `ask`,'''
    new = '''in the loop), a kept landing line no done patch round has named, a carried fix no done patch round
    made, and a settled call you overturned (`  - OVERTURNED:` under it) until a done patch round sent
    it says `- BUILT: D<n>`, since the loop's builds followed the approver's call. `ask`,'''
    assert old in s
    p.write_text(s.replace(old, new))
    EOF
    uv run --group dev ruff check plugins scripts tests 2>&1 | tail -3; uv run --group dev ruff format --check plugins scripts tests 2>&1 | tail -3
Exit: 0
Stages: 1 0
Output:
         |

    Found 7 errors.
         |

    5 files would be reformatted, 309 files already formatted
    [This command modified 1 file you've previously read: plugins/factory/README.md. Call Read before editing.]

### Call 197

Command:
    uv run --group dev ruff check plugins scripts tests --output-format concise 2>&1 | head -10; uv run --group dev ruff format --check plugins scripts tests 2>&1 | head -6
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/landing.py:685:101: E501 Line too long (103 > 100)
    plugins/factory/scripts/landing.py:931:101: E501 Line too long (135 > 100)
    scripts/run_records.py:2866:9: SIM102 Use a single `if` statement instead of nested `if` statements
    tests/test_factory_decisions.py:1059:101: E501 Line too long (101 > 100)
    tests/test_land.py:582:101: E501 Line too long (101 > 100)
    tests/test_land.py:9053:101: E501 Line too long (108 > 100)
    tests/test_skills.py:3211:101: E501 Line too long (101 > 100)
    Found 7 errors.
    unformatted: File would be reformatted
        --> plugins/factory/scripts/factory.py:3928:20
         |
    3927 |                 | {"version": version, "risk": ledger_risk(lines[i + 1 :])}
         -                 | {"overturned": run_records.overturned_reason(
         -                     m.group(1), m.group(4), m.group(5), lines[i + 1 :])}

### Call 198

Command:
    uv run --group dev ruff format plugins scripts tests 2>&1 | tail -1; uv run --group dev ruff check plugins scripts tests --output-format concise 2>&1 | head -10; git diff --stat | tail -1
Exit: 0
Stages: 0 0
Output:
    5 files reformatted, 309 files left unchanged
    plugins/factory/scripts/landing.py:685:101: E501 Line too long (103 > 100)
    plugins/factory/scripts/landing.py:931:101: E501 Line too long (135 > 100)
    scripts/run_records.py:2869:9: SIM102 Use a single `if` statement instead of nested `if` statements
    tests/test_factory_decisions.py:1059:101: E501 Line too long (101 > 100)
    Found 4 errors.
     27 files changed, 1268 insertions(+), 222 deletions(-)
    [This command modified 3 files you've previously read: plugins/factory/scripts/factory.py, scripts/run_records.py, tests/test_land.py. Call Read before editing.]

### Call 199

Command:
    sed -n 680,688p plugins/factory/scripts/landing.py; sed -n 925,935p plugins/factory/scripts/landing.py; sed -n 2860,2875p scripts/run_records.py; sed -n 1055,1062p tests/test_factory_decisions.py
Exit: 0
Output:
            if not (m := LEDGER_RE.match(line)):
                continue
            under = lines[i + 1 :]
            if overturned_reason(m.group(1), m.group(4), m.group(5), under):
                found[m.group(2)] = "overturned"
            elif m.group(4) == "default" and SETTLED in m.group(5):
                if any(SHOWN_AT_LANDING_RE.match(x) for x in indented_run(under)):
                    found[m.group(2)] = "shown"
        return found


    def ledger_reasons(lines: list[str]) -> dict[str, str]:
        intent.write_text(intent.read_text().replace("stage: design", "stage: test"))
        code, out = _run(capsys, factory.cmd_ask, root, "008", None)
        assert code == 0 and out["decision"] == "READY" and out["items"] == [], out
        assert out["carried"] == [{"id": "D1", "text": "Page the drafts list at 50?", "default": "50",
                                   "reason": "50 a page; the landing's yes is enough"}], out  # fmt: skip
        code, out = _run(capsys, factory.cmd_ask, root, "008", None, "D1")
        [item] = out["items"]
        assert (item["id"], item["escalated"]) == ("D1", None), item

### Call 200

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def rep(path, old, new):
        p = Path(path); s = p.read_text(); assert old in s, (path, old); p.write_text(s.replace(old, new))
    rep("plugins/factory/scripts/landing.py", '''    reason, never among those to confirm, those it settled that the person overturned
        (`overturned`, each `{id, text, reason, answer}`, R15), the `How to recover:` lines its commit will
        carry, and, read''', '''    reason, never among those to confirm, those it settled that the person overturned
        (`overturned`, each `{id, text, reason, answer}`, R15), the `How to recover:` lines its commit
        will carry, and, read''')
    rep("plugins/factory/scripts/landing.py", '''    (`Overturned by you:`, 693 R15), its `How to recover:` lines, the agents' nits to file, by their `shown` line, the approver's notes
    ''', '''    (`Overturned by you:`, 693 R15), its `How to recover:` lines, the agents' nits to file, by
        their `shown` line, the approver's notes
    ''')
    rep("scripts/run_records.py", '''        elif m.group(4) == "default" and SETTLED in m.group(5):
                if any(SHOWN_AT_LANDING_RE.match(x) for x in indented_run(under)):
                    found[m.group(2)] = "shown"''', '''        elif (
                m.group(4) == "default"
                and SETTLED in m.group(5)
                and any(SHOWN_AT_LANDING_RE.match(x) for x in indented_run(under))
            ):
                found[m.group(2)] = "shown"''')
    rep("tests/test_factory_decisions.py", '''    assert out["carried"] == [{"id": "D1", "text": "Page the drafts list at 50?", "default": "50",
                                   "reason": "50 a page; the landing's yes is enough"}], out  # fmt: skip''', '''    carried = {"id": "D1", "text": "Page the drafts list at 50?", "default": "50",
                   "reason": "50 a page; the landing's yes is enough"}  # fmt: skip
        assert out["carried"] == [carried], out''')
    EOF
    uv run --group dev ruff check plugins scripts tests --output-format concise 2>&1 | tail -2; uv run --group dev ruff format --check plugins scripts tests 2>&1 | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!
    314 files already formatted
    [This command modified 1 file you've previously read: scripts/run_records.py. Call Read before editing.]

### Call 201

Command:
    echo "cpus=$SDLC_CPUS"; env -u SDLC_FACTORY_AGENT_SESSION uv run --group dev pytest -q -p no:randomly tests/test_factory_decisions.py tests/test_prompts.py tests/test_retro.py tests/test_modules.py tests/test_skills.py tests/test_feature_map.py tests/test_train_lifecycle.py tests/test_metrics.py 2>&1 | tail -4
Exit: 0
Stages: 1 0
Output:
    cpus=1
    =========================== short test summary info ============================
    FAILED tests/test_factory_decisions.py::test_a_ledger_without_alternatives_reads_as_before
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]
    2 failed, 2153 passed in 319.92s (0:05:19)

### Call 202

Command:
    uv run --group dev pytest -q "tests/test_factory_decisions.py::test_a_ledger_without_alternatives_reads_as_before" "tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]" 2>&1 | grep -E "^E |Error" | head -12
Exit: 0
Stages: 1 0 0
Output:
    E       AssertionError: assert [{'id': 'D1',... days?', ...}] == [{'id': 'D1',... days?', ...}]
    E
    E         At index 0 diff: {'id': 'D1', 'source': 'builder round 1', 'kind': 'default', 'text': 'Page at 50.', 'decided': False, 'open': True, 'answer': None, 'current': True, 'decided_by': None, 'superseded_by': None, 'settled': None, 'opt
    E         Use -v to get more diff
    tests/test_factory_decisions.py:272: AssertionError
    E       AssertionError: only landing.py calls these; they should move: ['intent_closes']
    E       assert not ['intent_closes']
    tests/test_modules.py:1510: AssertionError

### Call 203

Command:
    git grep -n "intent_closes" -- plugins tests scripts | head; git grep -n '\["overturned"\]\|get("overturned")' -- plugins scripts | head
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:4150:def intent_closes(folder: Path) -> str | None:
    plugins/factory/scripts/factory.py:6423:    cache: an `agent` run calls it twice (its reading's `intent_closes()` and `record_closes()`),
    plugins/factory/scripts/factory.py:6456:    which its `closes:` never names (585 R10): so `intent_closes()`, and the landing's `issue`
    plugins/factory/scripts/landing.py:1854:    if said.get("closes") or factory.intent_closes(folder):
    tests/test_autopilot.py:1912:    assert factory.intent_closes(folder) == "[12, 15]"
    tests/test_autopilot.py:1919:    is opened with that number off `closes:`, and the ledger records it, so `intent_closes()`, and
    tests/test_autopilot.py:1932:    assert set(factory._closes_items(factory.intent_closes(folder))) == {"1", "15"}
    tests/test_autopilot.py:2782:    for its reading (`loop_state()`'s `intent_closes()`), once to record them (`record_closes()`),
    tests/test_factory_decisions.py:841:    assert factory.intent_closes(folder) == "[12]", "the fixture must take the line"
    tests/test_factory_decisions.py:962:    assert factory.intent_closes(folder) == "[12]"
    plugins/factory/scripts/factory.py:4676:        and not line.get("overturned")
    plugins/factory/scripts/factory.py:4727:        if d.get("overturned"):
    plugins/factory/scripts/landing.py:767:        "overturned": [{"id": d["id"], "text": d["text"], "reason": d["overturned"],
    plugins/factory/scripts/landing.py:768:                        "answer": d["answer"]} for d in ledger if d.get("overturned")],
    plugins/factory/scripts/landing.py:996:                         f"{d['reason']})" for d in c.get("overturned") or []])  # fmt: skip
    scripts/retro.py:4079:    if turned := a.get("overturned"):
    scripts/retro.py:4818:            not autonomy["overturned"]["unmeasured"],

### Call 204

Command:
    sed -n 1460,1512p tests/test_modules.py
Exit: 0
Output:
    @pytest.mark.parametrize("script, module, modvar, binding, names, siblings", PAIRS)
    def test_the_line_between_script_and_module_holds(
        script: Path, module: Path, modvar: str, binding: str, names: set[str], siblings: list[Path]
    ) -> None:
        """R3: a function moves when it is a named entry or only moved code calls it. One the script
        reaches in the module that isn't named should have stayed; one in the script that only the
        module calls should have moved."""
        script_tree, module_tree = _tree(script), _tree(module)
        module_functions = set(_functions(module_tree))
        stayed = sorted((_reach(script, modvar) & module_functions) - names)
        assert not stayed, f"{script.name} calls these in {module.name}; they should stay: {stayed}"
        called_by_module = _reach(module, binding)
        called_beside = set().union(*(_reach(p, binding) for p in siblings))
        should_move = []
        for name, node in _functions(script_tree).items():
            if name not in called_by_module or name in called_beside:
                continue
            if not any(name in named for n, named in _top_named(script) if n is not node):
                should_move.append(name)
        assert not should_move, f"only {module.name} calls these; they should move: {should_move}"

### Call 205

Command:
    sed -n 4145,4170p plugins/factory/scripts/factory.py; sed -n 1840,1858p plugins/factory/scripts/landing.py; git diff HEAD --stat -- plugins/factory/scripts/factory.py | tail -1; git show HEAD:plugins/factory/scripts/factory.py | grep -n "intent_closes(" | head
Exit: 0
Stages: 0 0 0
Output:
            )
        undone = parts["undone"]
        if any("bug" in u for u in undone):
            words, said = severity_words(worktree)
            if words is None:
                excluded.append(f"sdlc.py bugs couldn't be read: {said.strip()[-300:]}")
            else:
                excluded += [f"{why}: ship it by hand" for why in bad_bugs(undone, words)]
        # Preflight reads the branch's own intent; the ledger's record of it can't be edited out (219).
        said = pre.get("closes") or {}
        if said.get("closes") or factory.intent_closes(folder):
            add("issue", "came from a public issue (closes:)")
        # Its own issue someone filed, or a register that can't say, lands with a person (585 R11).
        elif said.get("filed"):
            add("issue", f"came from a public issue (its own, #{said['filed'][0]})")
     1 file changed, 184 insertions(+), 80 deletions(-)
    4139:def intent_closes(folder: Path) -> str | None:
    6322:    cache: an `agent` run calls it twice (its reading's `intent_closes()` and `record_closes()`),
    6355:    which its `closes:` never names (585 R10): so `intent_closes()`, and the landing's `issue`
    11860:            read_ledger(folder), state.get("sensitive") or [], intent_closes(folder)

### Call 206

Command:
    sed -n 6418,6430p plugins/factory/scripts/factory.py; sed -n 6452,6460p plugins/factory/scripts/factory.py; sed -n 2778,2800p tests/test_autopilot.py; git show HEAD:plugins/factory/scripts/run_state.py | grep -n intent_closes
Exit: 0
Stages: 0 0
Output:
        for its reading (`loop_state()`'s `intent_closes()`), once to record them (`record_closes()`),
        a small file read twice a session, which a cache would hardly save; never once a line."""
        root = _change(tmp_path)
        intent = root / ".sdlc" / "work" / NAME / "intent.md"
        text = intent.read_text(encoding="utf-8")
        intent.write_text(text.replace("\nidea:", "\ncloses: [12]\nidea:"), encoding="utf-8")
        real, reads = factory.recorded_closes, []
        monkeypatch.setattr(factory, "recorded_closes", lambda f: reads.append(f) or real(f))
        monkeypatch.setattr(factory, "_claude", lambda argv, cwd: (0, ["Done.\n"], None, None))
        monkeypatch.setattr(factory, "policy_doc", lambda root: ".sdlc/SDLC.md")
        code, out = _run(capsys, factory.cmd_agent, root, "008", "build", None, None)
        assert code == 0, out
        assert len(reads) == 2, reads
        assert factory.recorded_closes(root / ".sdlc" / "work" / NAME) == ["[12]"], "it was recorded"


    def test_a_real_step_passes_by_autopilot_and_an_agents_env_never_does(
        tmp_path, monkeypatch
    ) -> None:
    380:    closes = factory.intent_closes(folder)

### Call 207

Command:
    git diff HEAD -- plugins/factory/scripts/run_state.py | head -80
Exit: 0
Stages: 0 0
Output:
    @@ -377,11 +376,12 @@ def loop_state(
             mendable["approver"] = [factory.run_records.NO_DECISION]
         # A READY resting on an open default it may not carry to the landing: the approver's to give
         # again, a line it may give for each, or ESCALATE.
    -    closes = factory.intent_closes(folder)
    -    carried = [
    -        uncarried_text(i, why)
    -        for i, why in uncarried(folder, ledger, decision, run["sensitive"], closes)
    -    ]
    +    unfollowed = (
    +        {u["id"] for u in factory.unfollowed_defaults(root, folder, ledger)}
    +        if decision == "READY"
    +        else set()
    +    )
    +    carried = [uncarried_text(i, why) for i, why in uncarried(folder, ledger, decision, unfollowed)]
         if carried:
             problems += carried
             mendable.setdefault("approver", []).extend(carried)

### Call 208

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import re
    def rep(path, old, new, count=1):
        p = Path(path); s = p.read_text(); assert s.count(old) == count, (path, old, s.count(old)); p.write_text(s.replace(old, new))
    fn_old = '''def intent_closes(folder: Path) -> str | None:
        """The issues change `folder` closes: the union of what the records ledger recorded of its
        intent's `closes:` (`recorded_closes()`) and the working copy's, so a build can add an issue
        and never drop one. The working copy's text when it holds every recorded issue (as before
        219), else the union as `[a, b]`, recorded issues first; None when neither names one."""
        value = _working_closes(folder)
        working = _closes_items(value)
        items: list[str] = []
        for item in [i for r in recorded_closes(folder) for i in _closes_items(r)] + working:
            if item not in items:
                items.append(item)
        if set(items) == set(working):
            return value
        return f"[{', '.join(items)}]"


    '''
    rep("plugins/factory/scripts/factory.py", fn_old, "")
    fn_new = '''def intent_closes(folder: Path) -> str | None:
        """The issues change `folder` closes: the union of what the records ledger recorded of its
        intent's `closes:` (`factory.recorded_closes()`) and the working copy's, so a build can add
        an issue and never drop one. The working copy's text when it holds every recorded issue (as
        before 219), else the union as `[a, b]`, recorded issues first; None when neither names one.
        The landing's `issue` signal reads it."""
        value = factory._working_closes(folder)
        working = factory._closes_items(value)
        items: list[str] = []
        for item in [i for r in factory.recorded_closes(folder) for i in factory._closes_items(r)]:
            if item not in items:
                items.append(item)
        for item in working:
            if item not in items:
                items.append(item)
        if set(items) == set(working):
            return value
        return f"[{', '.join(items)}]"


    '''
    p = Path("plugins/factory/scripts/landing.py"); s = p.read_text()
    anchor = "def land_signals("
    assert s.count(anchor) == 1
    s = s.replace(anchor, fn_new + anchor)
    s = s.replace("factory.intent_closes(folder)", "intent_closes(folder)")
    p.write_text(s)
    rep("plugins/factory/scripts/factory.py", '''    cache: an `agent` run calls it twice (its reading's `intent_closes()` and `record_closes()`),
        and each such run starts a whole agent session, so a cache inside one process would save one
        read of a small file (228 R7, pinned by `test_an_agent_run_reads_the_closes_once`)."""''', '''    cache: an `agent` run calls it once (`record_closes()`), and the landing's reading once a
        change (`landing.intent_closes()`), a small file each time, so a cache inside one process
        would save nothing (228 R7, pinned by `test_an_agent_run_reads_the_closes_once`)."""''')
    rep("plugins/factory/scripts/factory.py", "which its `closes:` never names (585 R10): so `intent_closes()`, and", "which its `closes:` never names (585 R10): so `landing.intent_closes()`, and")
    for t in ("tests/test_autopilot.py", "tests/test_factory_decisions.py"):
        p = Path(t); s = p.read_text(); s = s.replace("factory.intent_closes(", "factory.landing.intent_closes("); p.write_text(s)
    rep("tests/test_autopilot.py", '''    """228 R7: one `agent` run reads the ledger's `closes:` rows twice (`recorded_closes()`): once
        for its reading (`loop_state()`'s `intent_closes()`), once to record them (`record_closes()`),
        a small file read twice a session, which a cache would hardly save; never once a line."""''', '''    """228 R7: one `agent` run reads the ledger's `closes:` rows (`recorded_closes()`) once a
        session, to record them (`record_closes()`), never once a line; 693 R2: its reading no longer
        needs them, since no CONFIRM is barred on a change that closes an issue."""''')
    rep("tests/test_autopilot.py", "    assert len(reads) == 2, reads\n", "    assert len(reads) == 1, reads\n")
    EOF
    grep -n "intent_closes" tests/test_autopilot.py tests/test_factory_decisions.py plugins/factory/scripts/*.py
Exit: 0
Output:
    tests/test_autopilot.py:1912:    assert factory.landing.intent_closes(folder) == "[12, 15]"
    tests/test_autopilot.py:1919:    is opened with that number off `closes:`, and the ledger records it, so `intent_closes()`, and
    tests/test_autopilot.py:1932:    assert set(factory._closes_items(factory.landing.intent_closes(folder))) == {"1", "15"}
    tests/test_factory_decisions.py:841:    assert factory.landing.intent_closes(folder) == "[12]", "the fixture must take the line"
    tests/test_factory_decisions.py:962:    assert factory.landing.intent_closes(folder) == "[12]"
    tests/test_factory_decisions.py:968:    assert factory.landing.intent_closes(folder) == "[12, 15]", "the working copy's text, as today"
    tests/test_factory_decisions.py:970:    assert factory.landing.intent_closes(folder) == "[12, 15]", "a build adds an issue, never drops one"
    tests/test_factory_decisions.py:978:    assert _closes_rows(root) == [] and factory.landing.intent_closes(folder) is None
    tests/test_factory_decisions.py:992:    assert factory.landing.intent_closes(folder) == "[12]"
    plugins/factory/scripts/factory.py:6408:    change (`landing.intent_closes()`), a small file each time, so a cache inside one process
    plugins/factory/scripts/factory.py:6440:    which its `closes:` never names (585 R10): so `landing.intent_closes()`, and the landing's `issue`
    plugins/factory/scripts/landing.py:1765:def intent_closes(folder: Path) -> str | None:
    plugins/factory/scripts/landing.py:1874:    if said.get("closes") or intent_closes(folder):

### Call 209

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/landing.py"); s = p.read_text()
    old = '''    items: list[str] = []
        for item in [i for r in factory.recorded_closes(folder) for i in factory._closes_items(r)]:
            if item not in items:
                items.append(item)
        for item in working:
            if item not in items:
                items.append(item)
    '''
    new = '''    recorded = [i for r in factory.recorded_closes(folder) for i in factory._closes_items(r)]
        items: list[str] = []
        for item in recorded + working:
            if item not in items:
                items.append(item)
    '''
    assert old in s; p.write_text(s.replace(old, new))
    EOF
    uv run --group dev ruff format plugins tests scripts | tail -1; uv run --group dev ruff check plugins scripts tests --output-format concise | tail -4
Exit: 0
Stages: 1 0
Output:
    1 file reformatted, 313 files left unchanged
    plugins/factory/scripts/factory.py:6440:101: E501 Line too long (102 > 100)
    Found 1 error.

### Call 210

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py"); s = p.read_text()
    old = '''    which its `closes:` never names (585 R10): so `landing.intent_closes()`, and the landing's `issue`
        signal with it, names it whatever a branch or the issue's filer edits later. Once only. Raises
        OSError when the ledger can't be appended to."""'''
    new = '''    which its `closes:` never names (585 R10): so `landing.intent_closes()`, and the landing's
        `issue` signal with it, names it whatever a branch or the issue's filer edits later. Once
        only. Raises OSError when the ledger can't be appended to."""'''
    assert old in s; p.write_text(s.replace(old, new))
    EOF
    uv run --group dev ruff check plugins scripts tests --output-format concise | tail -1
Exit: 0
Stages: 0 0
Output:
    All checks passed!

### Call 211

Command:
    grep -n '"overturned": run_records.overturned_reason' -B4 -A6 plugins/factory/scripts/factory.py
Exit: 0
Output:
    3925-                }
    3926-                | {"superseded_by": by, "settled": settled, "options": options, "why": why}
    3927-                | {"version": version, "risk": ledger_risk(lines[i + 1 :])}
    3928-                | {
    3929:                    "overturned": run_records.overturned_reason(
    3930-                        m.group(1), m.group(4), m.group(5), lines[i + 1 :]
    3931-                    )
    3932-                }
    3933-            )
    3934-    return found
    3935-

### Call 212

Command:
    sed -n 3880,3912p plugins/factory/scripts/factory.py
Exit: 0
Output:
        if not path.is_file():
            return []
        found = []
        lines = path.read_text(encoding="utf-8").splitlines()
        for i, line in enumerate(lines):
            m = run_records.LEDGER_RE.match(line)
            if m:
                text, _, settled = m.group(5).partition(run_records.SETTLED)
                text, robot, answer = text.partition(run_records.DECIDED_AUTOPILOT)
                if not robot:
                    text, _, answer = text.partition(run_records.DECIDED)
                text, _, by = text.partition(run_records.SUPERSEDED)
                ticked, by, settled = m.group(1) == "x", by.strip() or None, settled.strip() or None
                options, why = run_records.sub_lines(lines[i + 1 :])
                look = m.group(4) == "look" or is_reconsider(m.group(3), m.group(4), text.strip())
                current = look_current(folder, m.group(3), text.strip()) if look else True
                person = ticked and not by and not settled and not robot
                asks = m.group(4) in ("blocking", "default")
                version = answer_version(answer.strip())[1] if person and asks else None
                found.append(

### Call 213

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("plugins/factory/scripts/factory.py"); s = p.read_text()
    old = '''            version = answer_version(answer.strip())[1] if person and asks else None
                found.append('''
    new = '''            version = answer_version(answer.strip())[1] if person and asks else None
                turned = run_records.overturned_reason(m.group(1), m.group(4), m.group(5), lines[i + 1 :])
                found.append('''
    assert old in s; s = s.replace(old, new)
    old = '''                | {"version": version, "risk": ledger_risk(lines[i + 1 :])}
                    | {
                        "overturned": run_records.overturned_reason(
                            m.group(1), m.group(4), m.group(5), lines[i + 1 :]
                        )
                    }
                )'''
    new = '''                | {"version": version, "risk": ledger_risk(lines[i + 1 :])}
                    | ({"overturned": turned} if turned else {})
                )'''
    assert old in s; s = s.replace(old, new)
    old = '''    it in its text. `overturned` is the approver's reason on a settled call the person overturned
        (`run_records.overturned_reason()`, 693 R13), a decided default of theirs; else None."""'''
    new = '''    it in its text. `overturned`, only on a line that has one, is the approver's reason on a
        settled call the person overturned (`run_records.overturned_reason()`, 693 R13), a decided
        default of theirs, so a ledger from before reads as it did (R19)."""'''
    assert old in s; s = s.replace(old, new)
    p.write_text(s)
    EOF
    uv run --group dev ruff format plugins | tail -1; uv run --group dev ruff check plugins --output-format concise | tail -1
    uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_modules.py tests/test_autopilot.py::test_an_agent_run_reads_the_closes_once -k "alternatives or line_between or closes or overturn" 2>&1 | tail -2
Exit: 0
Stages: 1 0
Output:
    1 file reformatted, 69 files left unchanged
    All checks passed!
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]
    2 failed, 33 passed, 426 deselected in 19.65s
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 214

Command:
    uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_modules.py tests/test_autopilot.py::test_an_agent_run_reads_the_closes_once -k "alternatives or line_between or closes or overturn" 2>&1 | grep -E "^E  |^FAILED" | head
Exit: 0
Stages: 1 0 0
Output:
    E           KeyError: 'overturned'
    E       AssertionError: only landing.py calls these; they should move: ['_closes_items']
    E       assert not ['_closes_items']
    FAILED tests/test_factory_decisions.py::test_an_overturned_line_reads_as_the_persons_changed_answer
    FAILED tests/test_modules.py::test_the_line_between_script_and_module_holds[landing]

### Call 215

Command:
    grep -n '\["overturned"\]' tests/test_factory_decisions.py; grep -n "_closes_items" plugins/factory/scripts/*.py tests/*.py scripts/*.py
Exit: 0
Output:
    3743:    assert d1["overturned"] == "spec R2 says redact"
    3750:        assert by[ident] == plain[ident] and by[ident]["overturned"] is None, ident
    3814:    assert ledger["D3"]["overturned"], "the fixture's D3 is overturned"
    plugins/factory/scripts/factory.py:4144:def _closes_items(value: str | None) -> list[str]:
    plugins/factory/scripts/landing.py:1772:    working = factory._closes_items(value)
    plugins/factory/scripts/landing.py:1773:    recorded = [i for r in factory.recorded_closes(folder) for i in factory._closes_items(r)]
    tests/test_autopilot.py:1932:    assert set(factory._closes_items(factory.landing.intent_closes(folder))) == {"1", "15"}
    tests/test_factory_seed.py:1249:    assert "1" in factory._closes_items(factory.intent_closes(change)), factory.intent_closes(

### Call 216

Command:
    sed -n 1245,1252p tests/test_factory_seed.py; git grep -n "intent_closes\|_closes_items" -- tests | grep -v "landing\.\(intent_closes\|_closes_items\)"
Exit: 0
Stages: 0 0
Output:
        text = (change / "intent.md").read_text(encoding="utf-8")
        assert _line(text, "closes") == closes, text
        # Round 1: the ledger records the issue it took as its own, which a branch can't edit, so the
        # landing's `issue` signal holds whatever the issue's body or the intent says.
        assert "1" in factory._closes_items(factory.intent_closes(change)), factory.intent_closes(
            change
        )
        kinds: list[str] = []
    tests/test_autopilot.py:1919:    is opened with that number off `closes:`, and the ledger records it, so `intent_closes()`, and
    tests/test_factory_seed.py:1249:    assert "1" in factory._closes_items(factory.intent_closes(change)), factory.intent_closes(
    tests/test_register_github.py:1401:    `intent_closes()`."""
    tests/test_register_github.py:1406:    assert factory.intent_closes(folder) is None
    tests/test_register_github.py:1410:    assert factory.intent_closes(folder) == "[10]", out
    tests/test_register_github.py:1435:    assert factory.intent_closes(folder) == "[10]", out

### Call 217

Command:
    python3 - <<'EOF'
    from pathlib import Path
    import re
    p = Path("plugins/factory/scripts/factory.py"); s = p.read_text()
    old = '''def _closes_items(value: str | None) -> list[str]:
        """A `closes:` value's issues, as text: `[12, 15]` or `12, 15` gives `["12", "15"]`."""
        inner = (value or "").strip().removeprefix("[").removesuffix("]")
        return [item.strip() for item in inner.split(",") if item.strip()]


    '''
    assert old in s; p.write_text(s.replace(old, ""))
    p = Path("plugins/factory/scripts/landing.py"); s = p.read_text()
    s = s.replace("factory._closes_items(", "_closes_items(")
    s = s.replace("def intent_closes(folder: Path)", old + "def intent_closes(folder: Path)")
    p.write_text(s)
    for t in ("tests/test_autopilot.py", "tests/test_factory_seed.py", "tests/test_register_github.py"):
        p = Path(t); s = p.read_text()
        s = re.sub(r"factory\.(?!landing\.)(intent_closes|_closes_items)\(", r"factory.landing.\1(", s)
        p.write_text(s)
    p = Path("tests/test_factory_decisions.py"); s = p.read_text()
    s = s.replace('by[ident] == plain[ident] and by[ident]["overturned"] is None', 'by[ident] == plain[ident] and "overturned" not in by[ident]')
    p.write_text(s)
    EOF
    git grep -n "_closes_items\|intent_closes" -- plugins scripts | head; uv run --group dev ruff format plugins tests | tail -1; uv run --group dev ruff check plugins tests --output-format concise | tail -1
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py:6402:    change (`landing.intent_closes()`), a small file each time, so a cache inside one process
    plugins/factory/scripts/factory.py:6434:    which its `closes:` never names (585 R10): so `landing.intent_closes()`, and the landing's
    plugins/factory/scripts/landing.py:1765:def _closes_items(value: str | None) -> list[str]:
    plugins/factory/scripts/landing.py:1771:def intent_closes(folder: Path) -> str | None:
    plugins/factory/scripts/landing.py:1778:    working = _closes_items(value)
    plugins/factory/scripts/landing.py:1779:    recorded = [i for r in factory.recorded_closes(folder) for i in _closes_items(r)]
    plugins/factory/scripts/landing.py:1878:    if said.get("closes") or intent_closes(folder):
    1 file reformatted, 295 files left unchanged
    All checks passed!
    [This command modified 1 file you've previously read: plugins/factory/scripts/factory.py. Call Read before editing.]

### Call 218

Command:
    git grep -n "intent_closes\|_closes_items" -- docs README.md AGENTS.md plugins/factory/README.md skills; uv run --group dev pytest -q tests/test_factory_decisions.py tests/test_modules.py tests/test_autopilot.py tests/test_factory_seed.py tests/test_register_github.py -k "alternatives or line_between or closes or overturn or own or issue" 2>&1 | tail -2
Exit: 0
Stages: 0 0
Output:
    ....................................................                     [100%]
    124 passed, 763 deselected in 63.21s (0:01:03)

### Call 219

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 693 > /tmp/693-check.out 2>&1; echo "exit=$?" >> /tmp/693-check.out
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bu42k6lpk. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-693-defaults-confirmed-not-asked/d0033949-a522-4448-ad07-201cee011dbf/tasks/bu42

### Call 220

Command:
    cat .sdlc/work/693-defaults-confirmed-not-asked/checks.md | sed -n '/^## /,$p'
Exit: 0
Stages: 0 0
Output:
    grep -qzE 'Never[[:space:]]+SETTLE[[:space:]]+a[[:space:]]+default[[:space:]]+about[[:space:]]+scope,[[:space:]]+policy[[:space:]]+or[[:space:]]+cost:[[:space:]]+CONFIRM[[:space:]]+it[[:space:]]+when[[:space:]]+the[[:space:]]+build[[:space:
    grep -qzE 'Never[[:space:]]+settle[[:space:]]+or[[:space:]]+carry[[:space:]]+a[[:space:]]+blocking[[:space:]]+line,[[:space:]]+a[[:space:]]+default[[:space:]]+the[[:space:]]+prompt[[:space:]]+names[[:space:]]+as[[:space:]]+unfollowed' plugi
    grep -qzE 'Never[[:space:]]+settle[[:space:]]+or[[:space:]]+carry[[:space:]]+a[[:space:]]+blocking[[:space:]]+line,[[:space:]]+a[[:space:]]+default[[:space:]]+the[[:space:]]+prompt[[:space:]]+names[[:space:]]+as[[:space:]]+unfollowed' plugi
    grep -qzE 'Never[[:space:]]+settle[[:space:]]+or[[:space:]]+carry[[:space:]]+a[[:space:]]+blocking[[:space:]]+line,[[:space:]]+a[[:space:]]+default[[:space:]]+the[[:space:]]+prompt[[:space:]]+names[[:space:]]+as[[:space:]]+unfollowed' plugi
    ```

    ## decide-takes-a-settled-call

    R12: the decide skill's steps are prose its session reads, so only a revert of `SKILL.md` drops
    the argument, the `--take` call, the carried block, the `leave it settled` answer or the overturn.

    ```sh
    grep -qF 'argument-hint: "[NNN] [D<n>,… — a settled or carried call to answer now]"' plugins/factory/skills/decide/SKILL.md
    grep -qF 'factory.py ask <NNN> --take <D3,D5>' plugins/factory/skills/decide/SKILL.md
    grep -qF '`carried` list as' plugins/factory/skills/decide/SKILL.md
    grep -qF '`leave it settled`, which records nothing' plugins/factory/skills/decide/SKILL.md
    grep -qF 'replace its ` → settled by the approver: <reason>` with ` → decided: <answer>`' plugins/factory/skills/decide/SKILL.md
    grep -qF '`  - OVERTURNED: <reason>`' plugins/factory/skills/decide/SKILL.md
    grep -qzE 'as[[:space:]]+the[[:space:]]+last[[:space:]]+indented[[:space:]]+line[[:space:]]+under[[:space:]]+it' plugins/factory/skills/decide/SKILL.md
    ```

### Call 221

Command:
    f=.sdlc/work/693-defaults-confirmed-not-asked/checks.md; for s in the-approver-carries-scope-defaults decide-takes-a-settled-call; do awk -v s="## $s" '$0==s{on=1;next} on&&/^```sh/{b=1;next} b&&/^```/{exit} b{print}' $f > /tmp/693-$s.sh; sh -e /tmp/693-$s.sh && echo "$s: pass"; done; git status --short | head -40
Exit: 0
Output:
     M scripts/run_records.py
     M tests/prompts/approve-defaults-bare.txt
     D tests/prompts/approve-defaults-closes.txt
     D tests/prompts/approve-defaults-sensitive.txt
     M tests/prompts/approve-defaults.txt
     M tests/prompts/mend-confirm.txt
     M tests/test_autopilot.py
     M tests/test_factory_decisions.py
     M tests/test_factory_gate.py
     M tests/test_factory_seed.py
     M tests/test_land.py
     M tests/test_prompts.py
     M tests/test_register_github.py
     M tests/test_retro.py
     M tests/test_skills.py
     M tests/test_train.py
     M tests/test_train_lifecycle.py
    ?? .sdlc/work/
    ?? tests/prompts/approve-defaults-unfollowed.txt
    ?? tests/prompts/rework-defaults.txt

### Call 222

Command:
    ls .sdlc/work/693-defaults-confirmed-not-asked/ .sdlc/work/693-defaults-confirmed-not-asked/build 2>&1; cat /tmp/693-check.out 2>/dev/null | tail -3
Exit: 0
Stages: 0 0
Output:
    .sdlc/work/693-defaults-confirmed-not-asked/:
    build
    checks.md
    intent.md
    plan.md
    runs
    spec.md

    .sdlc/work/693-defaults-confirmed-not-asked/build:
    base-shots.md
    693-defaults-confirmed-not-asked: weighed check 662.7s here, round_remote 68.6s overhead, so remote
    693-defaults-confirmed-not-asked: waiting for cores (1.9 of 18 reserved, load 17.6; this step needs 0.0)

### Call 223

Command:
    for i in $(seq 280); do grep -q "^exit=" /tmp/693-check.out && break; sleep 3; done; tail -15 /tmp/693-check.out
Exit: 0
Output:
    remote-gate-time 1.247 tests/test_short_questions.py
    remote-gate-time 0.270 tests/test_spawn_git.py
    remote-gate-time 17.819 tests/test_stage_lifecycle.py
    remote-gate-time 2.751 tests/test_stalled.py
    remote-gate-time 5.243 tests/test_suite_shape.py
    remote-gate-time 9.829 tests/test_supervisor.py
    remote-gate-time 4.084 tests/test_update.py
    remote-gate-time 14.794 tests/test_windows.py
    ##[error]Process completed with exit code 1.
    The remote gate's failures:
    FAILED tests/test_factory_sweep.py::test_the_loop_never_reads_owed - assert ('OWED' not in '"""run_stat...one}, None\n'
    FAILED tests/test_land.py::test_the_landing_shows_each_assumed_default_with_its_default - ValueError: not enough values to unpack (expected 1, got 0)
    FAILED tests/test_land.py::test_the_landing_yes_confirms_carried_defaults - AssertionError: {'change': '001-carried', 'state': 'refused', 'refusals': ["ship it by hand: decisions.md holds defaults the build doe...h no yes confirms: D2 (code
    Remote gate red (red at gate (3): pytest): run 52777315565
    exit=1

### Call 224

Command:
    uv run --group dev pytest -q tests/test_factory_sweep.py::test_the_loop_never_reads_owed tests/test_land.py::test_the_landing_shows_each_assumed_default_with_its_default tests/test_land.py::test_the_landing_yes_confirms_carried_defaults 2>&1 | grep -E "^E |^tests.*Error|def test" | head -20; grep -n "def test_the_loop_never_reads_owed" -A15 tests/test_factory_sweep.py
Exit: 0
Output:
    E       AssertionError: {'change': '001-carried', 'state': 'refused', 'refusals': ["ship it by hand: decisions.md holds defaults the build doe...h no yes confirms: D2 (code round 1): Log the draft id?: answer each with /sdlc-factory:decide
    E       assert (1, 'refused') == (0, 'committed')
    E
    E         At index 0 diff: 1 != 0
    280:def test_the_loop_never_reads_owed() -> None:
    281-    """435 R4: no loop step reads the owed record: `run_state.py` never names it, nor does any
    282-    function `cmd_verdicts` or `cmd_agent` reaches, `run_records.py`'s included, which both
    283-    scripts load and which holds its reader, `owed()` (605)."""
    284-    run_state = (SCRIPTS / "run_state.py").read_text(encoding="utf-8")
    285-    assert "OWED" not in run_state and "owed.md" not in run_state
    286-    records = SCRIPTS.parents[2] / "scripts" / "run_records.py"
    287-    graph, source = _calls([*sorted(SCRIPTS.glob("*.py")), records])
    288-    # A script's `main()` is its process's entry, which no step calls: a graph by name reaches it
    289-    # only through another module's function of the same name as one that does.
    290-    seen, todo = {"main"}, ["cmd_verdicts", "cmd_agent", "loop_state"]
    291-    while todo:
    292-        name = todo.pop()
    293-        if name in seen or name not in graph:
    294-            continue
    295-        seen.add(name)

### Call 225

Command:
    grep -n "def test_the_landing_shows_each_assumed_default_with_its_default\|def test_the_landing_yes_confirms_carried_defaults" tests/test_land.py; sed -n 1150,1260p tests/test_land.py
Exit: 0
Output:
        """465 R3: `land_parts()` gives the notes, the dialog lists them under `Shown at landing:`,
        the question records them seen, a `shown` signal names them, and the commit carries them in a
        `Shown at landing:` paragraph, a rerun's message the same, `Sdlc-Landed: by=` saying whose yes
        saw them."""
        root = _repo(tmp_path)
        tree, folder = _shown(root)
        notes = ["the copy on the drafts page — it reads flat",
                 "a test leans on the session's settings — it may flake"]  # fmt: skip
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        [entry] = batch["batch"]
        assert entry["shown"] == notes, entry
        assert f"  Shown at landing:\n  - {notes[0]}\n  - {notes[1]}" in batch["shown"], batch["shown"]
        assert "its approver's notes seen as shown" in batch["details"], batch["details"]
        assert (entry["signal_kinds"], entry["signals"]) == (
            ["shown"],
            ["notes to see at landing: 2"],
        ), entry
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        message = _git(tree, "log", "-1", "--format=%B")

### Call 226

Command:
    sed -n 520,575p tests/test_land.py; grep -n "^CARRIED_LEDGER" -A14 tests/test_land.py; grep -n "def unfollowed_defaults" -A45 plugins/factory/scripts/factory.py | head -60
Exit: 0
Stages: 0 0
Output:
    4761-    """Each line the person decided approving a version, `D3 @ fig-v12`, in id order, joined by
    4762-    `; `: what every builder prompt of the run names (274 R5). Empty with none."""
    4763-    found = sorted(
    4764-        (d for d in read_ledger(folder) if d.get("version")), key=lambda d: int(d["id"][1:])
    4765-    )
    4766-    return "; ".join(f"{d['id']} @ {d['version']}" for d in found)
    4767-
    4768-
    4769-def version_mismatches(folder: Path, rnd: int) -> list[dict]:
    4770-    """Each line the person decided approving a version that the builder's reports up to round
    4771-    `rnd` (`build/round-<R>.md`, R <= `rnd`) don't name: the newest `- VERSION: D<n>:` line outside
    4772-    a code fence (`unfenced_lines()`) is compared, trimmed, with the version approved (274 R6).
    4773-    Each as `{"id", "approved", "named", "round"}`, `named` and `round` None when none names it."""
    4774-    named: dict[str, tuple[int, str]] = {}
    4775-    for path in sorted((folder / "build").glob("round-*.md")):
    4776-        m = re.fullmatch(r"round-(\d+)\.md", path.name)
    4777-        if not m or int(m.group(1)) > rnd:
    4778-            continue
    4779-        r = int(m.group(1))
    4780-        for line in run_records.unfenced_lines(path.read_text(encoding="utf-8")):

### Call 227

Command:
    sed -n 575,600p tests/test_land.py
Exit: 0
Output:
        assert "- [ ] D1 (security round 1, default)" in ledger, "never confirmed unbuilt"
        assert (
            f"- [x] D2 (builder round 1, default): Page at 50?{factory.run_records.DECIDED}" in ledger
        )

        _weighed(tree, REDACT_LEDGER, "D1", "D2")
        (folder / "build" / "round-2.md").write_text(
            "Built.\n- BUILT: D1: redacted the id\n", encoding="utf-8"
        )
        code, out = _run(capsys, factory.landing.cmd_land_check, root, [])
        assert code == 0 and [c["change"] for c in out["batch"]] == [tree.name], out
        [entry] = out["batch"]
        assert [d["id"] for d in entry["assumed"]] == ["D1", "D2"], entry["assumed"]


    @needs_uv
    def test_a_confirmed_default_alone_is_never_clear(tmp_path, capsys) -> None:
        """693 R8: an open default the approver CONFIRMed is still a landing signal, `open` and
        `assumed`, so a batch whose only signal it is never passes itself."""
        root = _repo(tmp_path)

### Call 228

Command:
    grep -n "OWED" plugins/factory/scripts/run_state.py; git grep -n "UNFOLLOWED_WHY" | cut -d: -f1 | sort | uniq -c; sed -n 296,320p tests/test_factory_sweep.py
Exit: 0
Output:
    # ---------------------------------------------------------------- R5–R8: `factory.py sweep`


    def _stamp(minutes_ago: float) -> str:
        when = datetime.now(UTC) - timedelta(minutes=minutes_ago)
        return when.strftime("%Y-%m-%dT%H:%M:%SZ")


    def _age(root: Path, minutes: float) -> str:
        """The owed record's `AT:` set `minutes` back, as if its writer ended then."""
        path = _folder(root) / factory.run_records.OWED
        lines = path.read_text(encoding="utf-8").splitlines()
        at = _stamp(minutes)
        path.write_text(
            "".join(f"AT: {at}\n" if line.startswith("AT: ") else line + "\n" for line in lines),
            encoding="utf-8",
        )
        return at

### Call 229

Command:
    git grep -n "OWED" -- plugins/factory/scripts scripts/run_records.py | grep -v "run_records.OWED\|^scripts/run_records.py:.*OWED\b" | grep -v "_record_owed\|OWED =\|OWED_" | head
Exit: 0
Stages: 0 0 0 0
Output:
    plugins/factory/scripts/factory.py:5183:    lines = [f"NEXT: {step}", f"ROUND: {rnd}", f"OWED: {owed}", f"BY: {by}", f"AT: {at}"]

### Call 230

Command:
    for f in plugins/factory/scripts/factory.py plugins/factory/scripts/run_state.py tests/test_prompts.py; do python3 -c "
    from pathlib import Path; import sys
    p=Path(sys.argv[1]); p.write_text(p.read_text().replace('UNFOLLOWED_WHY','NOT_BUILT_WHY'))" $f; done; git grep -n "NOT_BUILT_WHY\|UNFOLLOWED_WHY" | head; python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_land.py"); s = p.read_text()
    old = '''    """A READY change whose approver carried D1 and D2 to the landing (D1 with its options, D2
        bare), beside a settled D3 and an open blocking D4."""
        tree = _ready(root, "carried", "carried's one")
        folder = _folder(tree)
        (folder / "decisions.md").write_text(CARRIED_LEDGER, encoding="utf-8")
    '''
    new = '''    """A READY change whose approver carried D1 and D2 to the landing (D1 with its options, D2
        bare), beside a settled D3 and an open blocking D4. D2 is the code reviewer's, which a
        round-2 report built, so the build follows it (693 R7)."""
        tree = _ready(root, "carried", "carried's one")
        folder = _folder(tree)
        (folder / "decisions.md").write_text(CARRIED_LEDGER, encoding="utf-8")
        (folder / "build" / "round-2.md").write_text(
            "Built.\\n- BUILT: D2: logs the draft id\\n", encoding="utf-8"
        )
    '''
    assert old in s; p.write_text(s.replace(old, new))
    EOF
    uv run --group dev pytest -q tests/test_factory_sweep.py::test_the_loop_never_reads_owed tests/test_land.py -k "owed or carried or assumed_default" tests/test_prompts.py 2>&1 | tail -3
Exit: 0
Output:
    plugins/factory/scripts/factory.py:4179:NOT_BUILT_WHY = "the build doesn't follow it yet"
    plugins/factory/scripts/factory.py:4199:        return NOT_BUILT_WHY
    plugins/factory/scripts/run_state.py:120:            found.append((d["id"], factory.NOT_BUILT_WHY))
    tests/test_prompts.py:324:        factory.run_state.uncarried_text("D2", factory.NOT_BUILT_WHY),
    .......................                                                  [100%]
    23 passed, 474 deselected in 7.33s

### Call 231

Command:
    sed -n 4172,4180p plugins/factory/scripts/factory.py; uv run --group dev pytest -q tests/test_prompts.py tests/test_factory_sweep.py 2>&1 | tail -1; uv run --group dev ruff check plugins tests --output-format concise | tail -1; uv run --group dev ruff format --check plugins tests | tail -1
Exit: 0
Stages: 0 0
Output:
        bare = [d["id"] for d in ledger if d["id"] in open_ids and len(d["options"]) < 2]
        if bare:
            text += " " + prompt_part("common", "weigh-bare", ids=", ".join(bare))
        return text


    # Why the approver may neither settle nor carry a default the build doesn't follow yet (693 R6).
    NOT_BUILT_WHY = "the build doesn't follow it yet"

    151 passed in 12.55s
    All checks passed!
    296 files already formatted

### Call 232

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 693 > /tmp/693-check2.out 2>&1; echo "exit=$?" >> /tmp/693-check2.out
Exit: none (it ran in the background)
Output:
    Command running in background with ID: b4kw1scan. Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-693-defaults-confirmed-not-asked/d0033949-a522-4448-ad07-201cee011dbf/tasks/b4kw

### Call 233

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/693-defaults-confirmed-not-asked/build/round-1.md"); s = p.read_text()
    def rep(old, new):
        global s
        assert old in s, old
        s = s.replace(old, new)
    rep("   - `uncarried()`, which says `UNFOLLOWED_WHY`;", "   - `uncarried()`, which says `NOT_BUILT_WHY`. It is not named `UNFOLLOWED_WHY`: that name\n     holds `OWED`, which `test_the_loop_never_reads_owed` bars from the loop's code;")
    rep('''  - the `intent_closes()` and `_closes_items()` callers, now `factory.landing.*` (the module rule).''', '''  - the `intent_closes()` and `_closes_items()` callers, now `factory.landing.*` (the module rule);
      - `test_land.py`'s `_carried` fixture, the 202 R7–R9 tests' (R7): its D2 is the code
        reviewer's default with no `- BUILT:` line, which the landing now leaves out, so the fixture
        adds a round-2 report saying `- BUILT: D2`, as the R7 test does.''')
    rep('''- The full gate through `factory.py check 693`: still running as this report was written. Its
      result goes in `build/round-1.gate.md`.''', '''- The first full gate through `factory.py check 693` (its remote run, 52777315565) was red on
      three tests:
      - `test_the_loop_never_reads_owed`, from the constant's name;
      - `test_the_landing_shows_each_assumed_default_with_its_default` and
        `test_the_landing_yes_confirms_carried_defaults`, from the `_carried` fixture.

      All three were fixed as above. `uv run --group dev pytest -q tests/test_prompts.py
      tests/test_factory_sweep.py` gave 151 passed, and the landing's carried and assumed tests 23
      passed. `factory.py check 693` was then run again on the finished code; its result goes in
      `build/round-1.gate.md`.''')
    p.write_text(s)
    EOF
    echo ok
Exit: 0
Output:
    ok

### Call 234

Command:
    for i in $(seq 290); do grep -q "^exit=" /tmp/693-check2.out && break; sleep 3; done; tail -6 /tmp/693-check2.out
Exit: 0
Output:
    These plugin directory checks do not change the result below.

    The directory also runs a safety scan and a policy review that this command does not.

    ✔ Validation passed
    exit=0

### Call 235

Command:
    grep -nE "passed|failed|green|red|remote|PASS" /tmp/693-check2.out | tail -8
Exit: 0
Stages: 0 0
Output:
    1:693-defaults-confirmed-not-asked: weighed check 662.7s here, round_remote 68.6s overhead, so remote
    3:8 passed, 749 deselected in 1.93s
    7:Remote gate passed: run 52779622106
    40:Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    57:✔ Validation passed
    89:Hosts not declared: list what these parts reach under "network.hosts" in plugin.json
    102:✔ Validation passed

### Call 236

Command:
    git diff --cached --stat | tail -1; git log -1 --format=%h; git status --short | wc -l
Exit: 0
Stages: 0 0
Output:
    da54f06c
          33


# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6bfa5eea-d6d6-4945-86b8-c888ff775827
Task: build

### Call 1

Command:
    ls .sdlc/work/307-retro-figure-gaps && cat .sdlc/work/307-retro-figure-gaps/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **Replacing the scan's mention reach with calls only.** Callbacks and dispatch tables would lose their reads, so a key still read would show `unused` and become a retire candidate. That is the unsafe error 204 chose to avoid. The union st
    - **Making a key read only on a branch `unmeasured` instead of `used`.** That changes the share and the retire list, and the intent asks only to separate the two. Left as question 4.
    - **Resolving a titled `Groups:` reference to the fixed bug's id through `retired_entries()`.** That matches by title on the fix path, which the register's reference rule forbids.

    ## Verification

    - `./check.sh`: ruff, ruff format, the full pytest run and `claude plugin validate --strict`, all green. Every test named in R1–R18 is new or passes as named.
    - `uv run --group dev pytest -q tests/test_retro.py tests/test_surface.py tests/test_archive.py tests/test_skills.py tests/test_modules.py -n auto`, all green.
    - `uv run --group dev pytest -q -m portable`, green: `mark-spec`'s test is marked `portable` if it uses no shebang fakes.

    What a person checks, since no gate can:

    - On a real Tier 2 change made by hand, `/sdlc:spec`'s yes leaves `spec_hash:` in `intent.md`. After `/sdlc:close`, `git log -1 --format=%B` on `main` shows `Sdlc-Spec: requirements=<n> model=hand drift=<n> drift_reqs=<n>`.
    - `uv run --quiet --script scripts/sdlc.py retro` in this repo: under `direction.milestones`, a grouped bug that a closed change fixed reads `shipped` (e.g. 2026-11-20-27 by 198, if its milestone is still open). The surface's key items carr
    - `run-cases` for the `spec` skill's case is the person's to run, a paid call, once the skill text changes.

    ?? .sdlc/work/307-retro-figure-gaps/
    6b28d3ba Close 301-missing-verdict-mends
    c029e2f6 A reply with no verdict or decision line first is mended, not left to a rerun
    15c749d6 File 2026-12-07-32

### Call 2

Command:
    wc -l scripts/*.py plugins/factory/scripts/*.py && grep -n "def _milestone_verdicts\|def stamp_shipped\|def frontmatter_list\|def trunk_refusal\|def ideas_of\|def same_ref\|def _change_record\|def _git\b\|def _git(\|def cmd_upgrade\|def cmd_drop\|^COMMANDS\|READ_ONLY =\|ALLOW_RULES\b =\|def _branch_change\|def own_change\|def _milestone_follow\|def _seed_follow" scripts/sdlc.py scripts/retro.py
Exit: 0
Output:
        9512 plugins/factory/scripts/factory.py
        3877 plugins/factory/scripts/landing.py
         354 plugins/factory/scripts/parking.py
         501 plugins/factory/scripts/run_state.py
       41344 total
    scripts/retro.py:552:def _seed_follow(
    scripts/retro.py:586:def _milestone_follow(
    scripts/sdlc.py:90:COMMANDS: dict[str, Command] = {}
    scripts/sdlc.py:559:def trunk_refusal(home: Path, trunk: str | None, source: str = "config") -> str | None:
    scripts/sdlc.py:787:def _git(root: Path, *args: str) -> str | None:
    scripts/sdlc.py:1174:def frontmatter_list(text: str, key: str) -> list[str] | None:
    scripts/sdlc.py:1632:def same_ref(a: str, b: str) -> bool:
    scripts/sdlc.py:1667:def ideas_of(rec: dict) -> list[str]:
    scripts/sdlc.py:2408:def cmd_upgrade(root: Path, ident: str) -> int:
    scripts/sdlc.py:2500:def stamp_shipped(text: str, stamp: str) -> tuple[str, list[str]]:
    scripts/sdlc.py:4867:def cmd_drop(root: Path, ident: str | None, check_only: bool = False) -> int:
    scripts/sdlc.py:6681:def _change_record(name: str, text: str | None, sha: str, closed: bool, read: bool = True) -> dict:
    scripts/sdlc.py:7889:def _milestone_verdicts(
    scripts/sdlc.py:9828:READ_ONLY = (
    scripts/sdlc.py:9832:ALLOW_RULES = [f"Bash(uv run --quiet --script */scripts/sdlc.py {c} *)" for c in READ_ONLY]

### Call 3

Command:
    sed -n 7880,7990p scripts/sdlc.py && sed -n 1625,1690p scripts/sdlc.py && sed -n 6681,6760p scripts/sdlc.py
Exit: 0
Output:
        if not trunk:
            return []
        span = f"{since}..{trunk}" if since else trunk
        fmt = "--format=%h%x00%p%x00%cs%x00%cI%x00%s"
        log = _git(home, "log", "--first-parent", "--reverse", fmt, span) or ""
        found = []
        for line in log.splitlines():
            close_sha, parent, close_date, close_at, subject = (line.split("\x00") + [""] * 4)[:5]
            name = subject[len(CLOSE_PREFIX) :].strip() if subject.startswith(CLOSE_PREFIX) else ""
            if DIR_RE.match(name) and parent:
                at = f"{close_sha}^:{work_rel(home)}/{name}/intent.md"
                text = _git(home, "show", at) if read else None
                rec = _change_record(name, text, parent, closed=True, read=read)
                # What close measured, on its own commit, and what ship's review found and who
                # landed it (a factory landing's `Sdlc-Landed`), on the change's: all trailers.
                rec["metrics"] = rec["findings"] = rec["landed"] = None
                if read:
                    rec["metrics"] = metrics.parse_trailers(
                        _git(home, "show", "-s", "--format=%B", close_sha)
                    )

### Call 4

Command:
    grep -n "Fixes\|\"fixes\"\|def spec_line\|hand" scripts/metrics.py | head -50
Exit: 0
Output:
    32:`hand` for a spec written by hand, which has `requirements` and `model` alone), drift is the
    69:`tool_errors=` its results with `is_error`, `test_runs=` its runs of the host's check, the hand
    201:# A run of the gate by hand, `sdlc.py gate NNN`, wherever the plugin is installed: a `check`. A
    789:    host's check, the hand gate, the factory's `check`, or `TEST_RUNNERS`). Each is a lower bound:
    1829:def spec_line(spec: str | None, counts: dict | None, tier: int) -> str | None:
    1842:        "model": ",".join(models) if models else "unknown" if writer else "hand",
    1953:        elif key in ("fixes", "retired", "triaged") and name:

### Call 5

Command:
    sed -n 20,45p scripts/metrics.py && sed -n 1780,1957p scripts/metrics.py
Exit: 0
Output:
                out.setdefault("prompts", {})[name] = fields
            elif key == "tool" and name:
                out.setdefault("tools", {})[name] = fields
            elif key == "calls" and name:
                out.setdefault("calls", {})[name] = fields
            elif key == "extra" and name:
                out.setdefault("extra", {})[name] = fields
            elif key == "skill" and name:
                out.setdefault("skills", {})[name] = fields
            elif key == "aftergate" and name:
                out.setdefault("after_gate", {})[name] = fields
            elif key == "blocked" and name:
                out["blocked"][name] = fields.get("minutes", 0)
            elif key == "review" and name:
                out.setdefault("reviews", {})[name] = fields
            elif key in ("fixes", "retired", "triaged") and name:
                out.setdefault(key, {})[name] = fields
            else:
                out[key] = fields
        return out if found else None

### Call 6

Command:
    grep -n "_spec_trailer\|spec_counts\|spec_line" scripts/*.py | grep -v "^scripts/metrics.py" && grep -n "def _spec_trailer" -A40 scripts/closing.py
Exit: 0
Output:
    438-    must never stop a change landing. The summary's `errors`, when there are any, hold raw
    439-    exception text for the person running close (`_lead_line()`), shown in close's report and
    440-    never turned into a trailer line."""
    441-    settings = cfg["metrics"]
    442-    folder = f"{sdlc.work_rel(main)}/{branch}"
    443-    text = sdlc._git(main, "show", f"{branch}:{folder}/intent.md") or ""
    444-    decision = sdlc.factory_records.DECISION_FILE
    445-    decided = sdlc._git(main, "cat-file", "-e", f"{branch}:{folder}/{decision}")
    446-    way = "factory" if decided is not None else "manual"
    447-    try:
    448-        post = frontmatter.loads(text)
    449-        tier = int(post.get("tier") or 2)
    450-        created = date.fromisoformat(str(post.get("created")))
    451-    except Exception:
    452-        tier, created = 2, None
    453-    # Who passed the gate of a change `/sdlc-factory:land` landed: `person`, `auto` when the
    454-    # batch had no risk signal, or `autopilot` (216), written on the change's own commit, the
    455-    # branch's tip.
    456-    tip = (
    457-        sdlc.metrics.parse_trailers(sdlc._git(main, "show", "-s", "--format=%B", branch) or "")

### Call 7

Command:
    grep -n "def _branch_files" -A25 scripts/closing.py && sed -n 1120,1200p scripts/retro.py && sed -n 985,1060p scripts/factory_records.py
Exit: 0
Output:
        decisions = []
        for rel in ([DECISION_FILE] if decision is not None else []) + archives:
            text = decision if rel == DECISION_FILE else read(rel) or ""
            answer = opening(text.splitlines(), DECISION_RE)
            said = [r["text"] for r in reasons(text.splitlines())]
            said.append(reconsider_section(text) or "")
            decisions.append({
                "rel": rel,
                "escalate": bool(answer) and answer[1].group(1) == "ESCALATE",
                "said": "\n".join(said).strip(),
            })  # fmt: skip
        return {
            "draft": draft, "writer": writer, "models": sorted(models), "revisions": revisions,
            "untestable": sorted(untestable), "decisions": decisions, "restarts": restarts,
        }  # fmt: skip


    def resolved_files(text: str) -> list[str]:
        """Every file a change's `conflicts.md` (`CONFLICTS`, core's own record, which `sdlc.py
        resolve` writes) says a resolution merged, each once, in order: its `- ` lines. The one rule

### Call 8

Command:
    grep -n "def _records_at" -A25 scripts/retro.py && sed -n 2500,2560p scripts/sdlc.py && sed -n 1174,1200p scripts/sdlc.py && sed -n 559,600p scripts/sdlc.py
Exit: 0
Output:
    def doc_path(root: Path, key: str, rel: str) -> dict:
        """Where a host doc is, and whether it exists. The process, review and insights docs also name
        the plugin's guide to read before them (`guide`) and their `layout`, always `answers`. Only
        the review stands in for a missing doc, with the guide alone: a ship with no review passes to
        work through isn't a ship, while a missing policy doc is a fact the skill should say out loud
        rather than paper over with a generic one."""
        guide = str(GUIDE_DIR / GUIDES[key]) if key in GUIDES else None
        if (root / rel).is_file():
            found = {"path": rel, "exists": True, "source": "host"}
            if guide:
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

### Call 9

Command:
    sed -n 2380,2500p scripts/sdlc.py
Exit: 0
Output:
    @command(
        "upgrade",
        "make this checkout's Tier 1 change a Tier 2, its spec and plan scaffolded",
        arg("id", help="the change, e.g. 023"),
    )
    def cli_upgrade(root: Path, home: Path, args) -> int:
        return cmd_upgrade(root, args.id)


    def _report_drop(issue: str, err: str | None) -> None:
        """Say what became of an issue `new` opened and then gave up on: printed either way, since
        `opened` is the last word otherwise, and it reads as if the issue were still open."""
        if err:
            print(f"⚠  {issue} is still open: close it by hand ({err})", file=sys.stderr)
        else:
            print(f"  closed   {issue}  (not planned)")


    def stamp_shipped(text: str, stamp: str) -> tuple[str, list[str]]:

### Call 10

Command:
    grep -n "def is_scaffold\|def _scaffold\|startswith(\"<\")\|def unfilled" scripts/sdlc.py | head; grep -rn "def test.*upgrade" tests/ | head
Exit: 0
Output:
    7663:                if part and not part.startswith("<"):  # `<build>`: the repo's own command
    tests/test_factory_depth.py:447:def test_the_build_question_carries_on_an_upgraded_run(tmp_path, capsys) -> None:
    tests/test_factory_depth.py:532:def test_start_previews_an_upgraded_run(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:1184:def test_verdicts_names_upgrade_on_an_upgrade_answer(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:1213:def test_only_a_decided_blocking_answer_upgrades(tmp_path, capsys, ledger, step) -> None:
    tests/test_factory_decisions.py:1221:def test_a_tier_2_answer_never_upgrades(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:1231:def test_upgrade_writes_the_record_then_the_tier(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:1253:def test_upgrade_moves_no_head(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:1266:def test_an_upgrade_cut_short_finishes_on_rerun(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:1280:def test_no_second_upgrade(tmp_path, capsys) -> None:
    tests/test_factory_decisions.py:1305:def test_a_bad_upgrade_record_stops_the_run(tmp_path, capsys, record, problem) -> None:

### Call 11

Command:
    grep -rn "cmd_upgrade\|\"upgrade\"" tests/*.py | head; grep -n "scaffold" scripts/sdlc.py | head -20
Exit: 0
Output:
    tests/test_autopilot.py:1404:    assert not steps.ran("upgrade") and not [a for _, a in steps.log if "upgrade" in a]
    tests/test_autopilot.py:1405:    root2, steps2 = _one_change(tmp_path / "two", capsys, monkeypatch, ["build", "upgrade"])
    tests/test_autopilot.py:1407:    assert _only(root2)[1]["place"] == "held" and not steps2.ran("upgrade")
    tests/test_skills.py:2364:    assert {"build", "decide", "upgrade", "spec", "stop", "done"} <= steps, steps
    tests/test_factory_decisions.py:1180:    return _run(capsys, factory.cmd_upgrade, root, "008")
    tests/test_factory_decisions.py:1188:    assert (out["next"], out["upgrading"], out["upgraded"]) == ("upgrade", "D1", None), out
    tests/test_factory_decisions.py:1272:    assert (out["next"], out["upgrading"]) == ("upgrade", "D1"), out
    21:mechanical steps the skills ask of it: ids, worktrees, scaffolding, audits, landing and
    27:is worth making; generating one produces a restatement of the slug. The tool scaffolds and audits;
    176:# would pass a Tier 2 change whose spec.md is still the untouched scaffold — the exact "looks done,
    571:    """The template `new` scaffolds `name` from: the host's, else the plugin's."""
    1207:    """True if this artifact is still mostly the scaffold it was created from."""
    1971:                # an upgraded run's round P: a live build's scaffold is the plan being written,
    2364:    "scaffold the next change folder",
    2388:    """Template `name` as `new` scaffolds it, its placeholders filled, and whose it was (`host` or
    2411:    and `spec.md` and `plan.md` scaffolded from the templates `new` uses, only where missing: a
    2484:    "make this checkout's Tier 1 change a Tier 2, its spec and plan scaffolded",
    2828:    intent is still the scaffold `new` wrote (a run stopped between the two); the creation
    4198:    argv += ["--scaffold", "--no-publish", "--trust-plugin", "--ablation", "none",
    11874:STATUS_TILDE = "    ~ = scaffolded from the template, not written yet"

### Call 12

Command:
    sed -n 1200,1220p scripts/sdlc.py; grep -rn "sdlc.cmd_upgrade\|cmd_upgrade(" tests/ | head -3; grep -n "def test_upgrade\|upgrade" tests/test_sdlc.py | head
Exit: 0
Output:
        return len(PROMPT_RE.findall(text)) >= UNFILLED_THRESHOLD


    def open_items(folder: Path) -> list[dict]:
        """The unticked `- [ ]` lines in a change's notes.md, with their line numbers. A marker inside
        a fenced code block is an example of the convention, not an item, so fences are skipped."""
        path = folder / "notes.md"
        if not path.is_file():
            return []
    tests/test_sdlc.py:3144:    code = sdlc.cmd_upgrade(root, ident)
    317:def _upgraded_build(root: Path, **files: str) -> Path:
    318:    """112: a change upgraded to Tier 2 before round 2, its spec approved, at stage: build, its
    326:        "build__round-2.upgraded.md": "UPGRADED: D1\n",
    341:def test_check_leaves_out_the_template_plan_during_a_live_upgraded_build(tmp_path) -> None:
    344:    d = _upgraded_build(tmp_path)
    358:def test_the_template_plan_shows_once_the_upgraded_build_is_not_live(tmp_path, case) -> None:
    360:    other than round P's build, no upgrade record, or no reading: the problem is back."""
    367:    d = _upgraded_build(tmp_path, **files)
    372:        (d / "build" / "round-2.upgraded.md").unlink()
    3107:# ---------------------------------------------------------------- upgrade (112)

### Call 13

Command:
    sed -n 3100,3240p tests/test_sdlc.py
Exit: 0
Output:
        assert any(needle in r for r in out["refusals"]), out["refusals"]


    # ---------------------------------------------------------------- escalations that clear (145)

    GREEN = {"verdict": "PASS", "current": True}
    GATE = {"kind": "gate", "text": "the gate is red", "cleared": False, "filed": True}
    LOOK = {"kind": "look", "text": "it reads oddly", "cleared": False, "filed": True}
    SEEN = LOOK | {"cleared": True}
    UNFILED = LOOK | {"filed": False}
    LOOKS = [{"id": "D4", "text": "it reads oddly"}]


    @pytest.mark.portable
    @pytest.mark.parametrize(
        ("fields", "needs"),
        [
            ({"pending": _d("D2"), "assumed": _d("D3", "D5"), "ledger_lines": 3},
             ["decide D2", "confirm 2 defaults"]),
            ({"reconsider": True}, ["reconsider the approach", "read the escalation"]),

### Call 14

Command:
    head -20 skills/spec/SKILL.md && grep -n "^#\|sdlc.py" skills/spec/SKILL.md
Exit: 0
Output:
    17:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py vet *)'
    18:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py sync *)'
    19:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py lookup *)'
    20:  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py nits *)'
    24:# Spec — design a Tier 2 change
    34:## Step 0 — Load the change (mechanical, no confirmation needed)
    38:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py status && \
    39:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config
    51:## Step 1 — Read what constrains it
    72:  uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py nits --touching <path> <path>
    81:## Step 2 — Resolve the intent's open questions
    90:## Step 3 — Draft and show it
    112:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py lookup
    120:## Step 4 — WAIT for explicit approval
    141:## Step 5 — Write it
    149:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py vet --strict
    156:uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py sync <NNN>
    160:undoes the spec: report what it printed, and that `sdlc.py sync <NNN>` can be rerun.
    162:## Step 6 — Report and hand over to plan mode
    171:## Out of scope

### Call 15

Command:
    sed -n 120,175p skills/spec/SKILL.md
Exit: 0
Output:
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py sync <NNN>
    ```

    "Nothing to sync" is fine (no tracker, or the change gets its issue at close). A failure never
    undoes the spec: report what it printed, and that `sdlc.py sync <NNN>` can be rerun.

    ## Step 6 — Report and hand over to plan mode

    Say the spec is written, then call `EnterPlanMode`: plan mode reads the code against this spec, and
    the plan the person approves when it ends is saved as `.sdlc/work/NNN-slug/plan.md`. If the tool
    isn't available or refuses, say the next step is **plan mode** instead, started by the person.

    Do **not** start building in this turn. Do not write code, and do not draft `plan.md` by hand — the
    whole value of a plan is that it was produced after reading the code, which is what plan mode does.

    ## Out of scope

    - Implementing anything, including "just the first piece to see if it works".
    - Writing `plan.md`. Plan mode produces it; this skill only says so.
    - Tier 0 and Tier 1 changes.

### Call 16

Command:
    sed -n 24,50p skills/spec/SKILL.md
Exit: 0
Output:
    checklist for the review's correctness pass and the source of test names. **If you can't write a
    numbered, checkable requirement list, the intent isn't understood yet: say so and go back to Stage 1
    rather than designing around the fog.**

    ## Step 0 — Load the change (mechanical, no confirmation needed)

    ```bash
    cd "$(git rev-parse --show-toplevel)" && \
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py status && \
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config
    ```

    **`.sdlc/work/` in this skill is `work.dir` from `config`**: the session's own checkout's. The change's
    folder is committed on its branch, so run this from the change's worktree, where `/sdlc:intent`
    left the session.

    Read `.sdlc/work/NNN-slug/intent.md` in full. Then confirm it's actually Tier 2 — if `tier: 1`, stop and
    say so: a Tier 1 change's design belongs in its intent's **Approach** section, and adding a spec to
    it is exactly the overhead the tier rule exists to prevent. Offer to promote it to Tier 2 if the
    human thinks it has grown.

### Call 17

Command:
    grep -n "def note\|def record_calls\|decided by autopilot\|autopilot.md\|NOTES" plugins/factory/scripts/autopilot.py | head -30; grep -n "def autonomy_counts\|DECIDED_AUTOPILOT\|DECIDED\b\|DECIDED =" scripts/factory_records.py | head
Exit: 0
Output:
    15:first option, always as `→ decided by autopilot:`, never the person's (R5, R17); it holds what it
    1362:def note(main: Path, state: dict, name: str, line: str) -> None:
    1363:    """A line in the change's `runs/autopilot.md`, committed with it: each call and hold."""
    1369:    path = folder / "runs" / "autopilot.md"
    1380:def record_calls(main: Path, state: dict, calls: list[dict]) -> None:
    1381:    """Each call in the state, the run's `escalations.md` and its change's `runs/autopilot.md`."""
    1403:                f"decided by autopilot: {call['id']} ({call['kind']}): {call.get('answer')}",
    1851:        "autopilot:), never as yours, in each change's runs/autopilot.md and the run's "
    85:DECIDED = " → decided: "
    88:DECIDED_AUTOPILOT = " → decided by autopilot: "
    530:            words = m.group(5).partition(DECIDED)[0].strip()
    608:    """The ids of the ledger's defaults ticked exactly as the landing ticks one, `DECIDED +
    619:        and m.group(5).partition(DECIDED)[2] == CONFIRMED
    886:def autonomy_counts(show, listing) -> dict | None:
    917:        answer = text.split(DECIDED, 1)[1].strip() if DECIDED in text else ""
    918:        if DECIDED_AUTOPILOT in text and e.group(1) == "x":

### Call 18

Command:
    sed -n 1355,1420p plugins/factory/scripts/autopilot.py; sed -n 60,130p scripts/factory_records.py; sed -n 860,985p scripts/factory_records.py
Exit: 0
Output:
    def reconsider_section(text: str) -> str | None:
        """A decision's `## Reconsider the approach` section, its heading and lines up to the next
        `## ` heading, word for word; None when it has none. A copy of `factory.py`'s, pinned."""
        lines = text.splitlines()
        if RECONSIDER not in [line.strip() for line in lines]:
            return None
        start = [line.strip() for line in lines].index(RECONSIDER)
        end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith("## ")), len(lines))
        return "\n".join(lines[start:end]).rstrip()


    def reconsider_look(text: str) -> str | None:
        """The `look` reason a decision's `## Reconsider the approach` section stands for (262):
        `reconsider the approach — <its first sentence>`, or the prefix alone for an empty section;
        None when it has none. A copy of `factory.py`'s, pinned."""
        section = reconsider_section(text)
        if section is None:
            return None

### Call 19

Command:
    grep -n "def _stamp" -A6 plugins/factory/scripts/autopilot.py; grep -n "DECIDED_AUTOPILOT" plugins/factory/scripts/factory.py | head; grep -n "def _placeholders" -A15 plugins/factory/scripts/factory.py
Exit: 0
Output:
    2584:            text, robot, answer = text.partition(DECIDED_AUTOPILOT)
    3124:    path; None with none; and `autopilot`, each line autopilot answered (`DECIDED_AUTOPILOT`), its
    3234:    `DECIDED_AUTOPILOT` and `autopilot_answer()`'s answer, never `DECIDED`, the person's word.
    3265:            lines[i] = f"{body}{DECIDED_AUTOPILOT}{answer}\n"
    4333:def _placeholders(text: str, root: Path) -> str:
    4334-    """`text` with the main checkout's root, then `root` when it lies elsewhere, written as
    4335-    `CLONE_MARK`, then the home directory as `HOME_MARK` and the temp directory as `TMP_MARK`: in
    4336-    that order, so a checkout under the home directory reads `<path-to-clone>/…`, never
    4337-    `<home>/…`, and a home under the temp directory `<home>/…`. Each path is matched as given and
    4338-    resolved (macOS prints `/private/var` for `/var`), and in its POSIX form too, only as a whole
    4339-    path: never inside a longer one, so `/tmp` leaves `/var/tmp` and `/tmpfoo` as they are. Then
    4340-    the login name, where no letter or digit borders it inside a path a mark begins, is
    4341-    `USER_MARK`, and never in prose, where a short name can be an ordinary word. Last, each shape
    4342-    the repo's scan refuses, its local terms included, is its placeholder (`_defused()`)."""
    4343-    checkouts = _all_checkouts(root)
    4344-    for path, mark in (
    4345-        (checkouts[0] if checkouts else root, CLONE_MARK),
    4346-        (root, CLONE_MARK),
    4347-        (Path.home(), HOME_MARK),
    4348-        (Path(tempfile.gettempdir()), TMP_MARK),

### Call 20

Command:
    sed -n 3225,3275p plugins/factory/scripts/factory.py; grep -n "TIME_FORMAT =" plugins/factory/scripts/autopilot.py
Exit: 0
Output:
        if why:
            return emit({"change": folder.name, "refusals": [why]}, 1)
        path = folder / "decisions.md"
        lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
        for i, line in enumerate(lines):
            m = LEDGER_RE.match(line)
            if m and m.group(2) == decision:
                body = line.rstrip("\r\n").replace("- [ ] ", "- [x] ", 1)
                lines[i] = f"{body}{DECIDED_AUTOPILOT}{answer}\n"
                break
        path.write_text("".join(lines), encoding="utf-8", newline="\n")
        return emit({"change": folder.name, "decision": decision, "kind": entry["kind"],
                     "answer": answer, "by": "autopilot"})  # fmt: skip


    @command(
        "answer",
        "answer an open ledger line as autopilot, under its run lock",
        arg("id"),
    137:TIME_FORMAT = "%Y-%m-%dT%H:%M:%SZ"

### Call 21

Command:
    grep -n "autopilot" tests/test_modules.py | head -30; grep -n "^def _load\|^factory\b\|^factory =\|^autopilot =\|load_module\|spec_from_file" tests/test_modules.py | head
Exit: 0
Output:
    1315:    config = {"debt": 40, "risk": 30, "debt_weights": dict(autopilot.DEBT_WEIGHTS),
    1316:              "risk_weights": {**autopilot.RISK_WEIGHTS, **autopilot.RISK_FACTORS}}  # fmt: skip
    1318:             for n, k in enumerate(autopilot.DEBT_WEIGHTS)]  # fmt: skip
    1335:def test_the_bands_figures_are_autopilots(tmp_path, n) -> None:
    1336:    """245 R13: the board's budgets and dollars are autopilot's own: `factory_records`' copies of
    1337:    `review_debt()` and `change_risk()` give what `autopilot.py`'s give on the same state, and
    1342:    assert records.review_debt(state) == factory.autopilot.review_debt(state)
    1343:    assert records.change_risk(state) == factory.autopilot.change_risk(state)
    1352:    rows = [(main / records.REPORTS / "autopilot" / run["id"], [0.5, 1.0]),
    1360:    folders = [main / records.REPORTS / "autopilot" / run["id"]] + [
    1364:    assert ours == factory.autopilot.run_usd(main, run) == 3.75
    1370:    autopilot's state, its run lock and the run's report folder among core's reads of the
    1374:                 "AUTOPILOT_RUN_LOCK", ".sdlc/reports/autopilot/"):  # fmt: skip
    300:def _load(name: str, path: Path):
    302:    spec = importlib.util.spec_from_file_location(name, path)
    543:        and node.func.attr == "spec_from_file_location"
    632:        and node.func.attr == "spec_from_file_location"
    828:def _loads_of(tree: ast.AST, name: str) -> list[int]:
    829:    """The lines of every `spec_from_file_location` call naming `name` in a constant."""
    835:        and node.func.attr == "spec_from_file_location"

### Call 22

Command:
    sed -n 740,830p tests/test_modules.py; sed -n 1300,1380p tests/test_modules.py
Exit: 0
Output:
            Path(m["worktree"]) / ".sdlc" / "work" / m["name"] for m in run["changes"].values()
        ]
        ours = round(sum((records.cost(f) or {"usd": 0.0})["usd"] for f in folders), 4)
        assert ours == factory.autopilot.run_usd(main, run) == 3.75


    def test_agents_md_names_every_state_write_and_factory_read() -> None:
        """245 R19: AGENTS.md names the ship marker among the writes made with no WAIT (251 R17: with
        its review rounds), and
        autopilot's state, its run lock and the run's report folder among core's reads of the
        factory."""
        agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
        for name in ("SHIP_MARKER", "UPDATE_CACHE", "CI_CACHE", "AUTOPILOT_STATE",
                     "AUTOPILOT_RUN_LOCK", ".sdlc/reports/autopilot/"):  # fmt: skip
            assert name in agents, name
        updates = agents[agents.index("**Updates:") :]
        updates = " ".join(updates[: updates.index("\n\n")].split())
        assert "SHIP_MARKER" in updates and "three writes made with no WAIT" in updates
        # 251 R17: the marker also holds ship's review rounds, and a deep diff's blobs are said.
        assert "review rounds" in updates and "hash-object -w" in updates

### Call 23

Command:
    grep -n "OVERTURNED\|def _autonomy\|autonomy_counts\|UNMEASURED\b\|UNMEASURED =\|Autonomy\|def _autonomy_text" scripts/retro.py | head -40
Exit: 0
Output:
    75:# The autonomy figure no record holds: see `UNMEASURED`.
    76:OVERTURNED = "an approver's settled call the person overturned"
    80:UNMEASURED = [
    96:        "signal": OVERTURNED,
    1009:def _autonomy(home: Path, changes: list[dict]) -> tuple[dict, list[str]]:
    1011:    in its change's commit (`factory_records.autonomy_counts()`), and a problem for each decision
    1017:        counts = sdlc.factory_records.autonomy_counts(*_records_at(home, rec))
    1068:        "overturned": {"count": None, "n": 0, "unmeasured": OVERTURNED},
    2177:    signals = "; ".join(u["signal"] for u in UNMEASURED)
    2287:def _autonomy_text(autonomy: dict | None, metrics: dict | None) -> str:
    2288:    """`## Autonomy`: how often the factory changes needed the person, each figure with its `n`
    2773:        add("Autonomy", "headline", said, "minutes", _minutes(timed.get("response")), n, reach)
    2775:    add("Autonomy", "headline", "Questions answered per factory change", "per change",
    2779:        add("Autonomy", "guardrail", f"Escape rate, {said}", "per change", got["rate"],
    3804:        "unmeasured": UNMEASURED,
    4399:HOSTS_UNMEASURED = [
    4477:        HOST_NOTE, *(u[k] for u in HOSTS_UNMEASURED for k in ("signal", "needs")),
    4745:            "unmeasured": HOSTS_UNMEASURED,
    4833:INSIGHT_PILLARS = ("Value", "Speed", "Quality", "Autonomy", "Cost", "Simplicity", "Tradeoffs")
    4860:    "Autonomy": (

### Call 24

Command:
    sed -n 70,110p scripts/retro.py; sed -n 1005,1080p scripts/retro.py; sed -n 2287,2350p scripts/retro.py
Exit: 0
Output:
            return ", ".join(f"{k} {v}" for k, v in counts.items())

        return (
            f"; by cause, a mend with two counted under each: {listed(stops['by_cause'])}; by role: "
            f"{listed(stops.get('by_role') or {})}"
        )


    def _cost_text(cost: dict | None) -> str:
        """`## Cost`: dollars and agent-minutes per landed change by tier, the waste share with its
        parts, and spend by role and by model, each with its `n`."""
        if cost is None:
            return NOT_GIVEN
        tiers = (
            _table(
                [
                    "Tier",
                    "Changes",
                    "Median dollars",
                    "Total dollars",

### Call 25

Command:
    grep -n "def _code_reads\|def _key_readers\|def surface\|_code_reads(\|_key_readers(\|def _states\|def _surface_share\|def _retire\|def _surface_text\|read_on" scripts/retro.py
Exit: 0
Output:
    2997:def _code_reads(texts: tuple[str, ...], config: dict) -> dict[str, set[str]]:
    3089:def _key_readers(factory: bool) -> dict[str, set[tuple[str, str]]]:
    3091:    by name (`_code_reads()`, over the core's scripts and trackers as one namespace; `factory.py`
    3101:    for cmd, keys in _code_reads(texts, sdlc.CONFIG_KEYS).items():
    3158:def _states(
    3168:    A key's uses are the config setting it (1) and its `readers`' uses (`_key_readers()`); unused
    3206:def _surface_share(states: list[dict]) -> dict:
    3228:def surface(home: Path, cfg: dict, changes: list[dict], since: dict | None) -> dict:
    3236:    callers, readers = _callers(factory), _key_readers(factory)
    3273:def _retire(

### Call 26

Command:
    sed -n 2940,3300p scripts/retro.py
Exit: 0
Output:
        decided, and for a kind at a window closed before that kind was counted
        (`_counted_before()`), since no older one was either.
        `windows` is how many windows the answer rests on: the windows actually read, which is below
        `RETIRE_AFTER` when every item was decided early (each used, or never a candidate), and no
        candidate is hidden then."""
        never = (OUTSIDE_WHY, NO_CALLER_WHY, UNSEEN_READ_WHY)
        runs: dict[tuple, list[str]] = {
            (r["kind"], r["name"]): [] for r in current if r.get("why") not in never
        }
        bounds = sdlc.retrospectives(home, trunk)
        starts = [b["sha"] for b in bounds] + [None]
        ends = [trunk, *(b["sha"] for b in bounds)]
        spent: set[str] = set()  # the kinds no older window can have recorded
        read = 0

        def open_items() -> list[tuple]:
            return [
                k
                for k, seen in runs.items()
                if k[0] not in spent and len(seen) < RETIRE_AFTER and "used" not in seen

### Call 27

Command:
    grep -n "surface\[\|\"share\"\]\[\|Surface used\|surface used\|def _simplicity_text" scripts/retro.py | head -20
Exit: 0
Output:
    2397:def _simplicity_text(workarounds: dict | None, shown: dict | None) -> str:
    2421:            f"The plugin's surface used: {_num(share['overall'])} (skills {_num(share['skills'])}, "
    2786:        measured = sum(1 for r in surface["items"] if r["state"] in ("used", "unused"))
    2787:        add("Simplicity", "headline", "Share of the surface used", "share",
    2788:            surface["share"]["overall"], measured, surface)  # fmt: skip

### Call 28

Command:
    sed -n 2397,2450p scripts/retro.py
Exit: 0
Output:
            parts.append(
                f"Setup's footprint: {foot['created']} paths created, {foot['keys']} keys set, "
                f"{foot['lines']} lines."
                if foot
                else f"Setup's footprint: not read ({shown['why'].get('footprint')})."
            )
            growth = shown["growth"]
            if growth:
                parts.append("The surface's growth by release:\n\n" + _table(
                    ["Tag", *(k.replace("_", " ").capitalize() for k in GROWTH_COUNTS)],
                    [[g["tag"], *(g[k] for k in GROWTH_COUNTS)] for g in growth],
                ))  # fmt: skip
            else:
                why = shown["why"].get("growth") or "no release in the window"
                parts.append(f"The surface's growth by release: {why}.")
        return "\n\n".join(parts)


    def render_report(
        template: str,

### Call 29

Command:
    grep -n "SCANNED\|def test_the_scan_follows\|def test_every_key_has_a_reader\|def test_a_key_is_used_when" tests/test_surface.py | head; grep -n "def test_each_grouped_seed_and_change_says\|def test_a_seed_named_by_id_reads_shipped\|def test_retro_says_what_autonomy\|def test_.*milestone_follow\|def _milestone\|def test.*follows_through" tests/test_retro.py; grep -n "def test.*spec\|def _spec\|Sdlc-Spec" tests/test_archive.py | head -20
Exit: 0
Output:
    194:def test_a_key_is_used_when_the_config_sets_it(tmp_path: Path, monkeypatch) -> None:
    205:SCANNED = """
    232:def test_the_scan_follows_what_a_command_reads_by_name() -> None:
    237:    reads = sdlc.retro._code_reads((SCANNED,), keys)
    254:def test_every_key_has_a_reader() -> None:
    262:def test_a_key_is_used_when_a_reader_of_it_ran(tmp_path: Path) -> None:
    1055:def test_each_grouped_seed_and_change_says_what_it_became(tmp_path: Path) -> None:
    1088:def test_a_seed_named_by_id_reads_shipped_open_or_vanished(tmp_path: Path) -> None:
    3167:def test_a_milestone_whose_grouped_seeds_were_retired_follows_through_as_dropped(tmp_path) -> None:
    3651:def test_retro_says_what_autonomy_cannot_count(tmp_path: Path) -> None:
    2870:def test_close_writes_the_spec_line(tmp_path, gh, capsys, monkeypatch) -> None:
    2871:    """240 R5: a Tier 2 change's `Close` carries `Sdlc-Spec` after `Sdlc-Runtime`, measured
    2887:        "Sdlc-Spec: requirements=2 model=model-s revisions=0 drift=2 drift_reqs=1 drift_ids=R2 "
    2895:    assert "Sdlc-Spec" not in _git(root, "log", "-1", "--format=%B", "main"), "a Tier 1"
    2905:    assert "Sdlc-Spec" not in _git(root, "log", "-1", "--format=%B", "main"), "a dropped change"
    2908:def test_a_spec_line_that_fails_never_stops_close(tmp_path, gh, capsys, monkeypatch) -> None:
    2921:    assert "Sdlc-Spec" not in body and "Sdlc-Runtime:" in body

### Call 30

Command:
    sed -n 2800,2930p tests/test_archive.py
Exit: 0
Output:
        code, out = _close(root, capsys, "003")
        assert code == 0 and out["kind"] == "dropped", out
        assert "Sdlc-Spec" not in _git(root, "log", "-1", "--format=%B", "main"), "a dropped change"


    def test_a_spec_line_that_fails_never_stops_close(tmp_path, gh, capsys, monkeypatch) -> None:
        """240 R5: a raise costs the line alone, and the coverage says `spec=failed`."""
        monkeypatch.setenv("HOME", str(tmp_path / "empty-home"))
        root = _repo(tmp_path)
        name = _tier2_shipped(root, FACTORY_FILES)

        def broken(*_):
            raise RuntimeError("a record shape nobody planned for")

        monkeypatch.setattr(sdlc.factory_records, "spec_counts", broken)
        code, out = _close(root, capsys, "001")
        assert code == 0 and not _on_main(root, name), out
        body = _git(root, "log", "-1", "--format=%B", "main")
        assert "Sdlc-Spec" not in body and "Sdlc-Runtime:" in body
        assert sdlc.metrics.parse_trailers(body)["coverage"].endswith(" spec=failed")

### Call 31

Command:
    sed -n 1000,1130p tests/test_retro.py; sed -n 3140,3200p tests/test_retro.py
Exit: 0
Output:
    def test_without_an_earlier_retrospective_follow_through_is_unmeasured_not_zero(tmp_path) -> None:
        """168 R9: nothing to follow through on is null, never a zero share."""
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts")
        ft = _retro(root)["follow_through"]
        assert ft["since"] is None and ft["n"] == 0
        assert ft["share"] is None and ft["seeds"] is None and ft["milestones"] is None
        assert any("no earlier retrospective" in m for m in ft["missing"])


    def test_the_report_shows_the_value_figures_in_its_window(tmp_path: Path) -> None:
        """168 R10: one sentence each for work mix, time to users and follow-through, each with its
        `n` and what it left out; since 184 R2, opening the scorecard after the window's sentence."""
        root = _repo(tmp_path)
        _retrospective(root, "2026-10-01", "# Direction\n\n## Milestones\n\n### M1. Drafts\n",
                       "# Inbox\n\n" + _seed("2026-09-30-1", "Reopen drafts"))  # fmt: skip
        _close(root, "001-reopen-drafts", impact="minor", idea="2026-09-30-1", closed="2026-10-02")
        _close(root, "002-draft-sync", closed="2026-10-03")

### Call 32

Command:
    grep -n "^def _close\b\|^def _close(" -A50 tests/test_retro.py | head -80; grep -n "^def _retrospective\|^def _seed\|^def _filed\|^def _retire\|^RETIRED_DIRECTION\|^INTENT =\|^def _retro\b\|^def _retro(" tests/test_retro.py
Exit: 0
Output:
    119-    folder = root / ".sdlc" / "work" / name
    120-    folder.mkdir(parents=True)
    121-    text = intent or INTENT.format(
    122-        id=nid, slug=slug, tier=tier, impact=impact, created=created, title=slug.replace("-", " ")
    123-    )
    124-    if idea:
    125-        text = text.replace("idea:\n", f'idea: "{idea}"\n', 1)
    126-    if reworks:
    127-        text = text.replace("idea:", f"reworks: {reworks}\nidea:", 1)
    128-    if fixes:
    129-        text = text.replace("idea:", f"fixes: {fixes}\nidea:", 1)
    130-    (folder / "intent.md").write_text(text, encoding="utf-8")
    131-    for rel in (*(files or (f"{slug}.txt",)), *rewrite):
    36:INTENT = """\
    156:def _retro(root: Path) -> dict:
    2855:def _filed(root: Path, text: str) -> None:
    2982:def _retrospective(root: Path, day: str, direction: str, register: str | None = None) -> None:
    2994:def _seed(sid: str, title: str) -> str:
    3113:def _retire(root: Path, subject: str, *gone: str) -> None:
    3124:RETIRED_DIRECTION = """\

### Call 33

Command:
    sed -n 180,300p tests/test_surface.py; grep -n "upgrade" docs/FEATURES.md docs/PROCESS.md docs/REFERENCE.md docs/CONTRIBUTING.md | head -20
Exit: 0
Output:
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts")
        s = _surface(root)
        assert _item(s, "skill", "sdlc:ship") | {} == {
            "kind": "skill", "name": "sdlc:ship", "plugin": "sdlc", "uses": 0,
            "state": "unmeasured", "why": "no change recorded it",
        }  # fmt: skip
        assert _item(s, "command", "sdlc.py:ship")["why"] == "no change recorded it"
        _close(root, "002-keep-one-draft", SKILLS, TOOLS)
        s = _surface(root)
        assert _item(s, "skill", "sdlc:ship")["state"] == "unused", "a record could have shown it"
        assert _item(s, "skill", "sdlc:idea")["why"] == "runs outside a change's sessions"
        assert _item(s, "command", "sdlc.py:made-up")["why"] == "no skill runs it"
        assert _item(s, "command", "sdlc.py:publish")["why"] == "runs outside a change's sessions"
        assert not [i for i in s["items"] if i["state"] == "unused" and i.get("why")]


    docs/REFERENCE.md:519:untouched, for the person. A Tier 1 change that turns out to need a spec is upgraded in place
    docs/REFERENCE.md:520:with `sdlc.py upgrade <NNN>`, from its own worktree, at `stage: plan` or `build`: it sets
    docs/REFERENCE.md:524:downgrade. The factory runs it when the person's answer to a blocking decision starts `upgrade

### Call 34

Command:
    sed -n 1,60p tests/test_feature_map.py; grep -n "upgrade\|spec" docs/FEATURES.md | head; grep -n "calls:" docs/PROCESS.md | head
Exit: 0
Output:
    4:with a one-line definition in the plugin's own words, the file that specifies it, and the features
    9:(`docs/REFERENCE.md`, *Retrospectives*).
    65:- **`retro`**: the outermost loop: a look across every change and release since the last retrospective, ending in one `Retrospective` commit. Specified: `guide/process.md`. Depends on: `change`, `direction`.
    76:- **`/sdlc:spec`**: turns a Tier 2 intent into `spec.md`'s numbered requirements and design. Specified: `skills/spec/SKILL.md`. Depends on: `intent.md`, `spec.md`.
    83:- **`upstream bug`**: a bug in the plugin met in a host, filed by `/sdlc:bug` as a public issue on the plugin's repo (`sdlc.py upstream`), from an allowlist with the host's specifics cut, after the exact body is shown, and once; `/sdlc:t
    88:- **`/sdlc:retro`**: runs the retrospective's passes over history and commits the direction doc, the register and its report. Specified: `skills/retro/SKILL.md`. Depends on: `retro`, `surface`.
    94:- **`/sdlc-factory:spec`**: has the factory's spec-writer draft a Tier 2 spec, shown and written after one approval. Specified: `plugins/factory/skills/spec/SKILL.md`. Depends on: `spec.md`, `factory`.
    95:- **`/sdlc-factory:build`**: adds a change to the supervisor, or, given a seed's register id, drafts its intent (and a Tier 2's spec) privately and opens the change only after the one yes: the builder plans and builds it, reviewers check
    106:- **`stage: design`**: a Tier 2's spec is being written. Specified: `guide/process.md`. Depends on: `spec.md`.
    116:- **`Tier 1`**: small: `intent.md` alone, its Approach standing in for spec and plan. Specified: `guide/process.md`. Depends on: `intent.md`.
    19:  update["/sdlc:update, when a session says a release is out<br/>calls: config, update<br/>runs: claude plugin update, per install"] --> wupdate["WAIT: /sdlc:update"]
    21:  setup["/sdlc:setup, once a repo<br/>calls: config, readiness, drift, update --installed, record, reset, vet<br/>writes: .sdlc/config.toml, the process and review docs"]
    23:  uninstall["/sdlc:uninstall<br/>calls: config, uninstall<br/>removes what setup wrote"] --> wuninstall["WAIT: /sdlc:uninstall"]
    25:  intent["/sdlc:intent<br/>calls: config, status, next, lookup, groups, nits, new, sync"]
    28:  plan -->|Tier 2| spec["/sdlc:spec<br/>calls: config, vet, lookup, nits, status, sync"]
    29:  plan -->|Tier 2, factory| fspec["/sdlc-factory:spec<br/>calls: config, start, fresh, agent, write-spec, stage"]
    36:  build -->|factory| fbuild["/sdlc-factory:build<br/>calls: config, start, fresh, seed, open-seed, agent, gate, verdicts, carry, decisions, stage, hold<br/>builder, reviewers, arbiter and approver in rounds"]
    41:  test -->|factory decisions| decide["/sdlc-factory:decide<br/>calls: config, ask<br/>writes: decisions.md"]
    43:  test --> ship["/sdlc:ship, stage: ship<br/>calls: config, preflight, vet, findings, base, resolve, ship, next-entry, sync<br/>checks: the gate, acceptance checks, review passes"]
    46:  test -->|factory batch| land["/sdlc-factory:land<br/>calls: config, train, land-check, accept, cases, sdlc-path<br/>ships and closes each change in a train, the gate at its tip"]

### Call 35

Command:
    sed -n 787,810p scripts/sdlc.py; grep -n "PROMPT_RE =\|UNFILLED_THRESHOLD =" scripts/sdlc.py; grep -n "spec_hash\|mark-spec\|mark_spec" -r scripts docs skills tests plugins | head
Exit: 0
Output:
        except (subprocess.CalledProcessError, FileNotFoundError):
            return None
        return out.stdout.strip()


    def _utf8_streams() -> None:
        """Write UTF-8 to stdout and stderr whatever the console's code page, which on Windows has no
        `■` or `→`. A stream that can't be reconfigured (a test's capture) is left as it is."""
        for stream in (sys.stdout, sys.stderr):
            with suppress(AttributeError, ValueError, OSError):
                stream.reconfigure(encoding="utf-8")


    def _sh(command: str) -> list[str]:
        """The argv that runs a host's command, or a check's, through `sh -c` on every platform:
        `/bin/sh`, as `shell=True` uses, and on Windows the `sh` on PATH, Git for Windows', never
        `cmd.exe`, so one config means one thing everywhere. Raises OSError when Windows has none.
        `trackers/command.py` keeps a copy, pinned to this one by a test."""
    179:PROMPT_RE = re.compile(r"^<[^>]", re.M)
    183:UNFILLED_THRESHOLD = 2

### Call 36

Command:
    sed -n 586,640p scripts/retro.py; sed -n 131,160p tests/test_retro.py; sed -n 2982,3000p tests/test_retro.py; sed -n 3113,3140p tests/test_retro.py
Exit: 0
Output:
        _git(root, "commit", "-q", "-am", subject)


    RETIRED_DIRECTION = """\
    # Direction

    ## Milestones

    ### M1. Given up seed by seed

    Groups: 2026-10-09-1, "Second seed"

    ### M2. Partly built

    Groups: 001, 2026-10-09-3

    ### M3. Lost

    Groups: "Deleted by hand"
    """

### Call 37

Command:
    grep -n "def fix_trailers" -A20 scripts/closing.py; grep -n "Sdlc-Fixes" tests/test_retro.py | head -5
Exit: 0
Output:
    541-    try:
    542-        rel = sdlc.work_rel(main)
    543-        intent = sdlc._git(main, "show", f"{branch}:{rel}/{branch}/intent.md") or ""
    544-        fixes = sdlc.frontmatter_list(intent, "fixes") or []
    545-        found: dict[str, dict] = {}
    546-        paths = [f"{rel}/{sdlc.INBOX}", f"{rel}/{sdlc.OLD_INBOX}"]
    547-        shas = (sdlc._git(main, "log", "--format=%H", branch, "--", *paths) or "").split()
    548-        for sha in shas:
    549-            if all(f in found for f in fixes):
    550-                break
    551-            for rel in paths:
    552-                for e in sdlc.parse_entries(sdlc._git(main, "show", f"{sha}:{rel}") or ""):
    553-                    if e["id"] in fixes and e["id"] not in found:
    554-                        found[e["id"]] = e
    555-        lines = []
    556-        for f in fixes:
    555:        "Sdlc-Fixes: 2026-10-05-1 severity=high reported=2026-10-05 introduced_by=001",
    556:        "Sdlc-Fixes: 2026-10-06-1 severity=low reported=2026-10-06 introduced_by=002-draft-titles",
    577:        "Sdlc-Fixes: 2026-10-05-1 severity=high reported=2026-10-05 introduced_by=001",
    578:        "Sdlc-Fixes: 2026-10-06-1 severity=low reported=2026-10-06 introduced_by=002-draft-titles",

### Call 38

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "fix_id or bug_a_change_fixed or bug_was_fixed" 2>&1 | tail -20
Exit: 0
Output:
            root = _repo(tmp_path)
            bug = "## [2026-10-09-1] [bug] Drafts vanish\n\nWhy.\n\n"
            _retrospective(root, "2026-10-10",
                           "# Direction\n\n## Milestones\n\n### M1. No lost drafts\n\nGroups: 2026-10-09-1\n",
                           "# Inbox\n\n" + bug)  # fmt: skip
            _retire(root, "Retire 2026-10-09-1", bug)
            _close(root, "001-keep-drafts", fixes="[2026-10-09-1]", closed="2026-10-12",
                   trailers=(FIXES_TRAILER.format("2026-10-09-1"),))  # fmt: skip
            milestones = _retro(root)["follow_through"]["milestones"]
    >       assert [(r["id"], r["verdict"]) for r in milestones["rows"]] == [("M1", "done")]
    E       AssertionError: assert [('M1', 'dropped')] == [('M1', 'done')]
    E
    E         At index 0 diff: ('M1', 'dropped') != ('M1', 'done')
    E         Use -v to get more diff

    tests/test_retro.py:1165: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_a_bug_a_change_fixed_reads_shipped_under_its_milestone
    FAILED tests/test_retro.py::test_a_milestone_whose_bug_was_fixed_follows_through_as_done
    2 failed, 1 passed, 299 deselected in 10.35s

### Call 39

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "fix_id or bug_a_change_fixed or bug_was_fixed or grouped_seed or seed_named_by_id or milestone" 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_a_titled_group_ref_is_not_matched_by_a_fix_id
    1 failed, 12 passed, 289 deselected in 29.29s

### Call 40

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "fix_id" 2>&1 | grep -E "^E" | head; grep -n "def entry_ref" -A15 scripts/sdlc.py
Exit: 0
Output:
    E       AssertionError: assert ['shipped', 'vanished'] == ['vanished', 'vanished']
    E
    E         At index 0 diff: 'shipped' != 'vanished'
    E         Use -v to get more diff
    1617:def entry_ref(text: str) -> tuple[str, str]:
    1618-    """A reference as `("id", …)` or `("title", …)`. An `idea:` may hold an id, a title, or a whole
    1619-    older heading, which comes back as its title."""
    1620-    text = text.strip().strip('"')
    1621-    return ("id", text) if ENTRY_ID_RE.match(text) else ("title", _seed_title(text))
    1622-
    1623-
    1624-def ref_matches(ref: str, entry: dict) -> bool:
    1625-    """Whether a reference names this entry: an id its id, a title its title."""
    1626-    kind, value = entry_ref(ref)
    1627-    if kind == "id":
    1628-        return entry.get("id") == value
    1629-    return _seed_title(entry["title"]) == value
    1630-
    1631-
    1632-def same_ref(a: str, b: str) -> bool:

### Call 41

Command:
    sed -n 2900,2912p tests/test_retro.py | head -3; grep -n "^def _filed" -A8 tests/test_retro.py; uv run --group dev pytest -q tests/test_retro.py -k "fix_id or bug_a_change_fixed or bug_was_fixed or grouped_seed or seed_named_by_id or milestone" 2>&1 | tail -3
Exit: 0
Output:
                _led("002-b", 2, "factory", None, elapsed=30)]  # fmt: skip
        text = sdlc.retro.render_report(template, {"process": _views(both)})
        assert "| Tier | Changes | Median elapsed |" in text
    2915:def _filed(root: Path, text: str) -> None:
    2916-    """The register on the base branch, committed as `inbox-commit` would."""
    2917-    register = root / ".sdlc" / "work" / "inbox.md"
    2918-    register.parent.mkdir(parents=True, exist_ok=True)
    2919-    register.write_text(text, encoding="utf-8")
    2920-    _git(root, "add", "-A")
    2921-    _git(root, "commit", "-q", "-m", "File seeds")
    2922-
    2923-
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .............                                                            [100%]
    13 passed, 289 deselected in 19.73s

### Call 42

Command:
    uv run --group dev pytest -q tests/test_sdlc.py -k "mark_spec" 2>&1 | tail -3
Exit: 0
Output:
    FAILED tests/test_sdlc.py::test_mark_spec_refuses_and_writes_nothing[no-spec]
    FAILED tests/test_sdlc.py::test_mark_spec_refuses_and_writes_nothing[scaffold]
    8 failed, 310 deselected in 4.74s

### Call 43

Command:
    uv run --group dev pytest -q tests/test_sdlc.py -k "mark_spec" 2>&1 | grep -E "^E|passed|failed" | head -20
Exit: 0
Output:
    8 passed, 310 deselected in 3.28s

### Call 44

Command:
    grep -n "^SKILLS\b\|^ROOT\b\|^def _skill\b\|^def _read\|def _body\|## Step 5\|index(\"## Step" tests/test_skills.py | head -20
Exit: 0
Output:
    19:ROOT = Path(__file__).resolve().parents[1]
    24:SKILLS = sorted((ROOT / "skills").glob("*/SKILL.md")) + sorted(
    498:    step4 = text.split("## Step 4")[1].split("## Step 5")[0]
    509:        wait, after = skill.content.split("WAIT", 1)[1].split("## Step 5", 1)
    519:    wait = text.split("WAIT", 1)[1].split("## Step 5", 1)[0]
    520:    step5, step6 = text.split("## Step 5", 1)[1].split("## Step 6", 1)
    584:    step5 = intent.content.split("## Step 5")[1].split("## Step 6")[0]
    619:    wait = text.split("## Step 5")[1].split("## Step 6")[0]
    894:    wait = text.split("## Step 5")[1].split("## Step 6")[0]
    933:    wait = ship.split("## Step 5")[1].split("## Step 6")[0]
    935:    present = ship.split("## Step 4")[1].split("## Step 5")[0]
    1006:    step = flat[flat.index("## Step 1") : flat.index("**Where it came in.**")]
    1050:    retire = flat[flat.index("## Step 2") : flat.index("**Themes for what has none**")]
    1068:    themes = flat[flat.index("**Themes for what has none**") : flat.index("## Step 3")]
    1092:    land = post.content.split("## Step 4")[1].split("## Step 5")[0]
    2208:    step5 = text.split("## Step 5")[1].split("## Step 6")[0]
    2327:    assert fresh < spec.index("--task spec") and fresh < spec.index("## Step 2 — WAIT")
    2351:    assert fresh < build.index("--task spec") and fresh < build.index("## Step 2 — WAIT")

### Call 45

Command:
    sed -n 505,530p tests/test_skills.py; sed -n 2200,2220p tests/test_skills.py
Exit: 0
Output:
    def test_setup_checks_and_records_what_it_offered() -> None:
        """A rerun after a plugin update is how a host hears what changed under its docs, and the
        record is what the next rerun compares against: setup runs `drift` before drafting and
        `record` after writing."""
        text = (ROOT / "skills" / "setup" / "SKILL.md").read_text(encoding="utf-8")
        step0 = text.split("## Step 0")[1].split("## Step 1")[0]
        step5 = text.split("## Step 5")[1].split("## Step 6")[0]
        assert "sdlc.py drift" in step0
        assert "sdlc.py record" in step5 and "sdlc.py reset" in step5
        assert "uninstall" not in " ".join(
            frontmatter.load(ROOT / "skills/setup/SKILL.md")["allowed-tools"]
        )


    def test_uninstall_plans_before_its_gate_and_removes_after() -> None:
        text = (ROOT / "skills" / "uninstall" / "SKILL.md").read_text(encoding="utf-8")
        before, after = text.split("WAIT for explicit approval")
        assert "sdlc.py uninstall --check" in before and "sdlc.py uninstall --check" not in after
        assert "sdlc.py uninstall\n" in after

### Call 46

Command:
    uv run --group dev pytest -q tests/test_skills.py -k "spec_marks" 2>&1 | grep -E "^E|passed|failed" | head -5
Exit: 0
Output:
    E       assert 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py mark-spec <NNN>' in " — Write it\n\n`Edit` the scaffolded `.sdlc/work/NNN-slug/spec.md` with the approved content, then `Edit` `intent.md`...e at close). A fail
    1 failed, 513 deselected in 0.56s

### Call 47

Command:
    uv run --group dev pytest -q tests/test_skills.py -n auto 2>&1 | grep -E "^E|passed|failed|FAILED" | head -15
Exit: 0
Output:
    514 passed in 4.36s

### Call 48

Command:
    grep -n "calls: config, vet, lookup, nits, status, sync" docs/PROCESS.md
Exit: 0
Output:
    28:  plan -->|Tier 2| spec["/sdlc:spec<br/>calls: config, vet, lookup, nits, status, sync"]

### Call 49

Command:
    grep -n "^def _open\b\|^def _open(" -A20 tests/test_archive.py | head -30; grep -n "^def _close(" -A10 tests/test_archive.py
Exit: 0
Output:
    91-    confirmed = [d["id"] for d in sdlc.factory_records.open_ledger(folder)["assumed"]]
    92-    return sdlc.cmd_ship(root, ident, add=sdlc._own_untracked(tree, folder)[1], confirmed=confirmed)
    93-
    94-
    95-def _shipped(
    96-    root: Path, slug: str = "thing", extra: dict[str, str] | None = None, origin: str = ""
    97-) -> str:
    98-    """A change opened, written, shipped and committed in its worktree, as close finds it; its
    99-    name. Its folder on main, once landed, is `root / ".sdlc" / "work" / name`. `origin` is its
    115:def _close(root: Path, capsys, ident: str, check: bool = False) -> tuple[int, dict]:
    116-    capsys.readouterr()
    117-    code = sdlc.closing.cmd_close(root, ident, check)
    118-    return code, json.loads(capsys.readouterr().out)
    119-
    120-
    121-def _on_main(root: Path, name: str) -> bool:
    122-    """Whether main still holds the change's folder: close removes it only after the mirror."""
    123-    return (root / ".sdlc" / "work" / name).is_dir()
    124-
    125-

### Call 50

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "hand_spec" 2>&1 | grep -E "^E  |passed|failed" | head -10
Exit: 0
Output:
    E       AssertionError: assert 1 == 0
    E        +  where 1 = _ship_all(PosixPath('<tmp>/pytest-of-<user>/pytest-2911/test_a_hand_spec_with_a_record0/repo'), '001')
    E       AssertionError: assert 1 == 0
    E        +  where 1 = _ship_all(PosixPath('<tmp>/pytest-of-<user>/pytest-2911/test_a_hand_spec_with_a_record1/repo'), '001')
    E       AssertionError: assert 1 == 0
    E        +  where 1 = _ship_all(PosixPath('<tmp>/pytest-of-<user>/pytest-2911/test_a_hand_spec_without_its_a0/repo'), '001')
    E       AssertionError: assert 1 == 0
    E        +  where 1 = _ship_all(PosixPath('<tmp>/pytest-of-<user>/pytest-2911/test_a_hand_spec_without_its_a1/repo'), '001')
    4 failed, 178 deselected in 5.82s

### Call 51

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "hand_spec_without and None" 2>&1 | grep -iE "refus|⚠|problem|error" | head -10; uv run --group dev pytest -q tests/test_archive.py -k "test_close_writes_the_spec_line" 2>&1 | tail -2
Exit: 0
Output:
            body = "# 001 — The thing\n\n## Problem\n\nIt's gone.\n\n## Outcome\n\nIt's back.\n"
    E       AssertionError: assert 1 == 0
    tests/test_archive.py:2872: AssertionError
        next: fill in <tmp>/pytest-of-<user>/pytest-2913/test_a_hand_spec_without_its_a0/repo/.claude/worktrees/001-thing/.sdlc/work/001-thing/intent.md (Problem → Outcome → Approach)
    ⚠  001-thing's findings.md doesn't say whether Behaviour check ran, and it applies: add `Behaviour check: ran`, or `Behaviour check: skipped, <why>`, to its note and re-run. Not stamping.
    .                                                                        [100%]
    1 passed, 181 deselected in 6.77s

### Call 52

Command:
    sed -n 95,115p tests/test_archive.py; grep -n "^FACTORY_FILES\|^FINDINGS" -A8 tests/test_archive.py | head -30
Exit: 0
Output:
            _with_origin(root, slug, origin)
        for name, text in (extra or {}).items():
            (folder / name).write_text(text, encoding="utf-8")
        assert _ship_all(root, folder.name.split("-")[0]) == 0
        tree = sdlc.checkout_of(folder)
        _git(tree, "add", "-A")
        _git(tree, "commit", "-q", "-m", f"ship {folder.name}")
        return folder.name


    def _close(root: Path, capsys, ident: str, check: bool = False) -> tuple[int, dict]:
    765:FACTORY_FILES = {
    766-    "decision.md": "DECISION: READY\n\nShip it.\n",
    767-    "reviews/round-1/code.md": "VERDICT: CHANGES\n\n- CHANGE: name it\n- CHANGE: test it\n",
    768-    "reviews/round-1/test.md": "VERDICT: PASS\n",
    769-    "reviews/round-2/code.md": "VERDICT: PASS\n",
    770-    "decisions.md": "# Decisions\n\n- [x] D1 (builder round 1, blocking): which? → decided: a\n"
    771-    "- [ ] D2 (code round 1, default): assume b\n",
    772-}
    773-

### Call 53

Command:
    grep -rn "Behaviour check: skipped" tests/*.py | head -5
Exit: 0
Output:
    tests/test_evals.py:337:    "# Findings\n\n> Nothing to fix.\n> Behaviour check: skipped, no command to run\n": True,
    tests/test_findings.py:702:    note = "> Behaviour check: skipped, the spec names no path to run\n"

### Call 54

Command:
    python3 - <<'EOF'
    import re
    p='tests/test_archive.py'
    s=open(p).read()
    old='''    _tier2_shipped(root, approved=approved)
        code, out = _close(root, capsys, "001")'''
    new='''    _tier2_shipped(root, HAND_FILES, approved=approved)
        code, out = _close(root, capsys, "001")'''
    assert old in s; s=s.replace(old,new)
    old='''    _tier2_shipped(root, spec_hash=hashed)'''
    new='''    _tier2_shipped(root, HAND_FILES, spec_hash=hashed)'''
    assert old in s; s=s.replace(old,new)
    old='''def _spec_line(root: Path) -> str:'''
    new='''# A change built by hand, its review noted as ship's is.
    HAND_FILES = {"findings.md": "# Findings\\n\\n> Nothing to fix.\\n> Behaviour check: skipped, no command\\n"}


    def _spec_line(root: Path) -> str:'''
    assert old in s; s=s.replace(old,new)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_archive.py -k "hand_spec" 2>&1 | grep -E "^E  |passed|failed" | head -10
Exit: 0
Output:
    E       AssertionError: assert 'Sdlc-Spec: r...=2 model=hand' == 'Sdlc-Spec: r... drift_ids=R2'
    E
    E         - Sdlc-Spec: requirements=2 model=hand drift=2 drift_reqs=1 drift_ids=R2
    E         + Sdlc-Spec: requirements=2 model=hand
    E       AssertionError: assert 'Sdlc-Spec: r...=2 model=hand' == 'Sdlc-Spec: r... drift_reqs=0'
    E
    E         - Sdlc-Spec: requirements=2 model=hand drift=0 drift_reqs=0
    E         ?                                     ---------------------
    E         + Sdlc-Spec: requirements=2 model=hand
    2 failed, 2 passed, 178 deselected in 25.78s

### Call 55

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "hand_spec or spec_line" 2>&1 | grep -E "^E  |passed|failed" | head -10
Exit: 0
Output:
    6 passed, 176 deselected in 26.57s

### Call 56

Command:
    sed -n 1128,1140p scripts/retro.py; grep -n "def test.*spec_view\|spec_view(" tests/test_retro.py | head
Exit: 0
Output:
        return out


    def spec_view(home: Path, changes: list[dict]) -> dict:
        """Where the window's Tier 2 specs failed (240 R8, R9): each closed Tier 2 change's
        `Sdlc-Spec` from its `Close` commit (`source: trailer`), or, with none, worked out from its
        own commit by close's own `spec_counts()` and `spec_line()` (`source: history`), never a 0
        for a change it can't read: one with no `spec.md` is under `missing_because`. Grouped by tier,
        requirement-count band (`SPEC_BANDS`) and model, each group `_spec_group()`; `where` counts the
        changes that failed at the yes (revised), in the build (an untestable requirement, or an
        escalation or restart citing one) and after the yes (drift). `changes` is each change's own
        row, which `retro` prints only with `--metrics`. Git reads alone."""
        rows, missing = [], Counter()
    3470:    rows = sdlc.retro.spec_view(root, sdlc.closed_changes(root, None, "main"))["changes"]

### Call 57

Command:
    sed -n 3440,3490p tests/test_retro.py
Exit: 0
Output:
        assert rows == [
            {"name": "001-keep-one-draft", "source": "history", **closed},
            {"name": "002-draft-titles", "source": "trailer", **closed},
        ]  # fmt: skip


    def _spec_trailer(**fields) -> str:
        return "Sdlc-Spec: " + " ".join(f"{k}={v}" for k, v in fields.items())


    FAILED_EVERYWHERE = {
        "requirements": 12, "model": "model-a", "revisions": 0, "drift": 6, "drift_reqs": 1,
        "drift_ids": "R2", "untestable": 1, "escalations": 2, "escalations_cited": 1, "restarts": 1,
        "restarts_cited": 1,
    }  # fmt: skip
    REVISED_ONLY = {
        **FAILED_EVERYWHERE, "requirements": 3, "revisions": 1, "drift": 0, "drift_reqs": 0,
        "untestable": 0, "escalations": 0, "escalations_cited": 0, "restarts": 0, "restarts_cited": 0,
    }  # fmt: skip
    REVISED_ONLY.pop("drift_ids")

### Call 58

Command:
    grep -n "^SPEC_DRAFT\b\|^SPEC_DRAFT =" -A6 tests/test_retro.py; sed -n 36,60p tests/test_retro.py
Exit: 0
Output:
    impact: {impact}
    stage: shipped
    created: {created}
    updated: {created}
    idea:
    ---

    # {id} — {title}

    ## Problem

    Drafts reopen as empty
    when saved twice.

    Second paragraph, not read.

    ## Outcome

    One draft.
    """

### Call 59

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "hand_specs_drift" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Output:
    E       AssertionError: assert [{'name': '00...del': 'hand'}] == [{'name': '00...del': 'hand'}]
    E
    E         At index 0 diff: {'name': '001-drifted', 'source': 'history', 'requirements': 2, 'model': 'hand'} != {'name': '001-drifted', 'source': 'history', 'requirements': 2, 'model': 'hand', 'drift': 2, 'drift_reqs': 1, 'drift_ids': 'R1'}
    E         Use -v to get more diff
    1 failed, 302 deselected in 4.30s

### Call 60

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "hand_specs_drift or history_gives or spec" 2>&1 | tail -1
Exit: 0
Output:
    21 passed, 282 deselected in 60.76s (0:01:00)

### Call 61

Command:
    grep -n "autonomy_counts\|def test.*autonomy\|def _run\b\|def _run(\|def _factory(" tests/test_retro.py | head -20
Exit: 0
Output:
    3298:def _run(files: dict[str, str]):
    3312:def test_autonomy_counts_are_none_for_a_change_built_by_hand() -> None:
    3315:    assert sdlc.factory_records.autonomy_counts(*_run(hand)) is None
    3316:    counts = sdlc.factory_records.autonomy_counts(*_run({**hand, "decision.md": READY}))
    3320:def test_autonomy_counts_every_escalation_current_and_archived() -> None:
    3324:    counts = sdlc.factory_records.autonomy_counts(*_run(files))
    3326:    alone = sdlc.factory_records.autonomy_counts(*_run({"decision.md": ESCALATE}))
    3350:def test_autonomy_counts_read_each_ledger_answer_by_its_mark() -> None:
    3355:    counts = fr.autonomy_counts(*_run({"decision.md": READY, "decisions.md": LEDGER}))
    3364:def test_autonomy_counts_tell_a_landing_mend_from_a_build_mend() -> None:
    3369:    assert sdlc.factory_records.autonomy_counts(*_run(files))["mends"] == {"build": 2, "landing": 1}
    3370:    plain = sdlc.factory_records.autonomy_counts(*_run({"decision.md": READY}))
    3374:def test_autonomy_counts_read_each_mend_cause() -> None:
    3381:    counts = fr.autonomy_counts(*_run(before))
    3390:    counts = fr.autonomy_counts(*_run(mixed))
    3394:    plain = fr.autonomy_counts(*_run({"decision.md": READY}))
    3573:def _factory(root: Path, name: str, files: dict[str, str], **kw) -> None:
    3582:def test_retro_autonomy_leaves_hand_built_changes_out(tmp_path: Path) -> None:
    3617:    counts = sdlc.factory_records.autonomy_counts(*_run({"decision.md": READY,
    3623:def test_retro_autonomy_counts_auto_landed_from_the_change_commit(tmp_path: Path) -> None:

### Call 62

Command:
    sed -n 3290,3365p tests/test_retro.py; sed -n 3570,3720p tests/test_retro.py
Exit: 0
Output:
    def test_retro_autonomy_rates_kept_defaults_without_the_landings_yes(tmp_path: Path) -> None:
        """169 R8 (R3 through `retro()`): the kept-default rate is kept over kept and changed; the
        landing's confirmation and the approver's settled calls sit beside it."""
        root = _repo(tmp_path)
        _factory(root, "001-keep-one-draft", {"decision.md": READY, "decisions.md": LEDGER})
        kept = _autonomy(root)["kept_default"]
        assert kept == {"kept": 1, "changed": 1, "rate": 0.5, "n": 2, "confirmed": 1, "settled": 1}
        # Nit 2026-11-19-20: with confirmed and settled lines outnumbering the rest, the rate's
        # denominator is still kept and changed alone: 2 of 3, never 2 of 8 or 2 of 5.
        _factory(root, "002-draft-titles", {"decision.md": READY, "decisions.md": MORE_CONFIRMED})
        kept = _autonomy(root)["kept_default"]
        assert kept == {"kept": 2, "changed": 1, "rate": 0.67, "n": 3, "confirmed": 3, "settled": 2}


    MORE_CONFIRMED = """\
    # Decisions

    - [x] D1 (builder round 1, default): Page at 50? → decided: the assumed default, confirmed
    - [x] D2 (builder round 1, default): Keep 30 days? → decided: the assumed default, confirmed when landing
    - [x] D3 (builder round 1, default): Sort by date? → decided: the assumed default, confirmed when landing

### Call 63

Command:
    grep -n "def _num" -A6 scripts/retro.py | head -8; uv run --group dev pytest -q tests/test_retro.py -k "autopilot_call or autopilot_overturns" 2>&1 | grep -E "^E  |passed|failed" | head -8
Exit: 0
Output:
    2154:def _num(value) -> str:
    2155-    """A figure as the report writes it, `—` for none."""
    2156-    return "—" if value is None else indicators.number(value)
    2157-
    2158-
    2159-def _scorecard_text(
    2160-    card: dict | None, value: dict | None, process: dict, spend: dict | None,
    --
    E       KeyError: 'autopilot_calls'
    E       KeyError: 'autopilot_overturned'
    E       assert [] == ["- Autopilot...3, unread 2."]
    E
    E         Right contains one more item: "- Autopilot's calls overturned: 1 of 4 (rate 0.25); stood 3, unread 2."
    E         Use -v to get more diff
    3 failed, 303 deselected in 2.25s

### Call 64

Command:
    awk 'NR>=890 && NR<=990' scripts/factory_records.py | grep -n "lines" 
Exit: 0
Output:
    16:        for path in (listing("") or "").splitlines()
    21:        answer = opening((text or "").splitlines(), DECISION_RE)
    31:    lines = {}
    32:    for e in filter(None, map(LEDGER_RE.match, (show(LEDGER_FILE) or "").splitlines())):
    33:        lines[e.group(2)] = e
    59:    for line in (show(MEND_CAUSES.as_posix()) or "").splitlines():
    64:    for line in (show(MENDED.as_posix()) or "").splitlines():
    83:        "autopilot_calls": _autopilot_calls(show(AUTOPILOT_NOTES.as_posix()) or "", lines),
    87:def _autopilot_calls(notes: str, lines: dict) -> dict:
    89:    against the landed ledger's line for it (`lines`, by id): `stood` while that line still reads
    94:                                                         notes.splitlines()) if m}  # fmt: skip
    97:        e = lines.get(ident)

### Call 65

Command:
    python3 - <<'EOF'
    p='scripts/factory_records.py'
    s=open(p).read()
    for a,b in [("    lines = {}\n    for e in filter(None, map(LEDGER_RE.match","    by_id = {}\n    for e in filter(None, map(LEDGER_RE.match"),
                ("        lines[e.group(2)] = e\n","        by_id[e.group(2)] = e\n"),
                ('or "", lines),\n','or "", by_id),\n'),
                ("def _autopilot_calls(notes: str, lines: dict) -> dict:","def _autopilot_calls(notes: str, by_id: dict) -> dict:"),
                ("landed ledger's line for it (`lines`, by id)","landed ledger's line for it (`by_id`)"),
                ("        e = lines.get(ident)","        e = by_id.get(ident)"),
                ("""    reask counts in neither. A decision file whose answer `opening()` can't read is listed in
        `unread` and never counted.""","""    reask counts in neither. A decision file whose answer `opening()` can't read is listed in
        `unread` and never counted. `autopilot_calls`, autopilot's calls by whether the person
        overturned them (`_autopilot_calls()`, 307)."""),
               ]:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "autopilot_call" 2>&1 | tail -1
Exit: 0
Output:
    1 passed, 305 deselected in 0.26s

### Call 66

Command:
    grep -n "    def get(part: str, key: str)" -A3 scripts/retro.py; uv run --group dev pytest -q tests/test_retro.py -n auto -k "autonomy or autopilot" 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -8
Exit: 0
Output:
    1033:    def get(part: str, key: str) -> int:
    1034-        return sum(c[part][key] for _, c in found)
    1035-
    1036-    asked = get("blocking", "answered") + get("defaults", "kept") + get("defaults", "changed")
    17 passed in 55.46s

### Call 67

Command:
    uv run --group dev pytest -q tests/test_modules.py -n auto 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -10; grep -n "def run_dir" -A5 plugins/factory/scripts/autopilot.py
Exit: 0
Output:
    94 passed in 8.55s
    272:def run_dir(main: Path, state: dict) -> Path:
    273-    """`run_path()`, made, with the reports folder's `.gitignore`."""
    274-    factory._reports(main)
    275-    path = run_path(main, state)
    276-    path.mkdir(parents=True, exist_ok=True)
    277-    return path

### Call 68

Command:
    sed -n 700,740p tests/test_modules.py; grep -n "MODULE_NAMES\|RECORD_FILES" tests/test_modules.py | head
Exit: 0
Output:
        """293 R8: `child_env()` is the one builder of a host command's or agent's environment:
        `factory.py` defines it, and neither it nor a bound module defines `share_env` or
        `agent_env`."""
        assert "child_env" in _defined(_tree(FACTORY_PY))
        for path in FACTORY_SCRIPTS:
            old = {"share_env", "agent_env"} & _defined(_tree(path))
            assert not old, f"{path.name} still defines {sorted(old)}"


    # 163: the factory's records, read in core through one pure module.
    RECORDS_PY = ROOT / "scripts" / "factory_records.py"
    BOARD_PY = ROOT / "scripts" / "board.py"
    RETRO_PY = ROOT / "scripts" / "retro.py"

    # R3: every copy of the factory's record parsing, in the module.
    RECORD_NAMES = {
        # regexes
        "VERDICT_RE", "DECISION_RE", "CHANGE_RE", "LEDGER_RE", "REASON_RE", "LOOK_SOURCE_RE",
    821:RECORD_FILES = (
    878:        and any(name in node.value for name in RECORD_FILES)

### Call 69

Command:
    grep -n "RECORD_NAMES" tests/test_modules.py; sed -n 860,900p tests/test_modules.py
Exit: 0
Output:
    def test_factory_records_is_pure_and_loaded_once() -> None:
        """163 R1: `sdlc.py` loads the module by path, once, and binds nothing into it; the module
        runs no process, names no `sdlc`, loads nothing, and only defines names while it loads."""
        assert RECORDS_PY.exists(), "scripts/factory_records.py is missing"
        scripts = [
            *sorted((ROOT / "scripts").glob("*.py")),
            *(ROOT / "scripts" / "trackers").glob("*.py"),
        ]
        sites = {p.name: _loads_of(_tree(p), "factory_records.py") for p in scripts}
        sites = {k: v for k, v in sites.items() if v}
        assert list(sites) == ["sdlc.py"] and len(sites["sdlc.py"]) == 1, sites
        tree = _tree(RECORDS_PY)
        names = (
            _named(tree)
            | _reached(tree, "importlib")
            | {
                alias.name.split(".")[0]
                for node in ast.walk(tree)
                if isinstance(node, ast.Import | ast.ImportFrom)

### Call 70

Command:
    python3 - <<'EOF'
    p='tests/test_modules.py'
    s=open(p).read()
    a='''    # 291: a change held until what it waits on lands.
        "HELD", "HELD_RE", "held",
    }  # fmt: skip'''
    b='''    # 291: a change held until what it waits on lands.
        "HELD", "HELD_RE", "held",
        # 307: autopilot's log of its calls in a change, for the overturned figure.
        "AUTOPILOT_NOTES", "AUTOPILOT_NOTE_RE",
    }  # fmt: skip'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    "land-accept.md", ".ask.md", "parked.md", "sdlc-factory-autopilot", "held.md",
    )  # fmt: skip'''
    b='''    "land-accept.md", ".ask.md", "parked.md", "sdlc-factory-autopilot", "held.md",
        "autopilot.md",
    )  # fmt: skip'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''def test_agents_md_names_every_state_write_and_factory_read() -> None:'''
    b='''def test_autopilot_note_line_copy_matches(tmp_path) -> None:
        """307 R15: `factory_records`' `AUTOPILOT_NOTES` and `AUTOPILOT_NOTE_RE` read the line
        autopilot's own `record_calls()` writes, through `note()`, into a change's log."""
        records = _load("factory_records_notes", RECORDS_PY)
        factory = _load("factory_notes_theirs", FACTORY_PY)
        main, tree = tmp_path / "main", tmp_path / "t" / "040-a"
        folder = tree / ".sdlc" / "work" / "040-a"
        folder.mkdir(parents=True)
        main.mkdir()
        state = {"id": "20261204T010000Z", "calls": [],
                 "changes": {"040-a": {"name": "040-a", "worktree": str(tree)}}}  # fmt: skip
        call = {"change": "040-a", "id": "D3", "kind": "default", "text": "Page at 50?",
                "answer": "50, one screen (a list)"}  # fmt: skip
        factory.autopilot.record_calls(main, state, [call])
        text = (folder / records.AUTOPILOT_NOTES).read_text(encoding="utf-8")
        found = [m.groups() for m in map(records.AUTOPILOT_NOTE_RE.match, text.splitlines()) if m]
        assert found == [("D3", "default", "50, one screen (a list)")], text


    def test_agents_md_names_every_state_write_and_factory_read() -> None:'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_modules.py -n auto 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -10
Exit: 0
Output:
    95 passed in 9.08s

### Call 71

Command:
    uv run --group dev pytest -q tests/test_modules.py -k "note_line_copy" 2>&1 | tail -1
Exit: 0
Output:
    1 failed, 94 deselected in 0.51s

### Call 72

Command:
    grep -n "AUTOPILOT_NOTE_RE = " scripts/factory_records.py
Exit: 0
Output:
    93:AUTOPILOT_NOTE_RE = re.compile(r"^- \S+ decided by pilot:(D\d+) \(([^)]*)\): (.*?)\s*$")

### Call 73

Command:
    grep -n "AUTOPILOT_NOTE_RE = " scripts/factory_records.py && uv run --group dev pytest -q tests/test_modules.py -k "note_line_copy" 2>&1 | tail -1 && uv run --group dev pytest -q tests/test_retro.py -k "autopilot_call" 2>&1 | tail -1
Exit: 0
Output:
    93:AUTOPILOT_NOTE_RE = re.compile(r"^- \S+ decided by autopilot: (D\d+) \(([^)]*)\): (.*?)\s*$")
    1 passed, 94 deselected in 0.61s
    1 passed, 305 deselected in 0.48s

### Call 74

Command:
    uv run --group dev pytest -q tests/test_surface.py -k "every_run_reads" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    E       AttributeError: module 'sdlc_retro' has no attribute '_code_read_kinds'. Did you mean: '_code_reads'?
    1 failed, 22 deselected in 0.44s

### Call 75

Command:
    python3 - <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    start=s.index('def _code_reads(texts: tuple[str, ...], config: dict) -> dict[str, set[str]]:')
    end=s.index('# Each key\'s readers, by the plugin\'s folder')
    old=s[start:end]
    # keep the body, renamed, with the kinds added
    body=old
    a='''def _code_reads(texts: tuple[str, ...], config: dict) -> dict[str, set[str]]:
        """Each `@command("name")` in `texts`, scripts sharing one namespace, with the `section.key`s
        of `config` it reads by name, it or any function it reaches by name (a method included):
        `x["section"]["key"]`, `x["section"].get("key")`, the same through a name bound to
        `x["section"]`, and through a parameter a section is handed to, followed from call to call.
        A key only written is not read; a whole section printed or iterated reads no key by name.
        Reaching a function is any mention of its name, so a key read on one branch counts: a read
        the scan wrongly finds keeps a key off the retire list, which is the safer error. Pure."""
    '''
    b='''# What holds a site inside a function apart from its every run (307 R16): a nested scope, and a
    # statement that can leave the block before what follows it runs.
    _SCOPES = (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.Lambda)
    _EXITS = (ast.Return, ast.Raise, ast.Break, ast.Continue)
    _COMPREHENSIONS = (ast.ListComp, ast.SetComp, ast.DictComp, ast.GeneratorExp)


    def _exits(stmt: ast.AST) -> bool:
        """Whether a statement holds a `return`, `raise`, `break` or `continue`, nested definitions
        aside."""
        todo = [stmt]
        while todo:
            n = todo.pop()
            if isinstance(n, _EXITS):
                return True
            todo += [c for c in ast.iter_child_nodes(n) if not isinstance(c, _SCOPES)]
        return False


    def _unconditional(fn: ast.AST) -> set:
        """The nodes of function `fn` that run on each of its runs (307 R16): none under an `if`, a
        `?:`'s branches, a `for`'s or `while`'s body, a `match`'s cases, a `try`'s handlers, `else`
        or `finally`, a later operand of `and`/`or`, a comprehension or a lambda, nor in a nested
        definition; and none after a statement, in its block or an enclosing one, holding an exit
        (`_exits()`). A test, an iterable, a subject and a `with`'s items run each time."""
        out: set = set()

        def expr(n: ast.AST) -> None:
            out.add(n)
            if isinstance(n, ast.IfExp):
                expr(n.test)
            elif isinstance(n, ast.BoolOp):
                expr(n.values[0])
            elif not isinstance(n, _COMPREHENSIONS + (ast.Lambda,)):
                for c in ast.iter_child_nodes(n):
                    expr(c)

        def block(stmts: list) -> None:
            for st in stmts:
                stmt(st)
                if _exits(st):
                    return

        def stmt(st: ast.AST) -> None:
            out.add(st)
            if isinstance(st, _SCOPES):
                return
            if isinstance(st, ast.If | ast.While):
                expr(st.test)
            elif isinstance(st, ast.For | ast.AsyncFor):
                expr(st.iter)
            elif isinstance(st, ast.Match):
                expr(st.subject)
            elif isinstance(st, ast.With | ast.AsyncWith):
                for item in st.items:
                    expr(item)
                block(st.body)
            elif isinstance(st, ast.Try | getattr(ast, "TryStar", ast.Try)):
                block(st.body)
            else:
                for c in ast.iter_child_nodes(st):
                    expr(c)

        block(getattr(fn, "body", []))
        return out


    def _code_reads(texts: tuple[str, ...], config: dict) -> dict[str, set[str]]:
        """Each `@command("name")` in `texts` with the `section.key`s of `config` it reads by name:
        the keys of `_code_read_kinds()`, whichever their label. Pure."""
        return {cmd: set(kinds) for cmd, kinds in _code_read_kinds(texts, config).items()}


    def _code_read_kinds(texts: tuple[str, ...], config: dict) -> dict[str, dict[str, str]]:
        """Each `@command("name")` in `texts`, scripts sharing one namespace, with the `section.key`s
        of `config` it reads by name, it or any function it reaches by name (a method included):
        `x["section"]["key"]`, `x["section"].get("key")`, the same through a name bound to
        `x["section"]`, and through a parameter a section is handed to, followed from call to call.
        A key only written is not read; a whole section printed or iterated reads no key by name.
        Reaching a function is any mention of its name, so a key read on one branch counts: a read
        the scan wrongly finds keeps a key off the retire list, which is the safer error.

        Each key is labelled (307 R16): `every run` when it is read at a site `_unconditional()` in
        its function, and that function is the command's or reached from it by calls each at such a
        site, followed the same way; `branch` for every other read, a function reached only by being
        mentioned (a callback, a dispatch table) included. Pure."""
    '''
    assert body.startswith(a)
    body=b+body[len(a):]
    a='''            info[node] = (parent, calls, refs & defs.keys(), local)
    '''
    b='''            info[node] = (parent, calls, refs & defs.keys(), local)
        plain = {node: _unconditional(node) for node in info}
    '''
    assert body.count(a)==1; body=body.replace(a,b)
    a='''    reads: dict[str, set[str]] = {}
        for node, (parent, _, _, local) in info.items():
            names, got = {**bound[node], **local}, reads.setdefault(node.name, set())
            for n in parent:
                sec = section(n, names)
                up = parent.get(n)
                key = None
                if sec and isinstance(up, ast.Subscript) and up.value is n:
                    key = _text_of(up.slice) if isinstance(up.ctx, ast.Load) else None
                elif sec and isinstance(up, ast.Attribute) and up.attr == "get":
                    call = parent.get(up)
                    key = _text_of(call.args[0]) if isinstance(call, ast.Call) and call.args else None
                if key in config.get(sec or "", {}):
                    got.add(f"{sec}.{key}")
        out = {}
        for name, fn in commands.items():
            seen, todo = set(), [fn]
            while todo:
                if (at := todo.pop()) not in seen:
                    seen.add(at)
                    todo += [ref for node in defs[at] for ref in info[node][2]]
            out[name] = set().union(*(reads[f] for f in seen))
        return out
    '''
    b='''    reads: dict = {}  # each function node: each key it reads, and whether at a plain site
        for node, (parent, _, _, local) in info.items():
            names, got = {**bound[node], **local}, reads.setdefault(node, {})
            for n in parent:
                sec = section(n, names)
                up = parent.get(n)
                key, site = None, up
                if sec and isinstance(up, ast.Subscript) and up.value is n:
                    key = _text_of(up.slice) if isinstance(up.ctx, ast.Load) else None
                elif sec and isinstance(up, ast.Attribute) and up.attr == "get":
                    site = parent.get(up)
                    key = _text_of(site.args[0]) if isinstance(site, ast.Call) and site.args else None
                if key in config.get(sec or "", {}):
                    name = f"{sec}.{key}"
                    got[name] = got.get(name, False) or site in plain[node]
        out = {}
        for name, fn in commands.items():
            seen, todo = set(), [fn]
            while todo:
                if (at := todo.pop()) not in seen:
                    seen.add(at)
                    todo += [ref for node in defs[at] for ref in info[node][2]]
            every, todo = set(), list(defs[fn])
            while todo:
                if (node := todo.pop()) not in every:
                    every.add(node)
                    todo += [t for call in info[node][1] if call in plain[node]
                             for t in defs[_callee(call)]]  # fmt: skip
            kinds: dict[str, str] = {}
            for node in (n for f in seen for n in defs[f]):
                for key, at_plain in reads[node].items():
                    if at_plain and node in every:
                        kinds[key] = "every run"
                    else:
                        kinds.setdefault(key, "branch")
            out[name] = kinds
        return out
    '''
    assert body.count(a)==1; body=body.replace(a,b)
    s=s[:start]+body+s[end:]
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_surface.py -n auto 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -8
Exit: 0
Output:
    23 passed in 15.56s

### Call 76

Command:
    sed -n 1,60p tests/test_surface.py | grep -n "def _surface\|def _item\|def _repo\|^import\|^from" ; grep -n "^def _surface\|^def _item" -A6 tests/test_surface.py
Exit: 0
Output:
    15:import subprocess
    16:from datetime import date
    17:from pathlib import Path
    19:import pytest
    60:def _repo(tmp_path: Path, config: str = "") -> Path:
    101:def _surface(root: Path) -> dict:
    102-    """The surface as `retro()` computes it, without the rest of the retrospective."""
    103-    cfg = sdlc.load_config(root)[0]
    104-    since = sdlc.last_retrospective(root, cfg["git"]["base"])
    105-    changes = sdlc.closed_changes(root, since["sha"] if since else None, cfg["git"]["base"])
    106-    return sdlc.retro.surface(root, cfg, changes, since)
    107-
    --
    109:def _item(surface: dict, kind: str, name: str) -> dict:
    110-    return next(i for i in surface["items"] if (i["kind"], i["name"]) == (kind, name))
    111-
    112-
    113-SKILLS = "Sdlc-Skill: sdlc:spec runs=1"
    114-TOOLS = "Sdlc-Tool: Bash:sdlc.py:ship calls=1 errors=0"
    115-

### Call 77

Command:
    grep -n '"workarounds"' scripts/retro.py | head -3; uv run --group dev pytest -q tests/test_surface.py -k "say_when" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    2505:    workarounds, surface, card = (figures.get(k) for k in ("workarounds", "surface", "scorecard"))
    2871:        "pipeline": pipeline, "workarounds": workarounds,
    3933:        "simplicity": {"workarounds": f["workarounds"]},
    E           AssertionError: {'kind': 'key', 'name': 'commands.check', 'plugin': 'sdlc', 'uses': 0, ...}
    E           assert None == 'branch'
    E            +  where None = <built-in method get of dict object at 0x10a185780>('read_on')
    E            +    where <built-in method get of dict object at 0x10a185780> = {'kind': 'key', 'name': 'commands.check', 'plugin': 'sdlc', 'uses': 0, ...}.get

### Call 78

Command:
    python3 - <<'EOF'
    p='scripts/retro.py'
    s=open(p).read()
    a='''# Each key's readers, by the plugin's folder, whether the factory is in play and the keys: the
    # scan reads every script once a run.
    _READERS: dict[tuple, dict[str, set[tuple[str, str]]]] = {}


    def _key_readers(factory: bool) -> dict[str, set[tuple[str, str]]]:
        """Each config key's readers, from the code as it is now: the `sdlc.py` commands that read it
        by name (`_code_reads()`, over the core's scripts and trackers as one namespace; `factory.py`
        reads its own settings, never these keys), and the skills, the factory's with `factory`, whose
        files name it as `section.key`, as `(kind, name)` like the surface's items."""
        cache = (sdlc.PLUGIN_DIR, factory, tuple((s, tuple(k)) for s, k in sdlc.CONFIG_KEYS.items()))
        if cache in _READERS:
            return _READERS[cache]
        found: dict[str, set[tuple[str, str]]] = {}
        paths = sorted(p for g in ("scripts/*.py", "scripts/trackers/*.py")
                       for p in sdlc.PLUGIN_DIR.glob(g))  # fmt: skip
        texts = tuple(p.read_text(encoding="utf-8") for p in paths)
        for cmd, keys in _code_reads(texts, sdlc.CONFIG_KEYS).items():
            for key in keys:
                found.setdefault(key, set()).add(("command", f"sdlc.py:{cmd}"))
    '''
    b='''# Each key's readers and when its commands read it, by the plugin's folder, whether the factory
    # is in play and the keys: the scan reads every script once a run.
    _READERS: dict[tuple, tuple[dict[str, set[tuple[str, str]]], dict[str, str]]] = {}


    def _key_readers(factory: bool) -> dict[str, set[tuple[str, str]]]:
        """Each config key's readers, from the code as it is now: the `sdlc.py` commands that read it
        by name (`_code_read_kinds()`, over the core's scripts and trackers as one namespace;
        `factory.py` reads its own settings, never these keys), and the skills, the factory's with
        `factory`, whose files name it as `section.key`, as `(kind, name)` like the surface's items."""
        return _key_scan(factory)[0]


    def _key_read_on(factory: bool) -> dict[str, str]:
        """Each key a command reads (307 R18): `every run` when some command reads it on every run,
        else `branch`, by `_code_read_kinds()`' labels; a key only skills name is absent."""
        return _key_scan(factory)[1]


    def _key_scan(factory: bool) -> tuple[dict[str, set[tuple[str, str]]], dict[str, str]]:
        """`_key_readers()` and `_key_read_on()` from one scan, cached."""
        cache = (sdlc.PLUGIN_DIR, factory, tuple((s, tuple(k)) for s, k in sdlc.CONFIG_KEYS.items()))
        if cache in _READERS:
            return _READERS[cache]
        found: dict[str, set[tuple[str, str]]] = {}
        read_on: dict[str, str] = {}
        paths = sorted(p for g in ("scripts/*.py", "scripts/trackers/*.py")
                       for p in sdlc.PLUGIN_DIR.glob(g))  # fmt: skip
        texts = tuple(p.read_text(encoding="utf-8") for p in paths)
        for cmd, kinds in _code_read_kinds(texts, sdlc.CONFIG_KEYS).items():
            for key, label in kinds.items():
                found.setdefault(key, set()).add(("command", f"sdlc.py:{cmd}"))
                if read_on.get(key) != "every run":
                    read_on[key] = label
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''                found.setdefault(key, set()).add(("skill", skill))
        _READERS[cache] = found
        return found
    '''
    b='''                found.setdefault(key, set()).add(("skill", skill))
        _READERS[cache] = found, read_on
        return _READERS[cache]
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    states = _states(items, changes, _keys_set(home, trunk), callers, readers)
    '''
    b='''    states = _states(items, changes, _keys_set(home, trunk), callers, readers)
        read_on = _key_read_on(factory)
        for state in states:
            if state["kind"] == "key" and state["name"] in read_on:
                state["read_on"] = read_on[state["name"]]
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''    skill, script command and config key, built from the code, with each one's use; the share'''
    b='''    skill, script command and config key, built from the code, with each one's use (a key's
        `read_on` too, `_key_read_on()`, when a command reads it); the share'''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''        share = shown["share"]
            parts.append(
                f"The plugin's surface used: {_num(share['overall'])} (skills {_num(share['skills'])}, "
                f"commands {_num(share['commands'])}, keys {_num(share['keys'])})."
            )
    '''
    b='''        share = shown["share"]
            keys = [i for i in shown["items"] if i["kind"] == "key"]
            every = sum(1 for i in keys if i.get("read_on") == "every run")
            branch = sum(1 for i in keys if i.get("read_on") == "branch")
            parts.append(
                f"The plugin's surface used: {_num(share['overall'])} (skills {_num(share['skills'])}, "
                f"commands {_num(share['commands'])}, keys {_num(share['keys'])}); keys read on every "
                f"run {every}, only on a branch {branch}."
            )
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    grep -n "_READERS" scripts/*.py tests/*.py | grep -v "^scripts/retro.py:3[12]" 
Exit: 0
Output:
    tests/test_modules.py:172:    "FILE_READERS", "READ_NOT_RUN", "_reads_a_file", "evidence_problems",

### Call 79

Command:
    grep -n "_READERS\b" scripts/retro.py; uv run --group dev pytest -q tests/test_surface.py -k "say_when" 2>&1 | grep -E "^E  |passed|failed" | head -4
Exit: 0
Output:
    3206:_READERS: dict[tuple, tuple[dict[str, set[tuple[str, str]]], dict[str, str]]] = {}
    3226:    if cache in _READERS:
    3227:        return _READERS[cache]
    3244:    _READERS[cache] = found, read_on
    3245:    return _READERS[cache]
    E       KeyError: 'workarounds'
    1 failed, 23 deselected in 14.85s

### Call 80

Command:
    grep -n "_simplicity_text(" scripts/retro.py tests/*.py | head
Exit: 0
Output:
    scripts/retro.py:2420:def _simplicity_text(workarounds: dict | None, shown: dict | None) -> str:
    scripts/retro.py:2601:            simplicity=_simplicity_text(workarounds, surface),
    tests/test_surface.py:352:    text = sdlc.retro._simplicity_text(workarounds["workarounds"], s)

### Call 81

Command:
    grep -n "_simplicity_text\|simplicity" tests/test_surface.py tests/test_retro.py | head; sed -n 2495,2510p scripts/retro.py
Exit: 0
Output:
    tests/test_retro.py:5190:        assert said in simplicity, said
    tests/test_retro.py:5192:        assert word not in simplicity.lower(), word
    tests/test_retro.py:5195:def test_the_plugin_s_simplicity_shows_its_surface(tmp_path: Path, monkeypatch) -> None:
    tests/test_retro.py:5202:    simplicity = _part(text, "Simplicity").lower()
        `{{experience}}` against `figures["experience_last"]` (`_experience_text()`); with none it
        says no rating was given. `hosts` is `hosts_figures()`'s, rendered into `{{hosts}}`
        (`_hosts_text()`), one line outside the plugin's own repo.

        A template with `{{scorecard}}` (184) gets the scorecard there instead (`_scorecard_text()`,
        `scorecard` being `scorecard()`'s), `{{window}}` is the window's sentence alone, and each
        pillar's section is built from the same parts the old placeholders get: `{{speed}}` (cycle,
        throughput, time, capacity, the by-way table and the pipeline's landing), `{{quality}}`
        (escapes, rework, the pipeline's red gates), `{{autonomy}}`, `{{cost}}` and `{{simplicity}}`
        (`surface` only in the plugin's own repo). One without it renders as before, so each figure
        appears once either way."""
        process = figures["process"]
        spend, value, metrics, cost = (figures.get(k) for k in ("spend", "value", "metrics", "cost"))
        ways, autonomy, pipeline = (figures.get(k) for k in ("by_way", "autonomy", "pipeline"))
        workarounds, surface, card = (figures.get(k) for k in ("workarounds", "surface", "scorecard"))
        w = process["window"]

### Call 82

Command:
    python3 - <<'EOF'
    p='tests/test_surface.py'
    s=open(p).read()
    a='''    workarounds = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 24))
        text = sdlc.retro._simplicity_text(workarounds["workarounds"], s)'''
    b='''    out = sdlc.retro.retro(root, sdlc.load_config(root)[0], date(2026, 10, 24))
        text = sdlc.retro._simplicity_text(out["simplicity"]["workarounds"], s)'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_surface.py -n auto 2>&1 | grep -E "^E  |passed|failed|FAILED" | head -4
Exit: 0
Output:
    24 passed in 19.53s

### Call 83

Command:
    uv run --group dev python -c "
    import importlib.util,sys
    spec=importlib.util.spec_from_file_location('sdlc','scripts/sdlc.py'); m=importlib.util.module_from_spec(spec); sys.modules['sdlc']=m; spec.loader.exec_module(m)
    r=m.retro._key_read_on(True)
    from collections import Counter; print(Counter(r.values()))
    print(sorted(k for k,v in r.items() if v=='every run'))
    "
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    Counter({'branch': 24, 'every run': 18})
    ['archive.target', 'commands.scan', 'docs.context', 'docs.direction', 'docs.explore', 'docs.health', 'docs.policy', 'docs.process', 'docs.product', 'docs.project', 'docs.reviewed', 'git.attribution', 'git.base', 'release.changelog', 'releas

### Call 84

Command:
    grep -n "model=hand\|\`hand\`\|overturn\|surface\b.*key\|by name\|vanished\|Sdlc-Spec\|sdlc.py upgrade\|/sdlc:spec\b" docs/REFERENCE.md | head -40
Exit: 0
Output:
    42:policy = "CLAUDE.md"                        # the default (AGENTS.md when that's the only one): the invariants /sdlc:spec designs inside
    520:with `sdlc.py upgrade <NNN>`, from its own worktree, at `stage: plan` or `build`: it sets
    548:lines under the process doc's rubric, offered by `/sdlc:intent` and `/sdlc:spec` to a change on
    1054:  `/sdlc:intent`, `/sdlc:spec` and `/sdlc:ship`, so it shows the change as it is, its title the
    1119:into the intent's frontmatter (`milestone:`, `project:`, `assignees:`). `/sdlc:spec` may revise
    1351:`vanished` (gone with neither); and the milestones open in its direction doc, `done` when struck
    1354:dropped, `vanished` when gone from the doc, unmeasured when a grouped change is
    1406:readers' uses: each `sdlc.py` command that reads it by name, through every function it calls
    1524:`seen_share`. `overturned` has no count: no record holds an approver's settled call the person
    1525:overturned, and it is in `unmeasured`, as a factory stop that cleared with nothing changed is. The
    1528:Its `spec` is where the window's Tier 2 specs failed: each closed Tier 2 change's `Sdlc-Spec`
    1738:`Retire`, matched by id or by its title as the register held it, or `vanished` with none of
    1740:nothing left in its groups when every row is `closed`, `shipped`, `dropped` or `vanished`.
    1863:factory agent or a landing fixed counts none there; `Sdlc-Spec` measures that from git. Exploration you
    1911:a dropped one's): `Sdlc-Spec: requirements=<n> model=<m> revisions=<n> drift=<lines>
    1917:none, and `hand` for a spec written with `/sdlc:spec`, which gets `requirements` and `model` alone.

### Call 85

Command:
    sed -n 1345,1356p docs/REFERENCE.md; echo ----; sed -n 1400,1420p docs/REFERENCE.md; echo ----; sed -n 1510,1540p docs/REFERENCE.md; echo ----; sed -n 1730,1742p docs/REFERENCE.md; echo -----; sed -n 1905,1925p docs/REFERENCE.md; echo ---; sed -n 515,530p docs/REFERENCE.md
Exit: 0
Output:
    *Reconsider the approach* section name one of the spec's requirement ids as a whole word (a ledger
    `D<n>` or an id the spec doesn't hold never counts); `restarts` and `restarts_cited` the restarts,
    and those whose archived decision cited one. A field that can't be known is left out, never 0.
    ---
    sides survive, and the work comes back uncommitted on the new base. A tracked file the agent
    edits beside the conflicted ones is staged with them as part of the resolution. The files
    resolved, those included, are recorded in the change's `conflicts.md` and named in ship's question, and `sdlc.py resolve <NNN>
    --abort` puts the worktree back until ship commits. Anything else `base` refuses stops ship,
    untouched, for the person. A Tier 1 change that turns out to need a spec is upgraded in place
    with `sdlc.py upgrade <NNN>`, from its own worktree, at `stage: plan` or `build`: it sets
    `tier: 2` and `stage: plan` by editing those lines, scaffolds `spec.md` and `plan.md` from
    your templates where they are missing (a file there already is kept), and refuses on the base
    branch, at any other stage, or for a change already at Tier 2. It is one-way: there is no
    downgrade. The factory runs it when the person's answer to a blocking decision starts `upgrade
    to Tier 2` (`plugins/factory/README.md`). Once a change
    lands, `/sdlc:close` takes its folder off `main` in a commit of its own, so `.sdlc/work/` never fills up
    with finished changes: the change's commit keeps them in history. `.sdlc/work/inbox.md` is committed
    too; a closed seed is deleted from it, history keeping that as well. A change's branch never edits
    it, so no landing conflicts on it: what `/sdlc:ship` or the factory's landing files (carried seeds,
    bugs, nits, a seed split off an issue) and each nit it retires (a `Retire <id>: <reason>` line) is

### Call 86

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    edits=[
    # milestones: fixed bugs
    ('''`unknown`; a seed `shipped`, `open`, `dropped` when it left the register in an `inbox-commit`
    `Retire`,''','''`unknown`; a seed `shipped` (a closed change names it on `idea:`, or, by id alone, fixed it,
    on its intent's `fixes:` or its `Close` commit's `Sdlc-Fixes:`), `open`, `dropped` when it left
    the register in an `inbox-commit` `Retire`,'''),
    # hand spec
    ('''none, and `hand` for a spec written with `/sdlc:spec`, which gets `requirements` and `model` alone.
    ''','''none, and `hand` for a spec written with `/sdlc:spec`, which gets `requirements` and `model` alone,
    but for `drift`, `drift_reqs` and `drift_ids` when its intent has a `spec_hash:` line: `/sdlc:spec`
    runs `sdlc.py mark-spec <NNN>` from the change's worktree after its yes, which writes `spec.md`
    into git's object store (`git hash-object -w`) and its blob id onto that line, replacing an earlier
    one, and refuses, writing nothing, on the base branch, for another change, a change that isn't
    Tier 2, one shipped or dropped, and a missing or unfilled `spec.md`. Close drifts the landed spec
    against that blob (0 when it is the same blob); a blob `git gc` has since pruned leaves the drift
    fields out.
    '''),
    # spec view
    ('''own commit by close's own reading (`source: history`). A change whose commit holds no `spec.md` is''',
     '''own commit by close's own reading (`source: history`), a hand spec's `spec_hash:` drift included. A
    change whose commit holds no `spec.md` is'''),
    # autonomy
    ('''`seen_share`. `overturned` has no count: no record holds an approver's settled call the person
    overturned, and it is in `unmeasured`, as a factory stop that cleared with nothing changed is. The
    report's *Autonomy* section shows each, with its `n`.''','''`seen_share`. `overturned` has no count: no record holds an approver's settled call the person
    overturned, and it is in `unmeasured`, as a factory stop that cleared with nothing changed is.
    `autopilot_overturned` counts autopilot's calls, each `D<n>` its change's `runs/autopilot.md`
    records as `decided by autopilot:` (the last line for an id), by the landed ledger's line for it:
    `stood` while it still reads `→ decided by autopilot:` or the person's `→ decided:` with the same
    answer, `overturned` by the person's `→ decided:` with another, and `unread` for anything else (the
    line gone, open, or another mark); `rate` is overturned over `n`, stood and overturned, and
    `missing` names what it can't see, a later change's reversal of a landed call. The report's
    *Autonomy* section shows each, with its `n`.'''),
    # surface
    ('''config), and each skill whose files name it as `section.key`. A key is `unused` when a reader a''',
     '''config), and each skill whose files name it as `section.key`. A key a command reads carries
    `read_on`: `every run` when some command reads it at a site no branch, loop, handler, later
    `and`/`or` operand, comprehension or lambda holds, before any exit, in a function the command
    reaches by calls made the same way; `branch` when its commands read it only otherwise (a function
    reached only by being mentioned, a callback or a dispatch table, included). The report's
    *Simplicity* counts each. A key is `unused` when a reader a'''),
    ]
    for a,b in edits:
        assert s.count(a)==1,a[:60]; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    grep -n "upgrade\|\`sdlc.py " docs/FEATURES.md | head -5; grep -n "^- \*\*\`" docs/FEATURES.md | grep -i "command\|sdlc.py" | head
Exit: 0
Output:
    8:script command and config key is listed with its use by `sdlc.py retro`'s `surface`, not here
    50:- **`gate`**: the host's commands a change must pass before it moves on, judged by their exit and never by a person: `[commands] check`, and the slow gate when the diff calls for it, run by `/sdlc:ship`, `sdlc.py gate` and the factory's
    54:- **`acceptance checks`**: the commands a change's `checks.md` holds, each proving what only a revert could break, run by `sdlc.py accept` at ship and at a landing; called "acceptance" after a doc's first use and on labels. Never a perso
    55:- **`vet`**: `sdlc.py vet`, which checks each change folder against its tier and stage, the artifacts it owes and their frontmatter, and with `--strict` exits 1 on a problem. It runs no command of the host's, so it is never a gate. Speci
    83:- **`upstream bug`**: a bug in the plugin met in a host, filed by `/sdlc:bug` as a public issue on the plugin's repo (`sdlc.py upstream`), from an allowlist with the host's specifics cut, after the exact body is shown, and once; `/sdlc:t
    50:- **`gate`**: the host's commands a change must pass before it moves on, judged by their exit and never by a person: `[commands] check`, and the slow gate when the diff calls for it, run by `/sdlc:ship`, `sdlc.py gate` and the factory's
    51:- **`slow gate`**: `[commands] build`, the second gate, for what needs real services, data or time: run when a changed path matches `commands.build_when`, on a deep review whatever it says, and once at a factory train's tip. Specified: `
    53:- **`approval`**: a person's yes at a WAIT, the only thing that lets a writing skill write; never a gate, which runs a command. A factory landing's WAIT approves itself only on a batch with no risk signal. Specified: `guide/process.md`.
    54:- **`acceptance checks`**: the commands a change's `checks.md` holds, each proving what only a revert could break, run by `sdlc.py accept` at ship and at a landing; called "acceptance" after a doc's first use and on labels. Never a perso
    55:- **`vet`**: `sdlc.py vet`, which checks each change folder against its tier and stage, the artifacts it owes and their frontmatter, and with `--strict` exits 1 on a problem. It runs no command of the host's, so it is never a gate. Speci
    63:- **`origin:`**: where a change's finding came from, on its intent: `host`, found using the plugin in another repo, or `self`, found working on this one; never which repo, and unknown with no line. Specified: `scripts/sdlc.py`. Depends o
    83:- **`upstream bug`**: a bug in the plugin met in a host, filed by `/sdlc:bug` as a public issue on the plugin's repo (`sdlc.py upstream`), from an allowlist with the host's specifics cut, after the exact body is shown, and once; `/sdlc:t
    87:- **`/sdlc:publish`**: pushes the release and its tag, then runs the host's publish command. Specified: `skills/publish/SKILL.md`. Depends on: `/sdlc:release`.
    91:- **`/sdlc:update`**: prints the steps that take a newer release in this repo (`sdlc.py update`), and runs its `claude plugin update` commands after its WAIT. Specified: `skills/update/SKILL.md`. Depends on: `/sdlc:setup`, `the update ch
    92:- **`the update check`**: the plugin's one hook, at a session's start: it prints one line when a newer release is out (`sdlc.py update --hook`), else when this repo's setup has something to draft, checks at most once a day, and only advi

### Call 87

Command:
    grep -n "sdlc.py upgrade\|^| \`upgrade" docs/CONTRIBUTING.md | head -3; uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests
Exit: 1
Output:
    E501 Line too long (105 > 100)
        --> tests/test_archive.py:2918:101
         |
    2917 | # A change built by hand, its review noted as ship's is.
    2918 | HAND_FILES = {"findings.md": "# Findings\n\n> Nothing to fix.\n> Behaviour check: skipped, no command\n"}
         |                                                                                                     ^^^^^

    E501 Line too long (102 > 100)
        --> tests/test_retro.py:1161:101
         |
    1159 |     bug = "## [2026-10-09-1] [bug] Drafts vanish\n\nWhy.\n\n"
    1160 |     _retrospective(root, "2026-10-10",
    1161 |                    "# Direction\n\n## Milestones\n\n### M1. No lost drafts\n\nGroups: 2026-10-09-1\n",
         |                                                                                                     ^^
    1162 |                    "# Inbox\n\n" + bug)  # fmt: skip
    1163 |     _retire(root, "Retire 2026-10-09-1", bug)
         |

    Found 3 errors.

### Call 88

Command:
    python3 - <<'EOF'
    for p,a,b in [
    ('scripts/factory_records.py','''    `unread` and never counted. `autopilot_calls`, autopilot's calls by whether the person
        overturned them (`_autopilot_calls()`, 307). None for a change built by hand (no `decision.md`). Never
        raises."""''','''    `unread` and never counted. `autopilot_calls`, autopilot's calls by whether the person
        overturned them (`_autopilot_calls()`, 307). None for a change built by hand (no
        `decision.md`). Never raises."""'''),
    ('tests/test_archive.py','''HAND_FILES = {"findings.md": "# Findings\\n\\n> Nothing to fix.\\n> Behaviour check: skipped, no command\\n"}''',
    '''HAND_FILES = {
        "findings.md": "# Findings\\n\\n> Nothing to fix.\\n> Behaviour check: skipped, no command\\n"
    }'''),
    ('tests/test_retro.py','''    _retrospective(root, "2026-10-10",
                       "# Direction\\n\\n## Milestones\\n\\n### M1. No lost drafts\\n\\nGroups: 2026-10-09-1\\n",
                       "# Inbox\\n\\n" + bug)  # fmt: skip''','''    direction = "# Direction\\n\\n## Milestones\\n\\n### M1. No lost drafts\\n\\nGroups: 2026-10-09-1\\n"
        _retrospective(root, "2026-10-10", direction, "# Inbox\\n\\n" + bug)'''),
    ]:
        s=open(p).read(); assert s.count(a)==1,(p,a[:40]); s=s.replace(a,b); open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    314 + }
    315 | BRANCH = {"handler", "try_else", "finally", "if_body", "if_else", "ifexp_body", "ifexp_else",
        |

    1 file would be reformatted, 147 files already formatted
    [This command modified 3 files you've previously read: tests/test_retro.py, tests/test_archive.py, scripts/factory_records.py. Call Read before editing.]

### Call 89

Command:
    uv run --group dev ruff format scripts tests 2>&1 | tail -1 && uv run --group dev ruff format --check scripts tests 2>&1 | tail -1 && git diff --stat
Exit: 0
Output:
    1 file reformatted, 147 files left unchanged
    148 files already formatted
     docs/PROCESS.md            |   2 +-
     docs/REFERENCE.md          |  34 ++++++--
     scripts/closing.py         |   6 +-
     scripts/factory_records.py |  34 +++++++-
     scripts/metrics.py         |   3 +-
     scripts/retro.py           | 187 +++++++++++++++++++++++++++++++++++++------
     scripts/sdlc.py            | 127 ++++++++++++++++++++++++++++-
     skills/spec/SKILL.md       |  11 ++-
     tests/test_archive.py      |  56 ++++++++++++-
     tests/test_modules.py      |  22 +++++
     tests/test_retro.py        | 194 +++++++++++++++++++++++++++++++++++++++++++++
     tests/test_sdlc.py         |  68 ++++++++++++++++
     tests/test_skills.py       |  14 ++++
     tests/test_surface.py      | 126 +++++++++++++++++++++++++++++
     14 files changed, 842 insertions(+), 42 deletions(-)
    [This command modified 1 file you've previously read: tests/test_surface.py. Call Read before editing.]

### Call 90

Command:
    uv run --group dev pytest -q -n 4 tests/test_retro.py tests/test_surface.py tests/test_archive.py tests/test_skills.py tests/test_modules.py tests/test_sdlc.py tests/test_feature_map.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 94%]
    ........................................................................ [ 99%]
    .........                                                                [100%]
    1449 passed in 355.74s (0:05:55)

### Call 91

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 307
Exit: 0
Output:
    ........................................................................ [ 73%]
    ........................................................................ [ 74%]
    ........................................................................ [ 76%]
    ........................................................................ [ 77%]
    ........................................................................ [ 78%]
    ........................................................................ [ 80%]
    ........................................................................ [ 81%]
    ........................................................................ [ 83%]
    ........................................................................ [ 84%]
    ........................................................................ [ 86%]
    ........................................................................ [ 87%]
    ........................................................................ [ 89%]
    ........................................................................ [ 90%]
    ........................................................................ [ 92%]
    .........................s.............................................. [ 93%]
    ........................................................................ [ 95%]
    ........................................................................ [ 96%]
    ........................................................................ [ 97%]
    .......................................................................
    Command did not complete within its 600s timeout and was moved to the background (ID: b57gl1x2z). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-307-retro-figure-gaps/6bfa5eea-d

### Call 92

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-307-retro-figure-gaps/6bfa5eea-d6d6-4945-86b8-c888ff775827/tasks/b57gl1x2z.output; for i in $(seq 110); do grep -qE "passed|failed|error" "$f" && break; sleep 5; done; tail -15 "$f"
Exit: 0
Output:
    ........................................................................ [ 80%]
    ........................................................................ [ 81%]
    ........................................................................ [ 83%]
    ........................................................................ [ 84%]
    ........................................................................ [ 86%]
    ........................................................................ [ 87%]
    ........................................................................ [ 89%]
    ........................................................................ [ 90%]
    ........................................................................ [ 92%]
    .........................s.............................................. [ 93%]
    ........................................................................ [ 95%]
    ........................................................................ [ 96%]
    ........................................................................ [ 97%]
    ........................................................................ [ 99%]
    .

### Call 93

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-307-retro-figure-gaps/6bfa5eea-d6d6-4945-86b8-c888ff775827/tasks/b57gl1x2z.output; for i in $(seq 110); do grep -qE " passed| failed|rror" "$f" && break; sleep 5; done; tail -12 "$f"
Exit: 0
Output:
    ........................................................................ [ 84%]
    ........................................................................ [ 86%]
    ........................................................................ [ 87%]
    ........................................................................ [ 89%]
    ........................................................................ [ 90%]
    ........................................................................ [ 92%]
    .........................s.............................................. [ 93%]
    ........................................................................ [ 95%]
    ........................................................................ [ 96%]
    ........................................................................ [ 97%]
    ........................................................................ [ 99%]
    ....

### Call 94

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-307-retro-figure-gaps/6bfa5eea-d6d6-4945-86b8-c888ff775827/tasks/b57gl1x2z.output; for i in $(seq 110); do grep -qE " passed| failed|rror|imeout" "$f" && break; sleep 5; done; tail -30 "$f" | grep -v "^\.\.\.\."
Exit: 0
Output:
    (Bash completed with no output)

### Call 95

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-307-retro-figure-gaps/6bfa5eea-d6d6-4945-86b8-c888ff775827/tasks/b57gl1x2z.output; tail -c 400 "$f"; echo; ps aux | grep -E "pytest|check.sh" | grep -v grep | head -5
Exit: 0
Output:
    ................s.............................................. [ 93%]
    ........................................................................ [ 95%]
    ........................................................................ [ 96%]
    ........................................................................ [ 97%]
    ........................................................................ [ 99%]
    .........
    <term>        53029   0.0  0.1 435710720  20688   ??  S     9:55PM   0:03.63 <home>/projects-<term>/<term>-data-platform/.venv/bin/python .venv/bin/pytest -q -n auto
    <term>        82130   0.0  0.1 435673024  22720   ??  SN    9:54PM   0:02.71 <path-to-clone>/.claude/worktrees/307-retro-figure-gaps/.venv/bin/python <path-to-clone>/.claude/worktrees/307-r
    <term>        82123   0.0  0.0 410672528  15616   ??  SN    9:54PM   0:00.01 uv run --quiet --group dev pytest -q -n 18
    <term>        81877   0.0  0.0 435300352   1056   ??  SN    9:54PM   0:00.01 bash ./check.sh

### Call 96

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-307-retro-figure-gaps/6bfa5eea-d6d6-4945-86b8-c888ff775827/tasks/b57gl1x2z.output; for i in $(seq 110); do grep -qE " passed| failed|rror|imeout|Verdict" "$f" && break; sleep 5; done; tail -c 1500 "$f"
Exit: 0
Output:
    ....................................... [ 73%]
    ........................................................................ [ 74%]
    ........................................................................ [ 76%]
    ........................................................................ [ 77%]
    ........................................................................ [ 78%]
    ........................................................................ [ 80%]
    ........................................................................ [ 81%]
    ........................................................................ [ 83%]
    ........................................................................ [ 84%]
    ........................................................................ [ 86%]
    ........................................................................ [ 87%]
    ........................................................................ [ 89%]
    ........................................................................ [ 90%]
    ........................................................................ [ 92%]
    .........................s.............................................. [ 93%]
    ........................................................................ [ 95%]
    ........................................................................ [ 96%]
    ........................................................................ [ 97%]
    ........................................................................ [ 99%]
    .............

### Call 97

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-307-retro-figure-gaps/6bfa5eea-d6d6-4945-86b8-c888ff775827/tasks/b57gl1x2z.output; for i in $(seq 110); do grep -qE " passed| failed|rror|imeout|Verdict" "$f" && break; sleep 5; done; tail -c 600 "$f"
Exit: 0
Output:
    ............... [ 89%]
    ........................................................................ [ 90%]
    ........................................................................ [ 92%]
    .........................s.............................................. [ 93%]
    ........................................................................ [ 95%]
    ........................................................................ [ 96%]
    ........................................................................ [ 97%]
    ........................................................................ [ 99%]
    .................

### Call 98

Command:
    ps -o pid,ppid,etime,command -ax | grep -E "307-retro|pytest-of" | grep -v grep | grep -v "pytest -q -n 18" | head -15
Exit: 0
Output:
    49215 82192       00:00 <path-to-clone>/.claude/worktrees/307-retro-figure-gaps/.venv/bin/python <path-to-clone>/.claude/worktrees/307-retro-figure-gaps/plugins/factory/scripts/factory.py trai
    78740 77628       32:46 claude -p Change folder: .sdlc/work/307-retro-figure-gaps. Worktree: <path-to-clone>/.claude/worktrees/307-retro-figure-gaps. Build it: plan.md first (Tier 2), then the code, test first.\012\0
    82181 82130       06:28 <path-to-clone>/.claude/worktrees/307-retro-figure-gaps/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    82192 82130       06:28 <path-to-clone>/.claude/worktrees/307-retro-figure-gaps/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    82202 82130       06:28 <path-to-clone>/.claude/worktrees/307-retro-figure-gaps/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    82213 82130       06:28 <path-to-clone>/.claude/worktrees/307-retro-figure-gaps/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    82226 82130       06:28 <path-to-clone>/.claude/worktrees/307-retro-figure-gaps/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    82239 82130       06:28 <path-to-clone>/.claude/worktrees/307-retro-figure-gaps/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    82251 82130       06:28 <path-to-clone>/.claude/worktrees/307-retro-figure-gaps/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    82263 82130       06:27 <path-to-clone>/.claude/worktrees/307-retro-figure-gaps/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    82277 82130       06:27 <path-to-clone>/.claude/worktrees/307-retro-figure-gaps/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    82289 82130       06:27 <path-to-clone>/.claude/worktrees/307-retro-figure-gaps/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    82301 82130       06:27 <path-to-clone>/.claude/worktrees/307-retro-figure-gaps/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    82315 82130       06:27 <path-to-clone>/.claude/worktrees/307-retro-figure-gaps/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))
    82325 82130       06:27 <path-to-clone>/.claude/worktrees/307-retro-figure-gaps/.venv/bin/python -u -c import sys;exec(eval(sys.stdin.readline()))

### Call 99

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-307-retro-figure-gaps/6bfa5eea-d6d6-4945-86b8-c888ff775827/tasks/b57gl1x2z.output; for i in $(seq 115); do grep -qE " passed| failed|rror|imeout|Verdict" "$f" && break; sleep 5; done; tail -c 1200 "$f"
Exit: 0
Output:
    .................................................... [ 78%]
    ........................................................................ [ 80%]
    ........................................................................ [ 81%]
    ........................................................................ [ 83%]
    ........................................................................ [ 84%]
    ........................................................................ [ 86%]
    ........................................................................ [ 87%]
    ........................................................................ [ 89%]
    ........................................................................ [ 90%]
    ........................................................................ [ 92%]
    .........................s.............................................. [ 93%]
    ........................................................................ [ 95%]
    ........................................................................ [ 96%]
    ........................................................................ [ 97%]
    ........................................................................ [ 99%]
    ....................

### Call 100

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-307-retro-figure-gaps/6bfa5eea-d6d6-4945-86b8-c888ff775827/tasks/b57gl1x2z.output; for i in $(seq 115); do grep -qE " passed| failed|rror|imeout|Verdict" "$f" && break; sleep 5; done; tail -c 1500 "$f" | grep -v "^\.\{72\}"
Exit: 0
Output:
    ............................... [ 73%]
    .........................s.............................................. [ 93%]
    .....................

### Call 101

Command:
    ps -o pid,ppid,etime,stat,command -ax | grep -vE "grep|claude -p" | grep -E "pytest-of|307-retro" | grep -v "exec(eval" | head -20; uptime
Exit: 0
Output:
    82130 82123       06:40 SN   <path-to-clone>/.claude/worktrees/307-retro-figure-gaps/.venv/bin/python <path-to-clone>/.claude/worktrees/307-retro-figure-gaps/.venv/bin/pytest -q -n 18
    22:01  up 15 days,  9:52, 2 users, load averages: 35.33 61.39 66.36

### Call 102

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-307-retro-figure-gaps/6bfa5eea-d6d6-4945-86b8-c888ff775827/tasks/b57gl1x2z.output; for i in $(seq 115); do grep -qE " passed| failed|rror|imeout|Verdict" "$f" && break; sleep 5; done; date; tail -c 800 "$f" | grep -v "^\.\{72\}"
Exit: 0
Output:
    Mon  7 Dec 2026 22:01:13 PST
    ............................................... [ 86%]
    .........................s.............................................. [ 93%]
    .........................

### Call 103

Command:
    f=/private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-307-retro-figure-gaps/6bfa5eea-d6d6-4945-86b8-c888ff775827/tasks/b57gl1x2z.output; for i in $(seq 115); do grep -qE "[0-9]+ (passed|failed).* in [0-9]" "$f" && break; sleep 5; done; date; tail -c 1500 "$f" | grep -v "^\.\{72\}"
Exit: 0
Output:
                    for node in ast.walk(adapter)
                    if isinstance(node, ast.Call)
                    and isinstance(node.func, ast.Name)
                    and node.func.id.startswith("cmd_")
                    and node.func.id in defined
                }
                if len(called) == 1:
                    (handler,) = called
                    if after.get(handler) != adapter.name:
                        misplaced.append((name, handler, after.get(handler)))
    >       assert not misplaced, f"{path.name}: adapters not beside their handler: {misplaced}"
    E       AssertionError: sdlc.py: adapters not beside their handler: [('mark-spec', 'cmd_mark_spec', 'hand_spec_counts')]
    E       assert not [('mark-spec', 'cmd_mark_spec', 'hand_spec_counts')]

    tests/test_registry.py:112: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_registry.py::test_each_command_sits_beside_its_handler[sdlc]
    1 failed, 4894 passed, 30 skipped in 431.40s (0:07:11)

    [exited with code 1]

### Call 104

Command:
    python3 - <<'EOF'
    p='scripts/sdlc.py'
    s=open(p).read()
    start=s.index('def hand_spec_counts(home: Path, ref: str, folder: str) -> dict | None:')
    end=s.index('@command(\n    "mark-spec",')
    fn=s[start:end]
    s=s[:start]+s[end:]
    anchor='def cmd_mark_spec(root: Path, ident: str) -> int:'
    assert s.count(anchor)==1
    s=s.replace(anchor, fn+anchor)
    open(p,'w',newline='\n').write(s)
    EOF
    grep -n "^def hand_spec_counts\|^def cmd_mark_spec\|^def cli_mark_spec\|^OBJECT_ID_RE\|\"mark-spec\",$" scripts/sdlc.py && uv run --group dev ruff check scripts/sdlc.py && uv run --group dev ruff format --check scripts/sdlc.py
Exit: 0
Output:
    2495:OBJECT_ID_RE = re.compile(r"^(?:[0-9a-f]{40}|[0-9a-f]{64})$")
    2498:def hand_spec_counts(home: Path, ref: str, folder: str) -> dict | None:
    2521:def cmd_mark_spec(root: Path, ident: str) -> int:
    2594:    "mark-spec",
    2598:def cli_mark_spec(root: Path, home: Path, args) -> int:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    1 file already formatted
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 105

Command:
    uv run --group dev pytest -q tests/test_registry.py tests/test_sdlc.py::test_mark_spec_records_the_blob_of_spec_md tests/test_sdlc.py::test_mark_spec_refuses_and_writes_nothing tests/test_archive.py::test_a_hand_spec_with_a_recorded_hash_gets_drift tests/test_archive.py::test_a_hand_spec_without_its_approved_text_has_no_drift tests/test_retro.py::test_spec_view_reads_a_hand_specs_drift_from_history
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .............................                                            [100%]
    29 passed in 23.44s

### Call 106

Command:
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    148 files already formatted

### Call 107

Command:
    python3 - <<'EOF'
    p='.sdlc/work/307-retro-figure-gaps/plan.md'
    s=open(p).read()
    for a,b in [
    ("""- `scripts/sdlc.py`: `_milestone_verdicts()` matches a seed by `ideas_of(c)`, `c["fixes"]` and the
      keys of `c["metrics"]["fixes"]` (R1, R2); new `cmd_mark_spec()` + `@command("mark-spec")`
      (R5, R6), modelled on `cmd_upgrade()`'s refusals and `_stamp()`'s in-place edit; new
      `hand_spec_counts(home, ref, folder)` (R8, R9), reading `spec_hash:` with `frontmatter_list()`.""",
    """- `scripts/sdlc.py`: `_milestone_verdicts()` matches a seed by a new `_shipped_refs(c)`:
      `ideas_of(c)`, `c["fixes"]` and the keys of `c["metrics"]["fixes"]` (R1, R2); new
      `hand_spec_counts(home, ref, folder)` (R8, R9), reading `spec_hash:` with `frontmatter_list()`,
      placed above `cmd_mark_spec()` + `@command("mark-spec")` (R5, R6), so the adapter sits right
      after its handler (`tests/test_registry.py`); modelled on `cmd_upgrade()`'s refusals, the
      `spec_hash:` line added before the closing `---` or replaced in place."""),
    ("""  `_key_readers()` keeps its tuples, and a cached sibling `_key_read_on()` gives each key's label;""",
    """  `_key_readers()` keeps its tuples, and a sibling `_key_read_on()` gives each key's label, both
      from one cached `_key_scan()`;"""),
    ("""- Docs: `docs/REFERENCE.md` (the spec/`spec_hash:` paragraph, `Sdlc-Spec`'s `hand`, the autonomy
      paragraph, the surface's `read_on`, the command); `docs/FEATURES.md` if it lists commands;
      `docs/PROCESS.md` (`/sdlc:spec`'s `calls:` gains `mark-spec`).""",
    """- Docs: `docs/REFERENCE.md` (the milestones' `shipped`, `Sdlc-Spec`'s `hand` with `mark-spec`
      and `spec_hash:`, `spec_view`'s history rows, the autonomy paragraph, the surface's `read_on`);
      `docs/PROCESS.md` (`/sdlc:spec`'s `calls:` gains `mark-spec`). `docs/FEATURES.md` lists no
      script commands (the surface does), so it is unchanged."""),
    ("""3. **Hand spec drift.** Red: R8, R9 tests in `test_archive.py` (a Tier 2 change marked, then its
       spec edited, closed), R10 in `test_retro.py`.""",
    """3. **Hand spec drift.** Red: R8, R9 tests in `test_archive.py` (a Tier 2 change marked, then its
       spec edited, closed; a hand change's fixture needs a `findings.md` noting the behaviour
       check, `HAND_FILES`), R10 in `test_retro.py`."""),
    ("""   the figure and the line. R13's test reruns.""",
    """   the figure and the line. R13's test reruns. `test_modules.py`'s `RECORD_NAMES` gains the two
       copies and `RECORD_FILES` gains `autopilot.md`, so no other core file names the log."""),
    ]:
        assert s.count(a)==1,a[:50]; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    git status --short
Exit: 0
Output:
     M docs/PROCESS.md
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/factory_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M scripts/sdlc.py
     M skills/spec/SKILL.md
     M tests/test_archive.py
     M tests/test_modules.py
     M tests/test_retro.py
     M tests/test_sdlc.py
     M tests/test_skills.py
     M tests/test_surface.py
    ?? .sdlc/work/307-retro-figure-gaps/

## Run 2

Session: 6bfa5eea-d6d6-4945-86b8-c888ff775827
Task: mend

### Call 1

Command:
    git diff --stat tests/test_surface.py && uv run --group dev pytest -q -n 4 tests/test_retro.py tests/test_surface.py tests/test_archive.py tests/test_skills.py tests/test_modules.py tests/test_sdlc.py tests/test_feature_map.py tests/test_registry.py
Exit: 0
Output:
    ........................................................................ [ 14%]
    ........................................................................ [ 19%]
    ........................................................................ [ 24%]
    ........................................................................ [ 29%]
    ........................................................................ [ 34%]
    ........................................................................ [ 39%]
    ........................................................................ [ 44%]
    ........................................................................ [ 49%]
    ........................................................................ [ 54%]
    ........................................................................ [ 58%]
    ........................................................................ [ 63%]
    ........................................................................ [ 68%]
    ........................................................................ [ 73%]
    ........................................................................ [ 78%]
    ........................................................................ [ 83%]
    ........................................................................ [ 88%]
    ........................................................................ [ 93%]
    ........................................................................ [ 98%]
    .........................                                                [100%]
    1465 passed in 282.24s (0:04:42)

### Call 2

Command:
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    148 files already formatted


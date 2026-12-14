# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 13975a9d-ba85-40f3-bf7e-1af2b52f6839
Task: review

### Call 1

Command:
    ls .sdlc/work/371-undone-notes-as-nits .sdlc/work/371-undone-notes-as-nits/build .sdlc/work/371-undone-notes-as-nits/reviews; git log --oneline -5; git status --short; echo $SDLC_CPUS
Exit: 0
Output:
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
     M tests/test_factory_decisions.py
     M tests/test_factory_depth.py
     M tests/test_factory_seed.py
     M tests/test_land.py
     M tests/test_prompts.py
    ?? .sdlc/work/371-undone-notes-as-nits/
    ?? tests/prompts/spec-nits.txt
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/371-undone-notes-as-nits/.sdlc/work/371-undone-notes-as-nits && cat intent.md spec.md checks.md notes.md
Exit: 0
Output:
    ```

    ## The factory README's landing paragraph names the approver's nit

    A sentence in the README's landing paragraph: only a revert of it could fail.

    ```sh
    tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'one it proposed as a nit, a small, local fix on named paths'
    ```

    ## REFERENCE.md says an approver's nit names no pass

    A sentence in REFERENCE.md's `[nit]` fields: only a revert of it could fail.

    ```sh
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'has a bare `Raised by: NNN-slug`, with no pass'
    ```
    # Notes

    - [ ] `open-seed` doesn't check again that a nit the drafts take in beyond the group is still free at the yes: `start` refuses one claimed when it asks (R14), but a change opened between the question and the yes could claim it, and both wou

### Call 3

Command:
    cat .sdlc/work/371-undone-notes-as-nits/build/round-1.gate.md | head -60; cat .sdlc/work/371-undone-notes-as-nits/build/round-1.md; cat .sdlc/work/371-undone-notes-as-nits/plan.md
Exit: 0
Output:
    - R4: `tests/test_land.py::test_land_files_an_undone_nit_that_sdlc_nits_reads`.
    - R5: `tests/test_land.py::test_a_landing_rerun_files_an_undone_nit_once`.
    - R6: `tests/test_land.py::test_an_undone_nit_is_not_counted_against_the_cap`.
    - R7: the existing `tests/test_land.py` wrap and disposition tests, unedited.
    - R8: `tests/test_prompts.py` goldens (`approve*.txt` re-recorded).
    - R9: `tests/test_factory_seed.py::test_offered_nits_are_the_open_unclaimed_ones_on_the_named_paths`.
    - R10: `tests/test_factory_decisions.py::test_the_spec_prompt_offers_the_nits_on_the_intents_paths`,
      `::test_an_autopilot_spec_prompt_offers_no_nits`; spec goldens unchanged.
    - R11: `tests/test_factory_seed.py::test_seed_spec_prompt_offers_the_nits_on_the_drafts_paths`.
    - R12: `tests/test_factory_seed.py::test_seed_offers_the_open_nits_on_the_entries_paths`.
    - R13: `tests/test_factory_seed.py::test_seed_question_names_the_nits_taken_in_beyond_the_group`.
    - R14: `tests/test_factory_seed.py::test_seed_start_refuses_taking_in_a_claimed_nit`.
    - Doc sentences: `checks.md`, one section per file.

    ## Rollback

    `git revert` undoes the code, prompts and docs. It does not undo `[nit]` entries a landing has
    already filed into the register in a `Close` commit: they are ordinary nits, read and retired as
    any reviewer's are, so they can stay; to remove one, `/sdlc:triage` or an `inbox-commit` deleting
    the entry. Nothing is published or written outside the repo.

### Call 4

Command:
    git diff -- plugins docs; cat tests/prompts/spec-nits.txt; git diff --stat
Exit: 0
Output:
    +the same paths too.
     `sdlc.py nits` lists them (`--change NNN` or `--touching <path>…` to narrow), and `check` reports
     an entry it can't read.

    diff --git a/plugins/factory/README.md b/plugins/factory/README.md
    index 01a709c9..88d4a081 100644
    --- a/plugins/factory/README.md
    +++ b/plugins/factory/README.md
    @@ -230,7 +230,10 @@ reviewing, and deciding whether to escalate.
       which your yes approves as shown, as ship's `wrong` does; each undone note carried to the
       register as a seed or dropped, as its approver proposed, and a `pre-existing:` one it proposed
       as a bug filed as a `[bug]` with its severity and paths (`filed as a bug, <severity>: <title>
    -  (<paths>)`); each nit its agents weighed to file, as a `[nit]` entry with its theme, paths,
    +  (<paths>)`), and one it proposed as a nit, a small, local fix on named paths, filed as a `[nit]`
    +  that the next change on those paths is offered (`filed as a nit, [nit] <title> (<theme>, <cost>,
    +  <value>; <paths>)`), never counted against the agents' cap; each nit its agents weighed to
    +  file, as a `[nit]` entry with its theme, paths,
       cost and value (`[nit] <title> (<theme>, <cost>, <value>; <paths>)`); each assumed decision
    ...
    </persisted-output>

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/371-undone-notes-as-nits && git diff -- plugins/factory/scripts plugins/factory/prompts
Exit: 0
Output:
    +                    f"\n\n## [{entry_id}] [nit] {nit['title']}\n\nLeft undone by {folder.name}, "
    +                    f"filed as a nit when it landed: {item['text']}\nSee {rel}/notes.md in its "
    +                    f"commit.\n\nTheme: {nit['theme']}\nPaths: {', '.join(nit['paths'])}\n"
    +                    f"Cost: {nit['cost']}\nValue: {nit['value']}\nRaised by: {folder.name}\n"
    +                )
    +                filed.append(entry_id)
    +                continue
                 text = text.rstrip("\n") + (
                     f"\n\n## [{entry_id}] [idea] {item['seed']}\n\nLeft undone by {folder.name}, "
                     f"carried forward when it landed: {item['text']}\nSee {rel}/notes.md in its "
    @@ -1884,7 +1948,8 @@ def _dispose(root: Path, folder: Path, pre: dict) -> tuple[list[str], str | None
                 if "dropped" in item:
                     said = f"dropped: {item['dropped']}"
                 else:
    -                said = f"{'bug' if 'bug' in item else 'seed'}: {next(given)}"
    +                kind = next((k for k in ("bug", "nit") if k in item), "seed")
    +                said = f"{kind}: {next(given)}"
                 at = item["line"] - 1
                 lines[at] = lines[at].replace("[ ]", "[x]", 1).rstrip() + f" → {said}"
             notes.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/371-undone-notes-as-nits && git diff -- plugins/factory/agents plugins/factory/skills; cat tests/prompts/spec-nits.txt | head -30; grep -n "def test_land_files_an_undone_nit_that\|def test_land_check_shows_an_undone_nit\|def test_seed_offers_the_open\|def test_offered_nits\|def test_seed_question_names\|def test_seed_start_refuses_taking\|def test_seed_spec_prompt_offers" tests/*.py
Exit: 0
Output:
     `How to recover:` lines; and, for a change with `kept` (its last landing review kept changes, which
     ejected it), each of its `lines` and its `offer`, the words `yes, with a change` sends to its
    @@ -234,6 +236,8 @@ commands, and only one loop runs at a time (the run lock). The steps:
       a change whose checks haven't passed on it as it stands or whose cases haven't run. On `--by
       person` it writes each disposition (a carried item's seed held in the change's `entries.md`,
       ticked `→ seed: <id>`; a bug held there with its `Severity:` and `Paths:`, ticked `→ bug: <id>`;
    +  an approver's nit held there as a `[nit]` with its `Theme:`, `Paths:`, `Cost:`, `Value:` and
    +  `Raised by: <change>`, ticked `→ nit: <id>`, in its `filed_nits`;
       a dropped one ticked `→ dropped: <reason>`), files each nit to file as a `[nit]` entry with its
       `Theme:`, `Paths:`, `Cost:`, `Value:` and `Raised by:` lines (its `filed_nits`, ids from the
       same `next-entry` call; one already filed for the change is never filed twice), and ticks each
    Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Draft spec.md for this change. Every nit it takes in becomes a requirement, and its id goes on the Requirements section's `Nits taken in: <id>, <id>` line; an id written anywher
    tests/test_factory_seed.py:559:def test_seed_question_names_every_id_and_the_setup() -> None:
    tests/test_factory_seed.py:1673:def test_offered_nits_are_the_open_unclaimed_ones_on_the_named_paths(tmp_path, monkeypatch) -> None:
    tests/test_factory_seed.py:1709:def test_seed_offers_the_open_nits_on_the_entries_paths(tmp_path, capsys) -> None:
    tests/test_factory_seed.py:1724:def test_seed_spec_prompt_offers_the_nits_on_the_drafts_paths(
    tests/test_factory_seed.py:1744:def test_seed_question_names_the_nits_taken_in_beyond_the_group(tmp_path, capsys, tier) -> None:
    tests/test_factory_seed.py:1766:def test_seed_start_refuses_taking_in_a_claimed_nit(tmp_path, capsys) -> None:
    tests/test_land.py:3381:def test_land_check_shows_an_undone_nit_and_the_question_names_it(tmp_path, capsys) -> None:
    tests/test_land.py:3661:def test_land_files_an_undone_nit_that_sdlc_nits_reads(tmp_path, capsys) -> None:

### Call 7

Command:
    uv run --group dev pytest -q -n 1 tests/test_land.py tests/test_factory_seed.py tests/test_factory_decisions.py tests/test_prompts.py -k "nit or wrapped_undone"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    .............................................                            [100%]
    45 passed in 36.67s

### Call 8

Command:
    grep -n "filed_nits\|def filed_nit\b\|def filed_nit(\|def taken_lines" -A6 plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py | head -90; grep -n "def named_paths" -A45 plugins/factory/scripts/holding.py; grep -n "def _nits_report" -A40 scripts/sdlc.py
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

### Call 9

Command:
    grep -n "NIT_CAP\|filed_nit\|def nit_findings\|Raised by" plugins/factory/scripts/*.py | head -40; grep -n "def nit_findings" -A75 plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py; sed -n 1860,1885p plugins/factory/scripts/landing.py
Exit: 0
Output:
            if factory.FENCE_RE.match(line):
                fenced = not fenced
            if fenced or not line.startswith("## "):
                if entry is not None:
                    entry.append(line)
                continue
            if entry is not None:
                body = "\n".join(entry)
                raised = re.search(rf"^Raised by: {re.escape(change)}\b", body, re.M)
                if raised and nit["text"] in body:
                    return True
            entry = [] if factory.NIT_RE.match(line) else None
        return False


    def _dispose(root: Path, folder: Path, pre: dict) -> tuple[list[str], str | None]:
        """What the person's yes approved for change `folder`'s undone notes, its agents' nits and its
        assumed decisions, written in its worktree before `sdlc.py ship`, every edit by line: each
        carried item appended to the change's `entries.md` (never the register, which close files it
        into) as an `[idea]` seed, each approved bug as a `[bug]` with its `Severity:` and `Paths:`

### Call 10

Command:
    S=$(mktemp -d) && cat > "$S/probe.py" <<'EOF'
    import importlib.util, sys
    from pathlib import Path
    wt = Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("factory", wt / "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec)
    sys.modules["factory"] = f
    spec.loader.exec_module(f)
    main = f.main_checkout(wt)
    base = f._base(wt)
    nits, why = f.offered_nits(main, base, ["edit `plugins/factory/scripts/landing.py` and docs/REFERENCE.md"], [])
    print("base", base, "why", why, "offered", len(nits))
    for n in nits:
        print(n["id"], n["cost"], n["value"], n["theme"], n["paths"])
    import landing
    for tail in ["a.py, `b/c.py`: Say it once: twice {docs S low}", "Tidy the log: say it once {docs S low}", "a.py: t {docs S low}."]:
        r = landing.read_nit_proposal(tail)
        print(repr(tail), r, landing.nit_unfiled(*r[1:]))
    EOF
    PYTHONPATH="$PWD/plugins/factory/scripts" uv run --quiet --with python-frontmatter --with pyyaml python -B "$S/probe.py" "$PWD"
Exit: 1
Output:
    base main why None offered 0
    Traceback (most recent call last):
      File "<tmp>/tmp.8etc8cUX2X/probe.py", line 16, in <module>
        r = landing.read_nit_proposal(tail)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "<path-to-clone>/.claude/worktrees/371-undone-notes-as-nits/plugins/factory/scripts/landing.py", line 378, in read_nit_proposal
        w = factory.NIT_PROPOSAL_WEIGHT_RE.match(tail)
            ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    AttributeError: 'NoneType' object has no attribute 'NIT_PROPOSAL_WEIGHT_RE'

### Call 11

Command:
    sed -i '' 's/^import landing$/landing = f.landing/' "$TMPDIR"/tmp.8etc8cUX2X/probe.py 2>/dev/null; grep -n "landing.py\|_load_landing\|^landing\b\|landing = " plugins/factory/scripts/factory.py | head; uv run --quiet --script scripts/sdlc.py nits | grep -c '"id"'; uv run --quiet --script scripts/sdlc.py nits | grep -A8 '"paths"' | head -30
Exit: 0
Output:
          "paths": [
            "tests/test_factory.py"
          ],
          "cost": "S",
          "value": "med",
          "text": "Raised by the test review of 321-fast-round-gate, round 2: tests/test_factory.py:357: only `run_digest()` itself is tested with a `round_check`; no test sets one on the base branch and runs `start`, `hold` and the release, so
          "age_days": 6,
          "building": null,
          "taken_by": null
    --
          "paths": [
            ".sdlc/round-tests.py"
          ],
          "cost": "S",
          "value": "low",
          "text": "Past 256 combinations, `.sdlc/round-tests.py`'s `_joined()` returns the product so far and each side's strings unjoined, so `ROOT / \"scripts\" / \"app.py\"` with a many-valued `ROOT` gives `\"scripts\"` and `\"app.py\"` but
          "age_days": 4,
          "building": null,
          "taken_by": null
    --

### Call 12

Command:
    S=$(echo "$TMPDIR"/tmp.8etc8cUX2X); grep -q "^landing = f.landing$" "$S/probe.py" && sed -i '' 's|docs/REFERENCE.md"\], \[\])|docs/REFERENCE.md, scripts/board.py and tests/"], [])|' "$S/probe.py" && PYTHONPATH="$PWD/plugins/factory/scripts" uv run --quiet --with python-frontmatter --with pyyaml python -B "$S/probe.py" "$PWD"
Exit: 0
Output:
    base main why None offered 6
    2026-12-08-34 S med docs ['scripts/board.py']
    2026-12-08-36 S med tests ['tests/test_factory.py']
    2026-12-10-14 S med tests ['tests/test_factory_agent.py']
    2026-12-13-3 S med tests ['tests/test_land.py']
    2026-12-13-9 S med robustness ['tests/conftest.py']
    2026-12-13-18 S med tests ['tests/test_gate_queue.py']
    'a.py, `b/c.py`: Say it once: twice {docs S low}' ('nit', ['a.py', 'b/c.py'], 'Say it once: twice', 'docs', 'S', 'low') None
    'Tidy the log: say it once {docs S low}' ('nit', ['Tidy the log'], 'say it once', 'docs', 'S', 'low') None
    'a.py: t {docs S low}.' ('nit', ['a.py'], 't {docs S low}.', None, None, None) it has no {<theme> <cost> <value>}

### Call 13

Command:
    grep -n -B14 "def test_a_nit_that_cant_be_filed_is_carried_as_a_seed" tests/test_land.py; grep -n "NAMED_TOKEN_RE =<redacted> -A3 plugins/factory/scripts/factory.py
Exit: 0
Output:
    3347-    "tail, title, why",
    3348-    [
    3349-        (": Say what the flag is {docs S med}", "Say what the flag is", "it names no path"),
    3350-        ("README.md: Say what the flag is", "Say what the flag is",
    3351-         "it has no {<theme> <cost> <value>}"),
    3352-        ("README.md: Say what the flag is {docs L med}", "Say what the flag is",
    3353-         "its cost L isn't S or M"),
    3354-        ("README.md: Say what the flag is {docs S high}", "Say what the flag is",
    3355-         "its value high isn't med or low"),
    3356-        ("Say what the flag is {docs S med}", factory.first_sentence(NIT_NOTE),
    3357-         "its paths and title don't read"),
    3358-    ],
    3359-    ids=["no-path", "no-weights", "cost", "value", "unsplit"],
    3360-)  # fmt: skip
    3361:def test_a_nit_that_cant_be_filed_is_carried_as_a_seed(tmp_path, tail, title, why) -> None:
    2080:NAMED_TOKEN_RE = <redacted>
    2081-NAMED_EXT_RE = re.compile(r"\w\.[A-Za-z0-9]+$")
    2082-
    2083-

### Call 14

Command:
    PYTHONPATH="$PWD/plugins/factory/scripts" uv run --quiet --with python-frontmatter --with pyyaml python -B "$TMPDIR"/tmp.8etc8cUX2X/probe.py "$PWD"
Exit: 0
Output:
    base main why None offered 6
    2026-12-08-34 S med docs ['scripts/board.py']
    2026-12-08-36 S med tests ['tests/test_factory.py']
    2026-12-10-14 S med tests ['tests/test_factory_agent.py']
    2026-12-13-3 S med tests ['tests/test_land.py']
    2026-12-13-9 S med robustness ['tests/conftest.py']
    2026-12-13-18 S med tests ['tests/test_gate_queue.py']
    'a.py, `b/c.py`: Say it once: twice {docs S low}' ('nit', ['a.py', 'b/c.py'], 'Say it once: twice', 'docs', 'S', 'low') None
    'Tidy the log: say it once {docs S low}' ('nit', ['Tidy the log'], 'say it once', 'docs', 'S', 'low') None
    'a.py: t {docs S low}.' ('nit', ['a.py'], 't {docs S low}.', None, None, None) it has no {<theme> <cost> <value>}


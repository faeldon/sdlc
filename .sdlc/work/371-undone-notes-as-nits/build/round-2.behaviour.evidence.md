# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c4dc096c-ae2a-454b-b565-e088244f0896
Task: review

### Call 1

Command:
    ls .sdlc/work/371-undone-notes-as-nits .sdlc/work/371-undone-notes-as-nits/build .sdlc/work/371-undone-notes-as-nits/reviews/round-* ; git log --oneline | head -5; git status --short; echo "cpus=$SDLC_CPUS"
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
    cpus=1

### Call 2

Command:
    W=.sdlc/work/371-undone-notes-as-nits; cat $W/intent.md $W/spec.md
Exit: 0
Output:
    ## Alternatives rejected

    - **A keyed syntax for `→ nit:` (`cost=S value=med paths=…`).** It would be a third form for the approver to learn, when the reviewers' `{theme cost value}` and the bug's `paths: title` are already defined, parsed and rubric-backed.
    - **Refusing a malformed `→ nit:`, as a bad bug is refused.** It would keep the change out of the landing over what is at worst one more seed, today's behaviour. A seed with its reason shown costs nothing.
    - **Counting approver nits toward `NIT_CAP`.** The cap limits how many reviewer nits a change adds. An undone note is one register entry whatever its kind, so capping it would only turn the sixth into a seed, which is the pile this change e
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

### Call 3

Command:
    W=.sdlc/work/371-undone-notes-as-nits; cat $W/checks.md $W/build/round-2.gate.md $W/reviews/round-1/behaviour.md $W/build/round-2.md; ls $W/decisions.md 2>/dev/null
Exit: 1
Output:
    - UNTESTABLE: none

    ## Evidence

    $ uv run --group dev pytest -q tests/test_land.py tests/test_factory_seed.py -k "cant_be_filed or nits_beyond or nit_in_every_shape or undone_nit or offer or claimed_nit or not_taken_in" -n "${SDLC_CPUS:-1}"
    $ uv run --group dev ruff check . && uv run --group dev ruff format --check .

    I fixed the one test that failed the round-2 gate. It was my own new test: `test_nits_beyond_reads_a_tier_2_intents_approach_too` in `tests/test_factory_seed.py` wrote its `entry.md` without naming an encoding. That broke the Windows rule c

    The test's `write_text` now passes `encoding="utf-8"`. The encoding check and the test itself now pass (81 in all), and ruff check and format are clean on the file. I haven't rerun the full suite; the gate runs it next.

    Nothing changed in `plan.md` or `notes.md`.

    - UNTESTABLE: none

    ## Evidence

    $ uv run --group dev pytest -q "tests/test_windows.py::test_every_portable_test_names_its_encoding" tests/test_factory_seed.py::test_nits_beyond_reads_a_tier_2_intents_approach_too
    $ uv run --group dev ruff check tests/test_factory_seed.py && uv run --group dev ruff format --check tests/test_factory_seed.py

### Call 4

Command:
    git diff plugins/factory/scripts/ tests/test_factory_seed.py tests/test_land.py
Exit: 0
Output:
                       "upgraded": "decision answer round rel", "autopilot": "policy"},
             "fix": {"main": "round rel"},
    @@ -7897,6 +7898,10 @@ def _task_prompt(
                     question=upgrade["question"], answer=upgrade["answer"],
                     before=upgrade["round"] - 1,
                 )  # fmt: skip
    +        # The open nits on the intent's paths, but those it already names (371 R10).
    +        intent = (folder / "intent.md").read_text(encoding="utf-8")
    +        named = TAKEN_ID_RE.findall(taken_lines(intent) + "\n" + _section(intent, "## Problem"))
    +        prompt += offer_part(main_checkout(root), _base(root), [intent], named)
             return prompt, folder / SPEC_DRAFT, False
         restart = state.get("restart")
         if task == "build" and restart and rnd == restart["round"]:
    @@ -8918,9 +8923,14 @@ LANDED = "Sdlc-Landed"
     FRESH_SKIPPED = "Fresh review: skipped, the factory's rounds stand in"
     # What the approver proposes for each undone notes.md item, and for each irreversible path the
     # diff touches: read by land-check, which shows them, and by land, which writes them. A
    -# `pre-existing:` item may be proposed as a bug, `→ bug: <severity>: <path>[, <path>…]: <title>`.
    ...
    </persisted-output>

### Call 5

Command:
    grep -n "read_nit_proposal\|def nit_unfiled\|NIT_WEIGHT\|NIT_PROPOSAL\|def read_proposals\|BUG_PROPOSAL_RE\|UNDONE_RE\|def nits_beyond\|nits_beyond(" plugins/factory/scripts/landing.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    plugins/factory/scripts/landing.py:338:def read_proposals(folder: Path) -> tuple[dict[str, tuple], list[tuple[str, str]]]:
    plugins/factory/scripts/landing.py:342:    value), `read_nit_proposal()` (371), and each `- RECOVER:` item as (the
    plugins/factory/scripts/landing.py:359:        if (m := factory.UNDONE_RE.match(line)) and m.group(2) == "bug":
    plugins/factory/scripts/landing.py:360:            b = factory.BUG_PROPOSAL_RE.match(m.group(3))
    plugins/factory/scripts/landing.py:366:            undone.setdefault(m.group(1), read_nit_proposal(m.group(3)))
    plugins/factory/scripts/landing.py:372:def read_nit_proposal(tail: str) -> tuple:
    plugins/factory/scripts/landing.py:380:    w = factory.NIT_PROPOSAL_WEIGHT_RE.match(tail)
    plugins/factory/scripts/landing.py:382:    split = factory.NIT_PROPOSAL_RE.match(head.strip())
    plugins/factory/scripts/landing.py:393:def nit_unfiled(paths: list[str], title: str, theme, cost, value) -> str | None:
    plugins/factory/scripts/factory.py:338:NIT_WEIGHT_RE = re.compile(r"^(.*?)\s*\{([a-z][a-z0-9-]*)\s+(S|M|L)\s+(high|med|low)\}$")
    plugins/factory/scripts/factory.py:2310:    """A `- NIT:` line's text and its weights (`NIT_WEIGHT_RE`): `theme`, `cost` and `value`, each
    plugins/factory/scripts/factory.py:2312:    m = NIT_WEIGHT_RE.match(line)
    plugins/factory/scripts/factory.py:8930:UNDONE_RE = re.compile(r"^\s*- UNDONE:\s*(.+?)\s+→\s+(seed|dropped|bug|nit):\s*(.+?)\s*$")
    plugins/factory/scripts/factory.py:8931:BUG_PROPOSAL_RE = re.compile(r"^([^\s:]+):\s*(.*?):\s+(.+)$")
    plugins/factory/scripts/factory.py:8932:NIT_PROPOSAL_RE = re.compile(r"^(.*?):\s+(.+)$")
    plugins/factory/scripts/factory.py:8933:NIT_PROPOSAL_WEIGHT_RE = re.compile(r"^(.*?)\s*\{\s*([a-z][a-z0-9-]*)\s+(\S+)\s+(\S+)\s*\}$")
    plugins/factory/scripts/factory.py:10467:def nits_beyond(folder: Path, tier: int) -> list[str]:
    plugins/factory/scripts/factory.py:10541:    out["nits_beyond"] = beyond = nits_beyond(folder, tier) if not refusals else []

### Call 6

Command:
    sed -n 325,480p plugins/factory/scripts/landing.py; sed -n 10440,10500p plugins/factory/scripts/factory.py
Exit: 0
Output:
        """Whether the group `entry.md` holds has a nit among it."""
        entry = folder / SEED_ENTRY
        text = entry.read_text(encoding="utf-8") if entry.is_file() else ""
        return any((m := ENTRY_TAG_RE.match(e)) and m.group(1) == "nit" for _, e in seed_entries(text))


    def missing_waits(folder: Path, seeds: dict) -> list[str]:
        """The numbers the group's `After:` seeds wait on (`group_depends()`, from `status --json`'s
        standing) that the draft intent's `depends_on:` leaves out (294 R8), matched by value, so
        `9` and `009` are one number."""
        ids = seed_ids(folder) or []
        path = folder / "intent.md"
        have = depends_ids(path.read_text(encoding="utf-8")) if path.is_file() else []
        values = {int(h) for h in have if h.isdigit()}
        return [n for n in group_depends(ids, seeds) if int(n) not in values]


    def cmd_seed_start(root: Path, seed: str, purpose: str) -> int:
        """Whether a build may start on seed `seed`'s drafts, and what it will run with, as `start`
        says for a change: the run's fields for the draft's tier, the seed's, and the question and

### Call 7

Command:
    git diff tests/test_factory_seed.py; grep -n "cant_be_filed" -B45 -A25 tests/test_land.py
Exit: 0
Output:
    3376-    (folder / "notes.md").write_text(f"# Notes\n\n- [ ] {NIT_NOTE}\n", encoding="utf-8")
    3377-    (folder / "decision.md").write_text(
    3378-        f"DECISION: READY\n\n- UNDONE: {NIT_NOTE} → nit: {tail}\n", encoding="utf-8"
    3379-    )
    3380-    pre = {"undone": {"items": [{"line": 3, "text": NIT_NOTE}]}}
    3381-    [part] = factory.landing.land_parts(folder, pre)["undone"]
    3382-    assert "nit" not in part and part["seed"] == title, part
    3383-    assert part["shown"] == f"seed: {title} (proposed as a nit, but {why})"
    3384-    assert factory.landing.bad_bugs([part], ["med"]) == []
    3385-    shown = factory.landing.land_shown([{**_entry("001-nitted"), "undone": [part]}])
    3386-    assert f"- {NIT_NOTE} → seed: {title} (proposed as a nit, but {why})" in shown, shown
    3387-
    3388-
    3389-@needs_uv
    3390-def test_land_check_shows_an_undone_nit_and_the_question_names_it(tmp_path, capsys) -> None:
    3391-    """371 R3: `land-check` gives a fileable `→ nit:` its `nit` and `shown` line, the batch's
    3392-    shown lists it under Undone notes, and the question names nits among the dispositions."""
    3393-    root = _repo(tmp_path)
    3394-    tree = _ready(root, "noted", "noted's one")
    3395-    folder = _folder(tree)

### Call 8

Command:
    grep -n "read_nit_proposal" -A3 .sdlc/work/371-undone-notes-as-nits/reviews/round-1/code.md; head -12 .sdlc/work/371-undone-notes-as-nits/build/round-2.gate.md; grep -n "^Verdict\|^## Attempt\|passed\|failed" .sdlc/work/371-undone-notes-as-nits/build/round-2.gate.md; git diff plugins/factory/agents/approver.md plugins/factory/prompts/approve.md; cat .sdlc/work/371-undone-notes-as-nits/notes.md
Exit: 0
Output:
    +  or weights outside those is carried as a seed, saying why. A long line may
       wrap onto lines indented under it, its `→` and disposition among them: they are read joined with
       single spaces, up to the first line that isn't indented deeper or starts `- UNDONE:` or
       `- RECOVER:`. `/sdlc-factory:land` shows them in its question and writes them on the person's yes; an item
    diff --git a/plugins/factory/prompts/approve.md b/plugins/factory/prompts/approve.md
    index 4867ae43..25271b66 100644
    --- a/plugins/factory/prompts/approve.md
    +++ b/plugins/factory/prompts/approve.md
    @@ -35,7 +35,7 @@ The rounds ran out with changes still kept: say whether the approach should be r

     ## undone

    -For each unticked `- [ ]` item in notes.md, propose its disposition at landing: `- UNDONE: <the item's text, exactly> → seed: <a short title>` or `→ dropped: <why>`; an item starting `pre-existing:` may instead be filed as a bug, `→ bug: <
    +For each unticked `- [ ]` item in notes.md, propose its disposition at landing: `- UNDONE: <the item's text, exactly> → seed: <a short title>` or `→ dropped: <why>`; an item starting `pre-existing:` may instead be filed as a bug, `→ bug: <

     ## irreversible

    # Notes

    - [ ] `open-seed` doesn't check again that a nit the drafts take in beyond the group is still free at the yes: `start` refuses one claimed when it asks (R14), but a change opened between the question and the yes could claim it, and both wou

### Call 9

Command:
    uv run --group dev pytest -q -n 1 tests/test_land.py tests/test_factory_seed.py tests/test_factory_decisions.py tests/test_prompts.py -k "nit or wrapped_undone"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..................................................                       [100%]
    50 passed in 71.78s (0:01:11)

### Call 10

Command:
    S=$(mktemp -d) && cat > "$S/probe.py" <<'EOF'
    import sys, importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("factory", Path(sys.argv[1]) / "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec)
    sys.modules["factory"] = f
    spec.loader.exec_module(f)
    for tail in [
        "README.md, docs/a.md: Say the flag {docs S med}",
        "`src/`: Drop the stray file {drafts S low}",
        "README.md:12: Say the flag {docs S med}",
        "Stale comment: it names the old flag {docs S med}",
        "README.md and docs/a.md: Say it {docs S med}",
        "README.md (the intro): Say it {docs S med}",
        "Tidy the log: say it once {docs S low}",
        "Tests: add the empty case {drafts S low}",
    ]:
        r = f.landing.read_nit_proposal(tail)
        print(repr(tail), "->", r[1], repr(r[2]), "| unfiled:", f.landing.nit_unfiled(*r[1:]))
    EOF
    PYTHONPATH="$PWD/plugins/factory/scripts" uv run --quiet --with python-frontmatter --with pyyaml python -B "$S/probe.py" "$PWD"
Exit: 0
Output:
    'README.md, docs/a.md: Say the flag {docs S med}' -> ['README.md', 'docs/a.md'] 'Say the flag' | unfiled: None
    '`src/`: Drop the stray file {drafts S low}' -> ['src/'] 'Drop the stray file' | unfiled: None
    'README.md:12: Say the flag {docs S med}' -> [] 'README.md:12: Say the flag' | unfiled: it names no path
    'Stale comment: it names the old flag {docs S med}' -> [] 'Stale comment: it names the old flag' | unfiled: it names no path
    'README.md and docs/a.md: Say it {docs S med}' -> [] 'README.md and docs/a.md: Say it' | unfiled: it names no path
    'README.md (the intro): Say it {docs S med}' -> [] 'README.md (the intro): Say it' | unfiled: it names no path
    'Tidy the log: say it once {docs S low}' -> [] 'Tidy the log: say it once' | unfiled: it names no path
    'Tests: add the empty case {drafts S low}' -> ['Tests'] 'add the empty case' | unfiled: None

## Run 2

Session: 6ac7d0b2-1a4a-43cb-8d38-a2436168ca51
Task: mend
Replaced: 858a2b2f9894609d

### Call 1

Command:
    ls -R .sdlc/work/371-undone-notes-as-nits && git log --oneline | head -8 && git status --short
Exit: 0
Output:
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
     M tests/test_factory_decisions.py
     M tests/test_factory_depth.py
     M tests/test_factory_seed.py
     M tests/test_land.py
     M tests/test_prompts.py
    ?? .sdlc/work/371-undone-notes-as-nits/
    ?? tests/prompts/spec-nits.txt

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/371-undone-notes-as-nits/.sdlc/work/371-undone-notes-as-nits && cat intent.md spec.md checks.md
Exit: 0
Output:
    ```sh
    tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md | grep -qF 'filed as a nit, [nit] <title> (<theme>, <cost>, <value>; <paths>)' && tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md | grep -qF 'ticked `→ nit: <id>`'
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

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/371-undone-notes-as-nits/.sdlc/work/371-undone-notes-as-nits && cat reviews/round-1/behaviour.md reviews/round-2/behaviour.md build/round-2.gate.md; ls -a . ; cat decisions.md; cat build/round-2.md
Exit: 0
Output:
    - UNTESTABLE: none

    ## Evidence

    $ uv run --group dev pytest -q tests/test_land.py tests/test_factory_seed.py -k "cant_be_filed or nits_beyond or nit_in_every_shape or undone_nit or offer or claimed_nit or not_taken_in" -n "${SDLC_CPUS:-1}"
    $ uv run --group dev ruff check . && uv run --group dev ruff format --check .

    I fixed the one test that failed the round-2 gate. It was my own new test: `test_nits_beyond_reads_a_tier_2_intents_approach_too` in `tests/test_factory_seed.py` wrote its `entry.md` without naming an encoding. That broke the Windows rule c

    The test's `write_text` now passes `encoding="utf-8"`. The encoding check and the test itself now pass (81 in all), and ruff check and format are clean on the file. I haven't rerun the full suite; the gate runs it next.

    Nothing changed in `plan.md` or `notes.md`.

    - UNTESTABLE: none

    ## Evidence

    $ uv run --group dev pytest -q "tests/test_windows.py::test_every_portable_test_names_its_encoding" tests/test_factory_seed.py::test_nits_beyond_reads_a_tier_2_intents_approach_too
    $ uv run --group dev ruff check tests/test_factory_seed.py && uv run --group dev ruff format --check tests/test_factory_seed.py

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/371-undone-notes-as-nits
Exit: 0
Output:
    (Bash completed with no output)

### Call 5

Command:
    uv run --group dev pytest -q -n 1 tests/test_land.py tests/test_factory_seed.py tests/test_factory_decisions.py tests/test_prompts.py -k "nit or wrapped_undone"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..................................................                       [100%]
    50 passed in 33.08s

### Call 6

Command:
    S=$(mktemp -d) && cat > "$S/probe.py" <<'EOF'
    import sys, importlib.util
    from pathlib import Path
    spec = importlib.util.spec_from_file_location("factory", Path(sys.argv[1]) / "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec)
    sys.modules["factory"] = f
    spec.loader.exec_module(f)
    for tail in [
        "README.md, docs/a.md: Say the flag {docs S med}",
        "`src/`: Drop the stray file {drafts S low}",
        "README.md:12: Say the flag {docs S med}",
        "Stale comment: it names the old flag {docs S med}",
        "README.md and docs/a.md: Say it {docs S med}",
        "README.md (the intro): Say it {docs S med}",
        "Tidy the log: say it once {docs S low}",
        "Tests: add the empty case {drafts S low}",
    ]:
        r = f.landing.read_nit_proposal(tail)
        print(repr(tail), "->", r[1], repr(r[2]), "| unfiled:", f.landing.nit_unfiled(*r[1:]))
    EOF
    PYTHONPATH="$PWD/plugins/factory/scripts" uv run --quiet --with python-frontmatter --with pyyaml python -B "$S/probe.py" "$PWD"
Exit: 0
Output:
    'README.md, docs/a.md: Say the flag {docs S med}' -> ['README.md', 'docs/a.md'] 'Say the flag' | unfiled: None
    '`src/`: Drop the stray file {drafts S low}' -> ['src/'] 'Drop the stray file' | unfiled: None
    'README.md:12: Say the flag {docs S med}' -> [] 'README.md:12: Say the flag' | unfiled: it names no path
    'Stale comment: it names the old flag {docs S med}' -> [] 'Stale comment: it names the old flag' | unfiled: it names no path
    'README.md and docs/a.md: Say it {docs S med}' -> [] 'README.md and docs/a.md: Say it' | unfiled: it names no path
    'README.md (the intro): Say it {docs S med}' -> [] 'README.md (the intro): Say it' | unfiled: it names no path
    'Tidy the log: say it once {docs S low}' -> [] 'Tidy the log: say it once' | unfiled: it names no path
    'Tests: add the empty case {drafts S low}' -> ['Tests'] 'add the empty case' | unfiled: None

### Call 7

Command:
    grep -n -E "^GATE:|^## Attempt|^Verdict:|^Scope:" .sdlc/work/371-undone-notes-as-nits/build/round-2.gate.md; git diff --stat | tail -5
Exit: 0
Output:
    1:GATE: PASS
    3:## Attempt 1
    5:Verdict: FAIL
    7:Scope: round
    98:## Attempt 2
    100:Verdict: PASS
    102:Scope: round
     tests/test_factory_depth.py                  |   4 +-
     tests/test_factory_seed.py                   | 177 ++++++++++++++++++++++++++
     tests/test_land.py                           | 180 +++++++++++++++++++++++++++
     tests/test_prompts.py                        |  18 +++
     28 files changed, 710 insertions(+), 53 deletions(-)

## Run 3

Session: 4ec2488b-8708-4a94-94d4-726f47b07658
Task: reask
Replaced: 858a2b2f9894609d

### Call 1

Command:
    ls .sdlc/work/371-undone-notes-as-nits .sdlc/work/371-undone-notes-as-nits/reviews/* .sdlc/work/371-undone-notes-as-nits/build; git log --oneline -8; git status --short
Exit: 0
Output:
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
     M tests/test_factory_decisions.py
     M tests/test_factory_depth.py
     M tests/test_factory_seed.py
     M tests/test_land.py
     M tests/test_prompts.py
    ?? .sdlc/work/371-undone-notes-as-nits/
    ?? tests/prompts/spec-nits.txt

### Call 2

Command:
    cd .sdlc/work/371-undone-notes-as-nits; cat intent.md spec.md checks.md
Exit: 0
Output:
    ```sh
    tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md | grep -qF 'filed as a nit, [nit] <title> (<theme>, <cost>, <value>; <paths>)' && tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md | grep -qF 'ticked `→ nit: <id>`'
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

### Call 3

Command:
    cd .sdlc/work/371-undone-notes-as-nits; cat reviews/round-1/behaviour.md build/round-2.md build/round-2.gate.md build/round-2.files; ls . runs reviews/round-2; cat decisions.md notes.md
Exit: 1
Output:
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    mend-causes
    mended
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    reviewer-security.sessions
    reviewer-test.sessions
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md
    stopped.md
    cat: decisions.md: No such file or directory
    # Notes

    - [ ] `open-seed` doesn't check again that a nit the drafts take in beyond the group is still free at the yes: `start` refuses one claimed when it asks (R14), but a change opened between the question and the yes could claim it, and both wou

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/371-undone-notes-as-nits; cat .sdlc/work/371-undone-notes-as-nits/reviews/round-2/behaviour.md; head -30 .sdlc/work/371-undone-notes-as-nits/build/round-2.gate.md
Exit: 0
Output:
    Seconds: 736.9
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

        ........................................................................ [ 33%]
        ..........................................................s............. [ 34%]
        ...s....................................s............................... [ 35%]
        ........................................................................ [ 36%]
        ........................................................................ [ 38%]
        ........................................................................ [ 39%]
        ........................................................................ [ 40%]
        ........................................................................ [ 41%]
        ........................................................................ [ 42%]
        ........................................................................ [ 43%]
        ........................................................................ [ 45%]
        ........................................................................ [ 46%]
        ........................................................................ [ 47%]
        ........................................................................ [ 48%]

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/371-undone-notes-as-nits; grep -n "def read_nit_proposal" -A45 plugins/factory/scripts/landing.py; grep -n "def nit_unfiled" -A25 plugins/factory/scripts/landing.py; grep -n "def nits_beyond" -B3 -A35 plugins/factory/scripts/factory.py
Exit: 0
Output:
    10483-    text = entry.read_text(encoding="utf-8") if entry.is_file() else ""
    10484-    return any((m := ENTRY_TAG_RE.match(e)) and m.group(1) == "nit" for _, e in seed_entries(text))
    10485-
    10486-
    10487-def missing_waits(folder: Path, seeds: dict) -> list[str]:
    10488-    """The numbers the group's `After:` seeds wait on (`group_depends()`, from `status --json`'s
    10489-    standing) that the draft intent's `depends_on:` leaves out (294 R8), matched by value, so
    10490-    `9` and `009` are one number."""
    10491-    ids = seed_ids(folder) or []
    10492-    path = folder / "intent.md"
    10493-    have = depends_ids(path.read_text(encoding="utf-8")) if path.is_file() else []
    10494-    values = {int(h) for h in have if h.isdigit()}
    10495-    return [n for n in group_depends(ids, seeds) if int(n) not in values]
    10496-
    10497-
    10498-def cmd_seed_start(root: Path, seed: str, purpose: str) -> int:
    10499-    """Whether a build may start on seed `seed`'s drafts, and what it will run with, as `start`
    10500-    says for a change: the run's fields for the draft's tier, the seed's, and the question and
    10501-    preview the script words (`seed_question()`, `seed_preview()`), for the group `entry.md` holds
    10502-    (`ids`) and the base branch's `commands.worktree_setup`. Its one write is `shown`, in the seed

### Call 6

Command:
    S=$(mktemp -d) && cat > "$S/probe.py" <<'EOF'
    import sys, importlib.util
    from pathlib import Path

    spec = importlib.util.spec_from_file_location("factory", Path(sys.argv[1]) / "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec)
    sys.modules["factory"] = f
    spec.loader.exec_module(f)
    for tail in [
        "README.md, docs/a.md: Say the flag {docs S med}",
        "`src/`: Drop the stray file {drafts S low}",
        "README.md:12: Say the flag {docs S med}",
        "Stale comment: it names the old flag {docs S med}",
        "README.md and docs/a.md: Say it {docs S med}",
        "README.md (the intro): Say it {docs S med}",
        "Tidy the log: say it once {docs S low}",
        "Tests: add the empty case {drafts S low}",
    ]:
        r = f.landing.read_nit_proposal(tail)
        print(repr(tail), "->", r[1], repr(r[2]), "| unfiled:", f.landing.nit_unfiled(*r[1:]))
    EOF
    echo "$S/probe.py"
Exit: 0
Output:
    <tmp>/tmp.hLeiiRpyMU/probe.py

### Call 7

Command:
    PYTHONPATH="$PWD/plugins/factory/scripts" uv run --quiet --with python-frontmatter --with pyyaml python -B <tmp>/tmp.hLeiiRpyMU/probe.py "$PWD"
Exit: 0
Output:
    'README.md, docs/a.md: Say the flag {docs S med}' -> ['README.md', 'docs/a.md'] 'Say the flag' | unfiled: None
    '`src/`: Drop the stray file {drafts S low}' -> ['src/'] 'Drop the stray file' | unfiled: None
    'README.md:12: Say the flag {docs S med}' -> [] 'README.md:12: Say the flag' | unfiled: it names no path
    'Stale comment: it names the old flag {docs S med}' -> [] 'Stale comment: it names the old flag' | unfiled: it names no path
    'README.md and docs/a.md: Say it {docs S med}' -> [] 'README.md and docs/a.md: Say it' | unfiled: it names no path
    'README.md (the intro): Say it {docs S med}' -> [] 'README.md (the intro): Say it' | unfiled: it names no path
    'Tidy the log: say it once {docs S low}' -> [] 'Tidy the log: say it once' | unfiled: it names no path
    'Tests: add the empty case {drafts S low}' -> ['Tests'] 'add the empty case' | unfiled: None

### Call 8

Command:
    uv run --group dev pytest -q -n 1 tests/test_land.py tests/test_factory_seed.py tests/test_factory_decisions.py tests/test_prompts.py -k "nit or wrapped_undone"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..................................................                       [100%]
    50 passed in 32.11s

### Call 9

Command:
    git diff --word-diff -- docs/REFERENCE.md plugins/factory/README.md plugins/factory/agents/approver.md plugins/factory/agents/spec-writer.md plugins/factory/skills/build/SKILL.md plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    +++ b/plugins/factory/skills/land/SKILL.md
    @@ -94,7 +94,9 @@ which the person runs or confirms before answering (a step they couldn't do is `
    the skills' cases in scope and their cap (`at most $<cap_usd>`, a paid run, or `cap unknown`
    when a host's scope is `unread` and its `cap_usd` null); each undone item and its
    disposition (`→ seed: <title>`, `→ dropped: <reason>`, or a bug's `shown` line, `filed as a bug,
    <severity>: <title> [-(<paths>)`);-]{+(<paths>)`, or an approver's nit's, `filed as a nit, [nit] <title> (<theme>,+}
    {+<cost>, <value>; <paths>)`, or a nit carried as a seed, `seed: <title> (proposed as a nit, but+}
    {+<why>)`);+} each assumed decision by id, with what the build assumed; each
    nit to file, its `shown` line, `[nit] <title> (<theme>, <cost>, <value>; <paths>)`; the
    `How to recover:` lines; and, for a change with `kept` (its last landing review kept changes, which
    ejected it), each of its `lines` and its `offer`, the words `yes, with a change` sends to its
    @@ -234,6 +236,8 @@ commands, and only one loop runs at a time (the run lock). The steps:
      a change whose checks haven't passed on it as it stands or whose cases haven't run. On `--by
      person` it writes each disposition (a carried item's seed held in the change's `entries.md`,
      ticked `→ seed: <id>`; a bug held there with its `Severity:` and `Paths:`, ticked `→ bug: <id>`;
      {+an approver's nit held there as a `[nit]` with its `Theme:`, `Paths:`, `Cost:`, `Value:` and+}
    {+  `Raised by: <change>`, ticked `→ nit: <id>`, in its `filed_nits`;+}
      a dropped one ticked `→ dropped: <reason>`), files each nit to file as a `[nit]` entry with its
      `Theme:`, `Paths:`, `Cost:`, `Value:` and `Raised by:` lines (its `filed_nits`, ids from the
      same `next-entry` call; one already filed for the change is never filed twice), and ticks each


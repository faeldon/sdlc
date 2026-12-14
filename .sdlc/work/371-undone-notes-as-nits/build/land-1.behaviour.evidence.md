# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e07c36a6-5bc7-4a58-a3f3-f9fb16ed4c39
Task: land-review

### Call 1

Command:
    ls .sdlc/work/371-undone-notes-as-nits .sdlc/work/371-undone-notes-as-nits/* && git log --oneline 46f743f3d77076dc5df78234b36014cde81cb4e4...HEAD && git diff --stat 46f743f3d77076dc5df78234b36014cde81cb4e4...HEAD && echo "CPUS=$SDLC_CPUS"
Exit: 0
Output:
     tests/prompts/approve-defaults-bare.txt            |    2 +-
     tests/prompts/approve-defaults-closes.txt          |    2 +-
     tests/prompts/approve-defaults-sensitive.txt       |    2 +-
     tests/prompts/approve-defaults.txt                 |    2 +-
     tests/prompts/approve-directed.txt                 |    2 +-
     tests/prompts/approve-exhausted.txt                |    2 +-
     tests/prompts/approve-irreversible.txt             |    2 +-
     tests/prompts/approve-person.txt                   |    2 +-
     tests/prompts/approve-stuck.txt                    |    2 +-
     tests/prompts/approve-untestable.txt               |    2 +-
     tests/prompts/approve-upgraded.txt                 |    2 +-
     tests/prompts/approve.txt                          |    2 +-
     tests/prompts/spec-nits.txt                        |    1 +
     tests/test_factory_decisions.py                    |   68 +
     tests/test_factory_depth.py                        |    4 +-
     tests/test_factory_seed.py                         |  177 ++
     tests/test_land.py                                 |  180 ++
     tests/test_prompts.py                              |   18 +
     78 files changed, 5355 insertions(+), 53 deletions(-)
    CPUS=1

### Call 2

Command:
    cat .sdlc/work/371-undone-notes-as-nits/intent.md .sdlc/work/371-undone-notes-as-nits/spec.md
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
    cd <path-to-clone>/.claude/worktrees/371-undone-notes-as-nits/.sdlc/work/371-undone-notes-as-nits && cat checks.md decision.md findings.md entries.md build/land-1.gate.md | head -400; cat reviews/round-1/behaviour.md reviews/round-2/behaviour.md build/land-accept.md
Exit: 0
Output:
        (no output)

    ## Attempt 3

    Verdict: PASS
    Build: 97b6b809db399cab
    By: train

    - The approver is told when to propose a nit: exit 0, passed
        (no output)
    - The spec-writer takes in offered nits and names them: exit 0, passed
        (no output)
    - The build skill's S2 takes in the offered nits for a Tier 1: exit 0, passed
        (no output)
    - The land skill shows and ticks an approver's nit: exit 0, passed
        (no output)
    - The factory README's landing paragraph names the approver's nit: exit 0, passed
        (no output)
    - REFERENCE.md says an approver's nit names no pass: exit 0, passed
        (no output)

### Call 4

Command:
    git diff 46f743f3d77076dc5df78234b36014cde81cb4e4...HEAD -- plugins docs tests/test_prompts.py tests/prompts/spec-nits.txt tests/prompts/approve.txt
Exit: 0
Output:
    +the same paths too.
     `sdlc.py nits` lists them (`--change NNN` or `--touching <path>…` to narrow), and `check` reports
     an entry it can't read.

    diff --git a/plugins/factory/README.md b/plugins/factory/README.md
    index ce2f0179..40fb0e36 100644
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
    cd <path-to-clone>/.claude/worktrees/371-undone-notes-as-nits && git diff 46f743f3d77076dc5df78234b36014cde81cb4e4...HEAD -- plugins/factory/scripts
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
    @@ -1884,7 +1954,8 @@ def _dispose(root: Path, folder: Path, pre: dict) -> tuple[list[str], str | None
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
    cd <path-to-clone>/.claude/worktrees/371-undone-notes-as-nits && git diff 46f743f3d77076dc5df78234b36014cde81cb4e4...HEAD -- plugins/factory/agents plugins/factory/prompts plugins/factory/skills tests/prompts/spec-nits.txt tests/prompts/approve.txt; git status --short
Exit: 0
Output:
    +++ b/tests/prompts/approve.txt
    @@ -1 +1 @@
    -Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Decide. For each unticked `- [ ]` item in notes.md, propose its disposition at landing: `- UNDONE: <the item's text, exactly> → seed: <a short title>` or `→ dropped: <why>`; an
    \ No newline at end of file
    +Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Decide. For each unticked `- [ ]` item in notes.md, propose its disposition at landing: `- UNDONE: <the item's text, exactly> → seed: <a short title>` or `→ dropped: <why>`; an
    \ No newline at end of file
    diff --git a/tests/prompts/spec-nits.txt b/tests/prompts/spec-nits.txt
    new file mode 100644
    index 00000000..d1a2c20c
    --- /dev/null
    +++ b/tests/prompts/spec-nits.txt
    @@ -0,0 +1 @@
    +Change folder: .sdlc/work/008-reopen-drafts. Worktree: <root>. Draft spec.md for this change. Every nit it takes in becomes a requirement, and its id goes on the Requirements section's `Nits taken in: <id>, <id>` line; an id written anywhe
    \ No newline at end of file
     M .sdlc/work/371-undone-notes-as-nits/build/land-accept.md
     M .sdlc/work/371-undone-notes-as-nits/runs/land-step.md
     M .sdlc/work/371-undone-notes-as-nits/runs/land-times.jsonl
     M .sdlc/work/371-undone-notes-as-nits/runs/machine-use.jsonl
     M .sdlc/work/371-undone-notes-as-nits/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/371-undone-notes-as-nits/build/land-1.gate.md

### Call 7

Command:
    grep -rnE 'TICKED_RE|\["undone"\]|"seed" in |"bug" in |\(seed\|dropped|seed\|dropped\|bug' plugins/factory/scripts scripts
Exit: 0
Output:
    plugins/factory/scripts/landing.py:786:            else f"{u['text']} → seed: {u['seed']}" if "seed" in u
    plugins/factory/scripts/landing.py:788:            for u in c["undone"]
    plugins/factory/scripts/landing.py:1114:    undone = parts["undone"]
    plugins/factory/scripts/landing.py:1115:    if any("bug" in u for u in undone):
    plugins/factory/scripts/landing.py:1265:    undone = any(c["undone"] for c in batch)
    plugins/factory/scripts/landing.py:1268:             if any(kind in u for c in batch for u in c["undone"])]  # fmt: skip
    plugins/factory/scripts/landing.py:1822:                             else []) if (m := factory.TICKED_RE.match(line))]  # fmt: skip
    plugins/factory/scripts/landing.py:1904:    seeds = [u for u in parts["undone"] if "seed" in u or "bug" in u or "nit" in u]
    plugins/factory/scripts/landing.py:1950:    if parts["undone"]:
    plugins/factory/scripts/landing.py:1953:        for item in parts["undone"]:
    plugins/factory/scripts/factory.py:8952:UNDONE_RE = re.compile(r"^\s*- UNDONE:\s*(.+?)\s+→\s+(seed|dropped|bug|nit):\s*(.+?)\s*$")
    plugins/factory/scripts/factory.py:8962:TICKED_RE = re.compile(r"^\s*[-*] \[x\] (.+?) → (seed|dropped|bug): (.+?)\s*$")
    scripts/sdlc.py:2071:        rec["undone"] = open_items(folder)
    scripts/sdlc.py:10059:    "undone.md": lambda parts, path: bool(parts["undone"]["items"]),

### Call 8

Command:
    uv run --group dev pytest -q -n 1 tests/test_land.py tests/test_factory_seed.py tests/test_factory_decisions.py tests/test_prompts.py -k "nit or undone or approve or spec_prompt"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 92%]
    ......                                                                   [100%]
    78 passed in 78.50s (0:01:18)

### Call 9

Command:
    sed -n 1105,1135p plugins/factory/scripts/landing.py; sed -n 1805,1860p plugins/factory/scripts/landing.py; sed -n 8955,8970p plugins/factory/scripts/factory.py; grep -nE 'TICKED_RE|def autopilot_nits|def land_message|def ticked' -n plugins/factory/scripts/*.py
Exit: 0
Output:
        earlier train's (`rounds_before`, from `train --begin`): a change brought up to date by hand
    NIT_PROPOSAL_WEIGHT_RE = re.compile(r"^(.*?)\s*\{\s*([a-z][a-z0-9-]*)\s+(\S+)\s+(\S+)\s*\}$")
    PREEXISTING_ITEM = "pre-existing:"
    # An item's way back may be its indented lines alone (`- RECOVER: <path>:`, its steps below).
    RECOVER_RE = re.compile(r"^\s*- RECOVER:\s*(.+?):(?:\s+(.+?))?\s*$")
    # A notes.md item a landing (or ship) gave its disposition, as `land_message()` reads it back.
    # An unticked note, as `sdlc.py`'s `OPEN_ITEM_RE` reads one.
    OPEN_NOTE_RE = re.compile(r"^\s*[-*] \[ \] (.+?)\s*$")
    TICKED_RE = re.compile(r"^\s*[-*] \[x\] (.+?) → (seed|dropped|bug): (.+?)\s*$")
    # findings.md's note lines ship reads, and the cost ceiling of a change's run of the skills'
    # cases: copies of `sdlc.py`'s `FRESH_RE`, `CASES_RE` and `CASE_CAP["change"]`, pinned by a test.
    FRESH_RE = re.compile(r"^>?\s*Fresh review:\s*(ran|skipped)\b,?\s*(.*)$")
    CASES_RE = re.compile(r"^>?\s*Skill evals:\s*(ran|skipped)\b,?\s*(.*)$")
    CASE_CAP_USD = 5
    CONFIRMED = "the assumed default, confirmed when landing"
    # The lists `sdlc.py`'s `cases_note()` puts after `ran, <passed> of <cases>`, each `<word>: …`.
    CASES_NOTE_LISTS = {"failed": "failed", "environment": "environment",
    plugins/factory/scripts/factory.py:8962:TICKED_RE = re.compile(r"^\s*[-*] \[x\] (.+?) → (seed|dropped|bug): (.+?)\s*$")
    plugins/factory/scripts/landing.py:1792:def land_message(
    plugins/factory/scripts/landing.py:1822:                             else []) if (m := factory.TICKED_RE.match(line))]  # fmt: skip

### Call 10

Command:
    mktemp -d; grep -nE 'def _sdlc\(|def autopilot_running|def _base\(|def main_checkout|def load_config|def land_shown|def bind|landing' <path-to-clone>/.claude/worktrees/371-undone-notes-as-nits/plugins/factory/scripts/factory.py | head -40
Exit: 0
Output:
    923:    without asking, `batch`, the most changes one landing takes, `moves`, the most times a
    924:    landing follows the base branch moving under a change before it closes, and `behind`, how
    926:    `probe`, the host's command `land-check` runs for each change (`landing.run_probe()`, 365 R1),
    1163:    kept so `start`'s `models_at` and the landing name the model a depth runs on, if they part."""
    1208:    the landing's own first check, and the test reviewer for a Tier 2, whose spec numbers
    1279:def _base(root: Path) -> str | None:
    1422:    git-quoted: the landing matches the two (246)."""
    2150:    and the landing's `released_by()` read a change as `start` would."""
    2263:    """Every `reviews/round-<N>/`, in order (the landing's `reviews/land-<n>/` with `kind`
    2414:    unless a landing round's is given."""
    2419:    # The round's kind is its folder's: a landing round's is `land-<n>`, never a build round's.
    2559:    and a gate's or a landing's record is no builder report (250 R2)."""
    2982:    each `- CONFIRM: D<n>: <reason>`, a default carried to the landing's yes, by id, the first of
    3066:    """Why no open default of a change may be carried to the landing with `- CONFIRM:`: the
    3080:# A READY decision that rests on an open default it may not carry to the landing: no `- CONFIRM:`
    3083:UNCARRIED = "decision.md is READY on an open default it may not carry to the landing"
    3254:    # A CONFIRM marks nothing: its line stays open, assumed, for the landing's yes. An id given two
    3405:    escalating it from the current `decision.md` (`escalated`), or for carrying it to the landing
    3741:    """`runs/land-step.md`'s text: the step, the landing round, the moves followed and their
    3762:    """Write `runs/land-step.md` for landing step `step`, keeping `SINCE:` while the step and

### Call 11

Command:
    cat > <tmp>/tmp.vVvqxFxcJf/probe.py <<'EOF'
    import importlib.util, sys, tempfile
    from pathlib import Path

    wt = Path(sys.argv[1])
    spec = importlib.util.spec_from_file_location("factory", wt / "plugins/factory/scripts/factory.py")
    f = importlib.util.module_from_spec(spec)
    sys.modules["factory"] = f
    spec.loader.exec_module(f)

    d = Path(tempfile.mkdtemp(dir=sys.argv[2])) / "900-probe"
    d.mkdir()
    (d / "intent.md").write_text("---\nid: 900\ntier: 1\n---\n\n# 900 — Probe\n\n## Problem\n\nx.\n")
    (d / "notes.md").write_text(
        "# Notes\n\n- [ ] stale comment in the board\n- [ ] no path here\n- [ ] too big\n- [ ] plain\n"
    )
    (d / "decision.md").write_text(
        "DECISION: READY\n\n"
        "- UNDONE: stale comment in the board → nit: `scripts/board.py`, tests/test_board.py: Say it once: the board {docs S low}\n"
        "- UNDONE: no path here → nit: Tidy the log: say it once {docs S low}\n"
        "- UNDONE: too big → nit: scripts/board.py: Rework it {docs L high}\n"
        "- UNDONE: plain → seed: A plain seed\n"
    )
    parts = f.landing.land_parts(d, {}, None, None)
    for u in parts["undone"]:
        print({k: u[k] for k in ("text", "nit", "seed", "shown") if k in u})
    main = f.main_checkout(wt)
    for texts in (["Edit `scripts/board.py`."], ["Change what is under `tests/`."], ["No path."]):
        nits, why = f.offered_nits(main, f._base(main), texts, [])
        print(texts, "->", len(nits), why, [(n["id"], n["cost"], n["value"], n["paths"]) for n in nits][:4])
    print(f.offer_part(main, f._base(main), ["Edit `scripts/board.py`."], [])[:400])
    EOF
    cd <path-to-clone>/.claude/worktrees/371-undone-notes-as-nits && uv run --quiet --with python-frontmatter --with pyyaml python -B <tmp>/tmp.vVvqxFxcJf/probe.py "$PWD" <tmp>/tmp.vVvqxFxcJf
Exit: 0
Output:
    ['Edit `scripts/board.py`.'] -> 1 None [('2026-12-08-34', 'S', 'med', ['scripts/board.py'])]
    ['Change what is under `tests/`.'] -> 5 None [('2026-12-08-36', 'S', 'med', ['tests/test_factory.py']), ('2026-12-10-14', 'S', 'med', ['tests/test_factory_agent.py']), ('2026-12-13-3', 'S', 'med', ['tests/test_land.py']), ('2026-12-13-9', '
    ['No path.'] -> 0 None []
     These open nits sit on paths this change names: 2026-12-08-34 "D1's default assumes the `--recheck` gap is "stated in `_spec_progress()`'s docstring", and it isn't." (S med, docs; scripts/board.py). Take in only those of cost S, or of the

### Call 12

Command:
    grep -n -A25 'def note_items' plugins/factory/scripts/landing.py; grep -n -B2 -A20 'def open_note\|def _note_items\|def open_items' plugins/factory/scripts/factory.py | head -60
Exit: 0
Output:
    573-    found, fenced = {}, False
    574-    for i, line in enumerate(lines):
    575-        if factory.FENCE_RE.match(line):
    576-            fenced = not fenced
    577-            continue
    578-        m = None if fenced else factory.OPEN_NOTE_RE.match(line)
    579-        if not m:
    580-            continue
    581-        words = [m.group(1)]
    582-        for more in lines[i + 1 :]:
    583-            if not more.strip() or not more[:1].isspace() or factory.OPEN_NOTE_RE.match(more):
    584-                break
    585-            words.append(more.strip())
    586-        found[i + 1] = " ".join(" ".join(words).split())
    587-    return found
    588-
    589-
    590-def nit_findings(root: Path, folder: Path, cfg: dict) -> list[dict]:
    591-    """The agents' findings of change `folder`, as `carry` writes them (`agent_findings()` of the
    592-    rounds at the run's depth): the one reading the landing files nits from."""

### Call 13

Command:
    sed -n 612,625p plugins/factory/scripts/landing.py
Exit: 0
Output:
        notes = note_items(folder)
        undone = []
        for item in (pre.get("undone") or {}).get("items") or []:
            full = notes.get(item["line"], item["text"])
            kind, *said = (
                proposed.get(full)
                or proposed.get(item["text"])
                or ("seed", factory.first_sentence(full))
            )
            part = {"line": item["line"], "text": full}
            if kind == "bug":
                severity, paths, title = said
                part["bug"] = {"severity": severity, "paths": paths, "title": title}
                part["shown"] = f"filed as a bug, {severity}: {title} ({', '.join(paths)})"

### Call 14

Command:
    cd <tmp>/tmp.vVvqxFxcJf && python3 - <<'EOF'
    p = "probe.py"
    s = open(p).read()
    s = s.replace("parts = f.landing.land_parts(d, {}, None, None)",
     'pre = {"undone": {"items": [{"line": n, "text": t} for n, t in f.landing.note_items(d).items()]}}\nparts = f.landing.land_parts(d, pre, None, None)')
    open(p, "w", newline="\n").write(s)
    EOF
    cd <path-to-clone>/.claude/worktrees/371-undone-notes-as-nits && uv run --quiet --with python-frontmatter --with pyyaml python -B <tmp>/tmp.vVvqxFxcJf/probe.py "$PWD" <tmp>/tmp.vVvqxFxcJf
Exit: 0
Output:
    {'text': 'stale comment in the board', 'nit': {'theme': 'docs', 'paths': ['scripts/board.py', 'tests/test_board.py'], 'cost': 'S', 'value': 'low', 'title': 'Say it once: the board'}, 'shown': 'filed as a nit, [nit] Say it once: the board (d
    {'text': 'no path here', 'seed': 'Tidy the log: say it once', 'shown': 'seed: Tidy the log: say it once (proposed as a nit, but it names no path)'}
    {'text': 'too big', 'seed': 'Rework it', 'shown': "seed: Rework it (proposed as a nit, but its cost L isn't S or M)"}
    {'text': 'plain', 'seed': 'A plain seed'}
    ['Edit `scripts/board.py`.'] -> 1 None [('2026-12-08-34', 'S', 'med', ['scripts/board.py'])]
    ['Change what is under `tests/`.'] -> 5 None [('2026-12-08-36', 'S', 'med', ['tests/test_factory.py']), ('2026-12-10-14', 'S', 'med', ['tests/test_factory_agent.py']), ('2026-12-13-3', 'S', 'med', ['tests/test_land.py']), ('2026-12-13-9', '
    ['No path.'] -> 0 None []
     These open nits sit on paths this change names: 2026-12-08-34 "D1's default assumes the `--recheck` gap is "stated in `_spec_progress()`'s docstring", and it isn't." (S med, docs; scripts/board.py). Take in only those of cost S, or of the


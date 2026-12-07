# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 89edc190-77d8-44ff-971e-16a3af499e2b
Task: review

### Call 1

Command:
    cd .sdlc/work/304-docs-followups && ls -R . && git -C ../../.. log --oneline -8 && git -C ../../.. status --short
Exit: 0
Output:
    a85a773a File 2026-12-07-30
    9d94d805 Close 300-evidence-path-placeholder
    c097e4cb The evidence check reads a citation with the path placeholder as the command the session ran
    3efe09ad File 2026-12-07-28
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/approver.md
     M plugins/factory/agents/arbiter.md
     M plugins/factory/agents/builder.md
     M plugins/factory/agents/reviewer-behaviour.md
     M plugins/factory/agents/reviewer-code.md
     M plugins/factory/agents/reviewer-docs.md
     M plugins/factory/agents/reviewer-test.md
     M plugins/factory/agents/reviewer-ui.md
     M plugins/factory/agents/reviewer-ux.md
     M plugins/factory/skills/build/SKILL.md
     M tests/test_registry.py
     M tests/test_skills.py
    ?? .sdlc/work/304-docs-followups/

### Call 2

Command:
    git -C <path-to-clone>/.claude/worktrees/304-docs-followups diff
Exit: 0
Output:
     Before it lands, a change runs its own script where it writes. In this repo, once a change edits
    -`scripts/`, `ship`, `drop`, `base`, `sync`, `preflight` and `findings` run from its worktree hand
    -themselves to that worktree's `scripts/sdlc.py` before reading their arguments, so a flag the
    -change adds works, and say so (`ran the change's own code`); close has its own handoff. A change
    -script that crashes hands back to the running copy with a warning, so a half-built script never
    -blocks a stage; one that runs but is wrong is skipped with `SDLC_OWN_SCRIPT=off` before the command.
    -A factory landing runs `ship` and `preflight` from its own version, never the change's, so the
    -landing and the `ship` it runs always agree. The pin is a guard, not only a convenience: a change
    -whose own `preflight` and `ship` ran could edit them and so ease its own landing's signals, so never
    -undo it. To run the change's own `ship`, ship it by hand. Skill text has no handoff:
    -`/reload-plugins` it.
    +`scripts/`, `ship`, `drop`, `base`, `resolve`, `sync`, `preflight`, `findings`, `run-cases` and
    +`gate` run from its worktree hand themselves to that worktree's `scripts/sdlc.py` before reading
    +their arguments, so a flag the change adds works, and say so (`ran the change's own code`); close
    +has its own handoff. A change script that crashes hands back to the running copy with a warning,
    +so a half-built script never blocks a stage; one that runs but is wrong is skipped with
    +`SDLC_OWN_SCRIPT=off` before the command. A factory landing runs `ship` and `preflight` from its
    +own version, never the change's, so the landing and the `ship` it runs always agree. The pin is a
    ...
    </persisted-output>

### Call 3

Command:
    S=$(mktemp -d) && cat > $S/verify.py <<'EOF'
    import re, subprocess
    files = ["docs/REFERENCE.md", "plugins/factory/README.md", "plugins/factory/skills/build/SKILL.md"]
    for f in files:
        old = subprocess.run(["git", "show", "HEAD:" + f], capture_output=True, text=True, check=True).stdout
        new = open(f, encoding="utf-8").read()
        words = lambda t: [w for l in t.split("\n") for w in re.sub(r"^\s*(>\s*)+", "", l).split()]
        def blocks(t):
            # paragraph/list/fence structure: starts of blocks, to catch a rewrap that makes a new one
            out, prev = [], ""
            for l in t.split("\n"):
                s = l.lstrip()
                if re.match(r"([-*+]\s|\d+[.)]\s|#{1,6}\s|\||```|~~~)", s) or (s and not prev.strip()):
                    out.append((len(l) - len(s), s.split()[0]))
                prev = l
            return out
        def fences(t):
            return re.findall(r"^[ \t]*```.*?^[ \t]*```", t, re.M | re.S)
        long = [(i, len(l), l[:60]) for i, l in enumerate(new.split("\n"), 1) if len(l) > 100]
        print(f, "words_equal", words(old) == words(new), "blocks_equal", blocks(old) == blocks(new),
              "fences_equal", fences(old) == fences(new), "old_long", sum(len(l) > 100 for l in old.split("\n")), "new_long", len(long))
        for i, n, h in long:
            print("   ", i, n, h)
    EOF
    cd <path-to-clone>/.claude/worktrees/304-docs-followups && python3 -I $S/verify.py; echo "S=$S"
Exit: 0
Output:
        488 108 | `reviewer-ux` | how it works for a person: the task, empty
        489 145 | `reviewer-docs` | whether the docs still tell the truth af
        491 110 | `resolver` | resolves a landing train's conflicted files,
        569 101   notes.md                      - [ ] lines for what the las
        848 113 | Change | Tier | Build rounds | Ran in the rounds | The lan
        850 155 | 124 | 1 | 2 | code, ui, ux on haiku | ui: a heading outran
        851 153 | 125 | 1 | 1 | code on haiku | behaviour: "no gate configur
        852 139 | 129 | 2 | 1 | code, test on sonnet | test: no test for a r
        853 124 | 131 | 1 | 1 | code on haiku | nothing; its landing gate fa
    plugins/factory/skills/build/SKILL.md words_equal True blocks_equal True fences_equal True old_long 34 new_long 9
        3 1270 description: Add one change to the factory's supervisor, thi
        4 132 argument-hint: "[NNN — the change to add, or one or more reg
        433 104 uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/fact
        524 116 uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/fact
        558 107    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/f
        622 114      uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts
        659 194      uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts
        684 111      uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts
        748 119      uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts
    S=<tmp>/tmp.qkB1EvDitl

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/304-docs-followups && grep -nE 'sdlc:ship|sdlc-factory:land' plugins/factory/agents/*.md; grep -n -A14 '^OWN_SCRIPT_CMDS' scripts/sdlc.py
Exit: 0
Output:
    plugins/factory/agents/reviewer-behaviour.md:54:written. The landing runs them (`factory.py accept` at `/sdlc-factory:land`, `sdlc.py accept` at
    plugins/factory/agents/reviewer-behaviour.md:55:`/sdlc:ship` for a change shipped by hand), after a person has seen each one.
    plugins/factory/agents/reviewer-test.md:51:  `/sdlc-factory:land`, `sdlc.py accept` at `/sdlc:ship` for a change shipped by hand) after a
    plugins/factory/agents/reviewer-ui.md:12:reads it in the next round; a person reads it at the landing, `/sdlc-factory:land`'s question (or
    plugins/factory/agents/reviewer-ui.md:13:`/sdlc:ship`, for a change shipped by hand). You never commit, push, merge, switch branch or edit
    6125:OWN_SCRIPT_CMDS = (
    6126-    "ship", "drop", "base", "resolve", "sync", "preflight", "findings", "run-cases", "gate",
    6127-)  # fmt: skip
    6128-OWN_RAN = "the change's own code"
    6129-
    6130-
    6131-def _own_script(root: Path) -> Path | None:
    6132-    """The change's own `scripts/sdlc.py` when this command should run it: in the plugin's own
    6133-    repo (`_own_repo()`, read from its files, so never a host), from a change's checkout whose
    6134-    branch edits `scripts/` against its merge base with the base branch, when that copy isn't the
    6135-    one running. None otherwise, and on any failure: a handoff is never a refusal."""
    6136-    try:
    6137-        if os.environ.get(OWN_SCRIPT_ENV):
    6138-            return None
    6139-        if not DIR_RE.match(_git(root, "branch", "--show-current") or ""):

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/304-docs-followups && git diff -- plugins/factory/agents tests
Exit: 0
Output:
    +++ b/tests/test_skills.py
    @@ -1608,7 +1608,7 @@ def test_the_build_verifies_before_rework_and_states_its_depths() -> None:
         assert "Address every KEPT line" in step3 and "snapshot <NNN> --round <N>" in step3
         assert "## Reconsider the approach" in step3
         wait = build.split("## Step 2")[1].split("## Step 3")[0]
    -    question = " ".join(wait.split())
    +    question = " ".join(w for w in wait.split() if w != ">")  # the quoted question, unwrapped
         assert (
             "<reviewers> review it in up to <rounds> rounds (or <light reviewers> in up to "
             "<light rounds>, plus one docs-only round when the last keeps only doc changes, when the "
    @@ -1637,7 +1637,8 @@ def test_the_script_gates_each_build_before_any_reviewer() -> None:
         step3 = build.content.split("## Step 3")[1].split("## Step 4")[0]
         assert step3.index("**`gate`**") < step3.index("**`fix`**") < step3.index("**`review`**")
         assert "factory.py gate <NNN>" in step3 and "agent <NNN> --task fix" in step3
    -    wait = " ".join(build.content.split("## Step 2")[1].split("## Step 3")[0].split())
    +    step2 = build.content.split("## Step 2")[1].split("## Step 3")[0]
    +    wait = " ".join(w for w in step2.split() if w != ">")  # the quoted question, unwrapped
         clause = (
             "the builder plans and builds it, the base branch's gate <command> runs on each build "
             "before any reviewer (up to 2 fixes a round), <reviewers> review it"

### Call 6

Command:
    S=$(mktemp -d) && cat > $S/ctx.py <<'EOF'
    import subprocess, re
    for f, targets in {"docs/REFERENCE.md": [34, 265, 1147, 1264], "plugins/factory/README.md": [89, 569]}.items():
        opened = None
        for i, l in enumerate(open(f, encoding="utf-8").read().split("\n"), 1):
            s = l.strip()
            if s.startswith("```"):
                opened = None if opened and set(s) == {"`"} and len(s) >= opened[1] else (opened or (i, len(s) - len(s.lstrip("`"))))
            if i in targets:
                print(f, i, "inside fence opened at", opened and opened[0])
    # quote markers: every rewrapped '>' paragraph keeps '>' on each of its lines
    for f in ["docs/REFERENCE.md", "plugins/factory/README.md", "plugins/factory/skills/build/SKILL.md"]:
        prev = ""
        lazy = []
        for i, l in enumerate(open(f, encoding="utf-8").read().split("\n"), 1):
            if prev.lstrip().startswith(">") and l.strip() and not l.lstrip().startswith(">"):
                lazy.append(i)
            prev = l
        print(f, "lines continuing a quote without a marker:", lazy)
    EOF
    python3 -I $S/ctx.py
Exit: 0
Output:
    docs/REFERENCE.md 34 inside fence opened at 28
    docs/REFERENCE.md 265 inside fence opened at 263
    docs/REFERENCE.md 1147 inside fence opened at 1146
    docs/REFERENCE.md 1264 inside fence opened at 1259
    plugins/factory/README.md 89 inside fence opened at 87
    plugins/factory/README.md 569 inside fence opened at 530
    docs/REFERENCE.md lines continuing a quote without a marker: []
    plugins/factory/README.md lines continuing a quote without a marker: []
    plugins/factory/skills/build/SKILL.md lines continuing a quote without a marker: []

### Call 7

Command:
    uv run --group dev pytest -q tests/test_registry.py::test_contributing_names_every_own_script_command tests/test_skills.py::test_the_build_verifies_before_rework_and_states_its_depths tests/test_skills.py::test_the_script_gates_each_build_before_any_reviewer tests/test_update.py::test_reference_says_the_hook_carries_setup_s_line
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ....                                                                     [100%]
    4 passed in 0.23s

### Call 8

Command:
    grep -nE '@command\("accept"|def cmd_accept' plugins/factory/scripts/factory.py; git status --short
Exit: 0
Output:
    7461:def cmd_accept(root: Path, ident: str) -> int:
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/approver.md
     M plugins/factory/agents/arbiter.md
     M plugins/factory/agents/builder.md
     M plugins/factory/agents/reviewer-behaviour.md
     M plugins/factory/agents/reviewer-code.md
     M plugins/factory/agents/reviewer-docs.md
     M plugins/factory/agents/reviewer-test.md
     M plugins/factory/agents/reviewer-ui.md
     M plugins/factory/agents/reviewer-ux.md
     M plugins/factory/skills/build/SKILL.md
     M tests/test_registry.py
     M tests/test_skills.py
    ?? .sdlc/work/304-docs-followups/

### Call 9

Command:
    awk '/^[ \t]*```/{open=!open; next} length($0)>100 && !open && !/^[ \t]*\|/{print FILENAME":"FNR}' plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    plugins/factory/skills/build/SKILL.md:3
    plugins/factory/skills/build/SKILL.md:4
    plugins/factory/skills/build/SKILL.md:418

### Call 10

Command:
    python3 -I <tmp>/tmp.qkB1EvDitl/verify.py
Exit: 0
Output:
        487 118 | `reviewer-ui` | how the change looks: theme fit, spacing,
        488 108 | `reviewer-ux` | how it works for a person: the task, empty
        489 145 | `reviewer-docs` | whether the docs still tell the truth af
        491 110 | `resolver` | resolves a landing train's conflicted files,
        569 101   notes.md                      - [ ] lines for what the las
        848 113 | Change | Tier | Build rounds | Ran in the rounds | The lan
        850 155 | 124 | 1 | 2 | code, ui, ux on haiku | ui: a heading outran
        851 153 | 125 | 1 | 1 | code on haiku | behaviour: "no gate configur
        852 139 | 129 | 2 | 1 | code, test on sonnet | test: no test for a r
        853 124 | 131 | 1 | 1 | code on haiku | nothing; its landing gate fa
    plugins/factory/skills/build/SKILL.md words_equal True blocks_equal True fences_equal True old_long 34 new_long 9
        3 1270 description: Add one change to the factory's supervisor, thi
        4 132 argument-hint: "[NNN — the change to add, or one or more reg
        433 104 uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/fact
        524 116 uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/fact
        558 107    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/f
        622 114      uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts
        659 194      uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts
        684 111      uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts
        748 119      uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts

### Call 11

Command:
    awk '/^[ \t]*```/{open=!open; next} length($0)>100 && !open && !/^[ \t]*\|/{print FILENAME":"FNR}' docs/REFERENCE.md plugins/factory/README.md
Exit: 0
Output:
    docs/REFERENCE.md:577
    docs/REFERENCE.md:687
    docs/REFERENCE.md:713
    docs/REFERENCE.md:714
    docs/REFERENCE.md:717
    docs/REFERENCE.md:724
    docs/REFERENCE.md:725
    docs/REFERENCE.md:749
    docs/REFERENCE.md:771
    docs/REFERENCE.md:903
    docs/REFERENCE.md:921
    docs/REFERENCE.md:978
    docs/REFERENCE.md:1849
    plugins/factory/README.md:438
    plugins/factory/README.md:793

### Call 12

Command:
    grep -niE 'review|sdlc:reviewer' plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    129:change landed with paths no review read says so on its commit (`Sdlc-Landed: by=person
    130:unreviewed=<n>`). A conflict resolved while landing is seen once every reviewer at the run's depth
    132:complete build round's reviewers read its files as they now stand. The script decides both;
    141:> `Land <n> changes in this order, <NNN-slug, NNN-slug>, each shipped with its approver's impact as shown, or the one you give, its acceptance checks run as shown, and again as stacked, its person's steps run or confirmed by you as show
    147:exactly as printed, as the `preview` of each yes option, so what the yes files and confirms is in
    148:the dialog itself, not only above it. A preview past 40 lines keeps its approving part and ends
    152:right after what the preview holds, and stop.
    243:  `replayed`, so only `resolve <NNN> --continue` runs. A resolved conflict is reviewed again by
    244:  every reviewer at the run's depth, and **a change in a batch that passed itself closes only once that review
    247:  a train of one included, on the commit that lands, before any reviewer reads any change,
    253:  path matching its `build_when`, `build_when` unset or not a valid regex, or a `[review]
    266:- **`review`**, **`arbitrate`**, **`mend`**: the change's landing round, as `land-verdicts` reads it:
    267:  each missing reviewer, started together (`agent <NNN> --task land-review --role <role>`), the
    272:  that fails is the landing round's to read, an ejection with `cause` `review`.
    280:  is above it on the fixed commit, so the tip's gate and every reviewer at the run's depth read it.
    283:  and the review as for any fix; with no such answer, an empty fix still stops.
    291:  only the register it rebases each change as it closes, with no new gate or review.
    294:`cause` (`review`: a landing review that kept a change, a reply still unreadable after its one
    372:  the train's landing agent, reviewed again.
    375:- Writing or editing a review, a verification or a decision an agent didn't return.

### Call 13

Command:
    grep -nE 'reviews the diff again|with its own review|review rounds stand in' plugins/factory/agents/arbiter.md plugins/factory/agents/approver.md plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
    plugins/factory/agents/arbiter.md:53:that wasn't, since the landing reviews the diff again either way.
    plugins/factory/agents/approver.md:13:and the landing shows it with its own review before a person approves the commit. Nothing reaches
    plugins/factory/skills/land/SKILL.md:21:approval. The factory's review rounds stand in for ship's review: the reviewers checked each


# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 254d437f-a1c6-4103-a49d-08c9ff23ad53
Task: land-review

### Call 1

Command:
    git log --oneline 7e2a46259b490e770a5a5290b949240c5a2f4643..HEAD && git diff --stat 7e2a46259b490e770a5a5290b949240c5a2f4643...HEAD && ls -R .sdlc/work/304-docs-followups && git status --short
Exit: 0
Output:
    docs.md

    .sdlc/work/304-docs-followups/runs:
    approver.sessions
    arbiter.sessions
    builder.sessions
    costs.jsonl
    land-step.md
    land-times.jsonl
    mend-causes
    mended
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    step.md
     M .sdlc/work/304-docs-followups/build/land-accept.md
     M .sdlc/work/304-docs-followups/runs/land-step.md
     M .sdlc/work/304-docs-followups/runs/land-times.jsonl
     M .sdlc/work/304-docs-followups/runs/reviewer-behaviour.sessions
    ?? .sdlc/work/304-docs-followups/build/land-1.gate.md

### Call 2

Command:
    cat .sdlc/work/304-docs-followups/plan.md; ls .sdlc/work/304-docs-followups/decisions.md 2>/dev/null; git diff 7e2a46259b490e770a5a5290b949240c5a2f4643...HEAD -- tests plugins/factory/agents docs/CONTRIBUTING.md
Exit: 0
Output:
    +++ b/tests/test_skills.py
    @@ -1609,7 +1609,7 @@ def test_the_build_verifies_before_rework_and_states_its_depths() -> None:
         assert "Address every KEPT line" in step3 and "snapshot <NNN> --round <N>" in step3
         assert "## Reconsider the approach" in step3
         wait = build.split("## Step 2")[1].split("## Step 3")[0]
    -    question = " ".join(wait.split())
    +    question = " ".join(w for w in wait.split() if w != ">")  # the quoted question, unwrapped
         assert (
             "<reviewers> review it in up to <rounds> rounds (or <light reviewers> in up to "
             "<light rounds>, plus one docs-only round when the last keeps only doc changes, when the "
    @@ -1638,7 +1638,8 @@ def test_the_script_gates_each_build_before_any_reviewer() -> None:
         step3 = build.content.split("## Step 3")[1].split("## Step 4")[0]
         assert step3.index("**`gate`**") < step3.index("**`fix`**") < step3.index("**`review`**")
         assert "factory.py gate <NNN>" in step3 and "agent <NNN> --task fix" in step3
    -    wait = " ".join(build.content.split("## Step 2")[1].split("## Step 3")[0].split())
    +    step2 = build.content.split("## Step 2")[1].split("## Step 3")[0]
    +    wait = " ".join(w for w in step2.split() if w != ">")  # the quoted question, unwrapped
         clause = (
             "the builder plans and builds it, the base branch's gate <command> runs on each build "
             "before any reviewer (up to 2 fixes a round), <reviewers> review it"

### Call 3

Command:
    cat .sdlc/work/304-docs-followups/reviews/round-2/behaviour.md .sdlc/work/304-docs-followups/build/land-accept.md; cat .sdlc/work/304-docs-followups/findings.md | head -130; grep -n "OWN_SCRIPT_CMDS" -A6 scripts/sdlc.py | head -30
Exit: 0
Output:
    Evidence: plugins/factory/agents/approver.md:3
    Class: docs review, round 1
    Disposition: minor
    Reason: weighed low value: below the factory's filing bar
    By: docs
    6125:OWN_SCRIPT_CMDS = (
    6126-    "ship", "drop", "base", "resolve", "sync", "preflight", "findings", "run-cases", "gate",
    6127-)  # fmt: skip
    6128-OWN_RAN = "the change's own code"
    6129-
    6130-
    6131-def _own_script(root: Path) -> Path | None:
    --
    12307:    if len(sys.argv) > 1 and sys.argv[1] in OWN_SCRIPT_CMDS and (own := _own_script(repo_root())):
    12308-        code = _run_own(own, sys.argv[1:])
    12309-        if code is not None:
    12310-            return code
    12311-    args = ap.parse_args()
    12312-    root = repo_root()
    12313-    # State, the lock and the worktree list belong to the main checkout; change folders are found

### Call 4

Command:
    S=$(mktemp -d) && echo "$S" && cat > "$S/v.py" <<'EOF'
    import re, subprocess

    BASE = "7e2a46259b490e770a5a5290b949240c5a2f4643"
    FILES = ["docs/REFERENCE.md", "plugins/factory/README.md", "plugins/factory/skills/build/SKILL.md"]
    MARK = re.compile(r"(#{1,6}|[-*+]|\d+[.)]|\||```.*|~~~.*|=+|-+)$")


    def read(rev, f):
        return subprocess.run(["git", "show", f"{rev}:{f}"], capture_output=True, text=True, check=True).stdout


    def shape(text):
        """words (quote markers dropped), line-leading block markers, paragraph and quote starts, fences"""
        words, marks, breaks, fences, fence = [], [], [], [], False
        blank, quoted = True, False
        for line in text.split("\n"):
            if line.lstrip().startswith("```"):
                fence = not fence
                fences.append(line)
            elif fence:
                fences.append(line)
            q = line.lstrip().startswith(">")
            toks = [t for t in line.split() if t != ">"]
            if not toks:
                blank = True
                continue
            if blank:
                breaks.append(len(words))
            if q != quoted:
                marks.append((len(words), "quote" if q else "unquote"))
            if MARK.match(toks[0]):
                marks.append((len(words), toks[0]))
            words += toks
            blank, quoted = False, q
        return words, marks, breaks, fences


    def long_prose(text):
        out, fence, lines = [], False, text.split("\n")
        start = lines.index("---", 1) + 1 if lines[0] == "---" else 0
        for n in range(start, len(lines)):
            s = lines[n].lstrip()
            if s.startswith("```"):
                fence = not fence
            elif not fence and not s.startswith("|") and len(lines[n]) > 100:
                out.append(n + 1)
        return out


    for f in FILES:
        a, b = shape(read(BASE, f)), shape(read("HEAD", f))
        print(f, "words/markers/paragraphs/fences same:", [x == y for x, y in zip(a, b)])
        print("  long prose lines before:", len(long_prose(read(BASE, f))), "after:", long_prose(read("HEAD", f)))
    EOF
    python3 -I "$S/v.py"
Exit: 0
Output:
    <tmp>/tmp.AyNC6GyGmG
    docs/REFERENCE.md words/markers/paragraphs/fences same: [True, True, True, True]
      long prose lines before: 53 after: []
    plugins/factory/README.md words/markers/paragraphs/fences same: [True, True, True, True]
      long prose lines before: 19 after: []
    plugins/factory/skills/build/SKILL.md words/markers/paragraphs/fences same: [True, True, True, True]
      long prose lines before: 25 after: []

### Call 5

Command:
    grep -n "/sdlc:ship" plugins/factory/agents/*.md
Exit: 0
Output:
    plugins/factory/agents/approver.md:3:description: Reads one change's spec, plan, diff, every review round and notes.md after the factory's last round, and recommends READY or ESCALATE with the reasons, for the person who decides at the land
    plugins/factory/agents/approver.md:10:You give the person at the landing, `/sdlc-factory:land`'s question (or `/sdlc:ship`, for a
    plugins/factory/agents/approver.md:14:the batch carries a risk signal and otherwise lands on its own; `/sdlc:ship` shows it with its own
    plugins/factory/agents/approver.md:137:  a bug on any other item keeps the change out of the landing, for `/sdlc:ship`.
    plugins/factory/agents/approver.md:148:  subject covers none of the paths, keeps the change out of the landing, for `/sdlc:ship`.
    plugins/factory/agents/reviewer-docs.md:13:reads it at the landing, `/sdlc-factory:land`'s question (or `/sdlc:ship`, for a change shipped by
    plugins/factory/agents/reviewer-ux.md:13:it at the landing, `/sdlc-factory:land`'s question (or `/sdlc:ship`, for a change shipped by hand).
    plugins/factory/agents/arbiter.md:13:reads what you dropped at the landing, `/sdlc-factory:land`'s question (or `/sdlc:ship`, for a
    plugins/factory/agents/arbiter.md:54:stands on the factory's rounds; only a change shipped by hand is reviewed again, at `/sdlc:ship`.
    plugins/factory/agents/builder.md:3:description: Plans and implements one change in its own worktree, from its approved spec (or a Tier 1 intent's Approach), test first, in small slices, then reworks it from the reviewers' findings. Run by
    plugins/factory/agents/builder.md:15:`/sdlc:ship`, for a change shipped by hand), which makes the change's single commit. So
    plugins/factory/agents/builder.md:88:> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    plugins/factory/agents/reviewer-behaviour.md:13:a person reads your evidence at the landing, `/sdlc-factory:land`'s question (or `/sdlc:ship`, for
    plugins/factory/agents/reviewer-behaviour.md:55:`/sdlc:ship` for a change shipped by hand), after a person has seen each one.
    plugins/factory/agents/reviewer-code.md:16:`/sdlc:ship`, for a change shipped by hand). You never commit, push, merge, switch branch or edit
    plugins/factory/agents/reviewer-test.md:51:  `/sdlc-factory:land`, `sdlc.py accept` at `/sdlc:ship` for a change shipped by hand) after a
    plugins/factory/agents/reviewer-ui.md:13:`/sdlc:ship`, for a change shipped by hand). You never commit, push, merge, switch branch or edit

### Call 6

Command:
    uv run --group dev pytest -q tests/test_registry.py::test_contributing_names_every_own_script_command tests/test_skills.py::test_the_build_verifies_before_rework_and_states_its_depths tests/test_skills.py::test_the_script_gates_each_build_before_any_reviewer
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ...                                                                      [100%]
    3 passed in 0.21s

### Call 7

Command:
    grep -nE "review rounds stand in|approves itself|@command\(\"accept\"|def cmd_accept" plugins/factory/skills/land/SKILL.md plugins/factory/scripts/factory.py plugins/factory/scripts/landing.py
Exit: 0
Output:
    plugins/factory/skills/land/SKILL.md:21:approval. The factory's review rounds stand in for ship's review: the reviewers checked each
    plugins/factory/skills/land/SKILL.md:118:**With `clear` true, the WAIT approves itself.** Say so, `the batch is clear: landing without
    plugins/factory/scripts/factory.py:7748:def cmd_accept(root: Path, ident: str) -> int:

### Call 8

Command:
    python3 -I <tmp>/tmp.AyNC6GyGmG/v.py
Exit: 0
Output:
    docs/REFERENCE.md words/markers/paragraphs/fences same: [True, True, True, True]
      long prose lines before: 53 after: []
    plugins/factory/README.md words/markers/paragraphs/fences same: [True, True, True, True]
      long prose lines before: 19 after: []
    plugins/factory/skills/build/SKILL.md words/markers/paragraphs/fences same: [True, True, True, True]
      long prose lines before: 25 after: []


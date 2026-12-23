# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 89b1c591-2542-4410-be50-1dbd99d98f11
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold; ls .sdlc/work/540-fenced-prompts-arent-a-scaffold .sdlc/work/540-fenced-prompts-arent-a-scaffold/build .sdlc/work/540-fenced-prompts-arent-a-scaffold/reviews; git log --oneline -5; git status --short; git diff --stat main...HEAD; echo $SDLC_CPUS
Exit: 0
Output:
    runs

    .sdlc/work/540-fenced-prompts-arent-a-scaffold/build:
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    5620207e File 2026-12-23-15
    3458f14b File 2026-12-23-14
    3e73b7b4 Update 2026-12-23-9
    21eb7825 Close 537-review-a-teammates-pull-request
    a56b3822 The plugin's reviewers draft a review of a teammate's pull request, posted on the person's yes
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/scripts/factory.py
     M scripts/sdlc.py
     M tests/test_factory_agent.py
     M tests/test_sdlc.py
    ?? .sdlc/work/540-fenced-prompts-arent-a-scaffold/
    1

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/.sdlc/work/540-fenced-prompts-arent-a-scaffold; cat intent.md decisions.md plan.md build/round-1.gate.md build/round-1.md; ls runs
Exit: 0
Output:
      - OPTION: add a second prompt outside the fence in `templates/checks.md` — no special case; a host's own copy of the old template would read as written
      - WHY: the intent requires every template to still read as unfilled, and in `checks.md` the fence is the check itself, not an example

    ## Evidence

    ```
    $ uv run --group dev pytest -q tests/test_sdlc.py tests/test_factory_agent.py tests/test_acceptance.py tests/test_defaults.py tests/test_retro.py tests/test_output_checks.py
    $ uv run --group dev ruff check . && uv run --group dev ruff format --check .
    $ git grep -nE "with .<.|more left in a file" -- docs README.md AGENTS.md
    ```
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    owed.md
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    session-start.jsonl
    step.md

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold; git diff HEAD
Exit: 0
Output:
    +    assert not sdlc.is_unfilled(p)
    +
    +
    +def test_is_unfilled_counts_the_prompts_around_a_fence(tmp_path: Path) -> None:
    +    p = tmp_path / "spec.md"
    +    p.write_text(
    +        "# 001 — x · spec\n\n<what it is>\n\n```\n<an example>\n```\n\n<the requirements>\n",
    +        encoding="utf-8",
    +    )
    +    assert sdlc.is_unfilled(p)
    +
    +
    +def test_is_unfilled_reads_the_checks_template_s_fenced_prompt(tmp_path: Path) -> None:
    +    """In `checks.md` the fence holds the check itself, so its prompt there counts."""
    +    p = tmp_path / "checks.md"
    +    p.write_text((REPO / "templates" / "checks.md").read_text(encoding="utf-8"), encoding="utf-8")
    +    assert sdlc.is_unfilled(p)
    +
    +
     # ---------------------------------------------------------------- check / analyze

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold; git grep -nE "PROMPT_RE|is_unfilled|_scaffold\(|UNFILLED|^FENCE_RE" -- scripts plugins/factory/scripts; git grep -nE "def artifact_gaps|def cmd_new\b|def cmd_vet|def cmd_ship\b|add_parser\(\"(new|vet|ship|status)\"" scripts/sdlc.py
Exit: 0
Output:
    scripts/sdlc.py:212:UNFILLED_THRESHOLD = 2
    scripts/sdlc.py:252:FENCE_RE = re.compile(r"^\s*(```|~~~)")
    scripts/sdlc.py:1798:        elif is_unfilled(spec):
    scripts/sdlc.py:1811:        elif is_unfilled(plan) and not (stage == "build" and writing):
    scripts/sdlc.py:1908:def is_unfilled(path: Path) -> bool:
    scripts/sdlc.py:1921:        elif PROMPT_RE.match(line) and (not fenced or path.name == CHECKS):
    scripts/sdlc.py:1923:    return prompts >= UNFILLED_THRESHOLD
    scripts/sdlc.py:1982:    if is_unfilled(path):
    scripts/sdlc.py:2122:    if is_unfilled(path):
    scripts/sdlc.py:2699:        rec["unfilled"] = [n for n in rec["artifacts"] if is_unfilled(folder / n)]
    scripts/sdlc.py:2749:            elif is_unfilled(folder / name) and not (
    scripts/sdlc.py:2767:        if stage != "plan" and is_unfilled(folder / "intent.md"):
    scripts/sdlc.py:2776:        if not is_unfilled(folder / "intent.md"):
    scripts/sdlc.py:3388:    elif is_unfilled(spec):
    scripts/sdlc.py:3795:                created, drafted = folder.name, not is_unfilled(folder / "intent.md")
    scripts/sdlc.py:6956:    return "" if PROMPT_RE.search(reason) else reason
    scripts/sdlc.py:11908:    elif not spec.is_file() or is_unfilled(spec):
    scripts/sdlc.py:12919:        elif is_unfilled(Path(found["path"]) if Path(found["path"]).is_absolute() else root / rel):
    scripts/sdlc.py:12975:    elif is_unfilled(root / rel):
    scripts/sdlc.py:1751:def artifact_gaps(path: Path, home: Path, at: str) -> list[dict]:

### Call 5

Command:
    cd <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold; sed -n 1755,1830p scripts/sdlc.py; sed -n 1975,1990p scripts/sdlc.py; sed -n 2320,2345p plugins/factory/scripts/factory.py; grep -n "sdlc.py. new\|add_argument(\"--tier\"\|add_parser(\"new\"\|add_parser(\"ship\"\|add_parser(\"write-spec\"" scripts/sdlc.py plugins/factory/scripts/factory.py
Exit: 0
Output:
    def _upgraded_spec(root: Path, folder: Path) -> str:
        """The spec.md an upgraded run's `upgrade` wrote, for the build gate's preview: its
        Requirements, or, while it is still the scaffold, that the spec-writer's draft holds them."""
        path = folder / "spec.md"
        text = path.read_text(encoding="utf-8") if path.is_file() else ""
        if _scaffold(text):
            return (
                f"{path.relative_to(root).as_posix()} is still the scaffold upgrade wrote: the "
                "spec-writer's draft holds the requirements"
            )
        return _requirements_preview(text, path.relative_to(root))


    # ---------------------------------------------------------------- the short question (499)
    # A build's, a seed's and a landing's question come in two texts from the one output: `question`,
    # the short form a person reads, and `details`, the long builder's text up to its answers, which
    # `show the details` prints and the yes approves whether or not it was opened; `typed` holds the
    # answers left out of the dialog, still taken when typed.
    DETAILS_ANSWER = "show the details"

### Call 6

Command:
    cd <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold; grep -n -A30 "^def _scaffold_left" scripts/sdlc.py; grep -n -A20 'add_parser("new"\|add_parser("ship"' scripts/sdlc.py | head -40; cat templates/spec.md
Exit: 0
Output:
    <How it works. The pieces and how they connect, the data each one owns, what happens on the edge
    cases the requirements name. Name the existing code you're reusing rather than re-deriving it.>

    ## Contracts touched

    <For each invariant in the repo's policy doc this comes near: what it says, and how this design
    stays inside it. If it needs to *change* one, say so here loudly — that's a policy edit and its own
    decision, not a side effect.>

    ## Alternatives rejected

    <Say what you didn't do and why. This is the section that pays for itself six months later, when
    someone proposes the thing you already thought through. When the intent names an addition, weigh
    the subtraction (removing or changing what's underneath) and say why it wasn't chosen.>

    ## Verification

    <The commands to run and what healthy output looks like. This is what Stage 4 executes and what
    plan.md's Tests section implements.>

### Call 7

Command:
    mktemp -d; cd <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold; grep -n -A25 "^def prompt_lines" scripts/sdlc.py; grep -n -B3 -A30 'sub.add_parser("new"' scripts/sdlc.py | head -50; grep -n 'add_parser("ship"\|"ship",\|add_parser("vet"\|"vet",' scripts/sdlc.py
Exit: 0
Output:
    1731-
    1732-
    1733-def _scaffold_left(text: str, root: Path, name: str) -> list[str]:
    1734-    """The lines of `text` that are a line of `name`'s resolved template prompt, word for word."""
    1735-    try:
    1736-        template = template_path(root, name)[0].read_text(encoding="utf-8")
    1737-    except (OSError, UnicodeDecodeError):
    1738-        return []
    1739-    prompts = prompt_lines(template)
    1740-    return [ln.strip() for ln in _body(text).splitlines() if ln.strip() in prompts]
    1741-
    1742-
    139:    "status", "new", "vet", "ship", "next", "undone", "bugs", "inbox-commit", "intake",
    1695:    "nit": ("ship", "Step 4 — Present findings and the draft commit", "Raised by:"),
    1697:GAP_AT = ("sync", "ship", "vet")
    6766:    "ship",
    8476:    "ship", "drop", "base", "resolve", "sync", "preflight", "findings", "run-cases", "gate",
    11775:        if r["stage"] in (None, "ship", "shipped", "dropped"):
    12768:    "status", "vet", "config", "next", "undone", "checks", "context", "readiness", "unreleased",
    14938:    "vet",

### Call 8

Command:
    S=<tmp>/tmp.mkgbK9w8Hn; W=<path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold; mkdir "$S/host" && cd "$S/host" && git init -q -b main && git commit -q --allow-empty -m init && uv run --quiet --script "$W/scripts/sdlc.py" new reopen-drafts --tier 2 --title "Reopen drafts"; ls -R "$S/host/.claude/worktrees" "$S/host/.sdlc" 2>&1; git -C "$S/host" worktree list
Exit: 0
Output:
      created  <tmp>/tmp.mkgbK9w8Hn/host/.sdlc/work/001-reopen-drafts/intent.md  (plugin template)
      created  <tmp>/tmp.mkgbK9w8Hn/host/.sdlc/work/001-reopen-drafts/spec.md  (plugin template)
      created  <tmp>/tmp.mkgbK9w8Hn/host/.sdlc/work/001-reopen-drafts/plan.md  (plugin template)

    ■ 001-reopen-drafts — tier 2, stage: plan
        next: fill in <tmp>/tmp.mkgbK9w8Hn/host/.sdlc/work/001-reopen-drafts/intent.md (Problem → Outcome, then /sdlc:spec)
    ls: <tmp>/tmp.mkgbK9w8Hn/host/.claude/worktrees: No such file or directory
    <tmp>/tmp.mkgbK9w8Hn/host/.sdlc:
    last-id
    work

    <tmp>/tmp.mkgbK9w8Hn/host/.sdlc/work:
    001-reopen-drafts

    <tmp>/tmp.mkgbK9w8Hn/host/.sdlc/work/001-reopen-drafts:
    intent.md
    plan.md
    spec.md
    <tmp>/tmp.mkgbK9w8Hn/host  19ee3b5 [main]
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold

### Call 9

Command:
    mktemp -d
Exit: 0
Output:
    <tmp>/tmp.sHglLXdhVB

### Call 10

Command:
    cat > <tmp>/tmp.sHglLXdhVB/fill.py <<'EOF'
    import sys
    from pathlib import Path

    d = Path(sys.argv[1])


    def put(name, body):
        p = d / name
        head = p.read_text(encoding="utf-8").split("---\n")[1]
        if name == "intent.md":
            head = head.replace("origin:\n", "origin: self\n")
            if "origin: self" not in head:
                head += "origin: self\n"
        p.write_text(f"---\n{head}---\n\n{body}", encoding="utf-8")


    put("intent.md", "# 001 — Reopen drafts\n\n## Problem\n\nDrafts close.\n\n## Outcome\n\nDrafts reopen.\n")
    put(
        "spec.md",
        "# 001 — Reopen drafts · spec\n\n## Requirements\n\n1. R1. A draft reopens.\n\n## Design\n\n"
        "```markdown\n<what the review says overall>\n<each finding>\n<a verdict>\n```\n",
    )
    put("plan.md", "# 001 — Reopen drafts · plan\n\n## Work order\n\n1. Do it.\n")
    EOF
    cd <tmp>/tmp.mkgbK9w8Hn/host && python3 -I <tmp>/tmp.sHglLXdhVB/fill.py .sdlc/work/001-reopen-drafts && cat .sdlc/work/001-reopen-drafts/intent.md
Exit: 0
Output:
    impact:
    stage: plan
    created: 2026-12-23
    opened: 2026-12-23T11:35Z
    updated: 2026-12-23
    idea:
    depends_on:
    origin: self
    ---

    # 001 — Reopen drafts

    ## Problem

    Drafts close.

    ## Outcome

    Drafts reopen.
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold

### Call 11

Command:
    cd <tmp>/tmp.mkgbK9w8Hn/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py vet 1; echo "exit $?"; uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py status
Exit: 0
Output:
    <tmp>/tmp.mkgbK9w8Hn/host/.sdlc/work — 1 open, 1 total   today: 2026-12-23

    ■ Planned: 0

    ■ Designing: 0

    ■ Building: 0

    ■ Ready: 0

    ■ Landing: 0

    ■ Problems: 0
        none ✅

    ■ Needs you: 1
        001  T2 plan       0d  reopen-drafts                intent plan spec  · touched 0m ago
                                  001 — Reopen drafts
                                  needs you: approve its spec
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold

### Call 12

Command:
    cd <tmp>/tmp.mkgbK9w8Hn/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py vet --strict
Exit: 0
Output:
    ■ Problems: 0
        none ✅
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold

### Call 13

Command:
    cd <tmp>/tmp.mkgbK9w8Hn/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py ship --help
Exit: 0
Output:
    usage: sdlc.py ship [-h] [--leave PATH] [--add PATH] [--fixed IDS]
                        [--through ID] [--confirmed IDS]
                        id

    positional arguments:
      id               the 3-digit id, e.g. 001

    options:
      -h, --help       show this help message and exit
      --leave PATH     a path not to stage, to commit apart; repeatable
      --add PATH       an untracked file outside the change's folder to stage with
                       it; repeatable
      --fixed IDS      the findings a yes approved fixing, `F2,F4`: each must read
                       fixed
      --through ID     the highest finding id the question was asked over
      --confirmed IDS  a factory run's open defaults the yes confirmed as shown,
                       `D2,D3`: ticked
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold

### Call 14

Command:
    cd <tmp>/tmp.mkgbK9w8Hn/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py ship 001
Exit: 1
Output:
    ⚠  001-reopen-drafts's findings.md doesn't say whether Behaviour check ran, and it applies: add `Behaviour check: ran`, or `Behaviour check: skipped, <why>`, to its note and re-run. Not stamping.

### Call 15

Command:
    cd <tmp>/tmp.mkgbK9w8Hn/host && printf '# Findings\n\nBehaviour check: skipped, scratch repo\n' > .sdlc/work/001-reopen-drafts/findings.md && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py ship 001
Exit: 1
Output:
    ⚠  001-reopen-drafts's findings.md doesn't say whether Docs review ran, and it applies: add `Docs review: ran`, or `Docs review: skipped, <why>`, to its note and re-run. Not stamping.

### Call 16

Command:
    cd <tmp>/tmp.mkgbK9w8Hn/host && printf '# Findings\n\nBehaviour check: skipped, scratch repo\nDocs review: skipped, scratch repo\n' > .sdlc/work/001-reopen-drafts/findings.md && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py ship 001
Exit: 1
Output:
    ⚠  001-reopen-drafts/intent.md: impact must be one of major|minor|patch|none, got ''. Say what this change does to someone holding the previous release (the process doc, Releases) and re-run. Not stamping.

### Call 17

Command:
    cd <tmp>/tmp.mkgbK9w8Hn/host && perl -pi -e 's/^impact:.*/impact: patch/' .sdlc/work/001-reopen-drafts/intent.md && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py ship 001
Exit: 0
Output:
    ■ shipped 001-reopen-drafts  (stage: shipped, 2026-12-23): commit .sdlc/work/001-reopen-drafts/ with the change
      staged .sdlc/last-id
      staged .sdlc/work/001-reopen-drafts/findings.md
      staged .sdlc/work/001-reopen-drafts/intent.md
      staged .sdlc/work/001-reopen-drafts/plan.md
      staged .sdlc/work/001-reopen-drafts/spec.md
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold

### Call 18

Command:
    cd <tmp>/tmp.mkgbK9w8Hn/host && perl -ni -e 'print unless /^```/' .sdlc/work/001-reopen-drafts/spec.md && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py vet --strict
Exit: 1
Output:
    ■ Problems: 1
        ⚠  .sdlc/work/001-reopen-drafts: spec.md is still the template at stage: shipped

### Call 19

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py::test_is_unfilled_skips_a_fenced_example tests/test_sdlc.py::test_is_unfilled_counts_the_prompts_around_a_fence tests/test_sdlc.py::test_is_unfilled_reads_the_checks_template_s_fenced_prompt tests/test_factory_agent.py::test_the_scaffold_rule_is_sdlc_s_own
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed in 0.22s

## Run 2

Session: f03681bc-a4b0-425f-87e5-6b169bf74f85
Task: mend
Replaced: 55bb93563f120c70

### Call 1

Command:
    ls .sdlc/work/540-fenced-prompts-arent-a-scaffold .sdlc/work/540-fenced-prompts-arent-a-scaffold/build .sdlc/work/540-fenced-prompts-arent-a-scaffold/reviews/round-1; git log --oneline -5; git status --short; git diff main...HEAD --stat
Exit: 0
Output:
    round-1.files
    round-1.gate.md
    round-1.md

    .sdlc/work/540-fenced-prompts-arent-a-scaffold/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    5620207e File 2026-12-23-15
    3458f14b File 2026-12-23-14
    3e73b7b4 Update 2026-12-23-9
    21eb7825 Close 537-review-a-teammates-pull-request
    a56b3822 The plugin's reviewers draft a review of a teammate's pull request, posted on the person's yes
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/scripts/factory.py
     M scripts/sdlc.py
     M tests/test_factory_agent.py
     M tests/test_sdlc.py
    ?? .sdlc/work/540-fenced-prompts-arent-a-scaffold/

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/.sdlc/work/540-fenced-prompts-arent-a-scaffold && cat intent.md plan.md decisions.md build/round-1.gate.md reviews/round-1/behaviour.md; ls runs
Exit: 0
Output:
    ```
    $ S=<tmp>/tmp.mkgbK9w8Hn; W=<path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold; mkdir "$S/host" && cd "$S/host" && git init -q -b main && git commit -q --allow-empty -m init && uv run --quiet --script "$W/scripts/sdlc.py"
    $ cd <tmp>/tmp.mkgbK9w8Hn/host && python3 -I <tmp>/tmp.sHglLXdhVB/fill.py .sdlc/work/001-reopen-drafts && cat .sdlc/work/001-reopen-drafts/intent.md
    $ cd <tmp>/tmp.mkgbK9w8Hn/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py vet 1; echo "exit $?"; uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prom
    $ cd <tmp>/tmp.mkgbK9w8Hn/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py vet --strict
    $ cd <tmp>/tmp.mkgbK9w8Hn/host && perl -pi -e 's/^impact:.*/impact: patch/' .sdlc/work/001-reopen-drafts/intent.md && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py ship 001
    $ cd <tmp>/tmp.mkgbK9w8Hn/host && perl -ni -e 'print unless /^```/' .sdlc/work/001-reopen-drafts/spec.md && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py vet --strict
    $ cd <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold && uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py::test_is_unfilled_skips_a_fenced_example tests/test_sdlc.py::test_is_unfilled_counts_the_promp
    ```
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    owed.md
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    session-start.jsonl
    step.md
    stopped.md

### Call 3

Command:
    git diff
Exit: 0
Output:
    +    assert not sdlc.is_unfilled(p)
    +
    +
    +def test_is_unfilled_counts_the_prompts_around_a_fence(tmp_path: Path) -> None:
    +    p = tmp_path / "spec.md"
    +    p.write_text(
    +        "# 001 — x · spec\n\n<what it is>\n\n```\n<an example>\n```\n\n<the requirements>\n",
    +        encoding="utf-8",
    +    )
    +    assert sdlc.is_unfilled(p)
    +
    +
    +def test_is_unfilled_reads_the_checks_template_s_fenced_prompt(tmp_path: Path) -> None:
    +    """In `checks.md` the fence holds the check itself, so its prompt there counts."""
    +    p = tmp_path / "checks.md"
    +    p.write_text((REPO / "templates" / "checks.md").read_text(encoding="utf-8"), encoding="utf-8")
    +    assert sdlc.is_unfilled(p)
    +
    +
     # ---------------------------------------------------------------- check / analyze

### Call 4

Command:
    mktemp -d
Exit: 0
Output:
    <tmp>/tmp.DZIf5ewRDe

### Call 5

Command:
    S=<tmp>/tmp.DZIf5ewRDe; W=<path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold; mkdir "$S/host" && cd "$S/host" && git init -q -b main && git commit -q --allow-empty -m init && uv run --quiet --script "$W/scripts/sdlc.py" new reopen-drafts --tier 2 --title "Reopen drafts"; git -C "$S/host" worktree list; ls -R "$S/host/.claude/worktrees/001-reopen-drafts/.sdlc"
Exit: 1
Output:
      created  <tmp>/tmp.DZIf5ewRDe/host/.sdlc/work/001-reopen-drafts/intent.md  (plugin template)
      created  <tmp>/tmp.DZIf5ewRDe/host/.sdlc/work/001-reopen-drafts/spec.md  (plugin template)
      created  <tmp>/tmp.DZIf5ewRDe/host/.sdlc/work/001-reopen-drafts/plan.md  (plugin template)

    ■ 001-reopen-drafts — tier 2, stage: plan
        next: fill in <tmp>/tmp.DZIf5ewRDe/host/.sdlc/work/001-reopen-drafts/intent.md (Problem → Outcome, then /sdlc:spec)
    <tmp>/tmp.DZIf5ewRDe/host  460b251 [main]
    ls: <tmp>/tmp.DZIf5ewRDe/host/.claude/worktrees/001-reopen-drafts/.sdlc: No such file or directory

### Call 6

Command:
    cd <tmp>/tmp.DZIf5ewRDe/host && cat > .sdlc/work/001-reopen-drafts/intent.md <<'EOF'
    ---
    id: 001
    slug: reopen-drafts
    tier: 2
    impact: patch
    stage: plan
    created: 2026-12-23
    origin: self
    ---

    # 001 — Reopen drafts

    ## Problem

    A closed draft cannot be reopened.

    ## Outcome

    A closed draft can be reopened.

    ## Adds or removes

    One command.
    EOF
    cat > .sdlc/work/001-reopen-drafts/spec.md <<'EOF'
    ---
    id: 001
    slug: reopen-drafts
    kind: spec
    ---

    # 001 — Reopen drafts · spec

    ## Requirements

    - R1. `drafts reopen N` prints the report in this layout:

    ```markdown
    <what the review says overall>
    <each finding on its own line>
    ```
    EOF
    printf -- '---\nid: 001\nslug: reopen-drafts\nkind: plan\n---\n\n# 001 — Reopen drafts · plan\n\n## Files to change\n\n- `drafts.py`: the command.\n' > .sdlc/work/001-reopen-drafts/plan.md
Exit: 75
Output:
    540-fenced-prompts-arent-a-scaffold: the machine's slots stayed short for 303.1s, so the command didn't run

### Call 7

Command:
    cd <tmp>/tmp.DZIf5ewRDe/host && printf -- '---\nid: 001\nslug: reopen-drafts\ntier: 2\nimpact: patch\nstage: plan\ncreated: 2026-12-23\norigin: self\n---\n\n# 001 — Reopen drafts\n\n## Problem\n\nA closed draft cannot be reopened.\n\n## Outcome\n\nA closed draft can be reopened.\n\n## Adds or removes\n\nOne command.\n' > .sdlc/work/001-reopen-drafts/intent.md && printf -- '---\nid: 001\nslug: reopen-drafts\nkind: spec\n---\n\n# 001 — Reopen drafts · spec\n\n## Requirements\n\n- R1. `drafts reopen N` prints this layout:\n\n```markdown\n<what the review says overall>\n<each finding on its own line>\n```\n' > .sdlc/work/001-reopen-drafts/spec.md && printf -- '---\nid: 001\nslug: reopen-drafts\nkind: plan\n---\n\n# 001 — Reopen drafts · plan\n\n## Files to change\n\n- `drafts.py`: the command.\n' > .sdlc/work/001-reopen-drafts/plan.md
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold

### Call 8

Command:
    cd <tmp>/tmp.DZIf5ewRDe/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py status; uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py vet --strict
Exit: 1
Output:
    ■ Planned: 0

    ■ Designing: 0

    ■ Building: 0

    ■ Ready: 0

    ■ Landing: 0

    ■ Problems: 1
        ⚠  .sdlc/work/001-reopen-drafts: missing updated:

    ■ Needs you: 1
        001  T2 plan       0d  reopen-drafts                intent plan spec  · touched 0m ago
                                  001 — Reopen drafts
                                  needs you: fix: missing updated:, approve its spec
    ■ Problems: 1
        ⚠  .sdlc/work/001-reopen-drafts: missing updated:

### Call 9

Command:
    cd <tmp>/tmp.DZIf5ewRDe/host && perl -pi -e 's/^(created: .*)$/$1\nupdated: 2026-12-23/' .sdlc/work/001-reopen-drafts/intent.md && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py status && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py vet --strict
Exit: 0
Output:
    ■ Planned: 0

    ■ Designing: 0

    ■ Building: 0

    ■ Ready: 0

    ■ Landing: 0

    ■ Problems: 0
        none ✅

    ■ Needs you: 1
        001  T2 plan       0d  reopen-drafts                intent plan spec  · touched 0m ago
                                  001 — Reopen drafts
                                  needs you: approve its spec
    ■ Problems: 0
        none ✅
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold

### Call 10

Command:
    cd <tmp>/tmp.DZIf5ewRDe/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py ship 001
Exit: 1
Output:
    ⚠  001-reopen-drafts's findings.md doesn't say whether Behaviour check ran, and it applies: add `Behaviour check: ran`, or `Behaviour check: skipped, <why>`, to its note and re-run. Not stamping.

### Call 11

Command:
    cd <tmp>/tmp.DZIf5ewRDe/host && printf '# Findings\n\nBehaviour check: skipped, scratch repo\nDocs review: skipped, scratch repo\n' > .sdlc/work/001-reopen-drafts/findings.md && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py ship 001
Exit: 0
Output:
    ■ shipped 001-reopen-drafts  (stage: shipped, 2026-12-23): commit .sdlc/work/001-reopen-drafts/ with the change
      staged .sdlc/last-id
      staged .sdlc/work/001-reopen-drafts/findings.md
      staged .sdlc/work/001-reopen-drafts/intent.md
      staged .sdlc/work/001-reopen-drafts/plan.md
      staged .sdlc/work/001-reopen-drafts/spec.md
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold

### Call 12

Command:
    cd <tmp>/tmp.DZIf5ewRDe/host && perl -ni -e 'print unless /^```/' .sdlc/work/001-reopen-drafts/spec.md && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py vet --strict
Exit: 1
Output:
    ■ Problems: 1
        ⚠  .sdlc/work/001-reopen-drafts: spec.md is still the template at stage: shipped

### Call 13

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py::test_is_unfilled_skips_a_fenced_example tests/test_sdlc.py::test_is_unfilled_counts_the_prompts_around_a_fence tests/test_sdlc.py::test_is_unfilled_reads_the_checks_template_s_fenced_prompt tests/test_factory_agent.py::test_the_scaffold_rule_is_sdlc_s_own
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed in 0.15s

## Run 3

Session: 66e38f63-f01d-4a55-816b-1f9acf353a3d
Task: reask
Replaced: 3da41220d00e8560

### Call 1

Command:
    ls -R .sdlc/work/540-fenced-prompts-arent-a-scaffold && git log --oneline -5 && git status --short && echo "TMPDIR=$TMPDIR" && ls -d "${TMPDIR%/}"/tmp.DZIf5ewRDe
Exit: 75
Output:
    540-fenced-prompts-arent-a-scaffold: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 2

Command:
    ls -R <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/.sdlc/work/540-fenced-prompts-arent-a-scaffold
Exit: 0
Output:
    <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/.sdlc/work/540-fenced-prompts-arent-a-scaffold/reviews/round-1:
    behaviour.md
    code.md
    docs.md

    <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/.sdlc/work/540-fenced-prompts-arent-a-scaffold/runs:
    builder.sessions
    costs.jsonl
    machine-use.jsonl
    machine-waits.jsonl
    mend-causes
    mended
    never-ran.jsonl
    owed.md
    reviewer-behaviour.sessions
    reviewer-code.sessions
    reviewer-docs.sessions
    session-start.jsonl
    step.md
    stopped.md

### Call 3

Command:
    mktemp -d
Exit: 0
Output:
    <tmp>/tmp.oeIegz9wyM

### Call 4

Command:
    S=<tmp>/tmp.oeIegz9wyM; W=<path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold; mkdir "$S/host" && cd "$S/host" && git init -q -b main && git commit -q --allow-empty -m init && uv run --quiet --script "$W/scripts/sdlc.py" new reopen-drafts --tier 2 --title "Reopen drafts"
Exit: 0
Output:
      created  <tmp>/tmp.oeIegz9wyM/host/.sdlc/work/001-reopen-drafts/intent.md  (plugin template)
      created  <tmp>/tmp.oeIegz9wyM/host/.sdlc/work/001-reopen-drafts/spec.md  (plugin template)
      created  <tmp>/tmp.oeIegz9wyM/host/.sdlc/work/001-reopen-drafts/plan.md  (plugin template)

    ■ 001-reopen-drafts — tier 2, stage: plan
        next: fill in <tmp>/tmp.oeIegz9wyM/host/.sdlc/work/001-reopen-drafts/intent.md (Problem → Outcome, then /sdlc:spec)
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold

### Call 5

Command:
    cd <tmp>/tmp.oeIegz9wyM/host && printf -- '---\nid: 001\nslug: reopen-drafts\ntier: 2\nimpact: patch\nstage: plan\ncreated: 2026-12-23\nupdated: 2026-12-23\norigin: self\n---\n\n# 001 — Reopen drafts\n\n## Problem\n\nA closed draft cannot be reopened.\n\n## Outcome\n\nA closed draft can be reopened.\n\n## Adds or removes\n\nOne command.\n' > .sdlc/work/001-reopen-drafts/intent.md && printf -- '---\nid: 001\nslug: reopen-drafts\nkind: spec\n---\n\n# 001 — Reopen drafts · spec\n\n## Requirements\n\n- R1. `drafts reopen N` prints this layout:\n\n```markdown\n<what the review says overall>\n<each finding on its own line>\n```\n' > .sdlc/work/001-reopen-drafts/spec.md && printf -- '---\nid: 001\nslug: reopen-drafts\nkind: plan\n---\n\n# 001 — Reopen drafts · plan\n\n## Files to change\n\n- `drafts.py`: the command.\n' > .sdlc/work/001-reopen-drafts/plan.md
Exit: 0
Output:
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold

### Call 6

Command:
    cd <tmp>/tmp.oeIegz9wyM/host && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py status && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py vet --strict
Exit: 0
Output:
    ■ Planned: 0

    ■ Designing: 0

    ■ Building: 0

    ■ Ready: 0

    ■ Landing: 0

    ■ Problems: 0
        none ✅

    ■ Needs you: 1
        001  T2 plan       0d  reopen-drafts                intent plan spec  · touched 0m ago
                                  001 — Reopen drafts
                                  needs you: approve its spec
    ■ Problems: 0
        none ✅
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold

### Call 7

Command:
    cd <tmp>/tmp.oeIegz9wyM/host && printf '# Findings\n\nBehaviour check: skipped, scratch repo\nDocs review: skipped, scratch repo\n' > .sdlc/work/001-reopen-drafts/findings.md && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py ship 001
Exit: 0
Output:
    ■ shipped 001-reopen-drafts  (stage: shipped, 2026-12-23): commit .sdlc/work/001-reopen-drafts/ with the change
      staged .sdlc/last-id
      staged .sdlc/work/001-reopen-drafts/findings.md
      staged .sdlc/work/001-reopen-drafts/intent.md
      staged .sdlc/work/001-reopen-drafts/plan.md
      staged .sdlc/work/001-reopen-drafts/spec.md
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold

### Call 8

Command:
    cd <tmp>/tmp.oeIegz9wyM/host && perl -ni -e 'print unless /^```/' .sdlc/work/001-reopen-drafts/spec.md && uv run --quiet --script <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold/scripts/sdlc.py vet --strict
Exit: 1
Output:
    ■ Problems: 1
        ⚠  .sdlc/work/001-reopen-drafts: spec.md is still the template at stage: shipped

### Call 9

Command:
    uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py::test_is_unfilled_skips_a_fenced_example tests/test_sdlc.py::test_is_unfilled_counts_the_prompts_around_a_fence tests/test_sdlc.py::test_is_unfilled_reads_the_checks_template_s_fenced_prompt tests/test_factory_agent.py::test_the_scaffold_rule_is_sdlc_s_own
Exit: 0
Output:
    ....                                                                     [100%]
    4 passed in 0.20s


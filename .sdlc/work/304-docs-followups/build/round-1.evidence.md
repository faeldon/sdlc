# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: e9df1876-6c27-41c2-8788-387bdeaaf204
Task: build

### Call 1

Command:
    ls .sdlc/work/304-docs-followups && cat .sdlc/work/304-docs-followups/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - CONTRIBUTING's list names every command `OWN_SCRIPT_CMDS` holds, and a test fails when the two
      disagree.
    - Each agent prompt names the landing's question (`/sdlc-factory:land`) as where a person reads its
      work, with `/sdlc:ship` only where a change is shipped by hand; the prompt tests that pin their
      wording are updated to match.
    - Nothing a skill or the script does changes.

    ## Approach

    - Rewrap with no wording change; check each file with the same 100-column rule 295's acceptance
      check used.
    - Add the three commands to CONTRIBUTING's sentence, and a test reading `OWN_SCRIPT_CMDS` against
      it.
    - In each agent prompt, reword the "at `/sdlc:ship`" phrase; run the prompt tests and update any
      recorded prompt copy that changes (as 273 did for `tests/prompts/`).
    - **Moves O5:** the docs and prompts a session reads say what the factory actually does.
    ?? .sdlc/work/304-docs-followups/
    6b28d3ba Close 301-missing-verdict-mends
    c029e2f6 A reply with no verdict or decision line first is mended, not left to a rerun
    15c749d6 File 2026-12-07-32

### Call 2

Command:
    git log --all --oneline | grep -i 295 | head; git show $(git log --format=%H --grep='295' -1 main) --stat | head -30
Exit: 0
Output:
        Sdlc-Coverage: transcripts=2019 stages=build,ship
        Sdlc-Totals: elapsed=62 agent=26 response=4 away=0 blocked=0 stops=3 required=3 target=4 allowance=1 prompts=0 prompt_modes=- harness=0 command=0 ship_runs=0 auto=0 reenter=0 words=4 tools=169 in=214 cache_create=613134 cache_read=74887
        Sdlc-Stage: build segments=1 elapsed=55 agent=0 response=3 response_median=2 away=0 blocked=0 gate=1 question=1 extra=0 prompts=0 reply=approve checks=0 checks_failed=0 edits=code:5,doc:1,plan:1,test:7 words=2 in=4 cache_create=1438 cac
        Sdlc-Stage: ship segments=1 elapsed=7 agent=0 response=1 response_median=1 away=0 blocked=0 gate=1 question=0 extra=0 prompts=0 reply=approve checks=0 checks_failed=0 edits=- words=2 in=2 cache_create=1245 cache_read=674537 out=969
        Sdlc-Role: approver runs=2 agent=1 in=22 cache_create=105520 cache_read=360590 out=11660 model=sonnet edits=0 shell_edits=0 bg=0 tool_errors=0 test_runs=0 broke=0
        Sdlc-Role: arbiter runs=1 agent=0 in=6 cache_create=32866 cache_read=56939 out=2537 model=sonnet edits=0 shell_edits=0 bg=0 tool_errors=0 test_runs=0 broke=0
        Sdlc-Role: builder runs=1 agent=18 in=90 cache_create=115018 cache_read=3822353 out=37569 model=opus edits=14 shell_edits=6 bg=0 tool_errors=0 test_runs=9 broke=0
        Sdlc-Role: reviewer-behaviour runs=4 agent=4 in=56 cache_create=186279 cache_read=911854 out=27175 model=sonnet edits=0 shell_edits=4 bg=0 tool_errors=1 test_runs=5 broke=0
        Sdlc-Role: reviewer-code runs=2 agent=2 in=20 cache_create=105627 cache_read=303817 out=9498 model=sonnet edits=0 shell_edits=0 bg=0 tool_errors=0 test_runs=0 broke=0
        Sdlc-Role: reviewer-docs runs=2 agent=1 in=14 cache_create=65141 cache_read=146946 out=4698 model=sonnet edits=0 shell_edits=0 bg=0 tool_errors=1 test_runs=0 broke=0
        Sdlc-Calls: approver Glob=3 Grep=15 Read=31
        Sdlc-Calls: arbiter Bash:git:status=1 Bash:grep=1
        Sdlc-Calls: builder Bash:cat=1 Bash:git:show=5 Bash:grep=6 Bash:ls=1 Bash:python3=6 Bash:sed=7 Bash:uv=11 Bash:wc=1 Edit=13 Read=4 Write=1
        Sdlc-Calls: reviewer-behaviour Bash:cat=2 Bash:git:diff=3 Bash:git:status=1 Bash:grep=6 Bash:ls=5 Bash:mkdir=1 Bash:sdlc.py:config-=1 Bash:sed=1 Bash:uv=10 Read=9
        Sdlc-Calls: reviewer-code Bash:head=2 Bash:unknown=7 Read=2
        Sdlc-Calls: reviewer-docs Bash:cat=1 Bash:git:diff=1 Bash:git:status=2 Bash:grep=3 Read=2
        Sdlc-Tool: AskUserQuestion calls=3 errors=0 build=2 ship=1
        Sdlc-Tool: Bash:cat calls=4 errors=0 build=4
        Sdlc-Tool: Bash:git:diff calls=4 errors=0 build=2 ship=2
        Sdlc-Tool: Bash:git:show calls=5 errors=0 build=5

### Call 3

Command:
    git show 60e1d2cc^2 --stat 2>/dev/null | head -5; git show 60e1d2cc --stat | head -20; git show 60e1d2cc^:.sdlc/work/295-docs-and-style-paydown/checks.md 2>/dev/null
Exit: 0
Output:
    ## The test files keep only the `# fmt: skip` pragmas notes.md names

    Only adding pragmas back could fail it; the three kept in each file are named in `notes.md`.

    ```sh
    test "$(grep -c 'fmt: skip' tests/test_train.py)" -le 3 && \
    test "$(grep -c 'fmt: skip' tests/test_autopilot.py)" -le 3
    ```

    ## The gate, open-seed, cases and accept steps say to run in the background

    Only removing the sentence could fail it.

    ```sh
    tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF 'can take minutes, so run it with `run_in_background` and read its JSON when it exits, before carrying on' && \
    tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF 'so run it with `run_in_background`, as every `agent` call runs, and read its JSON when it exits' && \
    tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md | grep -qF 'A run takes minutes, so run it with the Bash tool'"'"'s `run_in_background`' && \
    tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md | grep -qF 'Each can take minutes: run it with the Bash tool'"'"'s `run_in_background`'
    ```

### Call 4

Command:
    mkdir -p /tmp/b304 && cat > /tmp/b304/long.py <<'EOF'
    import re, sys
    bad = []
    for f in sys.argv[1:]:
        lines = open(f, encoding="utf-8").read().split("\n")
        fence, front = None, lines[0] == "---"
        for i, l in enumerate(lines[1:] if front else lines, 2 if front else 1):
            if front:
                front = l != "---"
                continue
            m = re.match(r"\s*(`{3,}|~{3,})", l)
            if m:
                if fence is None:
                    fence = m.group(1)
                elif l.strip() == fence:
                    fence = None
                continue
            if fence is None and len(l) > 100 and not l.lstrip().startswith("|"):
                bad.append(f"{f}:{i}: {len(l)}: {l}")
    print("\n".join(bad))
    sys.exit(1 if bad else 0)
    EOF
    python3 -I /tmp/b304/long.py docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/build/SKILL.md
Exit: 1
Output:
    plugins/factory/skills/build/SKILL.md:176: 101: `fast-forwarded`, `rebased` or `resolved`, each with `from`, `head` and `undo`; `held` for a run that
    plugins/factory/skills/build/SKILL.md:177: 140: stopped part way at `stage: build`, or one upgraded to Tier 2 at any stage, which moves nothing, since its rounds were gated and reviewed on
    plugins/factory/skills/build/SKILL.md:208: 143: belongs in **Verification**. If one of those four is missing, send it back once, to the same spec-writer, which keeps its draft in context, and
    plugins/factory/skills/build/SKILL.md:229: 124: Then show the person, naming the change, after its intent as above: the spec draft and its questions, when there is one; the
    plugins/factory/skills/build/SKILL.md:242: 111: measuring; `runs/costs.jsonl`, each run's reported cost and tokens; with a spec draft, `runs/spec-draft.md` and
    plugins/factory/skills/build/SKILL.md:248: 105: run is stopped, its problems and the way on, for the board and `/sdlc:status`; `build/round-<N>.files` by
    plugins/factory/skills/build/SKILL.md:250: 181: resolve; with a `restart`, `decision-<n>.md` and `build/round-<R>.restart.md` by `restart`. Say that the run will ask them about any blocking decision, and that every builder report
    plugins/factory/skills/build/SKILL.md:252: 158: ran it, which the script checks against what the session ran), or the change stops: the behaviour check runs the spec's end-to-end path, and reads `checks.md`
    plugins/factory/skills/build/SKILL.md:284: 127: taken yet, an open change already takes it, or no entry has the id) or an open nit no change takes, an `Issue:` line that isn't
    plugins/factory/skills/build/SKILL.md:289: 107: **S2. Draft the intent** yourself, in this turn, as `/sdlc:intent` drafts one: read `<folder>/entry.md` and
    plugins/factory/skills/build/SKILL.md:296: 109: `[<n>, <m>]`, left empty for none: never work the numbers out yourself), `serves:` (only with a product doc),
    plugins/factory/skills/build/SKILL.md:335: 112: `seed` gave, no base): show them and stop. Its one write is `<folder>/shown`, the hashes of the drafts it showed
    plugins/factory/skills/build/SKILL.md:354: 133: run S3, then S4 again, which asks the ordinary question with the spec and the hold. The draft `intent.md` and `<folder>/decisions.md`
    plugins/factory/skills/build/SKILL.md:371: 638: > `Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command> runs on each build before any reviewer (up to 2 fixes a round), <reviewers> review it in up
    plugins/factory/skills/build/SKILL.md:379: 482: > `Open <id>, <id> and <id> as Tier <t> change NNN-<slug> (NNN if still free when created), serving <O3 (Few stops)>, found here, opening its GitHub issue with this title and intent, in a new
    plugins/factory/skills/build/SKILL.md:481: 114: only while the change is at `stage: plan`, then `stage build`. Then strike the open questions the spec resolved in
    plugins/factory/skills/build/SKILL.md:661: 114:      `question` in its upgraded form, and on a yes run Step 3's `write-spec` and stages, only the moves still owed
    plugins/factory/skills/build/SKILL.md:725: 103:      told each command and asked to run what its claims rest on again), a reviewer's verdict lines that
    plugins/factory/skills/build/SKILL.md:780: 115: those still assumed, each with its reason (the approver's calls, never the person's), and with any still open, that
    plugins/factory/skills/build/SKILL.md:782: 177: to the landing, which the landing's yes confirms as shown, or `decide` takes first); what `carry` added to `notes.md`, the files changed (`git diff --stat` in its worktree), and

### Call 5

Command:
    for f in docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/build/SKILL.md; do echo "$f $(python3 -I /tmp/b304/long.py $f | wc -l)"; done; python3 -I /tmp/b304/long.py plugins/factory/README.md | cut -c1-140
Exit: 0
Output:
    plugins/factory/skills/build/SKILL.md       25
    plugins/factory/README.md:58: 126: the hold alone, with `draft the spec now` beside it, and the hold opens the change with no spec, at `stag
    plugins/factory/README.md:113: 149:   the approver escalated for (its `## Reconsider the approach` note one of them), naming what to look at
    plugins/factory/README.md:122: 105:   changes as one batch, in that order, each shipped with the impact its approver proposed, or the one yo
    plugins/factory/README.md:124: 113:   the nits on its intent's or spec's `Nits taken in:` line retired, committed, and landed as a **train**
    plugins/factory/README.md:128: 170:   The train stacks each change on the one before it, in order, on the base branch; a stack that conflict
    plugins/factory/README.md:136: 161:   `[land] behind` commits behind the base branch is a signal, so you see it before the yes. Then the cha
    plugins/factory/README.md:152: 182:   short wait, a few times, before it stops, and that stop names the lock and never ejects; rerun `/sdlc-
    plugins/factory/README.md:154: 110:   `yes, with a change` and name the change and a fix, and the fix goes to its own builder, is gated, and
    plugins/factory/README.md:173: 106:   stops that change and those after it, and a rebased change runs its acceptance checks again, by the lo
    plugins/factory/README.md:367: 133:   docstring. A verdict or decision that follows prose is read where it stands (`opening()`). A reply wit
    plugins/factory/README.md:718: 121: `mode`, `gate_jobs`, `[park]`, `[models]`, `[land]`, `[autopilot]` and `[ui]` are read from the base bra
    plugins/factory/README.md:871: 112: `handback`, `done` or `stop`, each a row of *The loop's states*); a busy host's park, waited out (`park
    plugins/factory/README.md:872: 129: or cleared past its deadline (`park --clear`); a Tier 1 change upgraded to Tier 2 on your answer (`upgra
    plugins/factory/README.md:876: 112: through one function (`_run_check()`), the only places it runs a host's command (but for `open-seed`, wh
    plugins/factory/README.md:877: 102: `[commands] worktree_setup` once after build's yes, the question naming it, and never under autopilot,
    plugins/factory/README.md:881: 112: brought up to the base before a run (`fresh`, through `sdlc`'s own `base` and `resolve`); a seed's priva
    plugins/factory/README.md:889: 120: `--fix`, once for each change, `--eject` and `--stop`; `train --run`, the loop that takes each step, und
    plugins/factory/README.md:895: 139: approver's judgement of changed checks, `agent --task land-checks`); for the eval and the review, which
    plugins/factory/README.md:900: 163: --json`, `new` and `sync`) and autopilot (`new`, `status --json`, `config`) alone it runs the `sdlc.py`

### Call 6

Command:
    grep -rn "Run the factory on\|as Tier <t> change" tests plugins/factory/tests 2>/dev/null | head; ls plugins/factory; sed -n 365,382p plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    scripts
    skills
    Ask `start`'s `question` literally, as printed; never word your own. The script words it in the
    form this run takes (a spec draft, none, a `restart`, `upgraded`), so what the yes approves is
    what the run does. Its fullest form without a spec draft, each clause there only when the base
    branch's config names what it says (a `[commands] check`, `[review] sensitive` paths, a `[ui]`
    with `serve`, `shoot` and `paths`):

    > `Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command> runs on each build before any reviewer (up to 2 fixes a round), <reviewers> review it in up to <rounds> rounds (or <light reviewers> in up t

    With a spec draft, or `upgraded`, it opens by asking to write the spec and offers `revise a
    requirement` too; with a `restart`, it sends the change back and names the archive and the round.
    For a seed group it opens the change first, every id, its tier, what it serves and where it came
    from, the GitHub issue a yes opens with `ids_from: github`, the worktree and the repo's
    `worktree_setup` command that runs on it, and a Tier 2's spec, then asks the same run:

    > `Open <id>, <id> and <id> as Tier <t> change NNN-<slug> (NNN if still free when created), serving <O3 (Few stops)>, found here, opening its GitHub issue with this title and intent, in a new worktree and branch off <base>, set up by runnin

    A Tier 1 seed's ends `(yes / edit the intent / change the tier / no)`; a Tier 2's leaves its no to
    a dismissed dialog or a typed no. Its answers are *The seed's answers*, above.

### Call 7

Command:
    grep -n "OWN_SCRIPT_CMDS" -r scripts tests | head; grep -n "OWN_SCRIPT_CMDS = " -A8 scripts/sdlc.py; grep -n "own script" -B3 -A8 docs/CONTRIBUTING.md | head -60
Exit: 0
Output:
    6126-    "ship", "drop", "base", "resolve", "sync", "preflight", "findings", "run-cases", "gate",
    6127-)  # fmt: skip
    6128-OWN_RAN = "the change's own code"
    6129-
    6130-
    6131-def _own_script(root: Path) -> Path | None:
    6132-    """The change's own `scripts/sdlc.py` when this command should run it: in the plugin's own
    6133-    repo (`_own_repo()`, read from its files, so never a host), from a change's checkout whose
    61-skills and agents, whether the shared settings, and which of setup's files, or `unknown` and why
    62-when it couldn't tell.
    63-
    64:Before it lands, a change runs its own script where it writes. In this repo, once a change edits
    65-`scripts/`, `ship`, `drop`, `base`, `sync`, `preflight` and `findings` run from its worktree hand
    66-themselves to that worktree's `scripts/sdlc.py` before reading their arguments, so a flag the
    67-change adds works, and say so (`ran the change's own code`); close has its own handoff. A change
    68-script that crashes hands back to the running copy with a warning, so a half-built script never
    69-blocks a stage; one that runs but is wrong is skipped with `SDLC_OWN_SCRIPT=off` before the command.
    70-A factory landing runs `ship` and `preflight` from its own version, never the change's, so the
    71-landing and the `ship` it runs always agree. The pin is a guard, not only a convenience: a change
    72-whose own `preflight` and `ship` ran could edit them and so ease its own landing's signals, so never

### Call 8

Command:
    grep -ln "CONTRIBUTING" tests/*.py; sed -n 1,40p tests/test_registry.py; sed -n 130,150p tests/test_registry.py
Exit: 0
Output:
        monkeypatch.setattr(factory, "repo_root", lambda: tmp_path)
        monkeypatch.setattr(factory, "cmd_config", lambda root: 42)
        monkeypatch.setattr(sys, "argv", ["factory.py", "config"])
        assert factory.main() == 42


    def test_the_permission_lists_name_registered_commands() -> None:
        """R9: every command `READ_ONLY`, `ALLOW_RULES` and `OWN_SCRIPT_CMDS` name is registered."""
        sdlc = _script(SDLC_PY)
        rules = [re.fullmatch(r".*/sdlc\.py (\S+) \*\)", r) for r in sdlc.ALLOW_RULES]
        assert all(rules), sdlc.ALLOW_RULES
        named = [*sdlc.READ_ONLY, *(m.group(1) for m in rules), *sdlc.OWN_SCRIPT_CMDS]
        unknown = sorted(set(named) - set(sdlc.COMMANDS))
        assert not unknown, f"not registered: {unknown}"


    @pytest.mark.parametrize("path", SCRIPTS)
    def test_a_command_registered_twice_is_refused(path: Path) -> None:
        """R10: a second registration of one name fails, naming the command."""
        mod = _load(path, f"registry_twice_{path.stem}")

### Call 9

Command:
    grep -rn "sdlc:ship" plugins/factory/agents plugins/factory/prompts agents | cut -c1-220; ls plugins/factory/prompts tests/prompts 2>/dev/null | head -30
Exit: 0
Output:
    land-fix.md
    land-review.md
    mend.md
    reask.md
    resolve.md
    review.md
    rework.md
    spec.md
    train-resolve.md

    tests/prompts:
    approve-autopilot.txt
    approve-defaults-bare.txt
    approve-defaults-closes.txt
    approve-defaults-sensitive.txt
    approve-defaults.txt
    approve-directed.txt
    approve-exhausted.txt
    approve-irreversible.txt
    approve-person.txt

### Call 10

Command:
    grep -rln "reruns every one from the checkout root" . --include=*.md --include=*.py | grep -v '^./.sdlc/work/[0-9]' | head; grep -rn "sdlc:ship\|at \`/sdlc" tests/test_factory*.py tests/test_agents*.py 2>/dev/null | head -20; ls tests | grep -i -E "agent|prompt"
Exit: 0
Output:
    (eval):1: no matches found: --include=*.md
    (eval):1: no matches found: tests/test_agents*.py
    prompts
    test_factory_agent.py
    test_prompts.py

### Call 11

Command:
    grep -rln "reruns every one from the checkout root" --include='*.md' --include='*.py' . | grep -v '^\./\.sdlc/work/[0-9]' | head; grep -rn "sdlc:ship" tests/*.py | grep -i -E "agent|builder|approver|arbiter|reviewer" | cut -c1-200 | head -20
Exit: 0
Output:
    plugins/factory/agents/builder.md
    templates/checks.md
    tests/test_metrics.py:142:    _write(folder, "s0", [cmd(0, "sdlc:ship"), asst(1, "m1", [tool("Agent", "a1")])])

### Call 12

Command:
    grep -rn "Start the file from\|templates/checks.md\|checks_template\|\"checks.md\"" tests/*.py | head; grep -rn "agents/" tests/test_prompts.py | head; grep -rln "sdlc:ship" tests/prompts | head
Exit: 0
Output:
    tests/test_board.py:103:    _write(two / "checks.md", "# Checks\n\n## lists drafts\n\n```sh\ntrue\n```\n")
    tests/test_board.py:3468:    _write(folder / "checks.md", "# Checks\n\n## It holds\n\n```sh\ntrue\n```\n\n## And this\n\n"
    tests/test_land.py:354:        (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
    tests/test_land.py:504:    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
    tests/test_land.py:534:    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
    tests/test_land.py:837:    (_folder(stepped) / "checks.md").write_text(CHECKS, encoding="utf-8")
    tests/test_land.py:1894:    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")
    tests/test_land.py:1906:    (folder / "checks.md").write_text(CHECKS.replace("true", "pwd; false"), encoding="utf-8")
    tests/test_land.py:1938:    (folder / "checks.md").write_text(CHECKS.replace("true", f"touch {marker}"), encoding="utf-8")
    tests/test_land.py:1963:    (folder / "checks.md").write_text(CHECKS, encoding="utf-8")

### Call 13

Command:
    grep -rn "person reads\|reads it at\|single commit\|recommendation about one change" tests/*.py | head; grep -rn "sdlc:ship\|sdlc-factory:land" plugins/factory/prompts/*.md | cut -c1-200 | head
Exit: 0
Output:
    tests/test_factory_loop.py:379:        # Round 1's ux: the person reads both, so neither says the factory's word for asking again.
    tests/test_land.py:4206:    """133 round 1: the record a person reads on the board says what failed and how to see why;

### Call 14

Command:
    cd <path-to-clone>/.claude/worktrees/304-docs-followups/plugins/factory/agents && sed -n 8,16p arbiter.md; echo ---; sed -n 48,54p arbiter.md; echo ---; sed -n 9,15p reviewer-docs.md; echo ---; sed -n 10,16p reviewer-behaviour.md; sed -n 50,56p reviewer-behaviour.md; echo ---; sed -n 9,15p reviewer-ux.md; echo ---; sed -n 8,14p reviewer-ui.md; echo ---; sed -n 47,53p reviewer-test.md; echo ---; sed -n 11,17p reviewer-code.md; echo ---; sed -n 8,14p approver.md; sed -n 130,148p approver.md
Exit: 0
Output:
    `.sdlc/work/NNN-slug/decision.md`, and `/sdlc:ship` shows it with its own review before a person
    approves the commit. Nothing reaches `main` on your word, and you never commit, push, merge or
    change a file.
      code the change didn't touch) may instead be filed as a bug:
      `- UNDONE: <item text> → bug: <severity>: <path>[, <path>…]: <title>`, its severity one of the
      words in the Bugs section of the repo's process doc (`docs.process` in `.sdlc/config.toml`, else
      the plugin's process guide), judged as `/sdlc:bug` would, and the paths the fault is in. Never
      guess a word: with none that fits, carry it as a seed. A word that isn't the doc's, no paths, or
      a bug on any other item keeps the change out of the landing, for `/sdlc:ship`.
      `/sdlc-factory:land` shows them in its question and writes them on the person's yes; an item
      with no line is carried as a seed titled by its own text, never dropped or filed as a bug.
    - **How to recover**, when the prompt names irreversible paths the diff touches: one line per path
      or group, `- RECOVER: <path or glob>: <the way back>`, the command that reverses it or
      `fix forward:` and what the follow-up change would do. The subject is a path, a directory ending
      in `/`, a glob, a comma-separated list of them, or a brace list (`skills/{intent,spec}/SKILL.md`);
      a `(…)` note after one is ignored. A way back that takes steps ends its line with a colon and
      gives them as a list indented under it, each step on its own line; every indented line is shown
      and committed with the item. Start from `plan.md`'s Rollback, checked against the paths actually
      touched. It goes into the commit as `How to recover:`; a path with no item, or an item whose
      subject covers none of the paths, keeps the change out of the landing, for `/sdlc:ship`.

### Call 15

Command:
    cd <path-to-clone>/.claude/worktrees/304-docs-followups && grep -n "accept" plugins/factory/README.md | cut -c1-240 | head -20
Exit: 0
Output:
    76:  `/sdlc:ship` reviews it as it would any change, with its own gate and acceptance checks, its
    113:  the approver escalated for (its `## Reconsider the approach` note one of them), naming what to look at (`seen`, acknowledged and accepted as built,
    142:  your yes the skill runs each change's acceptance checks and cases behind their own prompts, then
    145:  yes approved, runs each change's acceptance checks again as stacked while its `checks.md` is the
    167:  has seen, a path no review read, a fix made while landing, acceptance checks, skills' cases in
    171:  its one question shows what your yes approves, for each change: each acceptance check's name
    172:  and command, run then through `factory.py accept` behind the harness's own prompt (a failure
    173:  stops that change and those after it, and a rebased change runs its acceptance checks again, by the loop
    180:  accepts as shown, as ship's `wrong` does; each undone note carried to the
    216:the builder's `plan.md` is accepted by your approval of the run**, not read by you in plan mode
    237:- **Records the script vouches for.** Before it writes a gate, build or accept record
    239:  `build/land-accept.md`, and `sdlc.py gate`'s `build/gate.md`), the script appends the record's
    242:  on it, the train stops before copying from it, a hand gate clears nothing, and `gate` and `accept`
    336:  shows each change's steps as `person`, under `Person's steps` right after its acceptance checks,
    339:  batch never passes itself over it, autopilot holds the change for you, and no agent, `accept` or
    542:                                landing gate, build and accept record is
    627:Since it is public, every record is filed in a form the repo's own scan accepts: this machine's
    651:                                           # the base branch; one of acceptEdits, auto,
    814:excludes or the train stops on; one with an acceptance check the read-only list refuses, or with
    892:(`land-verdicts --record` adds a stop and why, a plain line over the tool's words), its acceptance

### Call 16

Command:
    cat templates/plan.md; ls .sdlc/templates 2>/dev/null
Exit: 1
Output:
    ## Work order

    <Numbered steps in dependency order. Each step should end somewhere you could stop, with what it
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>

### Call 17

Command:
    sed -n 55,80p docs/CONTRIBUTING.md; tail -30 tests/test_registry.py
Exit: 0
Output:
        order = list(mod.HELP_ORDER)
        assert len(order) == len(set(order)), "HELP_ORDER names a command twice"
        unknown = sorted(set(order) - set(mod.COMMANDS))
        assert not unknown, f"HELP_ORDER names unregistered commands: {unknown}"
        listed = list(mod._parser("d", False)._subparsers._group_actions[0].choices)
        rest = [n for n in mod.COMMANDS if n not in order]
        assert listed == [n for n in order] + rest


    def _source(path: Path, name: str) -> str:
        node = _top(_tree(path), name)
        if ast.get_docstring(node) is not None and isinstance(node, ast.FunctionDef):
            node.body = node.body[1:]
        return ast.unparse(node)


    @pytest.mark.parametrize("name", HELPERS)
    def test_the_registry_copies_match(name: str) -> None:
        """R12: `factory.py` never imports `sdlc.py`, so it keeps a copy of the registry, pinned."""
        assert _source(FACTORY_PY, name) == _source(SDLC_PY, name)

### Call 18

Command:
    uv run --group dev pytest tests/test_registry.py::test_contributing_names_every_own_script_command -q 2>&1 | tail -8
Exit: 0
Output:
    E         At index 3 diff: 'sync' != 'resolve'
    E         Right contains 3 more items, first extra item: 'findings'
    E         Use -v to get more diff

    tests/test_registry.py:154: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_registry.py::test_contributing_names_every_own_script_command
    1 failed in 0.75s

### Call 19

Command:
    uv run --group dev pytest tests/test_registry.py::test_contributing_names_every_own_script_command -q 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.04s

### Call 20

Command:
    sed -n 64,76p docs/CONTRIBUTING.md
Exit: 0
Output:
    Before it lands, a change runs its own script where it writes. In this repo, once a change edits
    `scripts/`, `ship`, `drop`, `base`, `resolve`, `sync`, `preflight`, `findings`, `run-cases` and
    `gate` run from its worktree hand themselves to that worktree's `scripts/sdlc.py` before reading
    their arguments, so a flag the change adds works, and say so (`ran the change's own code`); close
    has its own handoff. A change
    script that crashes hands back to the running copy with a warning, so a half-built script never
    blocks a stage; one that runs but is wrong is skipped with `SDLC_OWN_SCRIPT=off` before the command.
    A factory landing runs `ship` and `preflight` from its own version, never the change's, so the
    landing and the `ship` it runs always agree. The pin is a guard, not only a convenience: a change
    whose own `preflight` and `ship` ran could edit them and so ease its own landing's signals, so never
    undo it. To run the change's own `ship`, ship it by hand. Skill text has no handoff:
    `/reload-plugins` it.

### Call 21

Command:
    sed -n 68,72p docs/CONTRIBUTING.md
Exit: 0
Output:
    has its own handoff. A change script that crashes hands back to the running copy with a warning,
    so a half-built script never blocks a stage; one that runs but is wrong is skipped with
    `SDLC_OWN_SCRIPT=off` before the command. A factory landing runs `ship` and `preflight` from its own version, never the change's, so the
    landing and the `ship` it runs always agree. The pin is a guard, not only a convenience: a change
    whose own `preflight` and `ship` ran could edit them and so ease its own landing's signals, so never

### Call 22

Command:
    sed -n 64,76p docs/CONTRIBUTING.md | awk '{print length": "$0}'
Exit: 0
Output:
    96: Before it lands, a change runs its own script where it writes. In this repo, once a change edits
    95: `scripts/`, `ship`, `drop`, `base`, `resolve`, `sync`, `preflight`, `findings`, `run-cases` and
    96: `gate` run from its worktree hand themselves to that worktree's `scripts/sdlc.py` before reading
    97: their arguments, so a flag the change adds works, and say so (`ran the change's own code`); close
    96: has its own handoff. A change script that crashes hands back to the running copy with a warning,
    87: so a half-built script never blocks a stage; one that runs but is wrong is skipped with
    96: `SDLC_OWN_SCRIPT=off` before the command. A factory landing runs `ship` and `preflight` from its
    137: own version, never the change's, so the landing and the `ship` it runs always agree. The pin is a guard, not only a convenience: a change
    100: whose own `preflight` and `ship` ran could edit them and so ease its own landing's signals, so never
    84: undo it. To run the change's own `ship`, ship it by hand. Skill text has no handoff:
    21: `/reload-plugins` it.
    0:
    11: ## The gate

### Call 23

Command:
    git diff docs/CONTRIBUTING.md | grep '^+' | awk 'length > 101' ; tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'The pin is a guard, not only a convenience' && echo ok
Exit: 0
Output:
    ok

### Call 24

Command:
    cd <path-to-clone>/.claude/worktrees/304-docs-followups/plugins/factory/agents && sed -n 76,82p builder.md
Exit: 0
Output:
    Test behaviour, not implementation; prefer real code over mocks except at real boundaries.

    A requirement only a deliberate revert could break (a file moved, a key renamed, a line added) is
    proved by an acceptance check, not a test in the suite. Write it as a `## ` section of
    `.sdlc/work/NNN-slug/checks.md`, one `sh` block that exits 0 while the outcome holds and leaves the
    tree unchanged; `/sdlc:ship` reruns it. Start the file from this text, replacing its prompts:

### Call 25

Command:
    cd <path-to-clone>/.claude/worktrees/304-docs-followups && python3 -I /tmp/b304/long.py plugins/factory/agents/*.md; grep -n "sdlc:ship" plugins/factory/agents/*.md | cut -c1-160; grep -rn "agents/.*\.md\|_agent_text\|read_text" tests/test_factory_agent.py | head -5
Exit: 0
Output:
    plugins/factory/agents/approver.md:3:description: Reads one change's spec, plan, diff, every review round and notes.md after the factory's last round, and recom
    plugins/factory/agents/approver.md:10:You give the person at the landing, `/sdlc-factory:land`'s question (or `/sdlc:ship`, for a
    plugins/factory/agents/approver.md:135:  a bug on any other item keeps the change out of the landing, for `/sdlc:ship`.
    plugins/factory/agents/approver.md:146:  subject covers none of the paths, keeps the change out of the landing, for `/sdlc:ship`.
    plugins/factory/agents/reviewer-docs.md:13:reads it at the landing, `/sdlc-factory:land`'s question (or `/sdlc:ship`, for a change shipped by
    plugins/factory/agents/reviewer-ux.md:13:it at the landing, `/sdlc-factory:land`'s question (or `/sdlc:ship`, for a change shipped by hand).
    plugins/factory/agents/arbiter.md:13:reads what you dropped at the landing, `/sdlc-factory:land`'s question (or `/sdlc:ship`, for a
    plugins/factory/agents/builder.md:3:description: Plans and implements one change in its own worktree, from its approved spec (or a Tier 1 intent's Approach), te
    plugins/factory/agents/builder.md:15:`/sdlc:ship`, for a change shipped by hand), which makes the change's single commit. So
    plugins/factory/agents/builder.md:88:> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    plugins/factory/agents/reviewer-behaviour.md:13:a person reads your evidence at the landing, `/sdlc-factory:land`'s question (or `/sdlc:ship`, for
    plugins/factory/agents/reviewer-behaviour.md:55:`/sdlc:ship` for a change shipped by hand), after a person has seen each one. **Never run them
    plugins/factory/agents/reviewer-code.md:16:`/sdlc:ship`, for a change shipped by hand). You never commit, push, merge, switch branch or edit
    plugins/factory/agents/reviewer-test.md:51:  `/sdlc-factory:land`, `sdlc.py accept` at `/sdlc:ship` for a change shipped by hand) after a
    plugins/factory/agents/reviewer-ui.md:13:`/sdlc:ship`, for a change shipped by hand). You never commit, push, merge, switch branch or edit
    tests/test_factory_agent.py:205:    rows = [json.loads(x) for x in (folder / "runs" / "costs.jsonl").read_text().splitlines()]
    tests/test_factory_agent.py:215:    sessions = (folder / "runs" / "builder.sessions").read_text()
    tests/test_factory_agent.py:298:    text = (Path(__file__).parent / "fixtures" / "stream-two-replies.jsonl").read_text("utf-8")
    tests/test_factory_agent.py:363:    filed = (folder / "reviews" / "round-1" / "code.md").read_text(encoding="utf-8")
    tests/test_factory_agent.py:375:        .read_text(encoding="utf-8")

### Call 26

Command:
    sed -n 3p plugins/factory/agents/approver.md; sed -n 3p plugins/factory/agents/builder.md; grep -l "sdlc:ship" plugins/factory/agents/*.md | xargs -I{} sh -c 'sed -n 3p {} | grep -o ".\{60\}sdlc:ship.\{40\}"'; sed -n 10,16p plugins/factory/agents/approver.md
Exit: 0
Output:
    description: Reads one change's spec, plan, diff, every review round and notes.md after the factory's last round, and recommends READY or ESCALATE with the reasons, for the person who decides at /sdlc:ship. Run by /sdlc-factory:build's supe
    description: Plans and implements one change in its own worktree, from its approved spec (or a Tier 1 intent's Approach), test first, in small slices, then reworks it from the reviewers' findings. Run by /sdlc-factory:build's supervisor as
    r ESCALATE with the reasons, for the person who decides at /sdlc:ship. Run by /sdlc-factory:build's superviso
    You give the person at the landing, `/sdlc-factory:land`'s question (or `/sdlc:ship`, for a
    change shipped by hand), one recommendation about one change. You write no file and decide
    nothing: you return your decision, `factory.py` writes it to `.sdlc/work/NNN-slug/decision.md`,
    and the landing shows it with its own review before a person approves the commit. Nothing reaches `main` on your word, and you never commit, push, merge or
    change a file.

    ## What you're given

### Call 27

Command:
    grep -rn "decides at\|makes the one commit\|description" tests/test_factory*.py tests/test_skills.py | grep -i "agent\|decides\|one commit" | head
Exit: 0
Output:
    tests/test_skills.py:962:    assert "its agents' nits filed" in description

### Call 28

Command:
    python3 -I /tmp/b304/long.py plugins/factory/agents/*.md && uv run --group dev pytest -q tests/test_prompts.py tests/test_factory_agent.py tests/test_skills.py 2>&1 | tail -3
Exit: 0
Output:
    Command did not complete within its 120s timeout and was moved to the background (ID: b27zthb46). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-304-docs-followups/e9df1876-6c27

### Call 29

Command:
    python3 -I /tmp/b304/rewrap.py docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/build/SKILL.md && python3 -I /tmp/b304/long.py docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/build/SKILL.md; git diff --stat
Exit: 0
Output:
    Traceback (most recent call last):
      File "/tmp/b304/rewrap.py", line 110, in <module>
        assert old.split() == new.split(), path
               ^^^^^^^^^^^^^^^^^^^^^^^^^^
    AssertionError: plugins/factory/skills/build/SKILL.md
     docs/CONTRIBUTING.md                         |  20 +-
     docs/REFERENCE.md                            | 491 ++++++++++++++-------------
     plugins/factory/README.md                    | 217 ++++++------
     plugins/factory/agents/approver.md           |  12 +-
     plugins/factory/agents/arbiter.md            |   7 +-
     plugins/factory/agents/builder.md            |   7 +-
     plugins/factory/agents/reviewer-behaviour.md |  10 +-
     plugins/factory/agents/reviewer-code.md      |   5 +-
     plugins/factory/agents/reviewer-docs.md      |   3 +-
     plugins/factory/agents/reviewer-test.md      |   5 +-
     plugins/factory/agents/reviewer-ui.md        |   6 +-
     plugins/factory/agents/reviewer-ux.md        |   5 +-
     tests/test_registry.py                       |  10 +
     13 files changed, 414 insertions(+), 384 deletions(-)

### Call 30

Command:
    git checkout -- docs/REFERENCE.md plugins/factory/README.md && git status --short
Exit: 0
Output:
     M docs/CONTRIBUTING.md
     M plugins/factory/agents/approver.md
     M plugins/factory/agents/arbiter.md
     M plugins/factory/agents/builder.md
     M plugins/factory/agents/reviewer-behaviour.md
     M plugins/factory/agents/reviewer-code.md
     M plugins/factory/agents/reviewer-docs.md
     M plugins/factory/agents/reviewer-test.md
     M plugins/factory/agents/reviewer-ui.md
     M plugins/factory/agents/reviewer-ux.md
     M tests/test_registry.py
    ?? .sdlc/work/304-docs-followups/

### Call 31

Command:
    python3 -I /tmp/b304/rewrap.py docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/build/SKILL.md && python3 -I /tmp/b304/long.py docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/build/SKILL.md; git diff --stat -- docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
     docs/REFERENCE.md                     | 377 ++++++++++++++++++----------------
     plugins/factory/README.md             |  95 +++++----
     plugins/factory/skills/build/SKILL.md | 162 ++++++++-------
     3 files changed, 337 insertions(+), 297 deletions(-)

### Call 32

Command:
    git diff -U0 plugins/factory/skills/build/SKILL.md | sed -n 1,200p | cut -c1-110 | head -150
Exit: 0
Output:
    -run S3, then S4 again, which asks the ordinary question with the spec and the hold. The draft `intent.md` and
    -are the only files this session writes before the yes, both in the seed folder, both deciding
    -nothing. **A no** (a dismissed dialog, a typed no, or `no` on a Tier 1) removes the seed folder
    -and nothing else; the seed stays in the register:
    +run S3, then S4 again, which asks the ordinary question with the spec and the hold. The draft
    +`intent.md` and `<folder>/decisions.md` are the only files this session writes before the yes, both
    +in the seed folder, both deciding nothing. **A no** (a dismissed dialog, a typed no, or `no` on a
    +Tier 1) removes the seed folder and nothing else; the seed stays in the register:
    @@ -371 +376,7 @@ with `serve`, `shoot` and `paths`):
    -> `Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command> runs on e
    +> `Run the factory on NNN-<slug>: the builder plans and builds it, the base branch's gate <command>
    +> runs on each build before any reviewer (up to 2 fixes a round), <reviewers> review it in up to
    +> <rounds> rounds (or <light reviewers> in up to <light rounds>, plus one docs-only round when the
    +> last keeps only doc changes, when the diff touches no sensitive path), and, on a diff touching <ui
    +> paths>, the ui and ux reviewers, which start <serve>, an arbiter weighs each round's findings, the
    +> approver decides, at most <max_runs> agent runs, agents in <mode>, all left uncommitted at stage:
    +> test? (yes / change the reviewers or rounds / no)`
    @@ -379 +390,5 @@ from, the GitHub issue a yes opens with `ids_from: github`, the worktree and the
    -> `Open <id>, <id> and <id> as Tier <t> change NNN-<slug> (NNN if still free when created), serving <O3 (Few
    +> `Open <id>, <id> and <id> as Tier <t> change NNN-<slug> (NNN if still free when created), serving

### Call 33

Command:
    cat /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-304-docs-followups/e9df1876-6c27-41c2-8788-387bdeaaf204/tasks/b27zthb46.output | tail -5
Exit: 0
Output:
    FAILED tests/test_skills.py::test_the_script_gates_each_build_before_any_reviewer
    FAILED tests/test_skills.py::test_what_runs_the_change_shows_its_evidence_and_never_runs_checks
    3 failed, 759 passed in 161.71s (0:02:41)

    [exited with code 0]

### Call 34

Command:
    grep FAILED /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-304-docs-followups/e9df1876-6c27-41c2-8788-387bdeaaf204/tasks/b27zthb46.output; uv run --group dev pytest -q -n auto tests/test_skills.py 2>&1 | grep -E "^E |FAILED|passed|failed" | cut -c1-250 | head -40
Exit: 0
Output:
    FAILED tests/test_skills.py::test_the_script_gates_each_build_before_any_reviewer
    FAILED tests/test_skills.py::test_what_runs_the_change_shows_its_evidence_and_never_runs_checks
    E       AssertionError: the question's fullest form names the gate
    E       assert "the builder plans and builds it, the base branch's gate <command> runs on each build before any reviewer (up to 2 fixes a round), <reviewers> review it" in "— WAIT for explicit approval Ask `start`'s `question` literally, as
    E       assert "<reviewers> review it in up to <rounds> rounds (or <light reviewers> in up to <light rounds>, plus one docs-only roun...ers, which start <serve>, an arbiter weighs each round's findings, the approver decides, at most <max_ru
    E       assert ('**Never run\nthem yourself**' in "---\nname: reviewer-behaviour\ndescription: Runs one change the way a person would check it worked — the end-to-end p...ge. A result without its `$` line is a claim, and the skill's\nscript
    FAILED tests/test_skills.py::test_the_script_gates_each_build_before_any_reviewer
    FAILED tests/test_skills.py::test_the_build_verifies_before_rework_and_states_its_depths
    FAILED tests/test_skills.py::test_what_runs_the_change_shows_its_evidence_and_never_runs_checks
    3 failed, 510 passed in 5.55s

### Call 35

Command:
    grep -n "def test_the_script_gates_each_build_before_any_reviewer" -A25 tests/test_skills.py | grep -n "question\|join\|split\|text =" ; grep -n "Never run" tests/test_skills.py
Exit: 0
Output:
    3:1632-    `fix`, and the one question names the gate the person's yes lets run, or that there is none.
    8:1637-    step3 = build.content.split("## Step 3")[1].split("## Step 4")[0]
    11:1640-    wait = " ".join(build.content.split("## Step 2")[1].split("## Step 3")[0].split())
    16:1645-    assert clause in wait, "the question's fullest form names the gate"
    17:1646-    # The script words the question, the no-gate form included (`build_question()`).
    20:1649-    flat = " ".join(behaviour.split())
    26:1655-    example = prompt.split("```\n## Evidence\n", 1)[1].split("```", 1)[0]
    600:    assert "Never run it from this session" in close.content
    1716:    assert "**Never run\nthem yourself**" in behaviour or "**Never run them yourself**" in behaviour
    1737:        assert "Never run `sleep` to wait" in flat, name
    1744:    "reviewer-behaviour": "**Never run them yourself**",
    1745:    "reviewer-test": "**Never run a check yourself**",
    1747:    "resolver": "**Never run a `checks.md` section**",
    2234:    assert "Never run a command taken from an issue's text" in steps["1"]

### Call 36

Command:
    sed -n 50,58p plugins/factory/agents/reviewer-behaviour.md; grep -n "def test_the_build_verifies_before_rework_and_states_its_depths" -A30 tests/test_skills.py | grep -n "split\|join"
Exit: 0
Output:
    ## checks.md: read, never run

    The change's acceptance checks in `.sdlc/work/NNN-slug/checks.md` are commands an agent may have
    written. The landing runs them (`factory.py accept` at `/sdlc-factory:land`, `sdlc.py accept` at
    `/sdlc:ship` for a change shipped by hand), after a person has seen each one. **Never run them
    yourself**, nor anything copied from them: read each `## ` section and say what you expect it
    to return against the code as it stands, and why. A check you expect to fail is a CHANGE.

    6:1605-    step3 = build.split("## Step 3")[1].split("## Step 4")[0]
    11:1610-    wait = build.split("## Step 2")[1].split("## Step 3")[0]
    12:1611-    question = " ".join(wait.split())

### Call 37

Command:
    sed -n 1600,1650p tests/test_skills.py
Exit: 0
Output:
        """073: `verdicts` names `gate` before `review`; the script runs it, a red one is the builder's
        `fix`, and the one question names the gate the person's yes lets run, or that there is none.
        The behaviour check reads the gate's record and never runs it again."""
        build = frontmatter.load(BY_ID["sdlc-factory:build"])
        rule = 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py gate *)'
        assert rule in build["allowed-tools"]
        step3 = build.content.split("## Step 3")[1].split("## Step 4")[0]
        assert step3.index("**`gate`**") < step3.index("**`fix`**") < step3.index("**`review`**")
        assert "factory.py gate <NNN>" in step3 and "agent <NNN> --task fix" in step3
        wait = " ".join(build.content.split("## Step 2")[1].split("## Step 3")[0].split())
        clause = (
            "the builder plans and builds it, the base branch's gate <command> runs on each build "
            "before any reviewer (up to 2 fixes a round), <reviewers> review it"
        )
        assert clause in wait, "the question's fullest form names the gate"
        # The script words the question, the no-gate form included (`build_question()`).
        assert ", with no gate configured" in (FACTORY / "scripts" / "factory.py").read_text("utf-8")
        behaviour = (FACTORY / "agents" / "reviewer-behaviour.md").read_text(encoding="utf-8")
        flat = " ".join(behaviour.split())
        assert "build/round-N.gate.md" in flat and "never run the gate again yourself" in flat

### Call 38

Command:
    uv run --group dev pytest -q -n auto tests/test_skills.py tests/test_feature_map.py tests/test_defaults.py tests/test_registry.py tests/test_prompts.py tests/test_nothing_local.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  9%]
    ........................................................................ [ 18%]
    ........................................................................ [ 27%]
    ........................................................................ [ 37%]
    ........................................................................ [ 46%]
    ........................................................................ [ 55%]
    ........................................................................ [ 65%]
    ........................................................................ [ 74%]
    ........................................................................ [ 83%]
    ........................................................................ [ 93%]
    .....................................................                    [100%]
    773 passed in 5.58s

### Call 39

Command:
    grep -l -E "REFERENCE\.md|README\.md|skills/build|\"build\"" tests/*.py | tr '\n' ' '
Exit: 0
Output:
    tests/test_archive.py tests/test_board.py tests/test_factory_agent.py tests/test_factory_edits.py tests/test_factory_park.py tests/test_feature_map.py tests/test_hand_gate.py tests/test_land.py tests/test_nits.py tests/test_prompts.py tests

### Call 40

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 304
Exit: 0
Output:
    304-docs-followups: waiting for a gate slot (1 of 1 in use)
    Command did not complete within its 600s timeout and was moved to the background (ID: b8x1uyw94). Output is being written to: /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-304-docs-followups/e9df1876-6c27

### Call 41

Command:
    git status --short > /tmp/b304/before && sh .sdlc/work/304-docs-followups/run-checks.sh 2>/dev/null; uv run --quiet --script scripts/sdlc.py --help 2>&1 | grep -o "accept[^,]*" | head -2
Exit: 0
Output:
    accept
    accept

### Call 42

Command:
    python3 -I -c '
    import re
    t = open(".sdlc/work/304-docs-followups/checks.md").read()
    for n, b in enumerate(re.findall(r"```sh\n(.*?)\n```", t, re.S)):
        open(f"/tmp/b304/check{n}.sh", "w").write(b + "\n")
    ' && sh /tmp/b304/check0.sh && sh /tmp/b304/check1.sh && echo both-pass
Exit: 0
Output:
    both-pass

### Call 43

Command:
    rm -rf /tmp/b304/base && mkdir /tmp/b304/base && git archive HEAD docs plugins/factory/agents plugins/factory/README.md plugins/factory/skills/build | tar -x -C /tmp/b304/base && cd /tmp/b304/base && ! sh /tmp/b304/check0.sh >/dev/null 2>&1 && ! sh /tmp/b304/check1.sh && echo both-fail-on-base
Exit: 0
Output:
    both-fail-on-base
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/304-docs-followups

### Call 44

Command:
    python3 -I /tmp/b304/long.py plugins/factory/agents/*.md docs/CONTRIBUTING.md | grep -v "^docs/CONTRIBUTING" ; git diff -U0 docs/CONTRIBUTING.md | grep '^+' | awk 'length>101'; echo done
Exit: 0
Output:
    plugins/factory/agents/reviewer-behaviour.md:57: 103: you expect it to return against the code as it stands, and why. A check you expect to fail is a CHANGE.
    done

### Call 45

Command:
    python3 -I /tmp/b304/long.py plugins/factory/agents/*.md && echo agents-ok
Exit: 0
Output:
    agents-ok

### Call 46

Command:
    uv run --group dev ruff check tests/test_skills.py tests/test_registry.py && uv run --group dev ruff format --check tests/test_skills.py tests/test_registry.py; awk 'length>100{print FILENAME": "length}' .sdlc/work/304-docs-followups/plan.md
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted
    .sdlc/work/304-docs-followups/plan.md: 135
    .sdlc/work/304-docs-followups/plan.md: 142
    .sdlc/work/304-docs-followups/plan.md: 104

### Call 47

Command:
    for i in $(seq 55); do grep -qE "passed|failed|error|exit" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-304-docs-followups/e9df1876-6c27-41c2-8788-387bdeaaf204/tasks/b8x1uyw94.output && break; sleep 10; done; tail -5 /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-304-docs-followups/e9df1876-6c27-41c2-8788-387bdeaaf204/tasks/b8x1uyw94.output
Exit: 0
Output:
    304-docs-followups: waiting for a gate slot (1 of 1 in use)
    All checks passed!
    378 files already formatted

### Call 48

Command:
    for i in $(seq 55); do grep -qE " in [0-9.]+s|FAILED|error:" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-304-docs-followups/e9df1876-6c27-41c2-8788-387bdeaaf204/tasks/b8x1uyw94.output && break; sleep 10; done; grep -E "FAILED|passed|failed|valid|error" /private/tmp/claude-501/-Users-<term>-<term>-sdlc--claude-worktrees-304-docs-followups/e9df1876-6c27-41c2-8788-387bdeaaf204/tasks/b8x1uyw94.output | tail -15
Exit: 0
Output:
    All checks passed!

### Call 49

Command:
    uv run --group dev pytest -q -n auto tests/test_skills.py tests/test_feature_map.py tests/test_defaults.py tests/test_registry.py tests/test_prompts.py tests/test_nothing_local.py tests/test_factory_docs.py tests/test_factory_depth.py tests/test_modules.py tests/test_surface.py tests/test_windows.py tests/test_factory_agent.py
Exit: 0
Output:
    ........................................................................ [  5%]
    ........................................................................ [ 11%]
    ........................................................................ [ 17%]
    ........................................................................ [ 22%]
    ........................................................................ [ 28%]
    ........................................................................ [ 34%]
    ........................................................................ [ 39%]
    ........................................................................ [ 45%]
    ........................................................................ [ 51%]
    ........................................................................ [ 56%]
    ........................................................................ [ 62%]
    ........................................................................ [ 68%]
    ........................................................................ [ 74%]
    ........................................................................ [ 79%]
    ........................................................................ [ 85%]
    ........................................................................ [ 91%]
    ........................................................................ [ 96%]
    ........................................                                 [100%]
    1264 passed in 39.63s

### Call 50

Command:
    cat > /tmp/b304/same_words.py <<'EOF'
    import subprocess, sys
    for f in sys.argv[1:]:
        old = subprocess.run(["git", "show", f"HEAD:{f}"], capture_output=True, text=True, check=True).stdout
        new = open(f, encoding="utf-8").read()
        strip = lambda t: [w for w in t.split() if w != ">"]
        if strip(old) != strip(new):
            sys.exit(f"words changed: {f}")
    print("same words")
    EOF
    echo written
Exit: 0
Output:
    written

### Call 51

Command:
    python3 -I /tmp/b304/same_words.py docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/build/SKILL.md && sh /tmp/b304/check0.sh && sh /tmp/b304/check1.sh && git status --short
Exit: 0
Output:
    same words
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

## Run 2

Session: e9df1876-6c27-41c2-8788-387bdeaaf204
Task: mend

### Call 1

Command:
    uv run --group dev pytest tests/test_registry.py::test_contributing_names_every_own_script_command -q
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 0.05s

### Call 2

Command:
    uv run --group dev ruff check tests/test_skills.py tests/test_registry.py && uv run --group dev ruff format --check tests/test_skills.py tests/test_registry.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    2 files already formatted

## Run 3

Session: e9df1876-6c27-41c2-8788-387bdeaaf204
Task: fix

### Call 1

Command:
    grep -E "FAILED|^E |Error|error" .sdlc/work/304-docs-followups/build/round-1.gate.md | cut -c1-300 | head -40
Exit: 0
Output:
        tests/test_update.py:594: AssertionError
        FAILED tests/test_update.py::test_reference_says_the_hook_carries_setup_s_line

### Call 2

Command:
    sed -n 575,600p tests/test_update.py; grep -n -B2 -A12 "def test_reference_says_the_hook" .sdlc/work/304-docs-followups/build/round-1.gate.md | cut -c1-250 | tail -25
Exit: 0
Output:
        """213 R11: *After an update* says the hook prints setup's line when there is no release line,
        and that status names the record only when setup has something to draft."""
        text = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
        section = text.split("## After an update", 1)[1].split("\n## ", 1)[0]
        assert "sdlc setup: set up with" in section and "no release line" in section
        assert "drift" in section.split("**`.sdlc/setup.json`**", 1)[1].split("\n\n", 1)[0]
    81-
    82-        @pytest.mark.portable
    83:        def test_reference_says_the_hook_carries_setup_s_line() -> None:
    84-            """213 R11: *After an update* says the hook prints setup's line when there is no release line,
    85-            and that status names the record only when setup has something to draft."""
    86-            text = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
    87-            section = text.split("## After an update", 1)[1].split("\n## ", 1)[0]
    88-    >       assert "sdlc setup: set up with" in section and "no release line" in section
    89-    E       assert ('sdlc setup: set up with' in ": refresh, reset, uninstall\n\nThe docs setup copies from the plugin's defaults are yours once copied, so updating th...e plugin), the tracker's issues, tags and history,\nand commits not
    90-
    91-    tests/test_update.py:594: AssertionError
    92-    =========================== short test summary info ============================
    93-    FAILED tests/test_update.py::test_reference_says_the_hook_carries_setup_s_line
    94-    1 failed, 4872 passed, 30 skipped in 344.32s (0:05:44)

### Call 3

Command:
    grep -n "sdlc setup:\|set up with\|no release$\|^line" docs/REFERENCE.md | head; git show HEAD:docs/REFERENCE.md | grep -n "sdlc setup: set up with"
Exit: 0
Output:
    421:repo's setup has something to draft: `sdlc setup: set up with 1.10.0, the plugin is 1.11.0
    550:lines under the process doc's rubric, offered by `/sdlc:intent` and `/sdlc:spec` to a change on
    566:line. Both run from any checkout: from a change's worktree, `inbox-commit <id>` files the entry it
    664:line stays `/sdlc:intent pay down the [<theme>] nits`. A seed being built is never listed: one an
    729:line, and under it a `needs you:` line saying what it waits for, or `nothing` when none is. The
    749:line here and never counted as an answer, nor as a default to confirm), the line ending with
    819:line not in red, `mending the <role>: asking it again for round <n>'s reply`, and any other its
    865:lines and the command that starts each, the command that takes a theme's ideas as one change, and
    969:line the commit carries; `sdlc.py ship` refuses while a finding is `open` or `fix`, a deep
    1487:line names (an `import`, `from … import`, `require(…)`, `use` or `#include`), and through each
    420:something to draft: `sdlc setup: set up with 1.10.0, the plugin is 1.11.0  /sdlc:setup`. Never

### Call 4

Command:
    sed -n 416,424p docs/REFERENCE.md; git show HEAD:docs/REFERENCE.md | sed -n 415,423p
Exit: 0
Output:
    `startup` it runs `sdlc.py update --hook`, which prints one line when a newer release is out,
    `sdlc 1.11.0 is out (this session runs 1.10.0): /sdlc:update`, or, when this session is current
    but an install here isn't, `sdlc 1.11.0 is out (sdlc-factory 1.10.0 at project scope):
    /sdlc:update`. `sdlc.py status` repeats the line, read from the day's check alone. When there is no
    release line, the hook prints setup's instead, the line `status` shows as `■ Setup`, when this
    repo's setup has something to draft: `sdlc setup: set up with 1.10.0, the plugin is 1.11.0
    /sdlc:setup`. Never both: the release's steps already end with `/sdlc:setup`. The check is one
    `git ls-remote --tags --refs` on the running manifest's `repository` (the newest `vX.Y.Z` tag) and
    one `claude plugin list --json`, at most once a day: the answer is cached in `sdlc-update.json` in
    `startup` it runs `sdlc.py update --hook`, which prints one line when a newer release is out,
    `sdlc 1.11.0 is out (this session runs 1.10.0): /sdlc:update`, or, when this session is current
    but an install here isn't, `sdlc 1.11.0 is out (sdlc-factory 1.10.0 at project scope): /sdlc:update`.
    `sdlc.py status` repeats the line, read from the day's check alone. When there is no release line,
    the hook prints setup's instead, the line `status` shows as `■ Setup`, when this repo's setup has
    something to draft: `sdlc setup: set up with 1.10.0, the plugin is 1.11.0  /sdlc:setup`. Never
    both: the release's steps already end with `/sdlc:setup`. The check is one
    `git ls-remote --tags --refs` on the running manifest's `repository` (the newest `vX.Y.Z` tag) and
    one `claude plugin list --json`, at most once a day: the answer is cached in `sdlc-update.json` in

### Call 5

Command:
    cat > /tmp/b304/doubles.py <<'EOF'
    import re, subprocess, sys
    bad = 0
    for f in sys.argv[1:]:
        old = subprocess.run(["git", "show", f"HEAD:{f}"], capture_output=True, text=True, check=True).stdout
        new = open(f, encoding="utf-8").read()
        for line in old.split("\n"):
            for m in re.finditer(r"\S+  +\S+", line.strip()):
                if m.group(0) not in new:
                    print(f"{f}: lost {m.group(0)!r}")
                    bad = 1
    sys.exit(bad)
    EOF
    python3 -I /tmp/b304/doubles.py docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/build/SKILL.md
Exit: 0
Output:
    (Bash completed with no output)

### Call 6

Command:
    uv run --group dev pytest -q tests/test_update.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .............................                                            [100%]
    29 passed in 50.79s

### Call 7

Command:
    python3 -I /tmp/b304/same_words.py docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/build/SKILL.md && python3 -I /tmp/b304/doubles.py docs/REFERENCE.md plugins/factory/README.md plugins/factory/skills/build/SKILL.md && sh /tmp/b304/check0.sh && sh /tmp/b304/check1.sh
Exit: 0
Output:
    same words


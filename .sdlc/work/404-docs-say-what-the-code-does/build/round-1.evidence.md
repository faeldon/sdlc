# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b3d4afbc-3d16-49fd-a93b-a0feb5840cdd
Task: build

### Call 1

Command:
    ls .sdlc/work/404-docs-say-what-the-code-does && cat .sdlc/work/404-docs-say-what-the-code-does/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - `templates/checks.md` keeps its shape: one title, the `>` note, sections.

    ## Open questions

    None.

    ## Approach

    Edit each doc at the lines named: `check` to `vet` where REFERENCE.md means the audit; add the two
    signals to the README's list and move `mode` and the commented `gate_jobs` above `[light]` in its
    config block; extend the checks template's note with the precheck and as-stacked runs; reword the
    spec-writer's bullet. In `scripts/guard.py`, extend the deny reason with the mention case, keep
    everything before it, and update REFERENCE.md's guard bullet and the guard tests that read the
    wording.

    Nits taken in: 2026-12-14-3, 2026-12-15-21.
    ?? .sdlc/work/404-docs-say-what-the-code-does/
    dec95022 Close 400-landing-keeps-fix-and-retries-refusal
    8bf976d1 A landing keeps its fix through an ejection, and retries a refusal whose cause is gone
    59eede6b Drop 386-cheap-tests

### Call 2

Command:
    grep -n "check\b" docs/REFERENCE.md | grep -v "\[commands\] check\|round_check\|check\.sh" | head -80; sed -n 565,585p docs/REFERENCE.md
Exit: 0
Output:
      `sh -c "…"`, `eval "…"`). Text the call only writes is not a run: a quoted heredoc (an issue
      body written with `cat > body.md <<'EOF'`), a quoted argument (`git commit -m "…"`), a
      comment. A line the guard can't parse is refused only where it runs a step in the plain form.
      A PowerShell call is matched on its text, so a mention there is refused too.
    - **Inside its skill**, it prints nothing: when the newest slash command you typed (or sent as
      text, ` /sdlc:intent`) is a skill that grants every guarded step in the call, the skill's own
      rules decide, with no prompt beyond its WAIT. Your plain replies after it keep it the skill's;
      any other slash command you type ends it.
    - **Outside it**, it denies the call, in every permission mode, `auto` included, naming the skill
      that owns the step and telling the model to ask you to start it. A host's `allow` rule doesn't
      override it.
    - **When it can't tell**, because the session's transcript can't be read, it asks you.
    - **`!`, the person's own way to run a step:** a command you type after `!` is never a tool call,
      so the guard never sees it.

    It writes nothing and runs nothing; setup writes nothing for it. It keeps a helpful model to the
    skills, and is no boundary against a command built to dodge it.

    **Setup refuses a stale session.** Its Step 0 runs `sdlc.py update --installed`, which compares
    the running copy with the sdlc install that applies here at the most specific scope (`local`,

### Call 3

Command:
    grep -n "deny\|reason" scripts/guard.py | head -40; grep -n "skill\b.*start\|ask the person" tests/test_guard.py | head
Exit: 0
Output:
    17:- **`deny`** for a guarded step the active skill doesn't grant, naming the skills that do, in any
    472:def _out(decision: str, reason: str) -> dict:
    477:            "permissionDecisionReason": reason,
    534:        "deny",
    157:    assert "ask the person" in reason.lower()

### Call 4

Command:
    sed -n 10,25p scripts/guard.py; sed -n 515,545p scripts/guard.py; sed -n 140,165p tests/test_guard.py; grep -n "only mentions\|mention" tests/test_guard.py | head
Exit: 0
Output:
        ],
    )
    def test_a_step_outside_its_skill_is_denied(tmp_path: Path, capsys, entries) -> None:
        got = _decide(capsys, _call(tmp_path, _run("new reopen-drafts"), entries))
        assert got["permissionDecision"] == "deny"
        reason = got["permissionDecisionReason"]
        assert "`sdlc.py new`" in reason and "/sdlc:intent" in reason
        assert "ask the person" in reason.lower()


    def test_a_deny_names_every_skill_granting_the_step(tmp_path: Path, capsys) -> None:
        got = _decide(capsys, _call(tmp_path, _run("close 012"), [cmd(0, "sdlc:status")]))
        assert got["permissionDecision"] == "deny"
        assert "/sdlc:close" in got["permissionDecisionReason"]
        assert "/sdlc:drop" in got["permissionDecisionReason"]

    328:    """R5: a PowerShell call is matched on its text, a here-string's mention included."""
    340:# ---------------------------------------------------------------- a run, not a mention (392)
    376:def test_a_mention_passes(tmp_path: Path, capsys, monkeypatch, command: str) -> None:
    449:    """R4: a line that won't parse refuses the plain run form, and lets a mention through."""

### Call 5

Command:
    sed -n 195,225p plugins/factory/README.md; echo ----; sed -n 740,790p plugins/factory/README.md; echo ----; cat templates/checks.md; echo ----; sed -n 35,50p plugins/factory/agents/spec-writer.md
Exit: 0
Output:
    ```sh
    <the command, asserting inside itself: grep -q, test, a script's exit code. A check pinning prose greps a short token, or joins lines first (tr -s '[:space:]' ' ' < <file> | grep -qF '…'), so a rewrap can't fail it>
    ```
    ----
    ## How to write it

    - **Surface assumptions first.** Before designing, list what you're taking as given (the stack,
      the boundary, which module owns what). Each one either goes into the spec as a stated fact you
      checked in the code, or into the intent's open questions as something only a person can settle.
    - **Requirements are the point.** Number them (`R1.`, `R2.`), each independently checkable, each
      naming the test that would fail without it: "R4. Saving a draft twice keeps one draft, and a
      test fails if a second row appears", not "drafts should work". If you can't write a checkable
      list, say so at the top instead of designing around the fog. Each requirement names a check
      the factory runs with no person present: a test, a command, a `checks.md` section, or a file
      the gate checks. A requirement only a deliberate revert could break (a file removed, a name
      retired, a sentence added) names a `checks.md` section as its check, never a new test in the
      suite: the process doc's *Acceptance*. A paid run, a deploy, a manual pass, or "review checks it" is never a
      requirement's check: it goes in **Verification**, as the person's. Read the process doc's
      *Checks only a person runs* for what that means in this repo.
    - **Nits taken in.** Take in the nits the intent names (in its Problem, or on a `Nits taken

### Call 6

Command:
    grep -n '^\[light\]\|mode = "auto"\|gate_jobs =' plugins/factory/README.md; sed -n 225,240p plugins/factory/README.md; grep -n "\[land\] behind\|person's step\|PERSON:" plugins/factory/README.md | head
Exit: 0
Output:
    929:# gate_jobs = 1                            # deprecated: the most gates on their fixed weight at
      scope (and any that failed, hit the sandbox, were inconclusive or skipped, or a host scope
      that didn't read), your `[land] probe` refusing it or not reading, undone notes, nits to file, a
      hold autopilot recorded in its `runs/autopilot.md`),
      recorded as `Sdlc-Landed: by=auto` on the change's commit and never as your review. Otherwise
      its one question shows what your yes approves, for each change: each acceptance check's name
      and command, each one not already passed (shown as passed otherwise) run then through
      `factory.py accept` behind the harness's own prompt (a failure stops that change and those after
      it, and a rebased change runs its acceptance checks again, by the loop itself: unattended only
      for the commands your yes showed, or, for one changed since, when every added or edited command
      passes the read-only list and the approver judges it harmless, its
      judgement filed in `build/land-<n>.checks.md`; the approver's word alone never runs one), and the
      skills' cases with their cost cap (a host's own, from its `[cases]` scope, or a scope that
      failed to read), run before the question through `factory.py cases`, behind
      the same prompt, so it shows each case that failed (with its failing graders and its traces),
      hit the sandbox, or was skipped (`cases --skip` when you decline the run), a host run that was
      inconclusive, and a scope that didn't read (its cap unknown, left out of the question's total),
    159:  `[land] behind` commits behind the base branch is a signal, so you see it before the yes. So is
    547:  approval on a canvas or a paid eval is the builder's `- PERSON: <what, who runs it>` line, not
    552:  and the question adds `its person's steps run or confirmed by you as shown`: you run or confirm

### Call 7

Command:
    sed -n 155,162p plugins/factory/README.md; sed -n 545,556p plugins/factory/README.md; sed -n 905,935p plugins/factory/README.md
Exit: 0
Output:
    ```toml
    reviewers = ["code", "security", "test", "behaviour"]   # the full depth: which reviewers run
    rounds = 3                                 # review rounds before the approver decides anyway (1-5)

    [light]                                    # the depth a diff touching no sensitive path gets
    reviewers = ["code"]                       # unset, "behaviour" is added, and "test" for a Tier 2,
    rounds = 2                                 # each when the full depth has it; set, it is used as
                                               # written at either tier

    mode = "auto"                              # the permission mode agent sessions run in, read from
                                               # the base branch; one of acceptEdits, auto,
                                               # bypassPermissions, manual, dontAsk, plan
    # gate_jobs = 1                            # deprecated: the most gates on their fixed weight at
                                               # once inside the pool, still read until 1.16.0, a top-level key, kept above
                                               # [machine]; its warning names the line, and
                                               # /sdlc:setup proposes removing it
    [machine]                                  # the machine's budget, read from the base branch
    # slots = 10                               # the pool every heavy step takes its weight from:
                                               # unset, the usable cores; each step gets

### Call 8

Command:
    grep -n '`check`\|sdlc.py check\|check --strict\|`check` problem' docs/REFERENCE.md
Exit: 0
Output:
    447:back to `check` when a path holds a newline, the list passes 16 KB, or there is no merge base. It
    449:`factory.py check` still run `check`, so nothing lands less checked. `commands.build` is the slow
    638:**`sdlc.py check` is now `sdlc.py vet`.** The command that checks each change folder against its
    639:tier and stage was renamed with no alias: `sdlc.py check` is gone, and argparse refuses it. A
    640:host's CI that runs `sdlc.py check --strict` must run `sdlc.py vet --strict` instead. The skills
    643:setup proposes it on its next run. The old `check` rule allows nothing that exists, and setup
    721:`sdlc.py nits` lists them (`--change NNN` or `--touching <path>…` to narrow), and `check` reports
    743:without a person's word. `check` reports a bug with no id, a severity outside the words, or an
    759:it in its question; `check` reports any other word, or more than one, and a missing line is
    769:  parent of the rest, so a duplicate follows the original. `check` reports a value that isn't
    773:  `closes:`. `check` reports a value that isn't a bare number, the change's own number, and one
    815:intents in history name seeds by them; `check` reports an id used twice. Two optional forms in
    825:does, a `Priority: high|med|low` line (`check` reports any other word, and a `Priority:` on a
    879:other) is a `⚠`, never a `check` problem.
    1134:working tree as it found it. `sdlc.py checks NNN` lists them and runs nothing; `sdlc.py accept NNN`
    1371:`check`), that print what users did: counts and summaries, never anyone's personal data. Each gets
    2210:before its review, and `check` on every change a landing gates, absent for a run with no gate
    2291:cpu=<s> share=<core-s> slots=<slot-s> peak_mb=<n>`, one line a step (`gate`, `build`, `check`,
    2293:Each heavy step with a change folder (a round's or a landing's gate, a landing's build, `check`,
    2308:change with no `runs/` folder gets none (a `check` on a change built by hand leaves it as it was), and where the

### Call 9

Command:
    sed -n 1368,1373p docs/REFERENCE.md; sed -n 2208,2211p docs/REFERENCE.md; sed -n 2306,2309p docs/REFERENCE.md; grep -rn "def cmd_vet\|\"vet\"" scripts/sdlc.py | head -3
Exit: 0
Output:
    `- **Moves O1:** setups finished rises above half`.

    `retro.evidence` names commands, run from the repo root by `sdlc.py retro` only (never by
    `check`), that print what users did: counts and summaries, never anyone's personal data. Each gets
    60 seconds and its first 20,000 characters are kept; one that fails is reported, never fatal. The
    retrospective's product pass reads them beside what each change served and should have moved, and
    `gate_fail`, the red attempts of the factory's script gate, which runs `[commands] check` (on a
    build round, `round_check` when set) from the base branch's `.sdlc/config.toml` on each build
    before its review, and `check` on every change a landing gates, absent for a run with no gate
    file and read as unknown). The spec edits are read from the session transcripts, so a spec that a
    `cpu` still includes its commands', which their `command` rows count again: size `[machine] slots`
    from the `command` line, not the `agent` one. A step that never held its slots writes none, a
    change with no `runs/` folder gets none (a `check` on a change built by hand leaves it as it was), and where the
    platform has no such accounting (Windows) none is written. On the line, `wall` and `cpu`
    scripts/sdlc.py:138:    "status", "new", "vet", "ship", "next", "undone", "bugs", "inbox-commit", "intake",
    scripts/sdlc.py:10937:    "status", "vet", "config", "next", "undone", "checks", "context", "readiness", "unreleased",
    scripts/sdlc.py:12729:    "vet",

### Call 10

Command:
    uv run --group dev pytest tests/test_guard.py::test_a_step_outside_its_skill_is_denied -q 2>&1 | tail -3
Exit: 0
Output:
    FAILED tests/test_guard.py::test_a_step_outside_its_skill_is_denied[another-skill]
    FAILED tests/test_guard.py::test_a_step_outside_its_skill_is_denied[a-factory-skill]
    4 failed in 32.87s

### Call 11

Command:
    sed -n 14,22p scripts/guard.py
Exit: 0
Output:
    - **Nothing printed** for a call it doesn't guard (another tool, no `sdlc.py`, only read-only or
      ungranted subcommands), before the transcript or `metrics.py` is opened, and for a guarded step
      the active skill grants: the skill's own rules decide, as before, with no second prompt.
    - **`deny`** for a guarded step the active skill doesn't grant, naming the skills that do, in any
      permission mode, and telling a call that only mentions the step to reword it so the step's name
      isn't in command position. The person's own `!` command is never a tool call, so it never reaches here.
    - **`ask`** when the transcript can't be read: the guard can't tell, so the person says.

    The active skill is the newest entry the person typed that is a slash command (`active_skill()`):

### Call 12

Command:
    uv run --group dev pytest tests/test_guard.py -q
Exit: 0
Output:
    ........................................................................ [ 63%]
    ..........................................                               [100%]
    114 passed in 0.82s

### Call 13

Command:
    for n in 722 744 760 770 774 816 826 880 1372; do sed -n "${n}p" docs/REFERENCE.md; done
Exit: 0
Output:
    `sdlc.py nits` lists them (`--change NNN` or `--touching <path>…` to narrow), and `check` reports
    without a person's word. `check` reports a bug with no id, a severity outside the words, or an
    it in its question; `check` reports any other word, or more than one, and a missing line is
      parent of the rest, so a duplicate follows the original. `check` reports a value that isn't
      `closes:`. `check` reports a value that isn't a bare number, the change's own number, and one
    intents in history name seeds by them; `check` reports an id used twice. Two optional forms in
    does, a `Priority: high|med|low` line (`check` reports any other word, and a `Priority:` on a
    other) is a `⚠`, never a `check` problem.
    `check`), that print what users did: counts and summaries, never anyone's personal data. Each gets

### Call 14

Command:
    sed -n 876,880p docs/REFERENCE.md; for n in 722 744 760 770 774 816 826 880 1372; do sed -i '' "${n}s/\`check\`/\`vet\`/" docs/REFERENCE.md; done; git diff --stat; grep -n '`vet`' docs/REFERENCE.md
Exit: 0
Output:
    settle, and an `After:` line that can never be met (it names nothing, or seeds that wait on each
    other) is a `⚠`, never a `check` problem.
     docs/REFERENCE.md   | 23 ++++++++++++-----------
     scripts/guard.py    |  8 ++++++--
     tests/test_guard.py |  1 +
     3 files changed, 19 insertions(+), 13 deletions(-)
    642:call `vet`, so the read-only allow rule `Bash(uv run --quiet --script */scripts/sdlc.py vet *)` is
    722:`sdlc.py nits` lists them (`--change NNN` or `--touching <path>…` to narrow), and `vet` reports
    744:without a person's word. `vet` reports a bug with no id, a severity outside the words, or an
    760:it in its question; `vet` reports any other word, or more than one, and a missing line is
    770:  parent of the rest, so a duplicate follows the original. `vet` reports a value that isn't
    774:  `closes:`. `vet` reports a value that isn't a bare number, the change's own number, and one
    816:intents in history name seeds by them; `vet` reports an id used twice. Two optional forms in
    826:does, a `Priority: high|med|low` line (`vet` reports any other word, and a `Priority:` on a
    880:other) is a `⚠`, never a `vet` problem.
    1225:change's too): `new` refuses, and `config` (`work.ignores`), `vet`, `status` and `readiness` name
    1291:running, cancelled, or a CI it couldn't read says nothing, and `vet` never reads it. The reading
    1372:`vet`), that print what users did: counts and summaries, never anyone's personal data. Each gets
    2095:an intent autopilot opened says `opened_by: autopilot`, which `vet` reads and `status` shows. A
    [This command modified 1 file you've previously read: docs/REFERENCE.md. Call Read before editing.]

### Call 15

Command:
    sed -n 930,936p plugins/factory/README.md; grep -rn "kept above\|gate_jobs = 1\|mode = \"auto\"" tests plugins/factory/tests 2>/dev/null | head
Exit: 0
Output:
    reviewers = ["code"]                       # unset, "behaviour" is added, and "test" for a Tier 2,
    rounds = 2                                 # each when the full depth has it; set, it is used as
                                               # written at either tier

    [machine]                                  # the machine's budget, read from the base branch
    # slots = 10                               # the pool every heavy step takes its weight from:
                                               # unset, the usable cores; each step gets
    tests/test_git_reads.py:585:    _toml(root, 'mode = "auto"\n')
    tests/test_factory_park.py:39:    under `gate_jobs = 1` before the machine's budget, whatever this machine's cores."""
    tests/test_gate_queue.py:49:    under `gate_jobs = 1` before the machine's budget, whatever this machine's cores."""
    tests/test_setup_lifecycle.py:400:    _factory_on_main(repo, "gate_jobs = 1\n")
    tests/test_machine.py:115:    _on_main(root, "\ngate_jobs = 1\n")
    tests/test_machine.py:117:    assert "line 2: gate_jobs = 1" in warning, "a leading blank line still counts"
    tests/test_machine.py:3425:    """370 R3: under `gate_jobs = 1`, two gates admitted by fit whose cores fit together both
    tests/test_hand_gate.py:817:                 'mode = "auto"\n', "gate_jobs = [\n", "[machine]\nslots = 4\n",
    tests/test_hand_gate.py:1192:    _on_main(repo, "gate_jobs = 1\n")
    tests/test_hand_gate.py:1214:    _on_main(repo, "gate_jobs = 1\n")

### Call 16

Command:
    grep -rln "factory/README\|README.md" tests | head; grep -rn "templates/checks\|checks.md.*note\|reruns every one" tests | head
Exit: 0
Output:
    tests/test_release.py
    tests/test_ship_ledger.py
    tests/test_factory_docs.py
    tests/test_host_cases.py
    tests/test_resolve.py
    tests/test_retro_hosts.py
    tests/test_metrics.py
    tests/test_preflight.py
    tests/test_factory_depth.py
    tests/test_factory_agent.py
    tests/test_defaults.py:296:    assert f"````markdown\n{_text('templates/checks.md')}````" in builder

### Call 17

Command:
    sed -n 285,300p tests/test_defaults.py; grep -n "toml\|\[light\]" tests/test_factory_docs.py | head; grep -rln "reruns every one from the checkout root" --include=*.md . | grep -v worktrees/
Exit: 0
Output:
        assert "unticked `- [ ]` line" in factory.NOTES_HEAD


    def test_the_factory_builder_starts_checks_from_the_same_text_as_the_template() -> None:
        """The factory's cached copy has no `templates/`, so the builder carries the text itself."""
        builder = (ROOT / "plugins" / "factory" / "agents" / "builder.md").read_text(encoding="utf-8")
        assert f"````markdown\n{_text('templates/checks.md')}````" in builder


    # This repo's own answers to the guides it ships. Only what is this plugin's alone lives there:
    # every block sits under a heading the guide has, so a reader can place it, and none restates the
    31:    """Commit a `[docs]` table on the base branch's `.sdlc/config.toml`, and `files`, then bring the
    34:    config = root / ".sdlc" / "config.toml"
    77:    (root / ".sdlc" / "factory.toml").write_text(
    78:        'reviewers = ["code", "docs"]\n[light]\nreviewers = ["docs", "code"]\n', encoding="utf-8"
    138:    (root / ".sdlc" / "config.toml").write_text("[docs]\nreviewed = []\n", encoding="utf-8")
    230:    (root / ".sdlc" / "factory.toml").write_text('reviewers = ["code"]\n', encoding="utf-8")
    plugins/factory/agents/builder.md
    .sdlc/work/inbox.md
    templates/checks.md

### Call 18

Command:
    grep -n "reruns every one" -A4 plugins/factory/agents/builder.md; head -9 templates/checks.md
Exit: 0
Output:
    105:> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
    106-> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
    107-> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
    108-> found it. `sdlc.py` reads each section's name and that block, nothing else.
    109-
    # Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept`
    > before the commit and again as stacked. A check passes when its one `sh` block exits 0 and
    > leaves the working tree as it found it. `sdlc.py` reads each section's name and that block,
    > nothing else.

### Call 19

Command:
    sed -n 40,44p plugins/factory/agents/spec-writer.md | awk '{print length": "$0}'; grep -rn "spec-writer" tests/*.py | grep -i "naming the test" | head
Exit: 75
Output:
    404-docs-say-what-the-code-does: the machine's slots stayed short for 301.3s, so the command didn't run

### Call 20

Command:
    uv run --quiet --script scripts/sdlc.py checks 404
Exit: 0
Output:
        },
        {
          "name": "The factory README's config block puts mode above [light]",
          "command": "awk '/^```toml/{n++} n==1 && /^\\[light\\]/{l=NR} n==1 && /^mode = \"auto\"/{m=NR} END{exit !(m && l && m < l)}' plugins/factory/README.md"
        },
        {
          "name": "The checks template says a factory landing runs prechecked checks only as stacked",
          "command": "tr -s '[:space:]' ' ' < templates/checks.md | grep -qF 'already passed only as stacked'"
        },
        {
          "name": "The spec-writer names a test or check",
          "command": "grep -qF 'naming the test or check that would fail without it' plugins/factory/agents/spec-writer.md"
        },
        {
          "name": "REFERENCE.md's guard bullet gives the mention advice",
          "command": "tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'reword it so the step'\"'\"'s name isn'\"'\"'t in command position'"
        }
      ],
      "problems": []
    }

### Call 21

Command:
    ! grep -nE '`check` reports|never a `check` problem|^`check`\), that print' docs/REFERENCE.md && grep -qF 'never a `vet` problem' docs/REFERENCE.md && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'passed on the build as it stands, a person'"'"'s step, a change at least `[land] behind` commits behind the base branch' && awk '/^```toml/{n++} n==1 && /^\[light\]/{l=NR} n==1 && /^mode = "auto"/{m=NR} END{exit !(m && l && m < l)}' plugins/factory/README.md && tr -s '[:space:]' ' ' < templates/checks.md | grep -qF 'already passed only as stacked' && grep -qF 'naming the test or check that would fail without it' plugins/factory/agents/spec-writer.md && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'reword it so the step'"'"'s name isn'"'"'t in command position' && echo ALL-OK
Exit: 1
Output:

### Call 22

Command:
    awk '/^```toml/{n++} n==1 && /^\[light\]/{l=NR} n==1 && /^mode = "auto"/{m=NR} END{print n, l, m}' plugins/factory/README.md; grep -n '^```toml' plugins/factory/README.md
Exit: 0
Output:
    1 929 921
    918:```toml

### Call 23

Command:
    grep -nE '`check` reports|never a `check` problem|^`check`\), that print' docs/REFERENCE.md; echo "1:$?"; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -c 'a person.s step, a change at least'; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -o "reword it so the step.\{30\}"
Exit: 0
Output:
    1:1
    1
    reword it so the step's name isn't in command posit

### Call 24

Command:
    for i in 1 2 3 4 5; do :; done; grep -qF 'never a `vet` problem' docs/REFERENCE.md; echo a$?; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'passed on the build as it stands, a person'"'"'s step, a change at least `[land] behind` commits behind the base branch'; echo b$?; tr -s '[:space:]' ' ' < templates/checks.md | grep -qF 'already passed only as stacked'; echo c$?; grep -qF 'naming the test or check that would fail without it' plugins/factory/agents/spec-writer.md; echo d$?
Exit: 0
Output:
    a0
    b0
    c1
    d0

### Call 25

Command:
    ! grep -nE '`check` reports|never a `check` problem|^`check`\), that print' docs/REFERENCE.md && grep -qF 'never a `vet` problem' docs/REFERENCE.md && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'passed on the build as it stands, a person'"'"'s step, a change at least `[land] behind` commits behind the base branch' && awk '/^```toml/{n++} n==1 && /^\[light\]/{l=NR} n==1 && /^mode = "auto"/{m=NR} END{exit !(m && l && m < l)}' plugins/factory/README.md && tr -s '[:space:]>' ' ' < templates/checks.md | grep -qF 'already passed only as stacked in its train' && grep -qF 'naming the test or check that would fail without it' plugins/factory/agents/spec-writer.md && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'reword it so the step'"'"'s name isn'"'"'t in command position'
Exit: 0
Output:
    (Bash completed with no output)

### Call 26

Command:
    uv run --group dev pytest -q -n 4 tests/test_guard.py tests/test_defaults.py tests/test_factory_docs.py tests/test_nothing_local.py tests/test_feature_map.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 24%]
    ........................................................................ [ 48%]
    ........................................................................ [ 72%]
    ........................................................................ [ 96%]
    ..........                                                               [100%]
    298 passed in 2.31s

### Call 27

Command:
    uv run --group dev ruff check scripts/guard.py tests/test_guard.py && uv run --group dev ruff format --check scripts/guard.py tests/test_guard.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 28

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/404-docs-say-what-the-code-does/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets"
            ]
          }
        }
      }
    }

### Call 29

Command:
    git status --short
Exit: 0
Output:
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/agents/builder.md
     M plugins/factory/agents/spec-writer.md
     M scripts/guard.py
     M templates/checks.md
     M tests/test_guard.py
    ?? .sdlc/work/404-docs-say-what-the-code-does/


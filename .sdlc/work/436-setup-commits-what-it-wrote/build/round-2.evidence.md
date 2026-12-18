# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a1dbe1e0-1d49-4cc1-a595-29d44ae816f0
Task: rework

### Call 1

Command:
    cat .sdlc/work/436-setup-commits-what-it-wrote/reviews/round-1/verified.md | grep -A8 "KEPT"; sed -n 598,612p docs/REFERENCE.md; grep -n "Setup: \`drift()\` and \`readiness\`" AGENTS.md
Exit: 0
Output:
    - KEPT: docs: C2: AGENTS.md:243: the *Setup* paragraph says nothing about `cmd_setup_commit()`, which this change adds as a new commit path on the base branch. `grep` finds `setup-commit` only in `docs/REFERENCE.md` and `docs/PROCESS.md`, n

    ## Notes
    I ran `git diff` on `docs/REFERENCE.md` and `AGENTS.md`, and a `grep` for `setup-commit`. I ran no tests and no gate.
    can't tell (`restart_first: null`), setup goes on.

    **`.sdlc/setup.json`** is setup's record, written by `sdlc.py record` each time setup writes, and
    committed with the rest by `sdlc.py setup-commit`: one commit, behind setup's one yes, of exactly
    the paths that run wrote and this record, never another path in the checkout, never pushed.
    `setup-commit --check`, run before the question, writes nothing and names the subject, any reason
    it would refuse, and each named path's edits already uncommitted, which the question shows. It holds the plugin version, the config keys that version knew, a hash
    of each block of each default behind one of your docs (`process`, `review`, `health`, `product`,
    `project`), a hash of each plugin template, the files setup created, and whether it added the
    `.claude/worktrees/` line to `.gitignore`. A block is a `##`, `###` or `####` section, or a
    `- **lead**` bullet. Nothing else reads it, and `sdlc.py status` names it when it is missing or
    won't read, or when it is older than the plugin and `drift` finds something setup would draft (the
    same rule that makes `readiness` say `complete: false`). So after a release that changed nothing
    under your setup there is no nudge, and the record keeps the version setup last wrote at: setup
    stops at `complete` and writes nothing.
    243:**Setup: `drift()` and `readiness`.** `sdlc.py record` writes `.sdlc/setup.json` each time setup

### Call 2

Command:
    uv run python - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    t = p.read_text(encoding="utf-8")
    old = """committed with the rest by `sdlc.py setup-commit`: one commit, behind setup's one yes, of exactly
    the paths that run wrote and this record, never another path in the checkout, never pushed.
    `setup-commit --check`, run before the question, writes nothing and names the subject, any reason
    it would refuse, and each named path's edits already uncommitted, which the question shows. It holds the plugin version, the config keys that version knew, a hash
    of each block"""
    new = """committed with the rest. It holds the plugin version, the config keys that version knew, a hash
    of each block"""
    assert t.count(old) == 1
    t = t.replace(old, new)
    tail = """stops at `complete` and writes nothing.
    """
    i = t.index(new)
    j = t.index(tail, i) + len(tail)
    t = t[:j] + """
    **`sdlc.py setup-commit`** is how setup commits what it wrote, behind its one yes: one commit on
    the base branch, in the main checkout, of exactly the paths that run wrote and `.sdlc/setup.json`,
    never another path in the checkout, never pushed. It refuses, committing and staging nothing, from
    a change's worktree, with no base branch or the main checkout off it, for a path that isn't
    setup's (anything under `.sdlc/work/` included) or that holds staged changes, and when nothing
    named changed. `setup-commit --check`, run before the question, writes nothing and names the
    subject, any reason it would refuse, and each named path's edits already uncommitted, which the
    question shows.
    """ + t[j:]
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    sed -n 598,625p docs/REFERENCE.md; sed -n 243,262p AGENTS.md
Exit: 0
Output:
    **Setup: `drift()` and `readiness`.** `sdlc.py record` writes `.sdlc/setup.json` each time setup
    writes, and `drift` compares three ways (the default now, the recorded hash, the host's text), so
    a block the host changed is never proposed. `status`'s setup nudge (`setup_nudge()`) runs `drift`
    only when the record is older than the plugin, and shows only while `drift_pending()`, the rule
    `complete` shares, so a release that changed nothing leaves no nudge and no record to write.
    `breaking` is only what the plugin would now misread: rename or drop a config key, or make the
    script read a new template heading, and `RETIRED_KEYS` or `TEMPLATE_READS` gets the entry in the
    same change. `git.attribution` has no default on purpose: unset is a question setup asks.
    `readiness`'s `complete` lets a rerun read setup's `SKILL.md` alone, and errs towards false: a wrong
    true skips a host's setup without a word. The `setup` case's fixture must stay complete
    (`test_the_set_up_fixture_is_complete`). A nudge in `status` is never a problem: `vet --strict`
    refuses. REFERENCE.md, *After an update*; `cmd_record()`, `cmd_readiness()`.

    **Updates: `cmd_update()` and the update hook.** The plugin's one hook is in `hooks/hooks.json`
    (`test_sdlc_loads_nothing_from_plugins` pins it, and no second): the update check's, which runs
    `sdlc.py update --hook` at a session's `startup`. It only advises: one line or nothing, exit 0
    always, never an update; the line is the release's, else setup's (`setup_nudge()`). The check
    (`scripts/updates.py`) is one `git ls-remote` on the running manifest's `repository` and one
    `claude plugin list --json`
    (`plugin_installs()`, its one reader), at most once a day: the answer is cached in

### Call 3

Command:
    grep -l "AGENTS.md\|REFERENCE.md" tests/*.py | tr '\n' ' '
Exit: 0
Output:
    tests/test_archive.py tests/test_config_resolution.py tests/test_defaults.py tests/test_factory_docs.py tests/test_factory_seed.py tests/test_feature_map.py tests/test_findings.py tests/test_holding.py tests/test_host_cases.py tests/test_me

### Call 4

Command:
    uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_archive.py tests/test_config_resolution.py tests/test_defaults.py tests/test_factory_docs.py tests/test_feature_map.py tests/test_modules.py tests/test_nothing_local.py tests/test_readiness.py tests/test_release.py tests/test_surface.py tests/test_update.py tests/test_skills.py
Exit: 0
Output:
    ........................................................................ [  5%]
    ........................................................................ [ 10%]
    ........................................................................ [ 16%]
    ........................................................................ [ 21%]
    ........................................................................ [ 27%]
    ........................................................................ [ 32%]
    ........................................................................ [ 38%]
    ........................................................................ [ 43%]
    ........................................................................ [ 48%]
    ........................................................................ [ 54%]
    ........................................................................ [ 59%]
    ........................................................................ [ 65%]
    ........................................................................ [ 70%]
    ........................................................................ [ 76%]
    ........................................................................ [ 81%]
    ........................................................................ [ 87%]
    ........................................................................ [ 92%]
    ........................................................................ [ 97%]
    ............................                                             [100%]
    1324 passed in 224.66s (0:03:44)

### Call 5

Command:
    sh -c "$(awk '/^```sh$/{f=1;next}/^```$/{f=0}f' .sdlc/work/436-setup-commits-what-it-wrote/checks.md)"
Exit: 0
Output:
    (Bash completed with no output)


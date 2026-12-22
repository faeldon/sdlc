# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b679440f-8aae-4fc6-95d9-0ea8583c3dab
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/522-handover-is-a-close-key; D=.sdlc/work/522-handover-is-a-close-key; ls -R $D; cat $D/intent.md; cat $D/spec.md
Exit: 1
Output:
    ## Constraints

    - No other close key's signal, words or order changes.
    - Close's own reading of the key (from the base branch before the merge) doesn't change.

    ## Open questions

    - None.

    ## Approach

    Add `("commands", "land_deploy_handover")` to `CLOSE_KEYS` after `("commands", "land_deploy")`,
    and widen the comment above it to say it holds the keys that decide what a close runs or how its
    deploy's exit is read. `_close_value()` renders a list as JSON already. Add a test beside the
    existing `close_keys_set()` tests: a change setting `land_deploy_handover = [77]` is named with
    `base` `unset` and `lands` `[77]`; one leaving it as forked is not. Name the key in the land skill's
    Step 1 list of `commands` keys, the README's list and REFERENCE.md's, and in the autopilot skill's
    list if it has one.
    cat: .sdlc/work/522-handover-is-a-close-key/spec.md: No such file or directory

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/522-handover-is-a-close-key; D=.sdlc/work/522-handover-is-a-close-key; cat $D/plan.md $D/build/round-1.gate.md $D/build/round-1.md $D/build/round-1.files; ls $D $D/reviews; git status --short; git log --oneline -5; git diff $(git merge-base HEAD main) -- . ':(exclude).sdlc'
Exit: 0
Output:
    +    assert entry["commands"] == [{"key": key, "base": was, "lands": lands}]
    +    assert f"  - {key}: {was} → {lands}" in out["shown"], out["shown"]
    +
    +
     @needs_uv
     def test_the_bases_cleanup_is_named_only_when_close_runs_it(tmp_path, capsys) -> None:
         """452 R8: the base's `close_cleanup` is named in the entries (`{id}` filled), `shown` and the
    diff --git a/tests/test_modules.py b/tests/test_modules.py
    index 4f047939..9afe814d 100644
    --- a/tests/test_modules.py
    +++ b/tests/test_modules.py
    @@ -1258,7 +1258,7 @@ def test_close_keys_are_config_keys() -> None:
         sdlc = _load("sdlc_close_keys", SDLC_PY)
         factory = _load("factory_close_keys", FACTORY_PY)
         keys = factory.landing.CLOSE_KEYS
    -    assert len(keys) == 7 and len(set(keys)) == 7, keys
    +    assert len(keys) == 8 and len(set(keys)) == 8, keys
         assert keys[-1] == ("release", "remote"), keys
         missing = [f"{s}.{k}" for s, k in keys if k not in sdlc.CONFIG_KEYS.get(s, {})]
         assert not missing, missing

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/522-handover-is-a-close-key; grep -n -A45 "^def _repo(\|^def _config(\|^def _ready(\|^def _sets(\|^def _run(\|^def needs_uv\|^needs_uv\|^factory = \|^def _load" tests/test_land.py; grep -n "close_cleanup_runs" -r plugins docs README.md skills scripts/sdlc.py | head -40; echo $SDLC_CPUS
Exit: 0
Output:
    7287-    by = {c["change"]: c for c in out["batch"]}
    plugins/factory/README.md:235:  branch's `close_cleanup_runs` true, the question's details and what it shows name the cleanup each close
    plugins/factory/README.md:239:  `land_deploy_handover` (how its deploy's exit is read), `close_cleanup`, `close_cleanup_runs`,
    plugins/factory/scripts/landing.py:1198:    in, only while its `close_cleanup_runs` is TOML `true`, as `sdlc.py` keeps a non-bool as off;
    plugins/factory/scripts/landing.py:1213:    if commands.get("close_cleanup_runs") is not True or not isinstance(command, str):
    plugins/factory/scripts/landing.py:1226:    ("commands", "close_cleanup"), ("commands", "close_cleanup_runs"),
    plugins/factory/skills/land/SKILL.md:133:its `close_cleanup_runs` is true, its cleanup, as its close runs each (`Deploy after its close:`,
    plugins/factory/skills/land/SKILL.md:161:`land_deploy_handover`, `close_cleanup`, `close_cleanup_runs`, `archive.target`,
    docs/REFERENCE.md:39:close_cleanup_runs = false                  # true: close runs close_cleanup itself, last, behind its question
    docs/REFERENCE.md:131:`archive.command`, `commands.close_cleanup` under `close_cleanup_runs`, `commands.land_deploy`,
    docs/REFERENCE.md:141:With `commands.close_cleanup_runs = true`, `/sdlc:close` names the cleanup in its question, and a
    plugins/factory/skills/autopilot/SKILL.md:146:branch's `[commands] close_cleanup_runs` is true and it names `close_cleanup`, the question adds
    skills/close/SKILL.md:3:description: Close a shipped change from the session you're in — bring the session back to the main checkout, fast-forward main to the change's branch, mirror its folder to the tracker (its GitHub issue by default),
    skills/close/SKILL.md:21:of it behind one approval, the cleanup last and only when `commands.close_cleanup_runs` says close
    scripts/sdlc.py:264:        # The command that removes it; {id}. Handed to the human, or, with close_cleanup_runs,
    scripts/sdlc.py:267:        "close_cleanup_runs": False,
    scripts/sdlc.py:452:BOOL_KEYS = ("transcripts", "attribution", "close_cleanup_runs")
    scripts/sdlc.py:623:    if cfg["commands"]["close_cleanup_runs"] and not cfg["commands"]["close_cleanup"]:
    scripts/sdlc.py:624:        warnings.append("commands.close_cleanup_runs is on with no close_cleanup: nothing runs")
    1

### Call 4

Command:
    S=$(mktemp -d /tmp/b522.XXXXXX); echo $S; mkdir $S/repo; cat > $S/e2e.py <<'EOF'
    import json, os, subprocess, sys
    from pathlib import Path

    clone = Path(sys.argv[1]); scratch = Path(sys.argv[2])
    sys.path[:0] = [str(clone / "tests"), str(clone / "scripts")]
    import test_land as t

    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV" and not k.startswith("SDLC_")}
    for name, base, mine in [
        ("sets", "", "land_deploy_handover = [77]\n"),
        ("changes", "land_deploy_handover = []\n", "land_deploy_handover = [77]\n"),
        ("removes", "land_deploy_handover = [77]\n", ""),
        ("asforked", "land_deploy_handover = [77]\n", "land_deploy_handover = [77]\n"),
    ]:
        d = scratch / "repo" / name
        d.mkdir(parents=True)
        root = t._repo(d)
        t._config(root, f"[commands]\n{base}")
        tree = t._ready(root, "handover", "handover's")
        t._sets(tree, f"[commands]\n{mine}\n[review]\nsensitive = ['x/']\n")
        p = subprocess.run(
            ["uv", "run", "--quiet", "--script", str(clone / "plugins/factory/scripts/factory.py"), "land-check"],
            cwd=root, env=env, capture_output=True, encoding="utf-8")
        print("==", name, "exit", p.returncode, p.stderr[-500:])
        out = json.loads(p.stdout)
        e = out["batch"][0]
        print(" clear:", out["clear"], "excluded:", out["excluded"])
        print(" kinds:", e["signal_kinds"]); print(" signals:", e["signals"]); print(" commands:", e.get("commands"))
        print("\n".join(l for l in out["shown"].splitlines() if "close runs" in l or "commands." in l))
    EOF
    uv run --group dev python $S/e2e.py "$PWD" $S
Exit: 0
Output:
      - commands.land_deploy_handover: unset → [77]
    == changes exit 0
     clear: False excluded: []
     kinds: ['commands']
     signals: ['sets what a close runs: commands.land_deploy_handover: [] → [77]']
     commands: [{'key': 'commands.land_deploy_handover', 'base': '[]', 'lands': '[77]'}]
      What a close runs, as it sets it:
      - commands.land_deploy_handover: [] → [77]
    == removes exit 0
     clear: False excluded: []
     kinds: ['commands']
     signals: ['sets what a close runs: commands.land_deploy_handover: [77] → unset']
     commands: [{'key': 'commands.land_deploy_handover', 'base': '[77]', 'lands': 'unset'}]
      What a close runs, as it sets it:
      - commands.land_deploy_handover: [77] → unset
    == asforked exit 0
     clear: True excluded: []
     kinds: []
     signals: []
     commands: None

### Call 5

Command:
    uv run --group dev pytest -q -n 1 tests/test_land.py -k "handover_codes or sets_a_close_key" tests/test_modules.py tests/test_autopilot.py -k "handover_codes or sets_a_close_key or close_keys_are_config_keys or holds_a_change_that_sets_a_close_key"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........                                                                 [100%]
    8 passed in 4.23s

### Call 6

Command:
    sed -n 125,142p docs/REFERENCE.md; grep -rn "release\.remote\|land_deploy_handover" plugins/factory/skills docs/REFERENCE.md plugins/factory/README.md plugins/factory/scripts/autopilot.py | cut -c1-200
Exit: 0
Output:
    Git for Windows', never `cmd.exe`. So one config means the same thing in every session, whichever
    shell Claude Code runs its own commands in there, PowerShell or Git Bash: the commands a host
    configures still run through Git for Windows' `sh`. With no `sh` on Windows the command is
    refused, saying so. Their output is read
    as UTF-8, with any byte that isn't UTF-8 replaced.

    With `commands.close_cleanup_runs = true`, `/sdlc:close` names the cleanup in its question, and a
    yes has `sdlc.py close` run it as its last step: after the merge, the `Close` (or `Drop`) commit,
    plugins/factory/skills/land/SKILL.md:161:`land_deploy_handover`, `close_cleanup`, `close_cleanup_runs`, `archive.target`,
    plugins/factory/skills/land/SKILL.md:162:`archive.command`, `git.push` or `release.remote`, each with its base and landed values, or a
    plugins/factory/README.md:230:  deploy that exits with a code the base branch's `[commands] land_deploy_handover` lists is
    plugins/factory/README.md:239:  `land_deploy_handover` (how its deploy's exit is read), `close_cleanup`, `close_cleanup_runs`,
    plugins/factory/README.md:240:  `archive.target`, `archive.command`, `git.push` or `release.remote` (where a close pushes) carries
    docs/REFERENCE.md:41:land_deploy_handover = [77]                 # [] by default: exits of land_deploy that hand the rest to you, recorded waiting
    docs/REFERENCE.md:151:`land_deploy_handover`, which decides how the deploy's exit is read, `archive.target`,
    docs/REFERENCE.md:152:`archive.command`, `git.push` and `release.remote`, where it pushes) carries a `commands` signal
    docs/REFERENCE.md:163:is a handover. `commands.land_deploy_handover`, `[]` by default, lists the exits (whole numbers
    docs/REFERENCE.md:182:- `waiting`: it exited with a code `land_deploy_handover` lists. It keeps what a stopped deploy
    docs/REFERENCE.md:1551:remote-tracking ref (`<release.remote>/<git.base>`) names, is read through the tracker: one
    docs/REFERENCE.md:1729:skips the upload. After that mark, publish pushes the notes ref to `release.remote`, never forced,

### Call 7

Command:
    uv run --group dev python $(ls -d /tmp/b522.5o3hgV)/e2e.py "$PWD" "$(mktemp -d /tmp/b522x.XXXXXX)"
Exit: 0
Output:
      - commands.land_deploy_handover: unset → [77]
    == changes exit 0
     clear: False excluded: []
     kinds: ['commands']
     signals: ['sets what a close runs: commands.land_deploy_handover: [] → [77]']
     commands: [{'key': 'commands.land_deploy_handover', 'base': '[]', 'lands': '[77]'}]
      What a close runs, as it sets it:
      - commands.land_deploy_handover: [] → [77]
    == removes exit 0
     clear: False excluded: []
     kinds: ['commands']
     signals: ['sets what a close runs: commands.land_deploy_handover: [77] → unset']
     commands: [{'key': 'commands.land_deploy_handover', 'base': '[77]', 'lands': 'unset'}]
      What a close runs, as it sets it:
      - commands.land_deploy_handover: [77] → unset
    == asforked exit 0
     clear: True excluded: []
     kinds: []
     signals: []
     commands: None

### Call 8

Command:
    mkdir /tmp/b522.5o3hgV/run3
Exit: 0
Output:
    (Bash completed with no output)

### Call 9

Command:
    uv run --group dev python /tmp/b522.5o3hgV/e2e.py "$PWD" /tmp/b522.5o3hgV/run3
Exit: 0
Output:
      - commands.land_deploy_handover: unset → [77]
    == changes exit 0
     clear: False excluded: []
     kinds: ['commands']
     signals: ['sets what a close runs: commands.land_deploy_handover: [] → [77]']
     commands: [{'key': 'commands.land_deploy_handover', 'base': '[]', 'lands': '[77]'}]
      What a close runs, as it sets it:
      - commands.land_deploy_handover: [] → [77]
    == removes exit 0
     clear: False excluded: []
     kinds: ['commands']
     signals: ['sets what a close runs: commands.land_deploy_handover: [77] → unset']
     commands: [{'key': 'commands.land_deploy_handover', 'base': '[77]', 'lands': 'unset'}]
      What a close runs, as it sets it:
      - commands.land_deploy_handover: [77] → unset
    == asforked exit 0
     clear: True excluded: []
     kinds: []
     signals: []
     commands: None

### Call 10

Command:
    uv run --group dev pytest -q -n 1 tests/test_land.py tests/test_modules.py tests/test_autopilot.py -k "handover_codes or sets_a_close_key or close_keys_are_config_keys or holds_a_change_that_sets_a_close_key"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........                                                                 [100%]
    8 passed in 4.38s


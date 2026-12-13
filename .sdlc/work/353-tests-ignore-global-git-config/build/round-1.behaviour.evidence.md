# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d6b28697-0a50-4927-936f-a812ca3954b9
Task: review

### Call 1

Command:
    D=.sdlc/work/353-tests-ignore-global-git-config; ls -R $D; cat $D/intent.md $D/checks.md $D/decisions.md $D/build/round-1.gate.md; git status --short; git log --oneline -5
Exit: 0
Output:
        ⚠ Found 1 plugin directory warning:

          ❯ .claude-plugin/plugin.json icon: No icon (ICON_MISSING). No icon found in the plugin. The validator looked for `icon` in plugin.json and for a file at .claude-plugin/icon.png or .svg, assets/icon.png or .svg, or a similar path.
            Fix: Add a square PNG to the plugin folder at .claude-plugin/icon.png, or set `icon` in plugin.json to the path of a square PNG or JPEG in the plugin: 512 to 2048 px on each side, under 2 MB. SVG and WebP are not accepted. That file

        These plugin directory checks do not change the result below.

        The directory also runs a safety scan and a policy review that this command does not.

        ✔ Validation passed
     M tests/conftest.py
     M tests/test_adoption.py
     M tests/test_suite_shape.py
    ?? .sdlc/work/353-tests-ignore-global-git-config/
    5d65179e Retire 2026-12-13-1
    a4ef4e68 Close 350-landing-fix-in-own-folder
    82cc9a00 A landing fix to the change's own documents counts as a fix
    903714a7 Close 345-surface-supervised-calls
    705fc76e The retrospective never calls a command unused when it runs where no record shows it

### Call 2

Command:
    git diff; cat .sdlc/work/353-tests-ignore-global-git-config/build/round-1.md; cat .sdlc/work/353-tests-ignore-global-git-config/build/round-1.files; cat round-check.sh check.sh
Exit: 0
Output:
    claude plugin validate --strict .
    claude plugin validate --strict plugins/factory
    #!/usr/bin/env bash
    # Everything that says whether this plugin is correct. Fail-fast: a step that fails stops the rest,
    # so a green finish means every step ran and passed.
    set -euo pipefail
    cd "$(dirname "$0")"

    uv run --quiet --group dev ruff check .
    uv run --quiet --group dev ruff format --check .
    # No tolerance for pytest's exit 5 ("no tests collected"): discovery breaking is a red gate. The
    # tests run across the cores (pytest-xdist), which keeps pytest's exit codes: as many workers as
    # the share of the machine a gate gives in `SDLC_CPUS`, else one per core. The summary's `skipped`
    # count is expected: the pairs of board states that can't overlap, and the `browser` tests on a
    # machine without Chromium (docs/CONTRIBUTING.md, *The gate*). `pytest -rs` names each reason.
    uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}"
    # The sdlc plugin and the marketplace live in one folder here, so one validate covers both. The
    # optional factory is a plugin of its own.
    claude plugin validate --strict .
    claude plugin validate --strict plugins/factory

### Call 3

Command:
    cat .sdlc/round-tests.py | head -90; rg -n 'scope=|GIT_CONFIG|env=\{|env = \{|environ\.clear|delenv\("HOME|env\.pop|"HOME"' tests | head -80; rg -n 'GIT_CONFIG|startswith\("GIT' scripts plugins/factory/scripts evals .sdlc/*.py
Exit: 0
Output:
    tests/in_process.py:192:        env = {k: v for k, v in factory.host_env().items() if k not in factory.UNSET_FOR_SDLC}
    tests/test_autopilot.py:2188:    env = {k: v for k, v in factory.os.environ.items() if k not in ("VIRTUAL_ENV", *MARKERS)}
    tests/test_sdlc.py:2817:    monkeypatch.setenv("HOME", str(user))
    tests/test_hand_gate.py:256:    monkeypatch.setenv("HOME", str(repo.parent))
    tests/test_hand_gate.py:358:    monkeypatch.setenv("HOME", str(repo.parent / "home"))
    tests/test_hand_gate.py:391:    monkeypatch.setenv("HOME", str(repo.parent / "home"))
    tests/test_hand_gate.py:414:    monkeypatch.setenv("HOME", str(repo.parent))
    tests/test_hand_gate.py:843:    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"} | {"HOME": str(home)}
    tests/test_factory_gate.py:301:    monkeypatch.setenv("HOME", str(tmp_path))
    tests/test_factory_gate.py:329:    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    tests/test_factory_gate.py:358:    monkeypatch.setenv("HOME", str(tmp_path))
    tests/test_factory_gate.py:377:    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    tests/test_factory_gate.py:391:    monkeypatch.setenv("HOME", str(tmp_path))
    tests/test_adoption.py:39:    env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"} | GIT_ID
    tests/test_adoption.py:566:    env = {k: v for k, v in os.environ.items() if k not in dropped}
    tests/test_adoption.py:745:        env = {k: v for k, v in os.environ.items() if k != "VIRTUAL_ENV"} | GIT_ID
    tests/test_round_tests.py:1164:    env = {k: v for k, v in os.environ.items() if k not in ("SDLC_CHANGED", "SDLC_FORK")}
    tests/test_round_tests.py:1194:    env = {**env, "SDLC_CHANGED": "kept.py\ngone.py\nREADME.md\nsub dir/spaced.py",
    tests/test_round_tests.py:1216:    env = {**env, "SDLC_CHANGED": "README.md", "SDLC_FORK": "abc", "FAIL_ON": "pytest",
    tests/test_land.py:262:    want_env = {k: v for k, v in factory.landing._run_env(root).items() if k != marker}

### Call 4

Command:
    S=$(mktemp -d /tmp/b353.XXXXXX) && mkdir -p "$S/home" "$S/hooks" && printf '#!/bin/sh\nexit 1\n' > "$S/hooks/pre-commit" && chmod +x "$S/hooks/pre-commit" && printf '[commit]\n\tgpgsign = true\n[gpg]\n\tprogram = /nonexistent/gpg\n[core]\n\thooksPath = %s\n[init]\n\tdefaultBranch = hostile\n' "$S/hooks" > "$S/home/.gitconfig" && cp "$S/home/.gitconfig" "$S/system" && echo "$S"; sed -n 115,205p <path-to-clone>/.claude/worktrees/353-tests-ignore-global-git-config/tests/in_process.py
Exit: 0
Output:
                    (
                        f"in-process sdlc.py refused: sdlc_path() names {path}, the loaded module is "
                        f"{loaded}"
                    ),
                )
            factory._git_forget()
            env = {k: v for k, v in factory.host_env().items() if k not in factory.UNSET_FOR_SDLC}
            if pinned:
                env[factory.OWN_SCRIPT_ENV] = "factory"
            with _as_a_child(factory, sdlc, [str(path), *args], cwd, env, step=False) as (out, err):
                code = _exit(sdlc.main)
            return code, _json(out.getvalue()), out.getvalue() + err.getvalue()

        _sdlc.__wrapped__ = real
        return _sdlc


    def _step(factory, sdlc, main: Path, argv: list[str], cwd: Path) -> tuple[int, str, str]:
        env = factory.landing._run_env(main)
        script = str(factory.FACTORY_SCRIPT)

### Call 5

Command:
    HOME=/tmp/b353.3FoNTL/home XDG_CONFIG_HOME=/tmp/b353.3FoNTL/home/.config GIT_CONFIG_SYSTEM=/tmp/b353.3FoNTL/system UV_CACHE_DIR="$(uv cache dir)" uv run --group dev pytest -q tests/test_suite_shape.py tests/test_adoption.py tests/test_resolve.py tests/test_train.py::test_the_lock_is_reentrant_in_a_thread_and_exclusive_across_threads
Exit: 0
Output:
    .............................                                            [100%]
    29 passed in 160.76s (0:02:40)

### Call 6

Command:
    cd /tmp/b353.3FoNTL && git init -q control && cd control && HOME=/tmp/b353.3FoNTL/home git commit -q --allow-empty -m init
Exit: 128
Output:
    Author identity unknown

    *** Please tell me who you are.

    Run

      git config --global user.email "you@example.com"
      git config --global user.name "Your Name"

    to set your account's default identity.
    Omit --global to set the identity only in this repository.

    fatal: unable to auto-detect email address (got 'jafaeldon@mbp-m1.(none)')

### Call 7

Command:
    cd /tmp/b353.3FoNTL/control && HOME=/tmp/b353.3FoNTL/home git -c user.name=t -c user.email=t@t commit -q --allow-empty -m init
Exit: 1
Output:

### Call 8

Command:
    cd /tmp/b353.3FoNTL && mkdir -p xdg/git ig && printf 'hidden.md\n' > xdg/git/ignore && : > empty && git init -q ig && touch ig/hidden.md && XDG_CONFIG_HOME=/tmp/b353.3FoNTL/xdg GIT_CONFIG_GLOBAL=/tmp/b353.3FoNTL/empty GIT_CONFIG_NOSYSTEM=1 git -C ig status --porcelain --ignored
Exit: 0
Output:
    !! hidden.md
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/353-tests-ignore-global-git-config


# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: a324d5fa-b13c-47f0-980b-430cc7eeb7ce
Task: land-review

### Call 1

Command:
    git diff 76866bd7858b96d840bb995d2f136ef2c7d3ce14...HEAD --stat && ls .sdlc/work/600-remote-fallback-says-why .sdlc/work/600-remote-fallback-says-why/build; cat .sdlc/work/600-remote-fallback-says-why/intent.md; cat .sdlc/work/600-remote-fallback-says-why/checks.md
Exit: 1
Output:
      `_placeholders()` as the tail is, never the mirror's name or a path on this machine.
    - No gate's verdict changes: a stalled install is still 75, never red.

    ## Open questions

    - None.

    ## Approach

    In `cmd_gate()`, on the remote's clean 75, take the last line of `runs[0]["output"]` that starts
    "The remote gate couldn't run: ", keep the text after it up to "The gate to run here", and append it
    to `fallback`; write `Fallback: <why>` into the record beside its `Command:`/`Remote:` lines,
    through `_placeholders()`. In `gate.yml`, add `timeout-minutes: 4` to the playwright install step
    (its normal run is 13–17 s; slow ones that still passed took up to 504 s, so 4 minutes trades those
    rare slow passes for an early fallback). Complete `remote_gate.py`'s docstring. Tests as the
    Outcome says. Because this edits `gate.yml`, this change's own remote gates fall back until the
    mirror's copy matches, and so does every remote gate after it lands until the mirror is updated:
    `- PERSON:` update the mirror's `gate.yml` right after the landing, by the step in
    `docs/CONTRIBUTING.md`, *The round gate off this machine*.
    [31m[bat error][0m: '.sdlc/work/600-remote-fallback-says-why/checks.md': No such file or directory (os error 2)

### Call 2

Command:
    git diff 76866bd7858b96d840bb995d2f136ef2c7d3ce14...HEAD -- .github plugins tests docs | head -400; cat .sdlc/work/600-remote-fallback-says-why/build/round-1.gate.md
Exit: 0
Output:
    +
     def test_every_gh_call_names_github_com(world, capsys, fake_time) -> None:
         """567 R14 (nit 2026-12-25-14): with the caller's `GH_HOST` another host, every `gh api` call
         ends `--hostname github.com`, and every call, the `--repo` ones included, is given
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh
    Worktree: 4fe6208be0930bfb5beaf8d4d292d67e997fd44f
    Build: 9c5148617d5c1f42
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    From: check, 411.3s, ended 2026-12-26T05:13:56Z
    Tree: unchanged

    Last 80 lines of its output:

        its output went to the session that ran the check

### Call 3

Command:
    grep -n "couldn't run" tests/remote_gate.py | head; uv run --group dev pytest -q -n 2 tests/test_factory_gate.py -k "fallback_says_why or reason_names_no_path or remote_fallback" tests/test_remote_gate.py::test_the_install_step_times_out_before_the_job tests/test_remote_gate.py::test_the_budget_fits_the_gate_timeout 2>&1 | tail -8
Exit: 0
Output:
    20:- 75 (`EX_TEMPFAIL`), the remote couldn't run: `check.sh` exits 75 and runs nothing else, handing
    27:fallback's says why the remote couldn't run instead, on its `Fallback: <why>` line (600).
    44:line a 75 prints, "The remote gate couldn't run: <why>. The gate to run here: <command>.", is
    119:# What the round gate is called here, named when the remote couldn't run (567 R12); and, by mode,
    148:    """The remote couldn't run, and why: `run` exits 75, handing the round gate back."""
    803:        gate.say(f"The remote gate couldn't run: {why}. The gate to run here: {local}.")
    809:        gate.say(f"The remote gate couldn't run: {type(error).__name__}: {error}. "
    bringing up nodes...
    bringing up nodes...

    ......                                                                   [100%]
    6 passed in 3.21s

### Call 4

Command:
    sed -n 800,812p tests/remote_gate.py; uv run --group dev python - <<'E'
    import importlib.util as u
    s=u.spec_from_file_location("f","plugins/factory/scripts/factory.py");m=u.module_from_spec(s)
    try:
        s.loader.exec_module(m)
        print(repr(m.remote_reason("x\nThe remote gate couldn't run: the run was cancelled. The gate to run here: ./check.sh --round.\n")))
        print(repr(m.remote_reason("The remote gate couldn't run: ValueError: bad. thing. The gate to run here: ./c.")))
    except Exception as e: print("ERR",e)
    E
Exit: 0
Output:
        try:
            return gate.attempt()
        except Fallback as why:
            gate.say(f"The remote gate couldn't run: {why}. The gate to run here: {local}.")
            return FALLBACK
        except Interrupted as caught:
            gate.say(f"The remote gate was stopped by signal {caught.signum}")
            return 128 + caught.signum
        except Exception as error:  # noqa: BLE001 - a fault of the helper's reads as the remote's
            gate.say(f"The remote gate couldn't run: {type(error).__name__}: {error}. "
                     f"The gate to run here: {local}.")  # fmt: skip
            return FALLBACK
        finally:
    'the run was cancelled'
    'ValueError: bad. thing'


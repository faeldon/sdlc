# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3184e280-a20f-4a08-b8e8-f90a130e2148
Task: rework

### Call 1

Command:
    sed -n 955,962p plugins/factory/README.md; sed -n 1024,1032p plugins/factory/README.md
Exit: 0
Output:
                                               # SDLC-BUSY-UNTIL (1-1440)

    [evidence]                                 # what an evidence record never holds, beyond a
                                               # credential, read from the base branch
    # redact = ['(?i)\bwidget-\d+\b']          # each match written as <redacted> in a record's
                                               # commands, output and whys: text your own check
                                               # refuses in any committed file

    builder that greps for that pattern would otherwise leave it in its evidence record, which the
    change commits and no one may edit, and the landing's gate would go red on it. A citation of the
    command as it ran still matches its redacted run. A pattern that isn't a regular expression, or
    that matches the empty string, is a warning naming it in `config` and `start`, and is left out.
    The reply itself is the agent's text, not a record: a pattern in it can be edited out by hand.

    `serve`, `shoot` and `paths` must all be set for a UI review; the screenshot command is yours, so
    any tool that writes a PNG to `{out}` will do, and Playwright's CLI is one (`npx playwright
    install chromium` once, or `uvx --from playwright playwright …` without Node). A page that fills in after it loads needs the

### Call 2

Command:
    uv run --group dev pytest -q tests/test_factory_docs.py tests/test_feature_map.py
Exit: 0
Output:
    ...............................................                          [100%]
    47 passed in 3.75s


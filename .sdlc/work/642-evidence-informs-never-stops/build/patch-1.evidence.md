# Evidence: build/patch-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: fb4ccfce-597d-4134-abdf-b7f46aaa285a
Task: patch

### Call 1

Command:
    git show HEAD:plugins/factory/scripts/evidence.py | grep -n -E '^(SHAPE_|CITED_|READ_NOT_RUN|EVIDENCE_NO_SECTION|EVIDENCE_CITES_NOTHING)[A-Z_]* =|^def (cited_commands|citations_digest|never_ran_findings|_never_ran_shape|_expected_run|_found|_wrong|_inside_run|_unread_run)\(' ; git show HEAD:plugins/factory/scripts/factory.py | grep -n -E '^def (replaced_digest|never_ran_line)\('; grep -n -A4 '^## The citation judge is gone' .sdlc/work/642-evidence-informs-never-stops/checks.md
Exit: 0
Output:
    45:## The citation judge is gone
    46-
    47-R12: only defining one of the judge's names again, or regrowing `evidence.py`, could fail it.
    48-
    49-```sh

### Call 2

Command:
    sed -n 45,60p .sdlc/work/642-evidence-informs-never-stops/checks.md; grep -rnE --include='*.py' '^(CITED_|SHAPE_)[A-Z_]* =' plugins/factory/scripts scripts
Exit: 0
Output:
    ## The citation judge is gone

    R12: only defining one of the judge's names again, or regrowing `evidence.py`, could fail it.

    ```sh
    ! git grep -n -E '^(def )?(cited_commands|citations_digest|never_ran_findings|_never_ran_shape|_expected_run|_found|_wrong|_inside_run|_unread_run|CITED_[A-Z_]+|READ_NOT_RUN|EVIDENCE_NO_SECTION|EVIDENCE_CITES_NOTHING|SHAPE_[A-Z]+|replaced_d
    ! grep -n -E 'evidence\.(CITED_|READ_NOT_RUN|EVIDENCE_NO_SECTION|EVIDENCE_CITES_NOTHING)' plugins/factory/scripts/factory.py
    test "$(wc -l < plugins/factory/scripts/evidence.py)" -le 1200
    ```

    ## The docs drop the citation judge

    R13: only rewording the docs back to the judge could fail it.

    ```sh
    readme=$(tr -s '[:space:]' ' ' < plugins/factory/README.md)
    scripts/sdlc.py:13118:CITED_EXTS = frozenset({
    scripts/sdlc.py:13123:CITED_TOKEN_RE = <redacted>
    scripts/sdlc.py:13124:CITED_NAME_RE = re.compile(r"`([A-Za-z_][\w.]*)\([^`]*\)`")
    scripts/sdlc.py:13126:CITED_LINE_RE = re.compile(r":\d+(?:-\d+)?$")

### Call 3

Command:
    grep -rnE --include='*.py' '^def (_expected_run|_found|_wrong|_inside_run|_unread_run)\(' scripts plugins/factory/scripts; echo "grep exit: $?"
Exit: 0
Output:
    scripts/closing.py:5426:def _found(name: str, state: bool | None, do: str) -> dict:
    grep exit: 0

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py accept 642
Exit: 0
Output:
        },
        {
          "name": "The docs drop the citation judge",
          "command": "readme=$(tr -s '[:space:]' ' ' < plugins/factory/README.md)\ncase \"$readme\" in *'**Shown, not said.** Working, high-quality code matters more than a step that adds nothing to it: proof of a claim is welcome, and never re
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "8ab62d49eba706854798888f57bd613eba6a2fb0",
      "problems": [],
      "warnings": []
    }

### Call 5

Command:
    grep -n 'def _run_check\|def cmd_accept\|def _accept_one\|"sh", "-' scripts/sdlc.py | head; grep -n 'set -e\|errexit\|"-ec"\|"-e"' scripts/sdlc.py | head
Exit: 0
Stages: 0 0
Output:
    4612:def cmd_accept(root: Path, ident: str, base: str | None = None) -> int:
    1252:        if arg == "-e":
    2114:GREP_VALUE_OPTIONS = {"-e", "-f", "-m", "-A", "-B", "-C", "-d", "-D", "--regexp", "--file",
    2192:            if word in {"-e", "--regexp"} and i + 1 < len(args):
    8380:            and _git(main, "cat-file", "-e", f"{trunk}:.sdlc/{LAST_ID}") is not None
    11877:    tracked = _git(home, "cat-file", "-e", f"HEAD:{reg}") is not None
    11885:        if _git(home, "cat-file", "-e", f"{r.tip}^{{commit}}") is None:
    12030:        tracked = _git(home, "cat-file", "-e", f"HEAD:{reg}") is not None
    13296:        found = _git(home, "grep", "-o", "-w", "-F", "-z", *(a for n in names for a in ("-e", n)),
    13407:        pattern = [a for n in sorted(names) for a in ("-e", n)]
    16125:    first = _git(home, "cat-file", "-e", f"HEAD:{HOST_DIR}/config.toml") is None

### Call 6

Command:
    sed -n 4612,4700p scripts/sdlc.py | grep -n '_sh\|run_check\|accept_check\|def \|command' | head -20
Exit: 0
Stages: 0 0 0
Output:
    1:def cmd_accept(root: Path, ident: str, base: str | None = None) -> int:
    8:    or a skill's allowed-tools, since an agent may have written the commands: a person sees them
    28:    def text(out: str | bytes | None) -> str:
    40:                _sh(check["command"]),
    62:                "command": check["command"],
    84:@command(

### Call 7

Command:
    grep -n -A12 '^def _sh(' scripts/sdlc.py
Exit: 0
Output:
    1323:def _sh(command: str) -> list[str]:
    1324-    """The argv that runs a host's command, or a check's, through `sh -c` on every platform:
    1325-    `/bin/sh`, as `shell=True` uses, and on Windows the `sh` on PATH, Git for Windows', never
    1326-    `cmd.exe`, so one config means one thing everywhere. Raises OSError when Windows has none.
    1327-    `trackers/command.py` keeps a copy, pinned to this one by a test."""
    1328-    if os.name != "nt":
    1329-        return ["/bin/sh", "-c", command]
    1330-    found = shutil.which("sh")
    1331-    if found is None:
    1332-        raise OSError("no sh on PATH: install Git for Windows, whose sh runs a host's commands")
    1333-    return [found, "-c", command]
    1334-
    1335-

### Call 8

Command:
    uv run --quiet --script scripts/sdlc.py accept 642 | python3 -c "import json,sys; d=json.load(sys.stdin); [print(c['name'], c['exit'], repr(c['output'][:200])) for c in d['checks']]"
Exit: 0
Stages: 1 0
Output:
    No prompt asks for a citation 0 ''
    The reviewers and the approver read the record 0 ''
    The citation judge is gone 1 'plugins/factory/scripts/evidence.py:651:CITED_RED_RUN = "a red run"'
    The docs drop the citation judge 0 ''

### Call 9

Command:
    uv run --quiet --script scripts/sdlc.py accept 642 | python3 -c "import json,sys; d=json.load(sys.stdin); [print(c['name'], c['exit'], repr(c['output'][:200])) for c in d['checks']]"
Exit: 0
Stages: 1 0
Output:
    No prompt asks for a citation 0 ''
    The reviewers and the approver read the record 0 ''
    The citation judge is gone 1 'scripts/run_records.py:2644:def citations_digest(cited):'
    The docs drop the citation judge 0 ''

### Call 10

Command:
    uv run --quiet --script scripts/sdlc.py accept 642 | python3 -c "import json,sys; d=json.load(sys.stdin); [print(c['name'], c['exit'], repr(c['output'][:200])) for c in d['checks']]"
Exit: 0
Stages: 1 0
Output:
    No prompt asks for a citation 0 ''
    The reviewers and the approver read the record 0 ''
    The citation judge is gone 0 ''
    The docs drop the citation judge 1 ''

### Call 11

Command:
    uv run --quiet --script scripts/sdlc.py accept 642
Exit: 0
Output:
        },
        {
          "name": "The docs drop the citation judge",
          "command": "readme=$(tr -s '[:space:]' ' ' < plugins/factory/README.md)\ncase \"$readme\" in *'**Shown, not said.** Working, high-quality code matters more than a step that adds nothing to it: proof of a claim is welcome, and never re
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "8ab62d49eba706854798888f57bd613eba6a2fb0",
      "problems": [],
      "warnings": []
    }

### Call 12

Command:
    ! grep -rn -E 'CITED_RED_RUN = "a red run"|def citations_digest\(cited\)|stage exits recorded for the evidence check' plugins/factory/scripts scripts docs/FEATURES.md
Exit: 0
Output:
    (Bash completed with no output)

## Run 2

Session: fb4ccfce-597d-4134-abdf-b7f46aaa285a
Task: patch-mend
Replaced: e3b0c44298fc1c14

### Call 1

Command:
    uv run --quiet --script scripts/sdlc.py accept 642
Exit: 0
Output:
        },
        {
          "name": "The docs drop the citation judge",
          "command": "readme=$(tr -s '[:space:]' ' ' < plugins/factory/README.md)\ncase \"$readme\" in *'**Shown, not said.** Working, high-quality code matters more than a step that adds nothing to it: proof of a claim is welcome, and never re
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.1,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "8ab62d49eba706854798888f57bd613eba6a2fb0",
      "problems": [],
      "warnings": []
    }

### Call 2

Command:
    ! grep -rn -E 'CITED_RED_RUN = "a red run"|def citations_digest\(cited\)|stage exits recorded for the evidence check' plugins/factory/scripts scripts docs/FEATURES.md
Exit: 0
Output:
    (Bash completed with no output)


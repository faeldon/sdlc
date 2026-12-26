# Evidence: reviews/round-3/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3ef02a45-8b79-49b5-8241-2b28f6e465a0
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/585-triage-adopts-the-filed-issue/.sdlc/work/585-triage-adopts-the-filed-issue && ls -R . | head -50 && cat intent.md | head -80 && cat build/round-3.gate.md | head -30 && ls reviews/*; cat decisions.md 2>/dev/null | head -40
Exit: 0
Output:
    docs.md
    security.md
    test.md
    verified.md

    reviews/round-2:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    verified.md
    # Decisions

    - [ ] D1 (builder round 1, default): An issue holding any comment the register marked (entry, retired, moved or notes) can't be adopted, not only one holding an entry. Going ahead with that unless told otherwise. OPTION: any register mark:
      - WHY: an issue the register already wrote on isn't plainly "someone filed it", and refusing it costs only a separate issue
      - REASON: spec
    - [ ] D2 (builder round 1, finding): R7 and R8 keep the filer's body byte for byte only off Windows. The tracker's `_gh()` writes stdin in text mode, which on Windows turns every `\n` into `\r\n`, and bodies written in GitHub's web form alr
    - [ ] D3 (code round 1, default): D1 and D2 (builder's) stand as logged. The D1 default (refuse an issue the register has already marked) is safe because the entry then goes to an issue of its own. D2 (byte-for-byte keeping only off Windows
    - [ ] D4 (builder round 2, finding): A change opened by hand with `/sdlc:intent` and then built by the factory gets no ledger record of its own issue. Only open-seed and autopilot write one. Its `filed` rests on the member's entry, so the f

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/585-triage-adopts-the-filed-issue && cd .sdlc/work/585-triage-adopts-the-filed-issue && sed -n 80,400p decisions.md | head -30; cat build/round-3.md | head -80; cat checks.md; grep -n "^## \|R1[01]" spec.md | head -60
Exit: 0
Output:
    ```sh
    f=docs/REFERENCE.md; j=$(tr -s '[:space:]' ' ' < "$f"); n=$(printf '%s' "$j" | grep -o 'held on that issue itself' | wc -l); m=$(printf '%s' "$j" | grep -o 'no second issue' | wc -l); test "$n" -ge 2 && test "$m" -ge 2 && printf '%s' "$j" |
    ```

    ## contributing-names-the-tracker-calls

    R14: `docs/CONTRIBUTING.md`'s *Writing a tracker* names `issue()`, `mark()`'s `label=` and
    `keep_from`; only rewording it could fail it.

    ```sh
    j=$(tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md); printf '%s' "$j" | grep -qF -- '- `issue(number)`:' && printf '%s' "$j" | grep -qF 'close=None, label=True)`' && printf '%s' "$j" | grep -qF '`keep_from`'
    ```
    16:## Requirements
    49:R10. **`closes:` never names the change's own issue.** `open-seed` writes the group's `Issue:` numbers less the change's own number. When none is left, it blanks a `closes:` line the draft held. Autopilot's `opened_intent()` is given the
    56:R11. **A change on a filed issue never lands without a person.** `_closes_report()`, which feeds `preflight`'s `closes` part and `sdlc.py closes`, adds `filed: [N]` when the change's own issue N holds `FILED_MARK`. When the register on i
    71:## Design
    103:## Contracts touched
    115:- **The landing approves itself only when no change carries a risk signal.** R11 keeps that true where this change would otherwise have emptied `closes:`. No policy changes.
    117:## Alternatives rejected
    126:## Verification

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/585-triage-adopts-the-filed-issue && 
    tr -s '[:space:]' ' ' < skills/intent/SKILL.md | grep -cF 'every number of each but the number `new` took as the change'"'"'s own';
    f=skills/triage/SKILL.md; for p in 'held on that issue itself' 'no second issue' 'labelled with its kind'; do tr -s '[:space:]' ' ' < "$f" | grep -o "$p" | wc -l; done
    f=docs/REFERENCE.md; j=$(tr -s '[:space:]' ' ' < "$f"); for p in 'held on that issue itself' 'no second issue'; do printf '%s' "$j" | grep -o "$p" | wc -l; done; printf '%s' "$j" | grep -cF 'body is never read'; printf '%s' "$j" | grep -cF 'kept below `<!-- sdlc:filed -->`'
    j=$(tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md); printf '%s' "$j" | grep -cF -- '- `issue(number)`:'; printf '%s' "$j" | grep -cF 'close=None, label=True)`'; printf '%s' "$j" | grep -cF '`keep_from`'
    grep -n "record_filed_issue" -r plugins scripts | head; git status --short | head -20
Exit: 0
Output:
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/autopilot.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M scripts/register_github.py
     M scripts/sdlc.py
     M scripts/trackers/github.py
     M skills/intent/SKILL.md
     M skills/triage/SKILL.md
     M tests/test_archive.py
     M tests/test_autopilot.py
     M tests/test_factory_decisions.py
     M tests/test_factory_seed.py
     M tests/test_intake.py
     M tests/test_land.py
     M tests/test_modules.py
     M tests/test_register_github.py
    ?? .sdlc/work/585-triage-adopts-the-filed-issue/

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/585-triage-adopts-the-filed-issue && SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_register_github.py::test_a_closed_own_issue_is_filed_unread tests/test_register_github.py::test_a_hand_opened_change_on_a_filed_issue_keeps_its_signal tests/test_factory_decisions.py::test_an_agent_run_records_a_filed_own_issue_without_start tests/test_register_github.py::test_preflight_names_a_filed_own_issue 2>&1 | tail -8
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ....                                                                     [100%]
    4 passed in 2.00s

### Call 5

Command:
    sed -n 5805,5870p plugins/factory/scripts/factory.py; grep -n "filed_unread" scripts/sdlc.py | head; grep -n "filed_unread" docs/REFERENCE.md plugins/factory/README.md
Exit: 0
Output:
            )
        except (OSError, UnicodeDecodeError):
            return None, False
        newest, gated = None, False
        for line in lines:
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if not isinstance(row, dict) or row.get("change") != folder.name:
                continue
            if "check" in row:
                newest, gated = row, False
            elif run_records.gate_kind(str(row.get("record")).removeprefix("build/")) == "round":
                gated = True
        return newest, gated
    13914:    issue N is one someone filed (585 R11), or `filed_unread` with why it can't be told: the
    13932:            out["filed_unread"] = str(e)
    13937:                out["filed_unread"] = (
    docs/REFERENCE.md:1377:open in it, as when its filer closed it, `preflight` reports `filed_unread` with the reason instead.


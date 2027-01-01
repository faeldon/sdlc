# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 152b8f87-949d-4892-8bb0-654ed8230e95
Task: review

### Call 1

Command:
    ls .sdlc/work/839-gate-records-hide-what-they-should/ .sdlc/work/839-gate-records-hide-what-they-should/build .sdlc/work/839-gate-records-hide-what-they-should/reviews/* 2>&1 | head -50; cat .sdlc/work/839-gate-records-hide-what-they-should/checks.md; git log --oneline | head -5
Exit: 0
Stages: 141 0
Output:
    round-1.md
    round-1.panel.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

    .sdlc/work/839-gate-records-hide-what-they-should/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    security.md
    test.md
    verified.md
    (eval):1: no matches found: .sdlc/work/839-gate-records-hide-what-they-should/checks.md
    3dcb5903b Close 817-a-landing-records-what-made-it-ask
    700b96ee4 A landing records what made it ask, and drops the git reads it never uses
    1c8807811 Close 818-retro-skill-says-only-what-misleads
    bfa09e32e The retro skill explains only the figures that could mislead
    d9cddde8b Close 815-review-noise-and-escapes-read-true

### Call 2

Command:
    head -30 .sdlc/work/839-gate-records-hide-what-they-should/build/round-2.gate.md; cat .sdlc/work/839-gate-records-hide-what-they-should/intent.md | head -60; git diff --stat HEAD | tail -15; git status --short | head -20
Exit: 0
Stages: 0 0
Output:
     M docs/CONTRIBUTING.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/evidence.py
     M plugins/factory/scripts/factory.py
     M plugins/factory/scripts/landing.py
     M plugins/factory/scripts/parking.py
     M plugins/factory/scripts/train.py
     M scripts/run_records.py
     M scripts/sdlc.py
     M tests/factory_helpers.py
     M tests/failed_gate.py
     M tests/test_evidence_record.py
     M tests/test_factory_gate.py
     M tests/test_factory_loop.py
     M tests/test_factory_park.py
     M tests/test_failed_gate.py
     M tests/test_hand_gate.py
     M tests/test_land_checks.py
     M tests/test_modules.py

### Call 3

Command:
    grep -n "_pr_red_attempt" -r plugins scripts tests | head; grep -n "def redacted" -A40 scripts/run_records.py | head -90
Exit: 0
Stages: 0 0
Output:
    3996-    patterns = table.get("redact", [])
    3997-    if not isinstance(patterns, list) or not all(isinstance(p, str) for p in patterns):
    3998-        return out, [*warnings, "evidence.redact must be a list of regular expressions"]
    3999-    for pattern in patterns:
    4000-        try:
    4001-            empty = re.compile(pattern).search("") is not None
    4002-        except re.error as e:
    4003-            warnings.append(f"evidence.redact {pattern!r} isn't a regular expression ({e}), so "
    4004-                            "it redacts nothing")  # fmt: skip
    4005-            continue
    4006-        if empty:
    4007-            warnings.append(f"evidence.redact {pattern!r} matches the empty string, so it "
    4008-                            "redacts nothing")  # fmt: skip
    4009-        else:
    4010-            out["redact"].append(pattern)
    4011-    return out, warnings
    4012-
    4013-
    4014-def redact_shapes(table: object) -> tuple[re.Pattern, ...]:
    4015-    """An `[evidence]` table's `redact`, compiled, its bad patterns left out (`evidence_table()`).

### Call 4

Command:
    grep -n "SECRET_SHAPES" -B3 -A40 scripts/run_records.py | sed -n 1,110p; grep -n "def cleaned_block\|def cleaned_record\|def _cleaned_lines\|def forbidden_lines" -A30 scripts/run_records.py plugins/factory/scripts/*.py | head -150
Exit: 0
Stages: 0 0
Output:
    plugins/factory/scripts/factory.py-7489-    594): each `<change>/<path>:<line>` in a change folder, with the command that rewrites them,
    plugins/factory/scripts/factory.py-7490-    and each `<path>:<line>` in the code or docs the landing pushes, which the change's builder
    plugins/factory/scripts/factory.py-7491-    fixes; never the text."""
    plugins/factory/scripts/factory.py-7492-    parts = ["gate: not run: the leak scan refuses lines the landing would push\n"]
    plugins/factory/scripts/factory.py-7493-    if in_folders:
    plugins/factory/scripts/factory.py-7494-        said = "\n".join(f"  {line}" for line in in_folders)
    plugins/factory/scripts/factory.py-7495-        parts.append(
    plugins/factory/scripts/factory.py-7496-            "in the change folders close would push (a home path, a change cited by its bare "
    plugins/factory/scripts/factory.py-7497-            "number, a term in .sdlc/terms.local, a secret in a record of a command's output):"
    plugins/factory/scripts/factory.py-7498-            f"\n{said}\n"
    plugins/factory/scripts/factory.py-7499-            "rewrite them (factory.py defuse <id> rewrites the shapes), then land again\n"
    plugins/factory/scripts/factory.py-7500-        )
    plugins/factory/scripts/factory.py-7501-    if pushed:
    plugins/factory/scripts/factory.py-7502-        said = "\n".join(f"  {line}" for line in pushed)
    plugins/factory/scripts/factory.py-7503-        parts.append(
    plugins/factory/scripts/factory.py-7504-            "in the change's code or docs (a term in .sdlc/terms.local):\n"
    plugins/factory/scripts/factory.py-7505-            f"{said}\nthe change's builder takes the term out, in a patch round, then land again\n"
    plugins/factory/scripts/factory.py-7506-        )
    plugins/factory/scripts/factory.py-7507-    return "".join(parts)
    plugins/factory/scripts/factory.py-7508-

### Call 5

Command:
    sed -n 4640,4700p plugins/factory/scripts/landing.py; grep -n "CHECK_OUTPUT_LINES\|redacted\|cleaned" scripts/sdlc.py | head -40
Exit: 0
Stages: 0 0
Output:
    LINK_MAX = 500


    def _safe_link(value: object) -> str | None:
        """`value` when it is a plain `https://` address of at most `LINK_MAX` characters, with no
        whitespace or control character, else None (688): a host's own tracker may give any text, and
        a red attempt is a vouched record an agent reads, where a link must never add a line. A copy
        of the GitHub tracker's `safe_link()`, pinned to it by `tests/test_land_pr.py`. Pure."""
        if not isinstance(value, str) or not value.startswith("https://") or len(value) > LINK_MAX:
            return None
        if any(c.isspace() or not c.isprintable() for c in value):
            return None
        return value

    2252:CHECK_OUTPUT_LINES = 40
    5053:                    run_records.redacted(output, shapes).splitlines()[-CHECK_OUTPUT_LINES:]
    6772:    # cleaned whole before the cut, and the tail again as the block a reader checks.
    6774:    output = run_records.redacted(output, shapes)
    6779:    tail = "".join(f"    {line}\n" for line in run_records.cleaned_block(kept, shapes))
    18396:    (`run_records.read_reading()`'s, its name cleaned), the factory's share left out when it

### Call 6

Command:
    SDLC_CPUS=2 uv run --group dev pytest tests/test_record_redaction.py -q -n 2 2>&1 | tail -5; sed -n 5040,5060p scripts/sdlc.py; sed -n 6760,6785p scripts/sdlc.py; grep -n "_placeholders(" plugins/factory/scripts/factory.py | head
Exit: 0
Stages: 0 0
Output:
        # The `python` the check's `PATH` finds first, as `factory.py gate` records it (332).
        python = run_records.placeholders(python_found(host_env()), checkout, _hand_main(checkout))
        kept = output.rstrip().splitlines()[-GATE_TAIL:] or ["(no output)"]
        tail = "".join(f"    {line}\n" for line in run_records.cleaned_block(kept, shapes))
        tree = f"changed: {', '.join(changed)}" if changed else "unchanged"
        section = (
            f"## Attempt {attempt}\n\nVerdict: {verdict}\nCommand: {command}\n"
            f"Build: {build}\nExit: {exit_text}\nPython: {python}\nSeconds: {seconds}\n"
            f"Waited: {waited}\n"
            f"Tree: {tree}\n\n"
    5408:    landing from the earliest. Each problem is written through `_placeholders()`, as the other
    5446:    problems = [_placeholders(p, root) for p in problems]
    5988:                        "why": _placeholders(" ".join(why.split()), root)})  # fmt: skip
    7380:def _placeholders(text: str, root: Path) -> str:
    8211:           "python": _placeholders(python_found(child_env()), root), "at": _utc_now()}  # fmt: skip
    8846:    output = _placeholders(run_records.redacted(output, shapes), root)
    8848:    python = _placeholders(python_found(child_env()), root)
    8943:    this machine's (`_placeholders()`): the record is committed with the change. git's answers
    12080:    quoting it is filed through `_placeholders()`)."""
    13255:    # this machine's paths, only the marks (`_placeholders()`), cites its own change's folder by

### Call 7

Command:
    python3 -I - <<'E'
    import importlib.util,re
    s=importlib.util.spec_from_file_location("rr","scripts/run_records.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    sh=(re.compile(r"(?i)\bhome\b"),re.compile(r"^FAILED"))
    t="FAILED x\nat <home>/foo\nassert out.endswith('<redacted>')\n"
    once=m.redacted(t,sh); print(repr(once))
    print(m.cleaned_block(once.split("\n"),sh)==once.split("\n"))
    print(repr(m.redacted("a FAILED\nb\n<redacted>")))
    print(repr(m.redacted("abc\nQUJD\n<redacted>")))
    E
    sed -n 8830,8870p plugins/factory/scripts/factory.py
Exit: 0
Output:
        tail = "".join(f"    {line}\n" for line in run_records.cleaned_block(kept, shapes))
        tree = f"changed: {', '.join(changed)}" if changed else "unchanged"
        # Only a round check's attempt says its scope, so a full one reads as it always has (R3).
        said = f"Scope: {scope}\n" if scope != "full" else ""
        # 564 R3: the red a bisect was told, by a path from the change folders, never this machine's.
        if bisects is not None:
            said += f"Bisects: {bisects}\n"
        # 484 R1, R4: the tree a round ran on and its changed paths' digest; a landing's remainder
        # the round attempt it stands on.
        if ran_on and not land:
            said += f"Worktree: {ran_on}\n"
        if ran_on and unseen:
            said += f"Untracked: {unseen}\n"
        if scope == "round" and extra:
            said += f"Changed: {changed_digest(extra['SDLC_CHANGED'])}\n"
        if rest is not None:
            said += f"Reused: {rest['from']}\n"
        # 575 R8: how the rule went, with both figures, after every line before it and before
        # `Remote:`, so each line keeps its place.
        if weighed is not None:


# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 64606677-beac-4cf4-9fc9-b46822d50c91
Task: review

### Call 1

Command:
    cd .sdlc/work/462-amend-numbers-past-every-requirement && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; cat build/round-1.gate.md | head -30
Exit: 0
Output:
    Seconds: 248.4
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/462-amend-numbers-past-every-requirement && git diff HEAD~1 --stat 2>/dev/null | tail -5; grep -n "def amend_spec" -A60 plugins/factory/scripts/factory.py | head -110
Exit: 0
Output:
    3357-        j = i + 1
    3358-        while (
    3359-            j < end
    3360-            and lines[j].strip()
    3361-            and not (ITEM_START_RE.match(lines[j]) or HEADING_LINE_RE.match(lines[j]))
    3362-        ):
    3363-            j += 1
    3364-        words = [m.group(4).strip()] + [x.strip() for x in lines[i + 1 : j]]
    3365-        body = " ".join(w for w in words if w)
    3366-        items.append({"id": m.group(3), "start": i, "end": j, "prefix": m.group(1),
    3367-                      "text": body, "moved": body.startswith(MOVED)})  # fmt: skip
    3368-        i = j
    3369-    return items
    3370-
    3371-
    3372-def move_spec(text: str, requirement: str, decision: str) -> str | None:
    3373-    """`text` with `requirement` moved to Verification by `decision` (241 R11): its item replaced
    3374-    in place by its prefix and the moved line, and the item's text added as one line at the end
    3375-    of `## Verification`, after a blank line. None when the spec has no `## Verification`, or not
    3376-    exactly one unmoved item for it."""

### Call 3

Command:
    grep -n "REQ_ID_RE =" -B1 -A3 plugins/factory/scripts/factory.py; git diff HEAD~1 -- tests | head -60
Exit: 0
Output:
    +        ("**R9**: A.\nR6) B.\n", "R10"),
    +    ],
    +    ids=["bold", "colon", "parenthesised", "every-shape", "highest-not-last"],
    +)
    +def test_amend_numbers_past_every_requirement(nits, k) -> None:
    +    """Bug 2026-12-19-19: the added requirement's number is one past the highest `R<n>` id in
    +    `## Requirements`, whatever shape its item has, so the spec never holds one number twice; the
    +    line still follows the last `R<n>.` item's block in today's form."""
    +    spec = MOVE_SPEC.replace("fails if one stays.\n\n", f"fails if one stays.\n\n{nits}\n")
    +    out = factory.amend_spec(spec, AMEND_WORDS, "D1")
    +    assert out is not None and out[1] == k, out
    +    assert out[0] == spec.replace(
    +        "fails if one stays.\n\n", f"fails if one stays.\n{k}. {AMEND_WORDS} (added by D1)\n\n"
    +    )
    +    assert factory.amend_spec(MOVE_SPEC, AMEND_WORDS, "D1") == (AMENDED_SPEC, "R4")
    +
    +
     @pytest.mark.portable
     def test_amend_rerun_adds_nothing(tmp_path, capsys) -> None:
         """378 R12: a second `amend` finds the `(added by D1)` item: refused, writing nothing."""

### Call 4

Command:
    uv run --group dev pytest tests/test_factory_loop.py -q -k amend -n 1
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..................                                                       [100%]
    18 passed in 26.27s


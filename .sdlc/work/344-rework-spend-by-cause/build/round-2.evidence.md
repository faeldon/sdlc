# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: fb69fa4b-c049-47c9-ba41-4dc5c465f6d2
Task: rework

### Call 1

Command:
    grep -n "def _rework_causes" -A22 scripts/retro.py && grep -n "def _rework_text" -A14 scripts/retro.py
Exit: 0
Output:
    925-                "changes": len({c["rec"]["name"] for c, _ in shares}),
    926-            }
    927-
    928-    def unattributed(c: dict) -> list[str]:
    929-        return [s["why"] for s in c["causes"] if s and "unattributed" in s["usd"]]
    2503:def _rework_text(block: dict | None) -> str:
    2504-    """The *Rework by cause* line (344 R9): each cause's dollars, rounds and runs, highest
    2505-    dollars first, `other` and `unattributed` last, then the block's `n`."""
    2506-    if not block:
    2507-        return "Rework by cause: not given."
    2508-    if not block["causes"]:
    2509-        return f"Rework by cause: no rework runs; n {block['n']}."
    2510-    last = ("other", "unattributed")
    2511-    rank = {c: last.index(c) + 1 if c in last else 0 for c in block["causes"]}
    2512-    ranked = sorted(block["causes"].items(), key=lambda kv: (rank[kv[0]], -kv[1]["usd"]))
    2513-    said = ", ".join(f"{c} ${r['usd']} ({r['rounds']} rounds, {r['runs']} runs)"
    2514-                     for c, r in ranked)  # fmt: skip
    2515-    return f"Rework by cause: {said}; n {block['n']}."
    2516-
    2517-

### Call 2

Command:
    uv run --group dev pytest -q tests/test_retro.py -k "count_rounds_sent_back or first_rounds_answer or largest_remainder or print_last_whatever" 2>&1 | grep -E "^E  +(Assert|assert)|passed|failed" | head
Exit: 0
Output:
    E       AssertionError: {'causes': {'code': {'usd': 0.5333, 'minutes': 2.3334, 'runs': 3, 'rounds': 3, ...}, 'test': {'usd': 0.0333, 'minutes'... ...}}, 'n': 3, 'coverage': {'measured': 2, 'of': 3, 'greyed': False}, 'missing_because': {'no
    E       assert {'code': {'us...nds': 1, ...}} == {'code': {'us...nds': 0, ...}}
    E       AssertionError: assert 'Rework by ca...1 runs); n 1.' == 'Rework by ca...1 runs); n 1.'
    2 failed, 3 passed, 318 deselected in 3.81s

### Call 3

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    t = p.read_text()
    reps = [
    ('''                "usd": round(sum(s["usd"][cause] for _, s in shares), 4),''',
     '''                # Six places, as each share is, so the causes add up to the rework part.
                    "usd": round(sum(s["usd"][cause] for _, s in shares), 6),'''),
    ('''                "rounds": len({(c["rec"]["name"], s["sent"]) for c, s in shares}),''',
     '''                "rounds": len({
                        (c["rec"]["name"], s["sent"]) for c, s in shares if s["sent"] is not None
                    }),'''),
    ('''    distinct change and round sent back that gave it a share) and changes, from''',
     '''    distinct change and round sent back that gave it a share; a share sent back by no round
        counts in none) and changes, its dollars to six places as each share is, from'''),
    ('''    said = ", ".join(f"{c} ${r['usd']} ({r['rounds']} rounds, {r['runs']} runs)"''',
     '''    said = ", ".join(f"{c} ${round(r['usd'], 4)} ({r['rounds']} rounds, {r['runs']} runs)"'''),
    ('''    """The *Rework by cause* line (344 R9): each cause's dollars, rounds and runs, highest
        dollars first, `other` and `unattributed` last, then the block's `n`."""''',
     '''    """The *Rework by cause* line (344 R9): each cause's dollars (to four places), rounds and
        runs, highest dollars first, `other` and `unattributed` last, then the block's `n`."""'''),
    ]
    for a, b in reps:
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t)
    EOF
    uv run --group dev ruff format scripts/retro.py tests/test_retro.py && uv run --group dev ruff check scripts/retro.py tests/test_retro.py
Exit: 0
Output:
    1 file reformatted, 1 file left unchanged
    All checks passed!

### Call 4

Command:
    git diff --stat && git diff scripts/retro.py | grep -n "^[-+]" | sed -n 1,200p | grep -v "^[0-9]*:[-+]\s*$" | tail -40
Exit: 0
Output:
    95:+        _coverage_line("rework by cause", (cost or {}).get("waste", {}).get("rework_causes")),
    103:-    parts, and spend by role and by model, each with its `n`."""
    104:+    parts, rework by cause (`_rework_text()`), and spend by role and by model, each with its
    105:+    `n`."""
    113:-    return "\n\n".join([tiers, waste, split("role", cost["by_role"]),
    114:+    return "\n\n".join([tiers, waste, _rework_text(w.get("rework_causes")),
    115:+                         split("role", cost["by_role"]),
    119:+def _rework_text(block: dict | None) -> str:
    120:+    """The *Rework by cause* line (344 R9): each cause's dollars (to four places), rounds and
    121:+    runs, highest dollars first, `other` and `unattributed` last, then the block's `n`."""
    122:+    if not block:
    123:+        return "Rework by cause: not given."
    124:+    if not block["causes"]:
    125:+        return f"Rework by cause: no rework runs; n {block['n']}."
    126:+    last = ("other", "unattributed")
    127:+    rank = {c: last.index(c) + 1 if c in last else 0 for c in block["causes"]}
    128:+    ranked = sorted(block["causes"].items(), key=lambda kv: (rank[kv[0]], -kv[1]["usd"]))
    129:+    said = ", ".join(f"{c} ${round(r['usd'], 4)} ({r['rounds']} rounds, {r['runs']} runs)"
    130:+                     for c, r in ranked)  # fmt: skip
    131:+    return f"Rework by cause: {said}; n {block['n']}."

### Call 5

Command:
    uv run --group dev pytest -q -n auto tests/test_retro.py -k "rework or cost or waste or bundle or report_s_sections or largest_remainder or greys_a_thin_headline or coverage"
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..........................                                               [100%]
    26 passed in 11.97s

### Call 6

Command:
    uv run --group dev ruff check scripts/retro.py tests/test_retro.py && uv run --group dev ruff format --check scripts/retro.py tests/test_retro.py
Exit: 0
Output:
    All checks passed!
    2 files already formatted

### Call 7

Command:
    uv run --group dev pytest -q -m portable tests/test_retro.py -k "first_rounds_answer or leftover_goes or print_last_whatever or kept_lines or largest_remainder"
Exit: 0
Output:
    .....                                                                    [100%]
    5 passed, 318 deselected in 0.07s

### Call 8

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    t = p.read_text()
    a = '''sum to the run. Its `causes` give each cause's `usd`, `minutes`, `runs`, `rounds` (each change's
    round sent back that gave it a share) and `changes`, over the same changes as `waste`; its `n` is'''
    b = '''sum to the run. Its `causes` give each cause's `usd` (to six places, so they add up to the
    `rework` part), `minutes`, `runs`, `rounds` (each change's round sent back that gave it a share;
    a share no round sent back counts in none) and `changes`, over the same changes as `waste`; its `n` is'''
    assert a in t; t = t.replace(a, b); p.write_text(t)
    p = Path(".sdlc/work/344-rework-spend-by-cause/plan.md")
    t = p.read_text()
    a = '''- R8: existing cost tests unedited, and `test_rework_causes_change_no_other_cost_figure`.'''
    b = '''- R8: existing cost tests unedited, and `test_rework_causes_change_no_other_cost_figure`.
    - After round 1's review: `test_rework_causes_count_rounds_sent_back_and_add_up_exactly` (R7: a
      three-way split adds up to the part at six places, `rounds` 3 over `changes` 2, no round for a
      share sent back by none, a change `waste` leaves out moves nothing),
      `test_a_first_rounds_answer_sends_the_next_round_back` (R3: a `build`-part sender, a later
      round's `build` follower), `test_the_leftover_goes_to_the_largest_remainder` (R5) and
      `test_other_and_unattributed_print_last_whatever_they_cost` (R9).
    - `test_the_report_greys_a_thin_headline` gains the `rework by cause` coverage line R9 adds.'''
    assert a in t; t = t.replace(a, b); p.write_text(t)
    EOF
    awk 'length > 100 {print FILENAME": "FNR}' docs/REFERENCE.md | head
Exit: 0
Output:
    docs/REFERENCE.md: 35
    docs/REFERENCE.md: 37
    docs/REFERENCE.md: 38
    docs/REFERENCE.md: 41
    docs/REFERENCE.md: 42
    docs/REFERENCE.md: 43
    docs/REFERENCE.md: 46
    docs/REFERENCE.md: 47
    docs/REFERENCE.md: 49
    docs/REFERENCE.md: 50

### Call 9

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    t = p.read_text()
    a = '''a share no round sent back counts in none) and `changes`, over the same changes as `waste`; its `n` is
    those with a rework run, and a change is measured when none of its rework is `unattributed`, else'''
    b = '''a share no round sent back counts in none) and `changes`, over the same changes as `waste`; its
    `n` is those with a rework run, and a change is measured when none of its rework is
    `unattributed`, else'''
    assert a in t; p.write_text(t.replace(a, b))
    EOF
    uv run --group dev pytest -q -n auto tests/test_feature_map.py tests/test_nothing_local.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..................                                                       [100%]
    18 passed in 0.95s

## Run 2

Session: fb69fa4b-c049-47c9-ba41-4dc5c465f6d2
Task: mend
Replaced: d5bd111965af9ebf

### Call 1

Command:
    uv run --group dev pytest -q -n auto tests/test_feature_map.py tests/test_nothing_local.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ..................                                                       [100%]
    18 passed in 1.05s


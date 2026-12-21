# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## Every board page-text test has a verdict

R5 to R9 and R11. `notes.md`'s table is this change's own record of the 58 tests, so only an edit
to it or to `tests/test_board.py` against it could fail this check. The check finds the tests R5's
rule takes in the base file at `"$SDLC_BASE"`. Each needs exactly one row with one of the four
verdicts and a detail. A `rewritten` row needs a `mutation:` holding `→`, and the test that runs
it (its `in:`, or itself) must call `_run_cards(` or `_render_markdown(`, or a helper of the
file's that calls one, and be marked `needs_node`. A rewritten test that still reads the page needs `kept part:`. A `kept: outside
the harness` row names a function. A `removed` test is gone, and the tests its row names exist. A
portable test kept by name stays portable, unless its row says `node only` and it is marked
`needs_node`. A row outside the harness needs one checkbox line naming `outside the harness`.

```sh
uv run --quiet --group dev python - <<'EOF'
import ast, os, re, subprocess, sys
from pathlib import Path

base = os.environ.get("SDLC_BASE")
if not base:
    sys.exit("SDLC_BASE is unset")
NOTES = Path(".sdlc/work/514-tests-502-left/notes.md")


def tests(src, helpers=False):
    lines, out = src.splitlines(), {}
    for n in ast.parse(src).body:
        if isinstance(n, ast.FunctionDef) and n.name.startswith("test_") != helpers:
            body = "\n".join(lines[n.lineno - 1 : n.end_lineno])
            out[n.name] = (body, [ast.unparse(d) for d in n.decorator_list])
    return out


def reads(body):
    return "board.html" in body or "_page_parts(" in body


shown = subprocess.run(["git", "show", f"{base}:tests/test_board.py"], capture_output=True,
                       encoding="utf-8", check=True).stdout
old = tests(shown)
src = Path("tests/test_board.py").read_text(encoding="utf-8")
new = tests(src)
# The harness, and the file's helpers that call it (`_strips()` runs `_run_cards()`).
HARNESS = ["_run_cards(", "_render_markdown("]
HARNESS += [f"{k}(" for k, (b, _) in tests(src, helpers=True).items()
            if k not in ("_run_cards", "_render_markdown") and any(h in b for h in HARNESS)]
want = {k for k, (b, _) in old.items() if reads(b)}
notes = NOTES.read_text(encoding="utf-8")
section = notes.split("\n## Board page-text tests\n", 1)[1].split("\n## ", 1)[0]
problems, rows = [], {}
for line in section.splitlines():
    if re.match(r"\s*- \[[ x]\] ", line) and re.search(r"`test_\w+`", line):
        problems.append(f"a checkbox line names a test: {line[:60]}")
    if not line.startswith("| `"):
        continue
    cells = [c.strip() for c in line.strip().strip("|").split("|")]
    if len(cells) != 3:
        problems.append(f"a row without three cells: {line[:60]}")
        continue
    name = cells[0].strip("`")
    if name in rows:
        problems.append(f"{name}: two rows")
    rows[name] = (cells[1], cells[2])
VERDICTS = {"rewritten", "kept: contract", "kept: outside the harness", "removed"}
problems += [f"{n}: no row" for n in sorted(want - rows.keys())]
problems += [f"{n}: a row naming no test R5's rule takes" for n in sorted(rows.keys() - want)]
for name, (verdict, detail) in sorted(rows.items()):
    if name not in want:
        continue
    if verdict not in VERDICTS:
        problems.append(f"{name}: verdict {verdict!r}")
        continue
    if not detail:
        problems.append(f"{name}: an empty detail")
    named = re.findall(r"`(test_\w+)`", detail)
    if verdict == "removed":
        if name in new:
            problems.append(f"{name}: removed, still in the file")
        if not named or any(t not in new for t in named):
            problems.append(f"{name}: names no test in the file that pins its rule")
        continue
    if name not in new:
        problems.append(f"{name}: kept by name, not in the file")
        continue
    body, decos = new[name]
    if verdict == "rewritten":
        m = re.search(r"\bin: `(test_\w+)`", detail)
        runner = m.group(1) if m else name
        if runner not in new:
            problems.append(f"{name}: its in: test {runner} is not in the file")
        else:
            rbody, rdecos = new[runner]
            if not any(h in rbody for h in HARNESS):
                problems.append(f"{name}: {runner} runs neither harness")
            if "needs_node" not in rdecos:
                problems.append(f"{name}: {runner} is not marked needs_node")
        if reads(body) and "kept part:" not in detail:
            problems.append(f"{name}: still reads the page, with no kept part")
        if "kept part:" in detail and not re.search(
            r"kept part: (contract|outside the harness): \S", detail
        ):
            problems.append(f"{name}: a kept part with no verdict and detail")
        if not re.search(r"mutation: \w+: .+ → .+", detail):
            problems.append(f"{name}: no mutation with →")
    if verdict == "kept: outside the harness" and not re.search(r"\w\(\)", detail):
        problems.append(f"{name}: names no function outside the harness")
    if "pytest.mark.portable" in old[name][1] and "pytest.mark.portable" not in decos:
        if "node only" not in detail or "needs_node" not in decos:
            problems.append(f"{name}: no longer portable, and not node only")
outside = [n for n, (v, d) in rows.items()
           if v == "kept: outside the harness" or "kept part: outside the harness" in d]
items = [ln for ln in notes.splitlines()
         if re.match(r"\s*- \[[ x]\] ", ln) and "outside the harness" in ln]
if outside and not items:
    problems.append("no checkbox line names the tests outside the harness")
print("\n".join(problems) or f"{len(rows)} rows, every one decided")
sys.exit(1 if problems else 0)
EOF
```

## The board's page is unchanged

R10. The change edits no line of `scripts/board.html`, and every R7 mutation was put back, so
only a deliberate edit to the page could fail this check.

```sh
git diff --quiet "$SDLC_BASE" -- scripts/board.html
```

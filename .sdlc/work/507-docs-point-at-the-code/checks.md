# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## Every name the factory paragraph held is still said

R3: each span in backticks of `AGENTS.md`'s factory paragraph as the base branch holds it is found
in the new map, the factory README, a `docs/*.md` file, a script's docstring, or, for a `name()`,
as a function with a docstring of its own; only a cut that dropped a rule could fail it.

```sh
python3 - "$(git merge-base HEAD main)" <<'PY'
import ast, re, subprocess, sys
from pathlib import Path

def squeeze(text):
    return " ".join(text.split())

old = subprocess.run(["git", "show", f"{sys.argv[1]}:AGENTS.md"], capture_output=True,
                     text=True, check=True, encoding="utf-8").stdout
start = old.index("**The factory: `plugins/factory/`.**")
end = old.find("\n\n", start)
spans = sorted(set(squeeze(s) for s in re.findall(r"`([^`]+)`", old[start:end])))
texts = [Path("AGENTS.md").read_text(encoding="utf-8"),
         Path("plugins/factory/README.md").read_text(encoding="utf-8")]
texts += [p.read_text(encoding="utf-8") for p in sorted(Path("docs").glob("*.md"))]
documented = set()
for pattern in ("scripts/*.py", "scripts/trackers/*.py", "plugins/factory/scripts/*.py"):
    for path in sorted(Path(".").glob(pattern)):
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
                doc = ast.get_docstring(node)
                if doc:
                    texts.append(doc)
                    if not isinstance(node, ast.Module):
                        documented.add(node.name)
corpus = squeeze("\n".join(texts))
missing = []
for span in spans:
    if span in corpus:
        continue
    call = re.fullmatch(r"[A-Za-z_][\w.]*\(\)", span)
    if call and span[:-2].rsplit(".", 1)[-1] in documented:
        continue
    missing.append(span)
for span in missing:
    print(f"not said anywhere: `{span}`")
print(f"{len(spans) - len(missing)} of {len(spans)} spans found")
sys.exit(1 if missing else 0)
PY
```

## The pins on the map still exist

R5: each test that pinned a phrase of the factory paragraph is still defined, moved to where its
text lives or left on the map, never deleted; only a revert that drops one could fail it.

```sh
for t in test_seed_commands_are_documented test_no_doc_says_any_default_escalates test_land_runs_the_train_unattended test_the_docs_name_the_landing_probe test_the_docs_point_to_the_evidence_module test_the_docs_point_to_the_parking_module test_the_docs_point_to_the_holding_module test_the_docs_point_to_the_machine_pool_module test_agents_md_names_every_state_write test_the_readme_names_cores_reads_of_the_factory; do grep -rq "def $t(" tests || { echo "missing: $t"; exit 1; }; done
```

## The invariants and the import are unchanged

R6: `AGENTS.md` from `## Invariants the tests enforce` to its end, and `.claude/CLAUDE.md`, are the
base branch's byte for byte; only an edit of the policy or the import could fail it.

```sh
base="$(git merge-base HEAD main)" && git show "$base:AGENTS.md" | sed -n '/^## Invariants the tests enforce$/,$p' > "${TMPDIR:-/tmp}/sdlc507-base-invariants" && sed -n '/^## Invariants the tests enforce$/,$p' AGENTS.md | cmp -s - "${TMPDIR:-/tmp}/sdlc507-base-invariants" && rm -f "${TMPDIR:-/tmp}/sdlc507-base-invariants" && git diff --quiet "$base" -- .claude/CLAUDE.md
```

## No test calls a moved name a copy

R11 (nit 2026-12-20-40): no test's prose calls a name "core's copy" or "the board's copy" now that
`run_records.py` is the one reader, and the board's tests say they read through it; only a revert
of the rewording could fail it.

```sh
! grep -rnE "core's copy|core's copies|the board's copy|board's pinned copy" tests/*.py && head -5 tests/test_board.py | grep -q "run_records.py"
```

## Only docstrings change in the scripts

R12: every `.py` file the change touches outside `tests/` parses to the same tree on the base
branch and here once docstrings are taken out; only an edit of code could fail it.

```sh
python3 - "$(git merge-base HEAD main)" <<'PY'
import ast, subprocess, sys

def stripped(text):
    tree = ast.parse(text)
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            body = node.body
            if body and isinstance(body[0], ast.Expr) and isinstance(body[0].value, ast.Constant) and isinstance(body[0].value.value, str):
                node.body = body[1:] or [ast.Pass()]
    return ast.dump(tree)

base = sys.argv[1]
names = subprocess.run(["git", "diff", "--name-only", base, "--", "*.py"], capture_output=True,
                       text=True, check=True, encoding="utf-8").stdout.split()
names += subprocess.run(["git", "ls-files", "--others", "--exclude-standard", "--", "*.py"],
                        capture_output=True, text=True, check=True, encoding="utf-8").stdout.split()
changed = []
for name in sorted(set(n for n in names if not n.startswith("tests/"))):
    old = subprocess.run(["git", "show", f"{base}:{name}"], capture_output=True, text=True,
                         encoding="utf-8")
    new = open(name, encoding="utf-8").read() if __import__("os").path.exists(name) else None
    if old.returncode != 0 or new is None or stripped(old.stdout) != stripped(new):
        changed.append(name)
for name in changed:
    print(f"code changed: {name}")
sys.exit(1 if changed else 0)
PY
```

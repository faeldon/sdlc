# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The docs point to the two modules

R15: the docs name where each piece now lives, which only an edit back to the old wording could
undo. Core's comments named `landing.py` only for what moved, so none names it now.

```sh
grep -q 'train\.py' AGENTS.md && grep -q 'patch_round\.py' AGENTS.md && grep -q 'train\.py' plugins/factory/README.md && grep -q 'patch_round\.py' plugins/factory/README.md && grep -qF '| `plugins/factory/scripts/train.py` |' docs/CONTRIBUTING.md && grep -qF '| `plugins/factory/scripts/patch_round.py` |' docs/CONTRIBUTING.md && ! grep -F '| `plugins/factory/scripts/landing.py` |' docs/CONTRIBUTING.md | grep -q 'and train' && awk 'NR > 1 && /^"""$/ {exit} {print}' plugins/factory/scripts/landing.py | tr -s '[:space:]' ' ' | grep -q 'train\.py' && awk 'NR > 1 && /^"""$/ {exit} {print}' plugins/factory/scripts/landing.py | tr -s '[:space:]' ' ' | grep -q 'patch_round\.py' && ! grep -n 'landing\.py' scripts/board.py scripts/factory_records.py scripts/retro.py
```

## `landing.py` is shorter by what moved

R16: `landing.py` holds fewer than 4,000 lines and `train.py` more than 1,500; only moving the code
back could fail it.

```sh
test "$(wc -l < plugins/factory/scripts/landing.py)" -lt 4000 && test "$(wc -l < plugins/factory/scripts/train.py)" -gt 1500
```

## Tests changed only in how they reach a moved name

R17: every removed `def test_` or `assert` line of the change's diff of `tests/` is still in the
same file's added text once a reach of a moved name, whitespace and parentheses are read alike
(so `ruff format`'s rewrap of a line whose reach grew or shrank reads alike). The files whose lists
R1, R6 and R8–R13 change are exempt. Only loosening a test in the change could fail it.

```sh
uv run --quiet --group dev python - <<'EOF'
import re
import subprocess
import sys


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, encoding="utf-8", check=True).stdout


base = git("merge-base", "HEAD", "main").strip()
EXEMPT = {"tests/test_modules.py", "tests/round_gate.py", "tests/test_round_gate.py",
          "tests/test_windows.py", "tests/test_factory_depth.py", "tests/test_git_reads.py",
          "tests/test_function_heat.py"}
READS = (("factory.patch_round.patch_unamended", "factory.landing.patch_unamended"),
         ("factory.patch_round.patch_amended", "factory.landing.patch_amended"),
         ("setattr(factory.train,", "setattr(factory.landing,"),
         ("factory.train.", "factory.landing."),
         ("setattr(factory.patch_round,", "setattr(factory,"),
         ("factory.patch_round.", "factory."),
         ("TRAIN_PY", "LANDING_PY"))


def norm(text):
    for old, new in READS:
        text = text.replace(old, new)
    return re.sub(r"[\s()]+", "", text)


bad = []
for path in git("diff", "--name-only", base, "--", "tests/").split():
    if path in EXEMPT:
        continue
    lines = git("diff", "-U0", base, "--", path).splitlines()
    removed = [line[1:] for line in lines if line.startswith("-") and not line.startswith("---")]
    added = norm("".join(line[1:] for line in lines if line.startswith("+") and not line.startswith("+++")))
    bad += [f"{path}: {line.strip()}" for line in removed
            if ("def test_" in line or "assert" in line) and norm(line) not in added]
print("\n".join(bad))
sys.exit(1 if bad else 0)
EOF
```

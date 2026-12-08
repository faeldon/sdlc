VERDICT: PASS

## Notes

**End-to-end path.** The Approach names no command a person would run. The closest path is `read_only_command()`, which the build's `precheck` and the landing use. I called it directly on sample commands from this worktree.

- `ugrep` with `-O md` or `-Omd` passes, including alongside `&& test -f` and `| wc -l`.
- `grep -O` and `grep -rOmd` are still refused.
- `-R` and `-S` are refused for both `grep` and `ugrep`, as are the sampled `--dereference` forms.
- `ugrep` is still refused with `--pager`, `--save-config` or a `..` path.
- `ug` and `/usr/bin/ugrep` are refused as programs the list doesn't name.

**`ug`.** The Approach says to allow both `ug` and `ugrep`. The build allows only `ugrep`, which D1 in `decisions.md` records as an open default, so I haven't raised it again.

**Tests and gate.** The named read-only tests passed (91 passed, 152 deselected). The whole suite's result is the gate record, `build/round-1.gate.md`, which reads PASS.

**checks.md.** The change folder has none (Tier 1), so there is no acceptance check to predict.

**Not run.** `command -v ugrep ug` found neither program on this shell's path, so I couldn't confirm against a real binary how `ugrep` treats `-O`. The verdict covers what the check admits and refuses, not `ugrep`'s own behaviour.

## Evidence

$ uv run --quiet --with python-frontmatter python - plugins/factory/scripts/factory.py "$PWD" <<'EOF'
import importlib.util, sys
from pathlib import Path
spec = importlib.util.spec_from_file_location("factory", sys.argv[1])
factory = importlib.util.module_from_spec(spec)
sys.modules["factory"] = factory
sys.dont_write_bytecode = True
spec.loader.exec_module(factory)
root = Path(sys.argv[2])
for cmd in [
    "ugrep -r -O md keep docs",
    "ugrep -rnOmd keep docs",
    "ugrep -Omd -q keep README.md && test -f README.md",
    "ugrep -O md keep docs | wc -l",
    "grep -r -O md keep docs",
    "grep -rOmd keep docs",
    "ug -r -O md keep docs",
    "/usr/bin/ugrep -O md keep docs",
    "ugrep -R keep docs",
    "ugrep -S keep docs",
    "grep -R keep docs",
    "grep -S keep docs",
    "ugrep --dereference keep docs",
    "grep --dereference-recursive keep docs",
    "ugrep --pager=sh keep docs",
    "ugrep --save-config keep docs",
    "ugrep -O md keep ../x",
]:
    print(repr(cmd), "->", factory.landing.read_only_command(cmd, root) or "PASSES")
EOF
$ uv run --group dev pytest tests/test_train.py -q -p no:cacheprovider -k read_only
$ command -v ugrep ug

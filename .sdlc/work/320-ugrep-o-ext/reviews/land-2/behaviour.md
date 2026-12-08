VERDICT: PASS

## Notes

**End-to-end path.** The Approach names no command a person would run, so I called `read_only_command()` directly on the rebased code. The build's `precheck`, the landing and autopilot all use it.
- **Passes:** `ugrep` with `-O md` or `-Omd`, including when piped to `wc -l`, as the intent's first outcome asks.
- **`-O` on grep:** `grep -O` and `grep -rOmd` are still refused.
- **Symlink flags:** `-R`, `-S` and `--dereference-recursive` are refused. I ran `-R` and `-S` on both `grep` and `ugrep`.
- **Other refusals:** `--from`, `--filter`, `--pager`, `--save-config` and a `..` path are still refused.
- **Other names:** `ug` and `/usr/bin/ugrep` are refused as programs the list doesn't name. Leaving `ug` out is D1 in `decisions.md`, which has been confirmed.

**Tests and gate.** The named read-only tests passed on the rebased code (94 passed, 163 deselected). The whole suite's latest record in the change folder is `build/round-2.gate.md`, which reads PASS. It is from the build round, before this rebase.

**checks.md.** The change folder has none, so there is no acceptance check to predict.

**Not run.** `command -v ugrep ug` found neither program on this shell's path. I couldn't confirm how a real `ugrep` treats `-O` or `--from`, so this verdict covers only what the check admits and refuses.

## Evidence

$ uv run --quiet --with python-frontmatter python - plugins/factory/scripts/factory.py "$PWD" <<'EOF'
import importlib.util, sys
from pathlib import Path
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location("factory", sys.argv[1])
factory = importlib.util.module_from_spec(spec)
sys.modules["factory"] = factory
spec.loader.exec_module(factory)
root = Path(sys.argv[2])
for cmd in [
    "ugrep -r -O md keep docs",
    "ugrep -rnOmd keep docs",
    "ugrep -O md keep docs | wc -l",
    "ugrep -q read_only_command plugins/factory/scripts/landing.py",
    "grep -r -O md keep docs",
    "grep -rOmd keep docs",
    "ug -r -O md keep docs",
    "/usr/bin/ugrep -O md keep docs",
    "ugrep -R keep docs",
    "ugrep -S keep docs",
    "grep -R keep docs",
    "grep -S keep docs",
    "ugrep --dereference-recursive keep docs",
    "grep --dereference-recursive keep docs",
    "ugrep --filter=x keep docs",
    "ugrep --pager=sh keep docs",
    "ugrep --save-config keep docs",
    "ugrep -O md keep ../x",
    "ugrep --from=names.txt keep",
    "cat names.txt | ugrep --from=- keep",
    "grep --from=names.txt keep",
]:
    print(repr(cmd), "->", factory.landing.read_only_command(cmd, root) or "PASSES")
EOF
$ uv run --group dev pytest tests/test_train.py -q -p no:cacheprovider -k read_only
$ command -v ugrep ug

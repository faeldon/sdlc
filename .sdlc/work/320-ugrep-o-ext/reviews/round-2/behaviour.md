VERDICT: PASS

## Notes

**Kept change from round 1.** The rework made it:
- `--from` is now in `GREP_REFUSED_LONG`.
- The comment above the set and the refusal message both say it reads file names.
- `READ_ONLY_REFUSALS` has both cases asked for, plus the space-separated `--from names.txt` form.

**End-to-end path.** The Approach names no command a person would run, so I called `read_only_command()` directly, which the build's `precheck` and the landing use.
- `ugrep` with `-O md` or `-Omd` passes, including when piped to `wc -l`.
- `grep -O` and `grep -rOmd` are still refused.
- The sampled `-R`, `-S` and `--dereference` forms are refused.
- `--from` is refused for both `ugrep` and `grep`, including when quoted or fed from stdin.
- `--pager`, `--save-config` and a `..` path are still refused.
- `ug` and `/usr/bin/ugrep` are refused as programs the list doesn't name. Leaving `ug` out is D1 in `decisions.md`, an open default, so I haven't raised it.

**Tests and gate.** The named read-only tests passed (94 passed, 152 deselected). The whole suite's result is the gate record, `build/round-2.gate.md`, which reads PASS.

**checks.md.** The change folder has none (Tier 1), so there is no acceptance check to predict.

**Not run.** `command -v ugrep ug` found neither program on this shell's path. I couldn't confirm how a real `ugrep` treats `-O` or `--from`, so the verdict covers only what the check admits and refuses.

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
    "grep -r -O md keep docs",
    "grep -rOmd keep docs",
    "ug -r -O md keep docs",
    "/usr/bin/ugrep -O md keep docs",
    "ugrep -R keep docs",
    "ugrep -S keep docs",
    "grep -S keep docs",
    "ugrep --dereference keep docs",
    "ugrep --pager=sh keep docs",
    "ugrep --save-config keep docs",
    "ugrep -O md keep ../x",
    "ugrep --from=names.txt keep",
    "cat names.txt | ugrep --from=- keep",
    "ugrep --from names.txt keep",
    "grep --from=names.txt keep",
    "ugrep '--from=names.txt' keep",
]:
    print(repr(cmd), "->", factory.landing.read_only_command(cmd, root) or "PASSES")
EOF
$ uv run --group dev pytest tests/test_train.py -q -p no:cacheprovider -k read_only
$ command -v ugrep ug

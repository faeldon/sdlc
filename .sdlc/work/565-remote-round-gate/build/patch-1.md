# Patch round 1: 565 remote round gate

D1 is built as answered: `tests/remote_gate.py` is now in `[review] sensitive` in `.sdlc/config.toml`, so changes to the remote gate's helper get the deep review.

- **Config:** the path sits beside `check.sh` and `.github/workflows/`. The list's comment now says why: the helper is one of the gates, and it pushes a scratch commit to the mirror with no question asked first.
- **Proof:** this is a config value, so it's proved by a new `checks.md` section, *The remote gate's helper gets the deep review*. It reads the list with `tomllib` and exits 0 only when the path is there. Run before the edit, it exited 1; after the edit, 0.
- **Other copies of the list:** no doc restates this repo's sensitive list. The one test that reads it, `test_the_landing_code_is_reviewed_in_depth`, still passes.
- **`plan.md`:** records D1 under *Files to change*.
- **Not run:** this round allows no git command, so I didn't run the other four `checks.md` sections, which go through `git` and `sdlc.py accept`. Neither file they read changed this round: the round touched only `.sdlc/config.toml`, `checks.md` and `plan.md`. The changed `.sdlc/config.toml` didn't touch R18's lines.

No decisions raised.

- BUILT: D1: `tests/remote_gate.py` added to `.sdlc/config.toml`'s `[review] sensitive`, with the list's comment saying why, proved by the `checks.md` section *The remote gate's helper gets the deep review*.

## Evidence

```
$ uv run --quiet --group dev python -c 'import sys, tomllib; listed = tomllib.load(open(".sdlc/config.toml", "rb"))["review"]["sensitive"]; sys.exit(0 if "tests/remote_gate.py" in listed else 1)'
$ uv run --quiet --group dev pytest -q -p no:cacheprovider -n 1 tests/test_factory_depth.py::test_the_landing_code_is_reviewed_in_depth tests/test_remote_gate.py tests/test_config_resolution.py
$ uv run --quiet --group dev ruff check . && uv run --quiet --group dev ruff format --check .
! grep -rn "\"check.sh\"\|sensitive.*check\.sh\|check\.sh.*sensitive" README.md AGENTS.md docs .sdlc/SDLC.md .sdlc/REVIEW.md .sdlc/PRODUCT.md
```

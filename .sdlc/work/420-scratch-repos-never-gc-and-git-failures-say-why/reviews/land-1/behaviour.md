VERDICT: PASS

## Notes

- **No production changes:** outside the change folder, the diff touches only `tests/conftest.py` and the new `tests/test_git_harness.py`. Nothing under `scripts/` or `plugins/` changed.
- **Change's own tests:** all 4 tests in `tests/test_git_harness.py` pass.
- **End to end:** I ran a real pytest session with this `conftest.py` over two tests in a temporary directory.
  - A fresh scratch repo read `gc.auto` as `0` and `maintenance.auto` as `false` through child `git config` calls.
  - A failing `check=True` git call stayed failed, and its report gained the section ``output of `git rev-parse --verify no-such-ref` `` with git's stderr, `fatal: Needed a single revision`.
- **Suite:** `build/round-1.gate.md` records `./check.sh` passing with exit 0. I didn't run it again.
- **`checks.md`:** this change has none, so there was no acceptance check to read.
- **Machine room:** my first command (a diff stat and folder listing, not cited) exited 75 because the machine's slots stayed short. It ran on the retry.
- **Not shown:** that the original exit-128 flake is gone. It is intermittent, and the intent doesn't ask for that proof.

## Evidence

```
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_git_harness.py
$ uv run --group dev python -c '
import os, subprocess, sys, tempfile
with tempfile.TemporaryDirectory() as d:
    p = os.path.join(d, "test_demo.py")
    open(p, "w").write("""import subprocess
def run(*a, cwd):
    return subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True, encoding="utf-8").stdout
def test_config(tmp_path):
    run("init", "-q", cwd=tmp_path)
    assert run("config", "--show-origin", "--get", "gc.auto", cwd=tmp_path).split()[-1] == "0"
    assert run("config", "--get", "maintenance.auto", cwd=tmp_path).strip() == "false"
def test_fails(tmp_path):
    run("init", "-q", cwd=tmp_path)
    run("rev-parse", "--verify", "no-such-ref", cwd=tmp_path)
""")
    env = {**os.environ, "PYTHONPATH": os.path.abspath("tests"), "PYTHONDONTWRITEBYTECODE": "1"}
    r = subprocess.run([sys.executable, "-m", "pytest", "-v", "-p", "conftest", "-p", "no:cacheprovider", "--rootdir", d, "-c", os.devnull, p], env=env, cwd=d)
    print("inner exit", r.returncode)
'
$ git diff --quiet 8f592bd3b79e541c04ac12c517d5f068561714e3...HEAD -- scripts plugins
```

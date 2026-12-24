The end-to-end check is done: the change marks temp paths correctly, and I'm writing up the verdict now.

VERDICT: PASS

The change does what the intent's Outcome and Approach say. With `TMPDIR=/tmp` on this Mac, 544's test passes for both of its cases.

I also ran `placeholders` on the same text with the base code and with the change, without patching anything. The temp folder was `/tmp`, resolving to `/private/tmp`:

| Input | Base | Change |
|---|---|---|
| `/private/tmp/tmp.a1/host` | `<tmp><tmp>.a1/host` | `<tmp>/tmp.a1/host` |
| Paths after `<user>`, `<path-to-clone>` or `<home>` | marked a second time | left as they are |
| A redirect's `>/tmp/f` | `><tmp>/f` | `><tmp>/f` |
| `/var/tmp/g`, `/tmpfoo` | unmarked | unmarked |

With the change, marking the text a second time gave the same result as the first.

Covering `<user>` goes one mark beyond the Approach's three. The Outcome needs it, so I don't count it as a fault.

## Notes

- There is no `checks.md` in the change folder, and as a Tier 1 change it has no `spec.md`, so there was no acceptance check to read.
- The gate record `build/round-1.gate.md` is a PASS with `Scope: round`. I did not run the suite again.
- CI's Linux job being green can't be checked until this is pushed. The `TMPDIR=/tmp` run stands in for it locally, on macOS rather than Linux.
- I ran the named tests only: 544's test and the four marking tests in `tests/test_factory_gate.py`.

## Evidence

```
$ TMPDIR=/tmp uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing
$ uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py::test_a_failed_call_s_move_into_a_scratch_directory_moves_nothing tests/test_factory_gate.py::test_a_path_is_marked_only_as_a_whole_path tests/test_factory_gate.py::test_a_path_right_after_a_mark_is_not_marked_again tests/test_factory_gate.py::test_a_temp_folder_with_two_spellings_is_marked_once tests/test_factory_gate.py::test_a_redirect_s_path_is_still_marked
$ TMPDIR=/tmp uv run --quiet --group dev python -B -c '
import subprocess, sys, tempfile, types
from pathlib import Path
new = Path("scripts/run_records.py").read_text(encoding="utf-8")
old = subprocess.run(["git", "show", "HEAD:scripts/run_records.py"], capture_output=True, encoding="utf-8", check=True).stdout
text = "cd /private/tmp/tmp.a1/host; cd /tmp/tmp.a1/host; echo x >/tmp/f; /var/tmp/g /tmpfoo <tmp>/pytest-of-<user>/tmp.a1 <path-to-clone>/tmp/x <home>/tmp/x\n"
root = Path.cwd()
print("tempdir", tempfile.gettempdir(), Path(tempfile.gettempdir()).resolve())
for name, src in (("base", old), ("change", new)):
    mod = types.ModuleType("rr_" + name)
    mod.__file__ = str(root / "scripts/run_records.py")
    sys.modules[mod.__name__] = mod
    exec(compile(src, mod.__file__, "exec"), mod.__dict__)
    once = mod.placeholders(text, root, root)
    print(name, "once ", once, end="")
    print(name, "twice", mod.placeholders(once, root, root), end="")
'
```

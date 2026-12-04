Both conflicts were plain additions on each side, so I kept both in each file. `tests/test_modules.py` passes (63 tests).

**`scripts/factory_records.py`**
- From 261's side I kept `OPTION_RE` and `WHY_RE` with their comment, which is the factory-records copy of `factory.py`'s parsing of a decision's alternatives.
- From 262 I kept `RECONSIDER_LOOK = "reconsider the approach"`.
- The two are independent constants, so I placed them one after the other.

**`tests/test_modules.py`**
- In the set of names `factory_records.py` is expected to define, I kept the `# 254:` entries (`OPTION_RE`, `WHY_RE`, `sub_lines`, `open_ledger`, `confirmed_defaults`). I also kept the `# 262:` entries (`RECONSIDER_LOOK`, `reconsider_look`).

**Left alone:** I didn't check that `reconsider_look` is defined in `factory_records.py`, because this conflict never touched it. The `tests/test_modules.py` run passing is the only check on that.

The first `sed -i` call left the markers in place (BSD `sed` on macOS), so I reran it as `sed -i ''`. After that no markers remained in either file.

## Evidence

$ sed -i '' -E '/^(<<<<<<<|=======|>>>>>>>)/d' scripts/factory_records.py tests/test_modules.py
$ uv run --quiet --group dev pytest -q tests/test_modules.py

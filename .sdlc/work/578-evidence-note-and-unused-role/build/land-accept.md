ACCEPT: PASS

## Attempt 1

Held: `_wrong()` takes `(text, run)` and `_judged()` calls it so: `grep -q '^def _wrong(text: str, run: Run) -> str | None:$' plugins/factory/scripts/evidence.py && grep -q 'wrong := _wrong(part or command, run):' plugins/factory/scripts/evidence.py && ! grep -q '_wrong(.*role' plugins/factory/scripts/evidence.py` isn't read-only: `!` isn't a read-only program the list names
Build: 891df5605a3b0867
By: precheck

- held: `_wrong()` takes `(text, run)` and `_judged()` calls it so: `grep -q '^def _wrong(text: str, run: Run) -> str | None:$' plugins/factory/scripts/evidence.py && grep -q 'wrong := _wrong(part or command, run):' plugins/factory/scripts/evidence.py && ! grep -q '_wrong(.*role' plugins/factory/scripts/evidence.py` isn't read-only: `!` isn't a read-only program the list names

## Attempt 2

Verdict: PASS
Build: 891df5605a3b0867

- `_wrong()` takes `(text, run)` and `_judged()` calls it so: exit 0, passed
    (no output)
- The evidence note says whose replies are checked against the record: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: e541ec99ba6c09e9
By: train

- `_wrong()` takes `(text, run)` and `_judged()` calls it so: exit 0, passed
    (no output)
- The evidence note says whose replies are checked against the record: exit 0, passed
    (no output)

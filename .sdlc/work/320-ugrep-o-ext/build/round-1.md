The change is built and its tests pass: a check that runs `ugrep` by that name may now use `-O EXT` and still run with no prompt. `grep -O` is refused as before. Nothing is committed. I've now rerun the cited commands without pipes; the code is unchanged since the first report.

The prompt said Tier 2, but `intent.md` says `tier: 1` and the change touches two files, so I wrote no `plan.md`, as the Tier 1 rule allows. The intent's Approach was the spec.

**What changed**
- In `plugins/factory/scripts/landing.py`, `ugrep` is now on the list of programs a check may run.
- `ugrep` is checked by the same rules as `grep`, except that `-O` is allowed for it. It still refuses:
  - `-R` and `-S`, which follow symlinks, anywhere in a group of short flags;
  - the long `--dereference-*` forms and `dereference-recurse`;
  - `--filter`, `--pager`, `--view`, `--save-config`, `--config` and `---FILE`;
  - paths outside the checkout.
- `grep` still refuses `-O` whatever it really is, including ugrep installed under the name `grep`. That answers the intent's open question the safer way: only the word `ugrep` counts as proof, and nothing is run to find out.
- The comments and the `read_only_command()` docstring describe the new rule.

**Tests added** (`tests/test_train.py`)
- **Allowed:** `ugrep -r -O md`, `ugrep -rnOmd` (with `-O` inside a flag group), `ugrep -r --file-extension=md` and a plain `ugrep -q`.
- **Refused:**
  - `grep` with `-O`, alone, inside `-rOmd`, and next to `--file-extension` so it only looks like ugrep;
  - `ugrep -R`, `-rS`, and `-rOmdS`, so an `S` after the `O` is still refused;
  - ugrep with `--dereference-files`, `-d dereference-recurse`, `--filter`, `---my.cfg` or a path to `/etc`;
  - `ug`, and `ugrep` called by its full path.
- I ran the tests before writing the code: 12 failed, because `ugrep` was refused as a program before any of its flags were read. That run was piped and is not cited below.
- After the change, all 90 matching tests passed. Lint and the format check passed, and the related autopilot test passed (1 test). I didn't run the whole suite; the gate does.

Nothing was left in `notes.md`, and no reviewer default was built.

- DECISION: [default] Allow only `ugrep` by name, and leave `ug` refused. Going ahead with this unless told otherwise.
  - OPTION: `ugrep` only — `ug` loads a `.ugrep` config file from the checkout or the home folder, and that file can run a program (`filter=`), so `ug` isn't read-only; a check using `ug` still stops for the person
  - OPTION: `ug` and `ugrep` — one fewer stop for `ug` users, but a `.ugrep` the change adds, or one in the home folder, could run a program or follow symlinks
  - WHY: the intent's rule "when in doubt, refuse", and the contract that the read-only list never lets in a command that runs a program
- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_train.py -k read_only_command
$ uv run --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py && uv run --group dev pytest -q tests/test_autopilot.py -k "read_only or precheck or R21"

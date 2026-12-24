The read-only list now refuses a command hidden behind a comment's quote: your repro is refused, naming `rm`. It's one slice, uncommitted.

The evidence was rejected because my last repeat of the test command never got a machine slot (exit 75). I've rerun both cited commands since, and each one's latest run exited 0. The code hasn't changed since my first report.

The named tests are green (118 passed) and `ruff` is clean. I haven't run the whole suite. I also tried `tests/test_modules.py` and `tests/test_nothing_local.py`, but they never got a slot, so the gate will be their first run.

The first prompt says Tier 2, but `intent.md` says `tier: 1` and there is no `spec.md`. I built to the Approach and wrote no `plan.md`, since it touches two files.

## What was built
- **Reading comments:** in `plugins/factory/scripts/landing.py`, `_simple_commands()` skips an unquoted `#` that starts a word, up to the next newline. A `#` inside a word or quotes is still text.
- **Keeping today's refusals:** `read_only_command()` judges the text with comments left out, then again with them kept as text. Both readings must pass, so nothing refused today can pass.
- **The open question on line endings:** a comment ends at `\n`. With `\r\n`, the `\r` falls inside the comment, and a test covers it.

## Tests (`tests/test_train.py`)
There are 13 new refusals, 4 new passes and 8 cases on how the text is split. I broke each behaviour, saw its tests fail on their assertions, then put the code back:
- **A comment hides no command:** with the comment branch off, 12 cases failed, the repro among them.
- **A `#` in a word or quotes is text:** with every `#` outside single quotes read as a comment, 4 split cases failed.
- **Nothing refused today passes:** with the second reading removed, `true # it's` and 3 others passed when they shouldn't.
- **An ordinary trailing comment still passes:** this already passed before the change, so its test only guards against a regression. I made no broken run for it.

After those runs I renamed one local variable; the green run is on the final code.

## Differences from the intent
- The Approach lists `echo a#b` as a pass, but `echo` isn't on the read-only list. I used `grep -q a#b README.md` instead.
- A comment on a line of its own, or straight after `&&` or `;`, is refused as "an empty command between separators". All three were already refused or hid a command, so nothing that should pass is lost.

No doc restates the splitting rules, so only the docstrings changed. There is no `notes.md`.

- DECISION: [default: spec] Keep refusing a harmless check whose comment text the list refuses today, such as `true # it's`? The Approach (leave the comment out) would let it pass; the constraint "Nothing the list refuses today may pass after" forbids that. Going ahead with refusing unless told otherwise.
  - OPTION: keep refusing — nothing newly runs unattended; a check with an apostrophe, a bracket or an outside path in its comment still waits for the person, and the reason may quote the comment's words
  - OPTION: ignore comment text entirely — such checks run unattended, as the shell would run them; it loosens the list and needs the constraint reworded
  - WHY: the constraint is explicit, and dropping the second reading later is a small edit

## Evidence

```
$ uv run --quiet --group dev pytest -q tests/test_train.py -k "read_only_command or simple_commands" && uv run --quiet --group dev ruff check plugins/factory/scripts/landing.py tests/test_train.py && uv run --quiet --group dev ruff format --check plugins/factory/scripts/landing.py tests/test_train.py && git status --short
$ git grep -n -i "read-only list\|read-only program\|lone \`&\`" -- docs README.md plugins skills AGENTS.md scripts
```

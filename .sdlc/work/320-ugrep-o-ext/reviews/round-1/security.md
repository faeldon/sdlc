VERDICT: PASS

I found no Critical or High findings.

## Notes

**Trust boundary.** The untrusted input is the command text of an acceptance check, which a builder agent wrote in the change's `checks.md`. `read_only_command()` decides whether that command runs with no prompt, at `precheck` and at the landing. The change adds `ugrep` to `READ_ONLY_PROGRAMS` and stops refusing `-O` for that one command word. STRIDE, as far as this diff reaches:
- **Tampering and elevation (running a program, writing a file):** ugrep's options that run a program or write a file are `--filter`, `--pager`, `--view` and `--save-config`. ugrep's `--config` and `---FILE` read options from a file. All of these are still refused for `ugrep`, because the check now uses `program in GREPS` where it used `program == "grep"`. `ug`, which loads a `.ugrep` config by default, stays off the list. That is D1, and I agree with it: a `.ugrep` file the change adds could set `filter=`.
- **Information disclosure (reading outside the checkout):** `-R`, `-S`, `--dereference-*` with any prefix GNU grep accepts, and `dereference-recurse` are still refused for `ugrep`. Absolute paths, `~`, `..`, and paths that resolve outside the checkout are refused as before, including a value glued to `-O` (`-O../x` is caught by `_path_refusal`). `-O` is exempted only when the command word is exactly `ugrep`. `grep -O`, an unproven ugrep, and `/usr/local/bin/ugrep` are all still refused. Nothing is weaker for BSD or GNU grep.
- **Spoofing the binary:** the only proof is the command word, and the check runs nothing to decide. A `ugrep` on PATH that isn't ugrep is the same exposure that already exists for `grep`. The check refuses `VAR=value` prefixes, so a check can't change PATH.

**Low and Info findings:**
- Info: ugrep's short options were already reachable before this change, through a `grep` that is ugrep on the host. Allowing `ugrep` by name adds only the `-O` exemption, and the other flag rules were already written with ugrep in mind. `-Q` (the interactive query UI, which can open an editor) is allowed for both names. It needs a terminal and a key press, so it can't do anything unattended. I'm not raising it.
- Low (stricter than it needs to be, not a hole): in `ugrep -rOmdS`, the `S` is part of `-O`'s extension value, but the check still refuses the word. That fits the intent's rule "when in doubt, refuse", so no fix is needed.

**What is done well:** the exemption is a set difference that applies to `ugrep` alone. The new tests cover the case that only looks like ugrep (`grep --no-config -rOmd`), every other refusal under `ugrep`, `ug`, and an absolute path to ugrep. The comment says why `ug` stays off the list.

**What I checked and ran:**
- Read `intent.md`, `decisions.md`, the diff, and the full `read_only_command()`, `_simple_commands()`, `_path_refusal()` and constants block in `landing.py`.
- `build/round-1.gate.md` records GATE: PASS for `./check.sh`.
- Ran `uv run --group dev pytest -q tests/test_train.py -k read_only`: 91 passed.
- ugrep isn't installed on this machine, so I judged its option behaviour from what I know of ugrep, not by running it.

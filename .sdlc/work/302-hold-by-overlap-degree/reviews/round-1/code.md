VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/factory.py:2017: `git diff -U0` follows the user's git config. With `diff.external` or `GIT_EXTERNAL_DIFF` set (difftastic, for example), or `color.ui=always`, the output has no line starting `@@` (I checked both: 0 matches). `_hunks()` then returns nothing, `touched` is empty and a same-code overlap silently gets `hold: false`. Pass `--no-ext-diff --no-textconv --no-color`, and add a test that sets `diff.external` (or `color.ui=always`) in the open change's repo and still expects `named_fn` on `touched`.
- CHANGE: [correctness] plugins/factory/scripts/factory.py:1894: R2's "each single-asterisk italic span" is missed in two common cases, so the wait doesn't hold. An italic wrapped across a line (`*Writing a\ntracker*`, usual in 100-column intents) gives nothing. An italic holding a code span (``*`.sdlc/work/` and worktrees*``) also gives nothing, and ``*The `held` record*`` gives `The   record`, because code spans are blanked before the italics are read. Keep a code span's text inside an italic (drop only its backticks, and don't let a `*` inside code open or close one). Let an italic cross a single newline, with its whitespace collapsed to one space. Add both cases to `test_named_symbols_reads_spans_and_never_a_path`.
- CHANGE: [correctness] tests/test_factory.py:562: parts of R4 and the spec's edge cases have code but no test that would fail without it. These are an insertion hunk (`-a,0`) inside a named function, a shared path the open change deleted (every named span is `touched`), and a path git can't read (`unread`, so the wait holds). Only the wording of `unread` is tested, from a hand-built dict. Add a case for each through `_wait()`, asserting `touched` or `unread`, and `hold`.

## Notes

- NIT: plugins/factory/scripts/factory.py:2018: the `numstat` call lacks the `if fork else None` guard its neighbours have. With no merge base and an untracked shared path, `None` reaches `subprocess.run` and raises `TypeError` instead of reading `unread` {robustness S med}
- NIT: plugins/factory/scripts/factory.py:1567: an `unread` path returns before `; sensitive` is added, although R7 marks every sensitive path {robustness S low}
- NIT: plugins/factory/scripts/factory.py:1887: `named_paths()` rebuilds its basename index over every tracked file for each backticked span. On a large host that is spans × files on every `start`; build the index once {refactor S low}
- NIT: plugins/factory/scripts/factory.py:2017: a shared binary or non-UTF-8 file always reads `unread` and so always holds, whatever the texts name. The spec's `unread` case was about git failing {robustness S low}

**Done well:**
- `why` is left exactly as it was, so `cmd_seed_start()`'s parsing still works.
- The measure is a separate field with one wording function that both the question and the preview use.
- `_string_after()` has a test pinning the failure it fixes.

**Ran:**
- The new overlap, symbol, mixed-wait and wording tests by name: 9 passed.
- A direct probe of `named_symbols()` on the italic cases.
- `git diff -U0` under an external diff and under forced colour.

The gate record for round 1 is green (`./check.sh`, exit 0). I did not rerun the gate.

VERDICT: PASS

## Notes

The rework made all nine kept changes and the numstat nit:

- **Diff config:** both diffs in `overlap_of()` pass `--no-ext-diff --no-textconv --no-color`. A test sets `diff.external` and `color.ui=always`.
- **Italics:** a wrapped italic and one holding a code span are now read. A `*` inside code opens nothing, and a blank line still ends an italic.
- **Tests:** there are now cases for:
  - an edit committed on the open change's branch;
  - spans read from the fork after lines shift;
  - insertion hunks;
  - a deleted path and an unread path, including no fork;
  - heading matching and JS `function` spans;
  - a non-layout section edit that holds.

I found nothing the rework broke.

These three nits from round 1 are still true:

- NIT: plugins/factory/scripts/factory.py:1567: an `unread` path returns before `; sensitive` is added, although R7 marks every sensitive path {robustness S low}
- NIT: plugins/factory/scripts/factory.py:1887: `named_paths()` rebuilds its basename index over every tracked file for each backticked span. On a large host that is spans × files on every `start`; build the index once {refactor S low}
- NIT: plugins/factory/scripts/factory.py:2017: a shared binary or non-UTF-8 file always reads `unread` and so always holds, whatever the texts name. The spec's `unread` case was about git failing {robustness S low}

**Done well:** the new `_wait()` options (commit, delete, bytes, git config) let each edge case run through the real `start` path instead of a hand-built dict.

**Ran:**
- Six named tests in `tests/test_factory.py` (named symbols, heading match, hunk lines, diff against the fork, diff config, deleted or unread path): 6 passed.
- A direct probe of `named_symbols()` on wrapped, code-holding, bulleted and CRLF italics, all read as expected.

The round 2 gate record is green (`./check.sh`, exit 0). I did not rerun the gate.

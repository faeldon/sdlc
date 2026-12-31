VERDICT: PASS

The landing merge changed only import lines, and both sides' names are kept in each file. That covers `_git` from this change and `ask_first` from main. I didn't run any tests. The evidence record shows `ruff check` and an import check passed on both helper files. The round-1 gate record is green.

## Notes
- The reverse scan, the stranger's-comment test, the retro-fill test, the single `_git` and the agent-session fixes match the intent. No plugin script changed.
- **Done well:** the made-up-source test shows the scan catches an unlisted write whose words wrap over two lines.
- NIT: tests/test_modules.py:3352: `_sayings()` reads only plain `ast.Assign` constants, so a constant written as `X: str = ...` would escape the scan. {robustness S low}

- KEPT: docs: C1: docs/REFERENCE.md:569: the sentence still describes per-line reading, but `_shell_heredoc()` gathers lines until they parse and text-matches everything from an unclosed quote to the end of the body (or past `CHUNK_LINES`), including later lines that parse on their own; reword it as proposed

## Notes

- I read the diff of `scripts/guard.py` and `docs/REFERENCE.md`, and `docs/REFERENCE.md:563-573`.
- I ran C1's two bodies through `run_steps()` with `uv run --quiet --group dev python -B -c …`, each inside `bash <<'EOF'`. `echo we don't wait` then `git commit -m "after sdlc.py new x"` returned `['new']`, and the reverse order returned `[]`, as C1 says. My first attempts under the system `python3` (3.9) hit a `zip(strict=)` TypeError and are not evidence.
- I didn't run the 200-line case. `len(chunk) > CHUNK_LINES` at `scripts/guard.py:426` shows it directly.
- I didn't run the gate.

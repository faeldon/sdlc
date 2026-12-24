VERDICT: PASS

The kept change is made: R1 is built. A cited heredoc command that carries on after `EOF` is now judged by the one call that ran all of it, with that call's exit. I replayed 542's real `reviews/land-1/behaviour.md` against its committed record. Its first citation matches no call when cut at `EOF`, and matches the exit 0 call when read in full.

## Notes

- **The rework meets R1 and the kept change:**
  - The longer reading counts only when the session ran exactly that text, or had it refused while never running the short form. Otherwise the lines are treated as pasted output, as before.
  - A citation that no call ran either way is still refused.
  - The tests are in `tests/test_evidence_record.py`, and the report says why.
  - The docstrings are updated.
- **Copied replies:** the digest is still built from the text through `EOF`, so `factory.py`'s `replaced_digest()` and `_copied()` compute the same keys. `_copied()` also checks the longer form, so a session that ran it isn't called a copier.
- **Known limit, not a change:** if the session ran only the heredoc part, a citation with an extra line after `EOF` still passes on that part. That matches the behaviour before this change, and the script can't tell such a line from pasted output. The builder's report says so.
- **Done well:** the output-pasted test also covers a stray quote in the pasted text and a citation repeated with different output.
- **Gate:** I didn't run it. `build/round-2.gate.md` records a PASS for `./check.sh --round` (round scope).
- **Commands run:**
  - `git status`, `git diff`, `git log`, `git ls-tree` and `git show` on 542's records.
  - `uv run --group dev pytest -q -n 1` on the three new heredoc tests and `test_the_evidence_marks_are_the_factorys`: 4 passed.
  - A short `uv run --group dev python` heredoc script that compared `_cited()`'s two readings of 542's reply with its recorded calls.
  - One combined read of the gate record and 542's reply first exited 75 for lack of a machine slot. It ran on a second try.

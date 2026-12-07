VERDICT: PASS

## Notes

I found nothing Critical or High. I also found no Medium findings.

**Trust boundaries the diff touches, and what can reach each one (STRIDE):**

- **`spec_hash:` in a change's `intent.md`.** This is committed text, so the author of the change's branch controls it. `hand_spec_counts()` (`scripts/sdlc.py`) checks it against `OBJECT_ID_RE` (`^(?:[0-9a-f]{40}|[0-9a-f]{64})$`) before passing it to `git cat-file blob`. A value can't start with `-`, so it can't become a git option. The call goes through `_git()`, which uses an argv list with no shell.
  - *Information disclosure:* a crafted id could point at any blob in the repo. But the blob's text only feeds `metrics.spec_line()`, which turns it into counts and `R<n>` ids. It never reaches a trailer, the report or the screen as text, so nothing leaks.
  - *Tampering:* a change can fake its own drift figure (for example `drift=0`). That is a self-reported metric, the same as the `Sdlc-*` trailers already are. It is not a security control.
- **`mark-spec` writing to disk.** The path is built from the checkout's branch name, and the branch name must match `DIR_RE` (`^\d{3,}-[a-z0-9][a-z0-9-]*$`) and the id must name that branch. So `..` and `/` can't get into the path.
  - It asks `trunk_refusal()` first, and also refuses the base branch explicitly.
  - It writes `intent.md` in place with `newline="\n"`, and refuses before writing anything.
  - `git hash-object -w` adds an unreferenced blob that is never pushed, the same as ship's deep-diff rounds. It is in neither `READ_ONLY` nor `ALLOW_RULES`. It runs after the spec skill's WAIT, and its `Bash(...)` rule matches the call exactly.
- **`runs/autopilot.md` and the ledger, read by `factory_records._autopilot_calls()`.** These are only parsed by a regex and counted, never executed or shown as text. The function stays pure: no subprocess and no import of `sdlc.py`. The regex `(.*?)\s*$` could backtrack in roughly quadratic time on a very long line of whitespace. Since the input is a small committed file, this is Info-level only.
- **`retro._code_read_kinds()`** parses the plugin's own sources with `ast`. It does not use `eval`, run no host command, and doesn't change what `retro` runs.
- **Close's `_spec_trailer()`** now also calls `hand_spec_counts()` inside the existing `try`, so a failure still only adds ` spec=failed`. Close can't be blocked by it.

**Also checked:** no new dependency, no secret in code or in the change's artifacts, and no destructive operation. `closing.py`'s change is limited to the trailer read.

**Gate:** `build/round-1.gate.md` reads PASS (`./check.sh`, exit 0). I didn't run it again.

- NIT: scripts/sdlc.py:2575: `git hash-object -w` follows a `spec.md` that is a symlink, so it stores the target's content as a local, unreferenced blob. It's harmless, since the blob is never pushed and its text never leaves the counts, but `mark-spec` could refuse a symlinked `spec.md` {robustness S low}

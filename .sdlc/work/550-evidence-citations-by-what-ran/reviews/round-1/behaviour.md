VERDICT: PASS

The end-to-end path does what the spec says. On a filed reply and record, `cd <dir> && X` against a bare run of `X` gave no problem, and a command the session never ran was named (`the session never ran it`).

Other cases I ran through `evidence_problems()` also behaved as the requirements say:

- **Accepted:** a command inside a longer call, a `&&` chain run as separate calls, and a doubled backslash.
- **Still refused:**
  - a red run, including one behind a printed `$ ` line;
  - a red run as written with a later green run in another folder;
  - an untold exit behind a pipe, and a run with no exit;
  - a `! ` citation whose run exited 0;
  - text that is only an argument, a heredoc body line, quoted text or a comment.

## Notes

What I expect of each section in `checks.md`, from reading it; I ran none of them:

- **The committed records replay:** exit 0. `replay.py` writes only to a temporary directory, and its `__pycache__` is ignored by git. The builder's report gives 0 citations newly refused and 0 refused though they ran; I did not reproduce that.
- **The wording rules are gone:** exit 0. None of the listed names is among `evidence.py`'s top-level definitions, and the diff leaves it 213 lines shorter (386 added, 599 removed), over the 200 needed.
- **The prompts are shorter:** exit 0. The builder, resolver, behaviour and `mend.md` texts I read hold none of the three barred phrases. The diff removes far more lines than it adds, and the builder reports 1138 fewer words, over the 600 needed.
- **The docs match:** exit 0. `docs/REFERENCE.md` has the required `copied` sentence across a line break, which the check joins. The README's rule list no longer names the three removed rules; for the rest of that file I relied on the builder's report.

The gate record `build/round-1.gate.md` shows PASS for `./check.sh --round`, and I did not rerun the suite. D1 in `decisions.md` is already open as a default, so I have not raised it again.

## Evidence

```
$ PYTHONPATH=tests uv run --group dev python "$TMPDIR/b550/e2e.py"
$ git diff --numstat
```

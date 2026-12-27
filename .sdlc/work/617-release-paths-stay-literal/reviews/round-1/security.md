VERDICT: PASS

## Notes

**Trust boundaries.** The untrusted input here is file names. They come from the working tree after the host's `after_bump` and `prepare` commands have run. The release hands them to git (`add`, `reset`, `ls-tree`, `checkout`), and git can push what gets staged to the remote. The other input is a child process's JSON report, which close's hand-off prints again.

- **Information disclosure, the main risk.** This was a real leak. A tracked file named `*` or `[ab]` was read as a glob, so a forced `add -f` in a separate index could stage an ignored `secret.env` and push it. The `swept` check compared only against `report["files"]`, so it would not have caught it. The change closes this:
  - `closing.py:4090` now runs `--literal-pathspecs` before every step of the separate-index build (`read-tree`, `add -f`, `write-tree`).
  - `sdlc.py:11074`, the local release's `add`, and the `_put_back()` calls at `sdlc.py:10597–10600` are literal too.
  - `--literal-pathspecs` also turns off magic like `:(glob)` and `:!x`, so a name that starts with `:` can't get round it.
  - Every list comes after `--`, so a name starting with `-` can't be read as an option.
- **Tampering and denial of service.** If `_git()` raised `UnicodeDecodeError` on a name that isn't UTF-8, a command would stop halfway. Now `stderr=subprocess.DEVNULL`, so git's error output is never decoded. No caller read `_git()`'s stderr before this change, its `except` branch never touched `e.stderr`, and stdout and the memo are unchanged. This matches the intent's constraint.
- **Output encoding.** `_handoff()` now prints both reports through `sdlc._json_text()`. A lone surrogate is written as `\udcXX`, so printing can't raise and the name reads back unchanged.

**Medium, Low and Info findings.** None at High or above.
- Info: `_restore_release()` at `sdlc.py:10915` still hands `report["files"]` to `ls-tree` without `--literal-pathspecs`. That doesn't contradict the intent's "every git call" outcome in practice. I checked in a scratch repo: `git ls-tree -- '[ab]'` lists nothing even when `a` and `b` are tracked, because `ls-tree` matches by literal prefix and not by glob. So this call can't over-match, and the flag added to `_put_back()`'s `ls-tree` is only for consistency. You could add the flag here for uniformity; it isn't needed for safety.
- Info: `factory.py`'s `_git_call()` still decodes stderr strictly, as `notes.md` records. It isn't on a release path, and nothing exploitable follows from it.
- No new dependencies, secrets, model or agent surfaces, or destructive operations.

**Done well.**
- The proposed-release test checks the remote branch's tree, which is the boundary that matters: what was actually pushed.
- The local-release test checks that the untracked and ignored files are both left out of the commit and still on disk.

**What I checked and ran.**
- Read `intent.md`, `notes.md`, the gate record (`build/round-1.gate.md`: PASS, `Scope: round`) and the full diff. There is no `spec.md` (Tier 1) and no `decisions.md`.
- Grepped `sdlc.py` and `closing.py` for every other place a list of names is handed to git.
- Tested `ls-tree`'s matching in a scratch repo: it doesn't expand globs, with or without the flag.
- Ran the six new tests by name with one worker (`-p no:xdist`, within `SDLC_CPUS=1`): all six pass.

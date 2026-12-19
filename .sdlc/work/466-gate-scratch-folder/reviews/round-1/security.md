VERDICT: PASS

## Notes

No Critical or High findings. I found nothing that can be exploited.

**Trust boundaries the diff touches.** There is one new input: the `SDLC_SCRATCH` environment variable. It comes from the person's own environment and reaches `check.sh` through the gates' existing pass-through (`host_env()`, `child_env()`). Nothing new is read from a model, a file or the network.

- **Spoofing / elevation:** to set `SDLC_SCRATCH`, a process already has to control the gate's environment. That same process could already change `PATH` or `TMPDIR`, or edit `check.sh` itself in the worktree, so the variable gives it nothing new.
- **Tampering in a shared folder:** pointing `TMPDIR` at a folder other users can write to (`/Volumes/Scratch` on a multi-user Mac, say) could invite a pre-created or symlinked `pytest-of-<user>` attack. I checked that the pinned pytest (9.1.1, `uv.lock`) guards against this. `_pytest/tmpdir.py` creates the folders with `mode=0o700` (lines 139–218) and refuses a `pytest-of-<user>` root whose `st_uid` isn't the caller's (line 197). Python's `tempfile` under `TMPDIR` uses `O_EXCL` creation. No new exposure.
- **Injection:** `$SDLC_SCRATCH` is double-quoted in every use (`[ -d ]`, `[ -w ]`, `echo`, `export`), so a path with spaces or glob characters can't split into words or run anything. `set -u` is safe because of `${SDLC_SCRATCH:-}`.
- **Information disclosure:** the refusal echoes the path the person set to their own stderr. The temp files stay in the person's own folder with pytest's 0700 modes.
- **Denial of service:** this change reduces load (it moves the churn off `fseventsd`). It fails closed: a bad path is refused with exit 2 before ruff runs, and the gate never silently falls back to the system temp folder.

**Destructive operations:** none in the script. The docs' macOS steps (`diskutil apfs addVolume`, `sudo mdutil -i off /Volumes/Scratch`, `.fseventsd/no_log`) are commands the person runs by hand on a volume they create for this. They are scoped to that volume, written with placeholders, and nothing runs them automatically. No secrets, dependencies or agent features are added.

**Tests:** the three new tests copy the real `check.sh` into `tmp_path` and run it with stand-in `uv` and `claude` on `PATH`. They strip the caller's `SDLC_SCRATCH`/`TMPDIR` and write only under `tmp_path`, so they can't leak state into the gate that runs them.

- NIT: check.sh:24: `[ -w ]` passes for a folder the caller can write but other users can too (a world-writable shared folder); pytest's 0700/uid check already covers it, so a sentence in CONTRIBUTING's section recommending a folder only the user owns would only make that explicit {docs S low}

**What I checked and ran:**
- Read the intent, `decisions.md` (D1 exit 2, D2 the real `check.sh` with stand-in commands; both open defaults, neither a security concern), the full `git diff`, and the current `check.sh`.
- Read `build/round-1.gate.md`: PASS, `./check.sh --round`, Scope: round, exit 0. It doesn't state a test count.
- Ran `grep` on `uv.lock` for the pytest version, and on `_pytest/tmpdir.py` for its ownership and mode checks.

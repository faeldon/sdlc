VERDICT: PASS

## Notes

I found no Critical, High or Medium findings. The change reaches three trust boundaries and none of them opens anything an attacker could use.

**Trust boundaries and STRIDE**

- **The new lock file `sdlc-register.lock` in the git common dir.** It is opened with `os.open(O_RDWR | O_CREAT, 0o644)` and holds no data.
  - Tampering, information disclosure: an attacker would need to plant a symlink at that path, which needs the same user's write access to `.git` and so gains nothing. No secret is written.
  - Denial of service:
    - The lock is a blocking `flock`, or `msvcrt` on Windows, and the OS lets it go when the holding process dies.
    - It is held only around `_load` and `_save`, never around a call to `gh`. I checked both places in `fresh()`: the GitHub reads finish before `_copy_lock` is taken.
    - No code takes it twice, so it can't deadlock on itself. A second `os.open` plus `flock` inside the same process would deadlock, but no path does that.
    - It is not `_main_lock()`, so `status` never waits on a landing.
    - If the lock can't be taken, `suppress(OSError)` skips the update and nothing fails, as the intent requires.
  - Registered in `WRITES_WITH_NO_WAIT` with the fixed words.
- **Copy and send-record keys (untrusted data read from disk).** `_number()` now accepts ASCII digits only, so a key like `'²'` no longer reaches `int()` and can't stop a command. This makes the code more robust, and an attacker would already need write access to `.git` to plant such a key.
- **Uninstall's `mentions` now also reads `guide["present"]`.**
  - Where the path comes from: it is either a configured policy doc, an entry in `GUIDE_FILES`, or a path that `_guide_imports()` takes from an `@import`.
  - Path traversal: `_guide_imports()` drops imports that are absolute or start with `~`. It resolves the rest and keeps them only if they pass `relative_to(root.resolve())`. That check runs after symlinks are followed, so an `@../…` import, or an in-repo symlink pointing outside, is never read.
  - What it can do with the file: uninstall only reads it and lists lines matching `MENTIONS_RE` or the passage. It writes and commits nothing. The `Path(r).as_posix()` normalising only removes duplicates.
- **Other parts of the diff.** The docstrings, `REFERENCE.md`, `CONTRIBUTING.md` and the uninstall `SKILL.md` text change prose only: no new `allowed-tools` rule and no new command. No dependencies were added, and no secrets appear in the code, tests or artifacts.

**Low / Info**
- `_copy_lock` creates the lock file `0o644` (then masked by umask). That matches the other common-dir state files and the file holds nothing, so I suggest no fix.

**What is done well:** the lock is narrow and fails open, which matches the "never fails for it" rule. The key check is one helper used at all three call sites. The guide-file reading relies on the import resolution that already refuses paths outside the repo instead of adding a second one.

**What I checked:** `git diff`, `git status`, `intent.md` (Tier 1, so there is no `spec.md`), and the gate record `build/round-1.gate.md`. The gate passed: `./check.sh --round --remote`, round scope, exit 0. I also read the code of `guide_passage()`, `_guide_imports()`, `closing._lock`/`_unlock` and `register_github._common`. I ran no tests and not the gate.

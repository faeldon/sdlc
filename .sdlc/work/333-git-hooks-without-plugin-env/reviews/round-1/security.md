VERDICT: PASS

## Notes

I found no security problem in this change. It changes which environment the scripts hand to git. It adds no new place where untrusted data can enter.

**The trust boundary is the environment passed to the host's git hooks.** The hooks are the host's own code. Before this change, git and its hooks got `os.environ`, which includes the plugin's `uv` virtual environment. Now they get `git_env()`. That is `host_env()` with the call's own values laid on top: `GIT_EDITOR=true`, `GIT_TERMINAL_PROMPT=0`, or an index file.

- **Spoofing and elevation:** `host_env()` (`scripts/sdlc.py:840-886`) only removes things: the `PATH` entries inside `sys.prefix`, and a `VIRTUAL_ENV` that names it. It never adds a variable or a `PATH` entry. So a hook now runs with the same `python` the person's own shell gives it, and no other. Nothing new can be put on `PATH`. When the interpreter runs outside a virtual environment (`prefix == base_prefix`), the environment passes through unchanged.
- **Tampering and injection:** no argument changed. No shell is involved, and no value from config or a model is put into the environment. The values laid on top are fixed literals.
- **Lost controls:**
  - `_push` and `_fetch_notes` still set `GIT_TERMINAL_PROMPT=0` with `stdin=DEVNULL`, and the update check still sets it too. A push or fetch that wants a password still fails at once instead of hanging.
  - `cmd_resolve` and `_land_close_step` replaced `{**os.environ, "GIT_EDITOR": "true"}` with `{"GIT_EDITOR": "true"}`. That dict now goes through `git_env(over)` (`_go_on`, `landing._git_run`), so nothing that used to reach git is lost.
  - No hook is skipped, and no `--no-verify` was added.
- **Loop markers and information disclosure:** the factory's `git_env()` builds on `host_env()`, not `child_env()`. So `SDLC_CHANGED` and `SDLC_FORK` reach a hook as they did before; the change neither adds nor removes exposure there. `take_markers()` still strips the autopilot and train markers when `factory.py` starts, so hooks still don't see them. No secret is logged or written to an artifact.
- **Destructive operations:** the same commits, rebases, `reset --keep` and pushes as before, with unchanged arguments and refusal paths. `closing.py` and `landing.py` changed only their `env=` lines.
- **Dependencies:** none added.

**What I checked:**
- I read `intent.md` and the full diff of `scripts/` and `plugins/factory/scripts/`.
- I read the body of `host_env()`.
- I grepped every `"git"` subprocess in `scripts/`, `scripts/trackers/` and `plugins/factory/scripts/`. Every one that the search turned up now passes `git_env()`, and the other matches are config keys and names, not git calls.
- The gate record `build/round-1.gate.md` is green: round scope, exit 0. I did not run the gate myself.

**What is done well:** each script now has one function that builds a git call's environment. The extra values are laid over `git_env()` instead of over `os.environ`, which removes three separate copies of the same pattern. And the change only removes things from the environment, so its security effect can only narrow what a hook inherits.

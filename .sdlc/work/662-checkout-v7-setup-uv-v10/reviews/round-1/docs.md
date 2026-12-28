VERDICT: PASS

The diff changes only the workflow pins in `check.yml` and `gate.yml`, a new test in `tests/test_ci.py`, and a fixture in `tests/test_remote_gate.py`. I found no false doc line and no addition a reader needs.

I grepped `README.md`, `AGENTS.md` and `docs/` for the action names and old versions (`checkout@`, `setup-uv`, `v4.4`, `v6.8`, `prune-cache`) and for both new SHAs. Nothing matched, so no doc cites a pin that changed.

The `docs/CONTRIBUTING.md` section *The round gate off this machine* makes no claim that the diff falsifies. It already says the remote gate refuses a mirror whose `gate.yml` differs and falls back to the local gate, and that is still true.

## Notes
- Done well: the intent names the downstream effect on the remote gate, and the new test pins the rule `gate.yml`'s comment states, so the docs need no restatement of it.
- Docs read: `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`, by grep for the pin terms. I also read the change's `intent.md` and the diff stat.
- I did not read the full `CONTRIBUTING.md` section on the remote gate. The intent summarises it, and nothing in the diff changes what it says.

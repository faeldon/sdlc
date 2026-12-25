VERDICT: PASS

The kept change is done. `tests/remote_gate.py:332-335` now asks `gh api repos/<mirror> --jq .private`, and it does so before the scratch commit. It falls back unless the answer is `true`. `tests/test_remote_gate.py:346` covers it, with the push never happening. CONTRIBUTING.md step 3 says the mirror must be private and that the gate refuses one that isn't. The prose about falling back also lists a mirror GitHub doesn't say is private.

- PREEXISTING: [context] docs/CONTRIBUTING.md:~150: "`./check.sh --rest` (484)" is described as "run by hand". I'd call it true but unverified. I left `docs/REFERENCE.md`'s `land_rest` text alone, since it is the host-facing contract and this repo simply sets none.

## Notes
- NIT: docs/CONTRIBUTING.md:~129: the new *round gate* paragraph breaks its line wrap, with one short line before `which \`tmp_path\``. Re-wrap it. {docs S low}
- NIT: docs/CONTRIBUTING.md:~385: the *Design philosophy* intro pointing to `PRODUCT.md`'s Principles is unrelated to this change. It is true, so I'm leaving it. {docs S low}

Done well:
- The "off this machine" section covers setup, the fallback cases and what still runs locally.
- It also says nothing the helper prints names the mirror, which matters because a gate record's tail is committed with the change.

I read AGENTS.md, README.md, `docs/CONTRIBUTING.md` (the diff), the `land_rest` and `round_check` lines of `docs/REFERENCE.md`, `.sdlc/config.toml`, and the private-check lines of `tests/remote_gate.py` and `tests/test_remote_gate.py`. I ran only git and grep.

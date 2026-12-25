VERDICT: PASS

I found no CHANGE or PREEXISTING lines. The diff changes this repo's own gate, and the docs it touches (`docs/CONTRIBUTING.md`, `.sdlc/SDLC.md`, `.sdlc/config.toml`, and the `check.sh` header) now agree with the code.

## Notes
- NIT: docs/CONTRIBUTING.md:~129: the new *round gate* paragraph breaks its line wrap, with one short line before `which \`tmp_path\``. Re-wrap it. {docs S low}
- NIT: docs/CONTRIBUTING.md:~385: the *Design philosophy* intro pointing to `PRODUCT.md`'s Principles is unrelated to this change. It is true, so I'm leaving it. {docs S low}
- Done well:
  - The *round gate off this machine* section matches the code on every point I checked:
    - exit 75 as the fallback;
    - the 30 s poll and the 15 min budget;
    - `refs/gates/<login>/`;
    - four shards, with ruff on shard 1 only;
    - the `gate.yml` copy-on-mirror caveat.
  - The `land_rest` removal is carried through `config.toml`, `SDLC.md`, CONTRIBUTING and the `check.sh` header.
  - The doc says why every landing now runs the full `./check.sh`.
  - The person-only steps (setup of the mirror, real runs) are listed in `SDLC.md`.
- `docs/REFERENCE.md` describes `round_check` and `land_rest` for hosts, generically. This change adds nothing to the plugin, so it stays true. `AGENTS.md` and `README.md` need no edit.
- I read the diffs of `check.sh`, `.sdlc/SDLC.md`, `.sdlc/config.toml` and `docs/CONTRIBUTING.md`. I also read `tests/remote_gate.py` and `.github/workflows/gate.yml` (grep only), and the start of `intent.md`.
- Not settled: the 2-hour sweep age for stale refs. I didn't find `STALE` in my grep. Check that `tests/remote_gate.py` sets it to two hours.

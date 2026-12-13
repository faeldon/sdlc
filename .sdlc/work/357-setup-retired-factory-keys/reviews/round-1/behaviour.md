VERDICT: PASS

## Notes

The end-to-end path in the spec's Verification works in a scratch host. `gate_jobs = 3` was committed on `main`, indented and with a trailing comment.
- **`drift`:** it gave one `report` entry with `class: "deprecated"`, line 2, the line's text, `until: "1.16.0"`, and a `proposed` missing only that line. The comment above and the `[machine]` table stayed.
- **`factory.py config`:** the warning named `.sdlc/factory.toml on main`, line 2, the line as written, `[machine] slots` and 1.16.0. With the value at 1, it said removing the line changes nothing.
- **After the removal:** I made the edit in the scratch host, standing in for setup's `Edit`. `drift` then reported nothing, and `readiness`'s `uncommitted` named `.sdlc/factory.toml`.
- **From a worktree:** the entry had no `proposed`, and its `fix` said to run setup from the main checkout.

- **`checks.md`:** the change has none, so there is no check to assess.
- **Not run:** the `/sdlc:setup` dialog itself, which the spec leaves to the person.
- **Retired path (1.16.0 and later):** I did not run it by hand. I relied on the named tests below.
- **Suite:** the round's gate record, `build/round-1.gate.md`, is green with `Scope: round`.
- **Minor, not a CHANGE:** with only a `report` entry pending, `readiness`'s `drift` item still reads `ok`, "setup matches this plugin's defaults". The item counts only `breaking` and `refresh`, which this change did not alter. `complete` follows `drift_pending()`, which counts `report` too.
- **Edge from reading the code, not run:** if `factory.toml` is deleted but not committed while on `main`, `_factory_drift()` would still report the key. Its `fix` would tell the person to run setup from the main checkout, where they already are.

## Evidence

$ W=<path-to-clone>; S=$(mktemp -d); echo "$S"; cd "$S" && git init -q -b main host && cd host && git config user.email t@example.com && git config user.name t && mkdir .sdlc && printf '# factory\n  gate_jobs = 3  # most gates\n\n[machine]\n# slots = 4\n' > .sdlc/factory.toml && printf '[git]\nbase = "main"\n' > .sdlc/config.toml && git add -A && git commit -qm init && uv run --quiet --script $W/scripts/sdlc.py drift

$ cd <tmp>/tmp.ubtM3rAuIO/host && uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py config

$ cd <tmp>/tmp.ubtM3rAuIO/host && uv run --quiet --script <path-to-clone>/scripts/sdlc.py readiness; printf '# factory\n\n[machine]\n# slots = 4\n' > .sdlc/factory.toml && uv run --quiet --script <path-to-clone>/scripts/sdlc.py drift && uv run --quiet --script <path-to-clone>/scripts/sdlc.py readiness; git diff

$ cd <tmp>/tmp.ubtM3rAuIO/host && git checkout -q .sdlc/factory.toml && git worktree add -q ../wt -b other && cd ../wt && uv run --quiet --script <path-to-clone>/scripts/sdlc.py drift && cd ../host && printf '# factory\ngate_jobs = 1\n' > .sdlc/factory.toml && git commit -qam one && uv run --quiet --script <path-to-clone>/scripts/sdlc.py drift

$ cd <path-to-clone> && uv run --group dev pytest -q -n 2 tests/test_setup_lifecycle.py tests/test_machine.py tests/test_skills.py -k "factory or gate_jobs or key_line"

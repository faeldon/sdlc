VERDICT: PASS

## Notes

The end-to-end path from the spec's Verification works in a fresh scratch host with `core.autocrlf=true` and a CRLF checkout of `factory.toml`, holding an indented `gate_jobs = 3` with a trailing comment.

- **`drift` before the removal:** one `report` entry, `class: "deprecated"`, line 2, the line as written, `until: "1.16.0"`. `proposed` kept an uncommitted `mode = "auto"` line, the comments and `[machine]`, kept the CRLF endings, and dropped only the key's line.
- **`factory.py config`:** the warning named `.sdlc/factory.toml on main`, line 2, the line, `[machine] slots` and 1.16.0.
- **After the removal:** I made the edit with `printf`, standing in for setup's `Edit`. `drift` then had no factory entry, and `readiness`'s `uncommitted` listed `.sdlc/factory.toml`. This is the case the kept code change asked for.
- **Kept test changes:**
  - R2 now asserts `complete` is true and then false on the `set-up` fixture.
  - R6 now puts an uncommitted line in the base checkout and asserts `proposed` keeps it.
  - The new autocrlf R7 case is there.
- **Named tests:** the factory, `gate_jobs` and `key_line` tests passed (170).
- **`checks.md`:** the change has none, so there is no check to assess.
- **Suite:** `build/round-2.gate.md` is green, with `Scope: round`.
- **Not run:** the `/sdlc:setup` dialog, which the spec leaves to the person. I also did not run the retired path (1.16.0 and later) by hand.

## Evidence

$ W="$PWD"; S=$(mktemp -d) && cd "$S" && git init -q -b main host && cd host && git config user.email t@example.com && git config user.name t && git config core.autocrlf true && mkdir .sdlc && printf '# factory\n  gate_jobs = 3  # most gates\n\n[machine]\n# slots = 4\n' > .sdlc/factory.toml && printf '[git]\nbase = "main"\n' > .sdlc/config.toml && git add -A && git commit -qm init && rm .sdlc/factory.toml && git checkout -q .sdlc/factory.toml && od -c .sdlc/factory.toml | head -3 && printf 'mode = "auto"\r\n' > extra && cat extra .sdlc/factory.toml > f && cp f .sdlc/factory.toml && rm f extra && echo DRIFT-BEFORE && uv run --quiet --script "$W"/scripts/sdlc.py drift && uv run --quiet --script "$W"/plugins/factory/scripts/factory.py config && git checkout -q .sdlc/factory.toml && printf '# factory\r\n\r\n[machine]\r\n# slots = 4\r\n' > .sdlc/factory.toml && echo DRIFT-AFTER && uv run --quiet --script "$W"/scripts/sdlc.py drift && uv run --quiet --script "$W"/scripts/sdlc.py readiness

$ uv run --group dev pytest -q -n 4 tests/test_setup_lifecycle.py tests/test_machine.py tests/test_skills.py -k "factory or gate_jobs or key_line"

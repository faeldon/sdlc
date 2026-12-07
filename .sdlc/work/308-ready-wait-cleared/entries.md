# 308-ready-wait-cleared — entries

## [2026-12-08-10] [bug] The retrospective's accept stops count the train's own as-stacked accept runs, which stop nobody

Found by the review of 308-ready-wait-cleared.
pre-existing: [context] docs/REFERENCE.md:1581: it calls every counted attempt in `build/land-accept.md` "a stop for the person". The train loop also records an attempt there when it runs `accept` itself on a stacked change (`RUN_STEPS` in `landing.py`), and that stops nobody. This change only leaves `precheck`'s attempts out of the count.

Severity: high
Paths: scripts/factory_records.py, docs/REFERENCE.md

## [2026-12-08-11] [idea] A person's landing rerun after a refused commit doesn't require unpassed checks to run

Left undone by 308-ready-wait-cleared, carried forward when it landed: pre-existing: plugins/factory/scripts/landing.py:1630: `_land_readiness()` asks for `accept` only at `stage: test`. So `land --by person` on a change shipped with its commit refused would commit even with its checks unpassed. This change leaves that condition as it was, and `auto` is refused by the signal. I found this by reading the code and did not run the `--by person` case.
See .sdlc/work/308-ready-wait-cleared/notes.md in its commit.
Raised 2026-12-08.

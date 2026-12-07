
Resolved from the code:
- **Where the open change's diff comes from:** `_changed_paths()` (factory.py:1098), against `merge-base(base, HEAD)` in the open change's worktree, uncommitted edits included. The measure uses the same fork.
- **Does anything read `why` beyond the question?** `cmd_seed_start()` splits it on `; ` to find `depends_on` (factory.py:8554). Core's `waits_on` in `sdlc.py` and `board.py` is a separate field built from `depends_on:`. So `why` stays as it is, and the measure is new fields.
- **Does autopilot ask or take holds?** No. `cmd_hold()` refuses under autopilot, and `autopilot.py` never reads `waits_on`.
- **Today's examples:** 299's intent names `evidence.py` and `run_state.py` only as entries in other files' lists (`FILES`, `SCRIPTS`) and names no symbol defined in either, so both read `mentioned only`. 300 on 295 is a rewrap, so it reads `layout only`. None of these holds under R6.
- **Does `hold` need to change for the typed-only form?** No. `cmd_hold()` takes any `--on` that still waits, and the skill already treats a typed `hold.answer` as the hold. The skill only needs `hold.first` to know whether to offer it.

Left for the person:
- **Should a sensitive shared path make an `edits` wait a hold by itself?** The draft shows it but never decides on it, which follows the intent's "only … in the same code". Making it decide would hold more often on `[review] sensitive` files: safer, but more waiting.
- **Should a large edit to a named file hold** (say, the open change rewrites most of it) even when no named symbol is touched? The draft says no: the size is shown, and the hold can be typed. A threshold would catch wholesale rewrites at the cost of an arbitrary number.
- **When some waits hold and some don't, is `hold.on` only the holding ones?** The draft says yes, so the small overlaps land through the train. The alternative is to hold on every wait whenever any holds, which is simpler but waits on changes the rule judged small.
- **Files with no known definitions** (TOML, YAML, other languages beyond `def`, `class` and `function`) never hold by themselves. Is that acceptable, or should a named file of an unknown kind hold whenever it's edited?

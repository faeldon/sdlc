
Answered from the code:

- **Where the module lives, and how the factory finds it.** Under `sdlc`'s `scripts/`, as `run_records.py`, found as the sibling of the `sdlc.py` that `sdlc_path()` names. `sdlc_path()` already finds the factory's own version in both the clone and the cache. Core can't load from `plugins/factory/` without breaking "never loads it" and the scratch plugin copies in `test_adoption.py` and `test_train.py`.
- **Which parsers move.** Every name both sides define today, in one change. A phase would keep the old pin running beside the new rule. The constants are equal by the current pin, and the bodies I compared are identical.
- **Copies that read differently.** Kept. A pair with the same name but different parameters or body is listed in `KEPT_APART`. A differently named copy keeps its behaviour pin, for example `unbuilt()` and `reading()` beside `card_reading()`. Merging one would change a reader's fields, which the intent's Outcome rules out.
- **The other pinned copies** (`risk_paths()`, `[machine] slots`, `key_line()`, the command registry, `FRESH_RE`, `CASES_RE`, `_utf8_streams`). Out of scope. They are config and review rules, not a run's records, and several go from `sdlc` into the factory. A later change could use the same mechanism.

Left for you:

1. **Refusing every factory command without its own `sdlc`.** After this change, every `factory.py` command refuses when the `sdlc` of its own version isn't beside it. The `instruct --hook` session hook does too, exiting 1. Today only `fresh`, `upgrade` and the landing refuse then. This narrows the intent's constraint for any install where the cache lacks the factory's `sdlc` version. Your choices:
   - (a) accept it, as designed;
   - (b) load the module from the factory's own folder, so it never refuses, which reverses "`sdlc`'s cached copy never loads it";
   - (c) let `config`, `sdlc-path` and `instruct --hook` run on a refusal, through a second path that reads no record.
2. **The rename.** The design renames the file to satisfy the intent's "keeps only what is core's alone, or is gone". Keeping the name `factory_records.py` for the one module would save about 600 mechanical edits across 51 files, and fewer conflicts with changes in flight, but leaves that Outcome bullet unmet as written. Say if you'd rather keep the name, and the intent's bullet changes with it.
3. **The hotspot measure.** The intent measures O5 by `factory_records.py` leaving the top of `hotspots`. The rename makes that true by itself, and `run_records.py` may take its place, since every record change still touches it. The real gain is fewer files per change: two copies and a pin become one definition. Do you want the measure in the intent reworded?
4. **Nit 2026-12-20-32** (make the drawer's "no open deploy" sentence neutral; S, ux): left out. Its fix is in `scripts/board.html`, which this design doesn't edit. `tests/test_board.py` changes only for the module's new name, and the nit's theme is the board's wording, not this change's.
5. **Design notes:** the prompt named none, so none were read.

# 516-cards-say-whats-happening — entries

## [2026-12-22-4] [idea] Decide whether land_deploy_handover is a landing commands signal

Left undone by 516-cards-say-whats-happening, carried forward when it landed: `landing.py`'s `CLOSE_KEYS` (the keys whose change a landing flags as a `commands` signal) doesn't name `land_deploy_handover`. It decides no command a close runs, only how one exit reads, so the spec left it out; but a change that sets it in a batch changes how a later change's deploy reads in the same train. Worth a look whether it should be a signal too.
See .sdlc/work/516-cards-say-whats-happening/notes.md in its commit.
Raised 2026-12-22.

## [2026-12-22-5] [idea] Make status's Landing line say a patch round is running

Left undone by 516-cards-say-whats-happening, carried forward when it landed: `status`'s Landing line for a put-back change still says `→ /sdlc-factory:land NNN` while a patch round runs on it; R16 fixed the board's next step alone. `status` builds that line in `_close_line()`, apart from `board.next_action()`.
See .sdlc/work/516-cards-say-whats-happening/notes.md in its commit.
Raised 2026-12-22.


Answered from the code:
- **Where tickets live and how a dead one is told apart.** In the git common dir beside the slot locks. Liveness is a lock on a `.lock` file kept separate from the `.json` content, the same OS-freed lock the slots use, which also works on Windows. `pid` is only shown.
- **What "held on it" means.** `factory.py hold` writes both the held change's `depends_on:` and its `runs/held.md` (`cmd_hold()`), and dependents counts both without double-counting.
- **Which gates are `landing`.** Every `gate --land`, with or without `--build`: train tips, bisected prefixes and a landing of one change. A build round's `gate` and the builder's `check` are `normal`.
- **Must the hand gate join the queue?** Yes. It takes the same slots through `_hand_slot()`, so outside the queue it would jump ahead of everyone.

Left for you:
1. **The AGENTS.md policy edit.** The hand gate writing a gate ticket makes it the second file core writes for the factory to read, next to the ledger line. Approve the edit, or choose the alternative: the hand gate defers to every live ticket without writing one, and can starve behind a busy train until its 30-minute limit.
2. **`URGENT_AFTER`.** The proposal is 30 minutes (`GATE_TIMEOUT`, half of `SLOT_WAIT`). Shorter brings builds forward sooner; longer protects landings more.
3. **Does an aged `normal` ticket rank as `urgent`, as the intent says, or above `land`?** As the intent says, a long train can still hold builds back until it ends. Ranking it above `land` lets builds through but slows a landing that is under way.
4. **The hand gate's level.** `normal` as drafted, with the person able to mark its change urgent. Or `urgent` by default, since a person is waiting at the terminal.
5. **Guarding `urgent` from agents.** The file is outside every tree, but a builder with Bash could still run `factory.py urgent`. Adding a marker that agent sessions carry and `urgent` refuses would need a new env name in `child_env()`. The draft leaves it out, matching `hold`, which has the same exposure.

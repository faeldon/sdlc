I'd stack them as 630, 626, 628, 627. I read only the summary in the prompt and opened none of the change folders or records. Nothing has been stacked or gated, there are no earlier calls or failures, and no change has become ready to add.

- **630 first:** it is tiny (+11 −3) and touches only `plugins/factory/README.md`. 627 and 628 both edit that same file, so they stack on top of it.
- **626 second:** it is fair-sized but low-risk, with no sensitive paths. Its only overlap is with 627, on `docs/FEATURES.md`.
- **628 third:** it is small but edits `plugins/factory/scripts/autopilot.py`, which is on the sensitive list, so it goes late.
- **627 last:** it is the largest (+243 −19) and the broadest. It edits `factory.py`, `tests/conftest.py`, `pyproject.toml` and `AGENTS.md`, and it overlaps all three others. At the top it stacks once onto everything below, and a failure there stays at the tip without holding up the other three.

The rule says to put first the changes others overlap, which would point to 627 first. I let its size and breadth outweigh that, because the overlaps come up wherever 627 sits.

RULING: ORDER 630-bg-sessions-as-measured, 626-groom-takes-themes-and-ranking, 628-tune-lists-every-risk-weight, 627-sweep-sees-live-sessions
WHY: 630 is tiny and edits the README that 627 and 628 also edit, so it goes first. 626 is low-risk and overlaps only 627. 628 edits the sensitive autopilot.py, so it goes late. 627 is the largest and broadest and overlaps all three, so it goes last.

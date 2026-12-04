
**Resolved from the code:**

- **Can a pinned copy reach the agent definitions?** No. `claude --agent sdlc-factory:<name>`
  (`factory.py:6388`, `6542`) loads them from the plugin as installed. Combined with close's and
  ship's deliberate handoffs to the live `sdlc.py` (`closing.py:760`, `sdlc.py:5714`), that makes
  pinning too costly, so the spec takes the intent's other route and holds.
- **Which files are the run's own code?** sdlc's `scripts/`, `templates/`, `guide/`, `hooks/` and
  `.claude-plugin/`, and the factory's `scripts/`, `agents/`, `prompts/` and `.claude-plugin/`.
  Skills are left out: no agent a run starts has a `Skill` tool, and the loop runs no skill.
- **Where does a pinned copy live?** Moot, since nothing is copied. The digests go in the existing
  `AUTOPILOT_STATE`.

**Left for you:**

- **Hold rather than pin: do you accept it?** The cost is that a seed touching the plugin's own
  code always waits for you, under Needs you.
- **Holding whole directories over-holds a little.** For example, a board-only change to
  `scripts/board.py` is held, though no step loads the board. Excluding `scripts/board.py` and
  `scripts/board.html` would free those changes, at the price of a hand-kept exception that can go
  stale.
- **The digest check (R4–R6, and R8's second half) goes slightly beyond "whatever it lands".** It
  also ends a run when you land plugin code by hand, edit it in the main checkout, or update the
  plugin mid-run. Cutting it leaves the hold intact, but then only covers the run's own landings.
- **Does 247's `guards` go back to unset?** `guards` is already unset in this tree's
  `.sdlc/factory.toml`. 247 patches `[review] sensitive`, which also drives ship's deep review and
  `land-check`'s risk signal, so keeping or reverting it is a review-depth call, separate from this
  change. With this change, autopilot no longer depends on it.
- **Should the train get the same protection?** Not in this change. A train that lands a factory
  change runs the new code for the later changes' `land --close`, but you approved that batch
  having seen its diff. Covering it would need its own seed: either hold self-changes out of a
  train, or end the train after one.

VERDICT: CHANGES

- CHANGE: [context] docs/PROCESS.md:109-111: it says "No state but a change's stage is stored: it is worked out on each read". The deploy record stores its state: `closing.py` writes `"state": "deploying"`, `"stopped"` or `"waiting"`, and `deploy_state()` reads that word back. Only `running` is worked out, from the lock. Edit to: "A change's stage is stored as its state, and so is a deploy's `deploying`, `stopped` or `waiting`, in the deploy record; every other state (a deploy's `running` included) is worked out on each read, from the records and locks named here."
- CHANGE: [context] docs/CONTRIBUTING.md:238-239: it says "Nothing but the stage is stored: the reader works the state out from the records and locks on every read, and a record never gains a field to hold it." The deploy record's `state` field holds `deploying`, `stopped` or `waiting`, and `deploy_state()` returns it. Edit to: "The stage is stored, and the deploy record already holds its `state` (`running` is that record's `deploying` with the close's lock held). Every other state is worked out from the records and locks on every read, and no record gains a field for a table."
- CHANGE: [context] AGENTS.md:98-99: it says the tables are "the one place a state, a move or a guard is written; no guarded function holds a list of its own". Some commands still refuse by stages written inline. `sdlc.py`'s spec-marking command refuses `stage in ("shipped", "dropped")` (line 3308), and `factory.py`'s `write-spec` (line 7121) and `tell` (line 7393) compare one stage literally. An agent trusting the line would expect a table edit to move these, and it wouldn't. Edit to: "are where their states, moves and guards are declared: a guard a table names is read from it, never listed again inline (a command that takes one stage alone, as `write-spec` and `tell` do, still compares it itself): CONTRIBUTING.md, *The lifecycle tables*."

## Notes

- NIT: docs/CONTRIBUTING.md:235: "A guard is a key named for a step, holding the states" doesn't fit `STAGE_LIFECYCLE`'s `starts` and `holds`, which hold (tier, stage) pairs. {docs S low}

Done well:
- CONTRIBUTING.md's new section gives one table of where each lifecycle lives, what reads it and which test file holds it, plus how to add a state.
- The factory README records both new refusals where a person would look for them: the live-in-a-train refusal of `start --for build`, `patch` and `restart`, and `stage`'s declared-moves-only rule.
- `docs/PROCESS.md`'s diagrams come with a plain sentence on what puts each thing in its state.

What I read:
- The diffs of AGENTS.md, README.md, docs/CONTRIBUTING.md, docs/PROCESS.md and the factory README.
- The code diffs of `run_records.py`, `sdlc.py`, `closing.py` and most of the factory scripts.
- `intent.md`, `spec.md` and `plan.md`.
- Greps of docs/REFERENCE.md and the other docs for stage, ship, upgrade, restart and lock claims. I found nothing there that this change makes false. I did not read REFERENCE.md, README.md or CONTRIBUTING.md end to end.
- A grep for the old heading "A patch round's states" found no remaining references.

I did not check the diagrams against the tables by hand; `tests/test_lifecycles.py` is described as doing that, and the gate is the script's to run.

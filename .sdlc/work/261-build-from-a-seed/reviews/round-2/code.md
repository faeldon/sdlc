VERDICT: PASS

Both items kept last round are done. The two round-1 nits are still true, so I raise them again below.

- **Test for a seed taken between `start` and the yes:** `test_open_seed_refuses_a_seed_taken_since_shown` (`tests/test_factory_seed.py:576`) opens the seed, makes another change take it, and runs `cmd_open_seed` with `_sdlc` spied. It asserts exit 1, "no longer an open seed", no `new` call, no `opened` file, and the seed folder still in place. I ran it and it passes.
- **`docs/FEATURES.md:95`:** the `/sdlc-factory:build` entry now says that, given a seed's register id, build drafts the intent (and a Tier 2's spec) privately and opens the change only after the one yes.

## Notes
- NIT: plugins/factory/scripts/factory.py:8131: a crash between `new` succeeding and the `opened` write would let a rerun run `new` twice. The window is tiny and R11 only covers a stop after `new`; writing `opened` atomically would narrow it further. {robustness S low}
- NIT: plugins/factory/scripts/factory.py:8042: a rerun feeds the already-seeded change `intent.md` back in as the scaffold. That works because only its frontmatter lines are used, but a comment saying so would help the next reader. {docs S low}
- Done well: the seed path is tested for refusals that write nothing, a draft changed since it was shown, and a rerun that never runs `new` twice.
- Ran: `test_factory_seed.py -k "taken_since or documented or feature"` (2 passed). I did not run the gate.

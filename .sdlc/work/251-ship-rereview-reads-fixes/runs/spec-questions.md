
Open questions resolved:

- **Where are the round count and the base of the last review kept?** In the ship marker's new `reviews` key, which `findings --shipping` already writes. The base is per-path blob ids, written on a deep diff only, so no stash, commit or tree is needed (Design; Contracts, said loudly).
- **How are the paths a round read recorded?** As `read` in each round. A full round reads every path of the change's diff, and a `fixes` round reads its fix diff's paths. `fix_scope()` compares the fix diff against their union, so the script decides when a full review is due (R6).

Left for the person:

- **N.** I set it to a fixed `SHIP_ROUNDS = 3`. With the only-Nits rule from round 2, the intent's five-round example ends after round 3 either way; the constant is only a backstop. The choices:
  - 2: winds down sooner, even after a round that raised a dismissed Important.
  - A `[review]` config key: lets a host tune it, at the cost of a key, docs and setup drift.
- **Do ship's own four passes narrow too?** I narrowed only the fresh reviewer, as the intent's Outcome says. Ship's correctness, contract, cost and context passes still rerun on the whole diff. Narrowing them too would cut the late-round Nits where they arise, but a fix round's own review would then never reread what the fix sits in.
- **Is a blob in the object store within "adds no new write"?** I read it as part of the marker write, since it dirties no checkout and touches no ref. If not, the fallback is the reviewed text kept in the marker, which makes the marker hundreds of kilobytes for the board to read on every poll.

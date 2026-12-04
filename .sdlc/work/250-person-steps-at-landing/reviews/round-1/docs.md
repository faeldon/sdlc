VERDICT: PASS

No doc the diff touched is now false, and the diff adds nothing a reader needs that the docs lack.

The factory README (`plugins/factory/README.md`) is where the new behaviour is documented. It covers the `- PERSON:` line, `verdicts` listing the steps as `person`, `land-check`'s `Person's steps` section and the added question clause, the signal, and autopilot holding the change. The build and land `SKILL.md` files and the `land_batch` docstring match it.

`AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` say nothing about `UNTESTABLE` handling in the factory, so none of them is stale. `docs/REFERENCE.md:1853` and `docs/FEATURES.md:189` use `untestable` only for the spec metric, and that meaning is unchanged. No stale lines were named.

## Notes
- NIT: AGENTS.md (Factory paragraph, autopilot's holds): `hold_causes()` is listed as covering guards, own code and `CONTRACT`/`RELAX` lines, and now a person's step is a hold too, in `land_batch`. A clause there would keep the list complete. {docs S low}
- Done well: the README entry names the whole path, from the builder's line to `verdicts`, `land-check`, the question clause and autopilot's hold. It also says the Tier 2 `move`/`keep` question still comes first.
- Read: `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` (by grep), the diff of the factory README, skills, autopilot, and `intent.md`. I ran only greps.

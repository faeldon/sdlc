VERDICT: PASS

## Notes

- **Checks:** the change folder has no `checks.md`, so there were no acceptance checks to assess. As a Tier 1 change it has no `spec.md`, so I took the path from the intent's Outcome and Approach.
- **End-to-end path:** I ran `status --all` and `factory.py seed` from this change's scripts against a scratch host with the factory enabled.
  - A seed held by another lead's draft reads `held by seed 2026-10-01-1's draft`, and `seed` refuses that seed.
  - The draft's lead names the whole group. `seed` takes that group again and refuses the lead alone.
  - A theme's group names its bug, then its ideas, then its nit. As seeds are drafted they drop out of the group, and the group line disappears once it no longer qualifies.
- **Four-entry group:** I also ran `seed` on the whole bug, two ideas and nit group that status first printed, after clearing the scratch drafts. It returned no refusals. That one-off run is not cited below.
- **Nit rows:** a nit held by a draft still shows `/sdlc:intent pay down the [<theme>] nits` on its own row. It never names build, and the intent says other lines read as before, so I did not raise it.
- **Not run end to end:** leaving out a nit that an open change takes in. The named test `test_a_themes_group_leaves_out_what_is_taken` covers it and passed.
- **Whole suite:** I did not run it. The round 1 gate record in `build/round-1.gate.md` shows PASS.

## Evidence

$ sh <tmp>/tmp.tAUzPbep5j/e2e.sh "$PWD" <tmp>/tmp.tAUzPbep5j/run2
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_next_up.py::test_a_themes_group_leaves_out_what_is_taken tests/test_next_up.py::test_a_seed_another_draft_holds_names_its_draft

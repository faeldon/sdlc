VERDICT: PASS

None of the four docs name `_command_key`, ANSI-C escapes or `CITED_NEVER_RAN`. I grepped `AGENTS.md`, `README.md`, `docs/*.md` and `plugins/factory/README.md`, and none of them matched. The change touches only `evidence.py` and its tests. It adds no command, key, flag or convention that a reader needs to find elsewhere. The new matching rule is explained in `evidence.py`'s own docstring ("Quoted words (477)"). `AGENTS.md` already points to that docstring for the evidence rules, so no doc claim is now false.

## Notes
- NIT: `plugins/factory/scripts/evidence.py`: the docstring's "(477)" tag matches the file's existing convention of tagging by change number. I read it only as a check on consistency, and it needs no action. {docs S low}
- Done well: the module docstring was updated in the same change as the behaviour, and it states what still keys as before ("any other command, or one with a quote left open, keys as ever").
- Read: `intent.md`, the diff of `evidence.py`, `git status`, and a grep of `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and the factory README. I did not read the test diff in detail, since test code doesn't affect what the docs say. I did not read the spec or plan, because intent.md showed this is a Tier 1 change.

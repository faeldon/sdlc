VERDICT: PASS

No doc this change touched says anything false now, and the diff adds nothing a reader needs that isn't already in the docstring.

I grepped the four named docs and `plugins/factory/README.md` for `command_parts`, substitution, subshell, "never ran" and "unsplit". None of them describes the evidence check's call-splitting or its refusal wording. The only hits were unrelated uses of "unsplit" and "ranked again".

The new behaviour is documented where it belongs. `evidence.py`'s module docstring gets a "call kept whole (473)" paragraph, and `_split()`, `command_parts()` and `_unsplit_run()` each have a docstring. Only the words of the refusal changed, so no other doc is stale.

## Notes
- NIT: plugins/factory/agents/reviewer-behaviour.md:~143: the reflowed paragraph leaves one line (`line of it, or put the script in a file … in a fenced block, …`) much longer than the ~100-column wrap around it. Rewrap it. {docs S low}
- Done well: the agent prompts (builder, resolver, reviewer-behaviour), the mend prompt and the pinned prompt fixtures all got the same plain-run rule. The prompts and the refusal text now agree.
- Read: the diff, `intent.md`, `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`, and `plugins/factory/README.md` by grep only. I ran only grep and git read commands. I did not read `spec.md` or `plan.md`, since this is a Tier 1 change.

VERDICT: PASS

I found nothing in the docs that is now false or missing. I read the diff against `docs/REFERENCE.md`, `plugins/factory/README.md`, the `machine_pool.py` docstring and `docs/CONTRIBUTING.md`. I didn't run any commands.

## Notes
- NIT: docs/REFERENCE.md:664: the new lines run past the repo's usual wrap width, as do the edits at lines 3644 and 3653. {docs S low}
- NIT: plugins/factory/README.md:680: the "(664)" tag in the new prose follows the README's own habit of citing change numbers. It's fine, but the sentence is dense. {docs S low}
- **Done well:**
  - The change covers every place that said a remote check holds a slot: the slot-free-read definition, the `command` row exclusion, the `child_env` note, the history sizes and the "every other agent hold" list.
  - It also states where a fallback runs: `factory.py check` holds its own slot, and `check.sh --remote` runs nothing heavy here.
  - `CONTRIBUTING.md` only describes the remote gate's own slot and the `remote-gate` rows, which are still true.
- **Read:** `intent.md`, the diff for `docs/REFERENCE.md`, `plugins/factory/README.md` and `machine_pool.py`, and greps of `AGENTS.md`, `README.md` and `docs/CONTRIBUTING.md` for remote and slot wording.

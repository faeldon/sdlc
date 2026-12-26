VERDICT: PASS

The docs match the diff. I read the changed lines in `docs/CONTRIBUTING.md`, `docs/REFERENCE.md`, `plugins/factory/README.md`, `tests/remote_gate.py` and `.github/workflows/gate.yml` against the `factory.py` change. I ran no commands beyond `git status`, `git diff` and a grep.

## Notes
- NIT: `plugins/factory/README.md`:408: the sentence now has a short line break after "(600). Each round attempt". The wording is fine, only the wrapping is uneven. {docs S low}
- Done well:
  - The new `Fallback:` line is described the same way in all five places: REFERENCE, CONTRIBUTING, the factory README, the `remote_gate.py` docstring and the `cmd_gate` docstring.
  - Every earlier "a fallback's says none" now says what stands in its place. A grep found no other stale mention.
  - CONTRIBUTING adds the new 75 causes: the setup-step timeout and the gate step cancelled by the job's timeout. It states the 4-minute figure that matches `gate.yml`.
- Unsure: I did not run the tests, so I haven't confirmed the claim in the `remote_reason()` docstring that it takes the last matching line. The diff reads that way.
- Docs read: AGENTS.md, README.md, CONTRIBUTING and REFERENCE (the changed sections), the factory README section, and the change's `intent.md`.

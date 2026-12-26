VERDICT: PASS

## Notes
- NIT: docs/REFERENCE.md:1922: the new line `first, \`tr -s ...' | grep -qF '…'\`. /sdlc:ship lists them after the gate, shows each` runs past the file's wrap width, so the next rewrap will move it. {docs S low}
- NIT: plugins/factory/README.md:333: the same overlong line, "line by line (a signal too), each one not already passed…". {docs S low}
- NIT: plugins/factory/agents/builder.md:142: the builder is told only to avoid `merge-base`. A one-line pointer to the new warning (join whitespace before grepping a phrase) would let it avoid the warning the first time. Optional, since the warning itself names the fix. {docs S low}

Done well:
- The diff adds a warning to `acceptance()`, and docs/REFERENCE.md says so next to the `merge-base` warning it extends. It names the fix, `tr -s '[:space:]' ' '`, and says the warning never refuses.
- The factory README's landing-question description now lists the new warning as a signal. That matches the decision recorded in `decisions.md` (D2).
- The `check_warnings` docstring in `factory.py` was updated to match.
- No other doc claims that `merge-base` is the only warning. AGENTS.md, README.md and CONTRIBUTING.md needed nothing.

I read AGENTS.md, README.md, docs/REFERENCE.md (the acceptance section), the factory README and the diff. I also read `intent.md` and ran a grep for `merge-base` across all `.md` files. I did not read CONTRIBUTING.md in full. I only grepped it, and it has no mention of the warning.

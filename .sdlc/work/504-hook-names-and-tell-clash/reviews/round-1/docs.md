VERDICT: PASS

No doc says anything the diff made false. The diff changes two things:
- `instruct --hook` now leads each named line with the name and indents the words beneath it.
- `tell`'s clash check now matches `R<n> (` only at the start of a ledger line.

The docs only say that the hook "prints… the open lines". That is still true. None of them describes the old words-first form or the whole-ledger search for a clash.

## Notes
- NIT: plugins/factory/README.md:932: the hook's "prints the file's path and the open instructions" could add "led by name, as `status` shows them" {docs S low}. It is optional, and `status` already shows this form.
- Done well: the `cmd_instruct_hook` docstring was updated alongside the code, and the clash-check comment explains why the match is anchored to the line start.
- I read AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md (the hook and `tell` passages). I also read plugins/factory/README.md and docs/FEATURES.md, and grepped them and the skills for the hook and the clash wording. I read `intent.md` and the diff. I ran no commands beyond reading and grep.

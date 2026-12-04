VERDICT: PASS

No doc is made false by this diff, and no `[context]` CHANGE is needed.

- The factory README (line 442) says `resolve --continue` refuses a resolution that changed any other file. That is still true. A sed backup is still refused, with a more specific message and an `rm` instruction.
- The change adds `_train_cleared`, so a finished `resolve --continue` or a landing commit clears a train's earlier refusal. The train and landing text in AGENTS.md, README.md, CONTRIBUTING.md and REFERENCE.md says only that a refusal stops the train and `--eject` removes the change. It does not say `failed` persists until `--eject`, so nothing there is false.
- The brief changes in `resolver.md` and `builder.md` are agent prompts, not docs I was asked to check.

## Notes
- NIT: plugins/factory/README.md:442: add a half-line saying a refusal clears once `resolve --continue` finishes, since the train's behaviour changed and a reader may want it {docs S low}
- Done well: the change is small and keeps the refusal wording specific about which stray files are sed backups. The "ejection is the person's choice, never undone" guard is stated in the `_train_cleared` docstring.
- Read: the diff (`git diff`, `git status`), `intent.md`, and AGENTS.md. I grepped README.md, REFERENCE.md and the factory README for `eject`, `failed` and `sed -i`. I did not read `spec.md` or `plan.md`, which a Tier 1 change doesn't have. I did not read README.md or CONTRIBUTING.md line by line; they surfaced no match for the changed behaviour.

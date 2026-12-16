# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The per-command claim names its capture

R13: the README's *Per-command slots* paragraph scopes "nothing is newly allowed or refused" to
the 2.1.346 capture and names the session audit as the guard for a later `claude`; only an edit
undoing those sentences could fail it.

```sh
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'nothing is newly allowed or refused in what that capture shows. A newer `claude` holds per command on the same reading, and the session audit (`sdlc-factory-command-slots-off.json`, below) is the guard should a later version bind otherwise.'
```

## The landing docs say what a put-back keeps and what a rerun retries

R14: the land skill and the factory README say that a put-back keeps the records but not a fix's
documents, that a carried fix is shown and made again (and replaced by a `yes, with a change`
naming its change), that a rerun after a refusal goes on when the worktree changed, and the
README's run-file table names `runs/land-fix-carried`; only a revert of those docs could fail it.

```sh
skill=$(tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md) &&
readme=$(tr -s '[:space:]' ' ' < plugins/factory/README.md) &&
printf '%s' "$skill" | grep -qF 'A put-back keeps the landing'"'"'s records, but not a fix'"'"'s edit to the change'"'"'s own documents' &&
printf '%s' "$skill" | grep -qF 'their words replace the carried fix: show the carried `words` as plain text first' &&
printf '%s' "$skill" | grep -qF 'its carried fixes made again as shown, with how to recover shown' &&
printf '%s' "$skill" | grep -qF 'the rerun'"'"'s reading goes on at the step that refused' &&
printf '%s' "$readme" | grep -qF 'its landing records come back into its folder, but not a fix'"'"'s edit to its own documents' &&
printf '%s' "$readme" | grep -qF '`yes, with a change` naming that change replaces it with your new words' &&
printf '%s' "$readme" | grep -qF 'goes on at the step that refused, with no ejection and no new question' &&
grep -qE '^  runs/land-fix-carried ' plugins/factory/README.md
```

VERDICT: PASS

I ran the closest path, since the spec names no command. `sdlc.py drift` reports nothing to refresh, report or break. `## Horizon` shows as an edited block, so the recorded setup matches the shipped doc. The six acceptance checks are read-only here, and I expect each one to pass.

## Notes
- The gate record for this round is `build/round-1.gate.md`: PASS, scope round. I did not rerun it.
- `defaults/PRODUCT.md` ends `## Bets`, then `## Horizon`. The prompt sits inside the section and says "Nothing in the plugin counts them".
- Checks in `checks.md`, each expected to pass:
  - **Shipped doc has a Horizon after its Bets:** the last two headings are `## Bets` and `## Horizon`, and the prompt says "Nothing in the plugin counts them".
  - **Retro reads the Horizon and never edits it:** `skills/retro/SKILL.md` has "and the bets, and the Horizon" at line 250. "never the idea whole" is present once. "Editing the product doc's users, problem, measures, bets or Horizon" is at line 584.
  - **Setup drafts no Horizon:** `skills/setup/drafts.md` line 189 reads "- **Horizon:** no question and no draft".
  - **Reference and feature map name it:** `docs/REFERENCE.md` has `**Horizon**` inside *The product doc* (line 1596). The `product doc` line of `docs/FEATURES.md` names the Horizon.
  - **This repo's own product doc:** `.sdlc/PRODUCT.md` has a `## Horizon` containing "Autopilot levels 2 to 4".
  - **No script reads the Horizon:** `git grep` finds no `Horizon` in `scripts` or `plugins/factory/scripts` (rc=1), so the negated check passes.
- The first read-only `Bash` call exited 75 because the machine's slots stayed short. I ran it again and it worked.

## Evidence
```
$ cd <path-to-clone>/.claude/worktrees/512-product-doc-horizon && uv run --quiet --script scripts/sdlc.py drift; echo; for t in "defaults/PRODUCT.md" ; do grep -n '^## ' $t; done; awk '/^## Horizon/{f=1} f' defaults/PRODUCT.md; grep -n 'Horizon' skills/retro/SKILL.md skills/setup/drafts.md docs/REFERENCE.md docs/FEATURES.md .sdlc/PRODUCT.md
$ tr -s '[:space:]' ' ' < skills/retro/SKILL.md | grep -cF 'never the idea whole'; awk '/^## Horizon/{f=1} f' .sdlc/PRODUCT.md | tr -s '[:space:]' ' ' | grep -cF 'Autopilot levels 2 to 4'; git grep -n 'Horizon' -- scripts plugins/factory/scripts; echo "rc=$?"
```

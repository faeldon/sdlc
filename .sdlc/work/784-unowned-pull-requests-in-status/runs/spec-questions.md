
I drafted the spec from the code in this checkout. No design notes were named, and no nits were offered, so none are taken in.

**Open questions I answered:**
- **Is one of these a step for you, or information?** I took the intent's leaning and decided it by who wrote it, with no login read:
  - **A bot's:** your step, including when it's stopped, because a bot doesn't fix its own failing checks.
  - **One from a fork:** your step for a review or a merge. When it's stopped, it waits on its author.
  - **The repo's own, by a person:** information.

  I placed these steps after `Unpushed` and before a `priority high` line, at most three of them. The other way, making every one information, would leave only triage's count to bring them to you.
- **The next step when checks fail or it conflicts:** the line says what stops it, with its link and no command, as the intent leaned. I made one change for a bot's: it says "fix or close it on GitHub" rather than "waits on its author", because a bot won't move past a failing check. That's your call: following the leaning exactly would say "waits on its author" for a bot's too.
- **Your own pull request that isn't a change:** I put it in the same group as a teammate's, so its line names no review. Telling yours apart would take `gh api user`, one more GitHub call each time the list is refreshed. The cost: a teammate's line doesn't print `/sdlc:review-pr N` either, though you can still run it.
- **Where triage's count comes from:** `intake` reads it from the cached list and asks GitHub only when that is due, as the intent leaned.
- **Which plugin branches are left out:** `sdlc-release`, the retrospective, setup and register branches, and any branch named like a change, but only on the repo's own pull requests. One from a fork is always listed, whatever its branch is called. I settled this from the code: those are the plugin's only branch names.

**What I found in the code that the design has to handle:**
- **Two places read the list.** Besides status and the board, the retrospective's landing reads it to find a teammate's open retrospective. Once forks are listed, a fork's retrospective-named branch would be taken for one, so R3 filters forks out there too. CONTRIBUTING.md already wrongly says status's reader is the only caller.
- **Auto-merge.** The plugin counts auto-merge as on only when it merges by rebase. A bot set to squash would read as "off", so the list now keeps GitHub's merge method alongside.

**Left for you:**
- **The note when the list can't be read or was cut.** It stays where it is today, once, under On the remote, and the new section never repeats it. The other choice is to move it under the new section, which changes the tests of the earlier pull-request change.
- **`status --json` is left unchanged.** The intent lists it under Contracts, but it asks GitHub nothing today, and autopilot reads it. Adding these would put a GitHub read in autopilot's path.
- **The section's name:** `■ Pull requests no change owns`, on the board too. Rename it if you prefer.
- **A GitHub detail I couldn't check here:** that a bot's `author` comes back with `is_bot` or a login starting `app/`. The test fake is built to that shape, and the Verification section has the `gh pr list` command that confirms it on a real repo.

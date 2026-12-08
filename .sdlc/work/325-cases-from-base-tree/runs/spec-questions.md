
Resolved:
- **Working directory and `{checkout}` (intent Q1):** the working directory is the base tree, and a new `{checkout}` placeholder carries the change's checkout. `{base}` stays the merge base. A command without `{checkout}` is unread or skipped, never run from the change's tree (R4). This breaks hosts that already set `[cases]`, but it fails loudly.
- **Where the tree lives (intent Q2):** neither in the common dir nor reused. Each run gets a fresh `checkout-index` of the base tip in the system temp dir, built from a throwaway index file and removed after. Parallel runs each have their own, so nothing waits (R5, R6).
- **Whether `_scope_runner_edited()` is still needed (intent Q3):** no, so it is retired (R10). A file only the change adds doesn't exist in the base tree. Only a host's own path built on `{checkout}` reaches the change's code, and REFERENCE now says so.
- **Merge base or tip:** the intent's Outcome says "a checkout of the merge base". This spec uses the base branch's tip, the commit the config is read from, so a script the config names always exists (R7). Tell me if you want the merge base.
- **Nits taken in:** all five the intent names: 2026-12-08-24, -27, -28, -29 and -30.

Left for you:
- **Release and deprecation:** should this ship with a `.sdlc/deprecations.toml` entry, or a release-note line telling hosts to add `{checkout}`? It isn't a retired key, so `drift` and `breaking` won't flag it. If no host uses `[cases]` yet, a changelog line may be enough.
- **Runners that need installed dependencies:** the base tree is bare, so such a runner's scope reads unread. There are three ways to handle it:
  - Accept it and say so in REFERENCE. This spec does that.
  - Run `[commands] worktree_setup` in the tree. That costs time on every `preflight`, and it is a host command running with no prompt.
  - Add a placeholder for an environment the host names.
- **A temp folder under `READ_ONLY`:** is a folder that `preflight` makes in the system temp dir and then removes acceptable for a read-only command? If not, the scope has to leave `preflight`, and ship and the landing would call `cases <NNN>` behind their prompts. That is a bigger change than the intent asks for.

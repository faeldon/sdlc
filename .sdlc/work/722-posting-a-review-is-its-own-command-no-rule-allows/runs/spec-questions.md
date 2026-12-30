
Open questions resolved:
- Whether a skill can run a command no rule of its own grants, without breaking the rule tests: yes. `test_every_command_a_skill_runs_has_a_rule` reads only bash blocks (`tests/test_skills.py`, `_block_commands`). The factory build's `words.md` (`stop`) and the land skill's `cases.md` (`cases`) already name commands in prose this way.
- Whether `review-pr *` could be narrowed instead: no. Reading takes a free-form ref, and a skill can only grant (see Alternatives rejected).
- What an old `review-pr --post` call does once the flag is gone: argparse exits 2 on the unrecognised argument, and `review_post()` is never reached (R3 tests it).

Left for the person:
- Setup offering the `ask` rule: the spec follows the intent's recommendation, no. A yes would add `post-review` to `ASK_RULES` and a setup question, and R4's assertion that it isn't in `ASK_RULES` would flip.
- Removing `--post` rather than keeping a shim: the spec follows the recommendation and removes it. A shim would refuse and name `post-review`, cost a `.sdlc/deprecations.toml` entry, and be retired in a later minor release.
- The command's name, `post-review`: my choice. Any name that doesn't start with `review-pr` meets the outcome.
- `dontAsk` denies the post outright. The spec treats a denial as the no (R6) and says so in REFERENCE. Say if you want the skill to say anything more in that mode.
- An "always allow" chosen at the prompt turns the prompt off for that person, by their own setting. REFERENCE says so, and nothing in the plugin can stop it.

Nits: the prompt offered none, and the intent names none, so none were taken in and the Requirements section has no `Nits taken in:` line. Design notes: none were named, so none were read.

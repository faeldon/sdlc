VERDICT: PASS

## Notes

**What I reviewed**
- I checked the uncommitted diff to `plugins/factory/scripts/autopilot.py`, `scripts/sdlc.py` (`cli_status --json`), the intent-writer's brief and prompt, the factory README and the tests, against `intent.md`.
- `build/round-1.gate.md` reads `GATE: PASS` (`./check.sh`, exit 0). I didn't run the gate.

**Where untrusted data enters (trust boundaries)**
1. **The intent-writer's reply (model output) becomes `serves:` in the intent's frontmatter.**
   - `meta` comes from `factory.frontmatter(draft)`, which reads text and never YAML: `tier` is already compared as `"1"`/`"2"`. So `written` is a string, and a YAML list can't cause a type confusion.
   - `intent_serves()` takes from it only what matches `\bO\d+\b`, and keeps an id only if the product doc lists it as open. The value written is built by the script as `[O1, O2]` or `none`. The model's raw text never reaches the frontmatter, so it can't inject a line such as a forged `opened_by:` or `closes:`.
   - **Tampering / elevation:** none. `serves:` is not among the inputs `hold_causes()` reads, so a chosen outcome can't make autopilot skip a hold. Its effect on retro scoring is a policy question, already filed as D1, not a security one.
2. **The seed's register entry becomes `origin:`.** `seed_origin()` writes only `host` or `self`, so nothing from the register is copied through. The register is committed on the base branch and is already trusted as the brief.
3. **The change number becomes the heading.** It comes from `created.split("-")[0]`, where `created` is parsed by `CREATED_RE` from `sdlc.py new`'s own output, not from the model. The heading rewrite runs once (`count=1`), in the body only.
4. **`status --json`'s new `outcomes` field.** It is read-only and adds outcome ids from the product doc to a payload that is already local. Nothing sensitive is exposed.
5. **The goal's `serves`.** It comes from autopilot's state in the git common dir, which `--begin` writes. Any id that isn't a goal reference still has to be an open outcome to be kept.

**Other checks**
- **Secrets and dependencies:** no secret anywhere in the diff, the tests or the change's own files. No new dependency.
- **Destructive operations:** none added. The only new write is `intent.md` in the change's own worktree, which was already written there.
- **Autopilot's boundaries:** unchanged. `opened_by: autopilot` is still stamped, so its calls stay marked as its own, and the hold on its own code (`own_paths()`) is untouched.

**Done well**
- Model output reaches the frontmatter only after being matched to an id pattern and to the product doc's open outcomes. `origin:` is never the writer's choice, and the frontmatter is still edited line by line rather than through YAML.

- NIT: plugins/factory/scripts/autopilot.py:1150: `intent_serves()` calls `GOAL_REF_RE.fullmatch(ref)` on each item of the goal's `serves` without checking it's a string. A hand-edited state file holding a number there would raise `TypeError` and end the wave instead of falling back to `none`. Fix: skip any item that isn't a `str`. {robustness S low}

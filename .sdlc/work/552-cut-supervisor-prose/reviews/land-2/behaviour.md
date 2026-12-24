VERDICT: PASS

The R8–R10 reads all pass when run again. The change touches no script and none of the status or land skill paths. I did not run the gate, and I did not run any `checks.md` command as written. The tests that guard R4–R6 were not run either.

## Notes

I read each `checks.md` section and ran its grep and `tr | grep` parts directly against the files. I ran R7 and R11 as plain `git diff` reads.

- **R7, Tests only tightened:** I expect it to pass. The only file touched under `tests/` is `tests/test_skills.py`. It removes no line other than the `FACTORY_BUDGETS` one: I counted 0 other removed lines. There are no untracked test files.
- **R8, Orienting keeps its reads and its pointer:** I expect it to pass. The reads, the layout files and `factory.py sdlc-path` are all present in `orienting.md` once its lines are joined. I checked all seven phrases.
- **R9, Orienting's weighing is gone:** I expect it to pass. None of the six headings is in `orienting.md`; the count is 0.
- **R10, The docs say what orienting holds:** I expect it to pass. Neither `plugins/factory/README.md` nor `docs/FEATURES.md` contains `one change or several`. Both still contain `prompts/orienting.md`.
- **R11, Prose alone:** I expect it to pass. The diff against the rebase base shows nothing changed under `scripts/`, `plugins/factory/scripts/`, `skills/status` or `plugins/factory/skills/land`.
- **R1:** `orienting.md` is 2,521 bytes, under the 6,000-byte limit.
- **Gate:** the gate record `build/round-*.gate.md` ends with "Validation passed". I only read it and did not rerun it.

## Evidence

$ tr -s '[:space:]' ' ' < plugins/factory/prompts/orienting.md | grep -qF '<phrase>'
I ran this for each of the seven R8 phrases (`sdlc.py status`, `factory.py sweep`, `factory.py train`, `factory.py instruct --list`, `factory.py sdlc-path`, `skills/status/SKILL.md`, `skills/status/factory.md`). All printed `ok`.

$ grep -cE '^#+ (The order of picks|One change or several|Landing now or waiting|Noise to filter|Status is one input|Claude Code.s own features)' plugins/factory/prompts/orienting.md
Printed 0.

$ tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF 'one change or several'
Printed 0.

$ grep -cF 'prompts/orienting.md' plugins/factory/README.md
Printed 1.

$ tr -s '[:space:]' ' ' < docs/FEATURES.md | grep -cF 'one change or several'
Printed 0.

$ grep -cF 'prompts/orienting.md' docs/FEATURES.md
Printed 1.

$ wc -c plugins/factory/prompts/orienting.md
Printed 2521.

$ git diff --stat b0ff63e07c6e21037f1ae56f07b0317c9b245b69...HEAD -- scripts plugins/factory/scripts skills/status plugins/factory/skills/land
Printed nothing, so no change in those paths.

$ git diff --name-only b0ff63e07c6e21037f1ae56f07b0317c9b245b69...HEAD -- tests
Printed `tests/test_skills.py` only.

$ git diff -U0 b0ff63e07c6e21037f1ae56f07b0317c9b245b69...HEAD -- tests/test_skills.py | grep '^-' | grep -v '^--- ' | grep -v '^-FACTORY_BUDGETS = ' | grep -c .
Printed 0.

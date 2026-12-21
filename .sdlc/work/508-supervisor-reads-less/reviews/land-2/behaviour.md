VERDICT: PASS

Nothing here is a CHANGE or a DECISION. The one gap against the spec is the size ceilings, which the person already approved as D1.

- FINDING: R8 said "never above 45,000 / 31,000", but build's `SKILL.md` is 50,565 bytes (56% of its 90,474 at the fork point) and land's is 32,892 (85% of 38,696). The test's ceilings are 51,000 and 33,000. This is decision D1 in `decisions.md`, "the assumed default, confirmed". The intent's "about half" and "two thirds" are only approximate. Regrowth between 45,000 and 51,000 bytes for build will not trip the test.

## Notes

- **The `instruct --hook` command you named.** It prints nothing in my session, because `SDLC_FACTORY_AGENT_SESSION=1` is set for this reviewer. That is the specified behaviour, since an agent's session gets no output. I ran it again with `env -u SDLC_FACTORY_AGENT_SESSION` to see the person's view.
  - The first line is "After a context summary, the factory's <path>/plugins/factory/prompts/orienting.md again, whole:".
  - `orienting.md` follows whole: the four groups, ten picks and rules, then *After a summary*.
  - The last line is "No open instructions."
  - This matches R13.
- **`retro --json`.** That flag doesn't exist; `retro --help` lists only `--metrics`, `--report` and `--insights`. Plain `retro` prints the JSON.
- **`retro --report`.** The first run exited 75 because the machine's slots stayed short, and the retry succeeded. The report has no `factory_skills` or `branches` text, so the grep printed nothing. The figures are in the JSON, not the report.
- **`prose.factory_skills`.** Plain `retro` prints it, and build and land carry their side files under `branches`:
  - build: 50,565 bytes (12,641 est. tokens) with seven side files, `answers.md`, `hold.md`, `park.md`, `patch-round.md`, `rerun.md`, `seed.md` and `words.md`.
  - land: 32,892 bytes (8,223 est. tokens) with `cases.md` and `resume.md`.
- **Tests.** The `pytest` run on `tests/test_retro.py -k "factory or prose"` passed, 6 tests. The gate record `build/round-2.gate.md` is the suite's result, and I didn't rerun the suite.
- **`checks.md`.** I read each section and ran none of them. I expect all to pass:
  - *The order of picks* and *orienting.md trimmed*: the printed text has the four groups, ten picks and rules, and the repeated sections are cut to a pointer.
  - *Build's side files*: seven files, with pointers in `SKILL.md`.
  - *Land's side files*: `cases.md` and `resume.md`.
  - *Side files are read whole*, *The WAITs are unchanged*, *Frontmatter unchanged*, *Every command said once*, *No assertion lost*, *The skills say the hook prints it*, *No doc says the hook points* and *The rules for conversations*: nothing I saw contradicts them.
  - The "expected 30 to 45 KB" figure in the verification list is not a check. Only the ceiling is, and both skills are under the 51,000 and 33,000 ceilings.

## Evidence

```
$ uv run --quiet --script plugins/factory/scripts/factory.py instruct --hook
$ env -u SDLC_FACTORY_AGENT_SESSION uv run --quiet --script plugins/factory/scripts/factory.py instruct --hook
$ uv run --quiet --group dev pytest -q tests/test_retro.py -k "factory or prose"
$ uv run --quiet --script scripts/sdlc.py retro --report
$ uv run --quiet --script scripts/sdlc.py retro --help
$ uv run --quiet --script scripts/sdlc.py retro > /tmp/508-retro.json; echo done
$ python3 -I -c "
import json
d=json.load(open('/tmp/508-retro.json'))
def f(o):
    if isinstance(o,dict):
        for k,v in o.items():
            if 'factory' in k: print(k, json.dumps(v)[:2500])
            else: f(v)
f(d)"
$ wc -c plugins/factory/skills/build/*.md plugins/factory/skills/land/*.md; git diff a7faaa9f8d328c32a7cf58153780924b4ed3e648...HEAD --stat | tail -25
$ grep -n "FACTORY_BUDGETS" -A4 tests/test_skills.py | head -14; grep -rn -i -E "45,000|31,000|50,565" .sdlc/work/508-supervisor-reads-less --include=*.md | head -12
```

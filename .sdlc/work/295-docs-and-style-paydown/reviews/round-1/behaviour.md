VERDICT: CHANGES

- CHANGE: plugins/factory/skills/build/SKILL.md:425: the `open-seed` step still gives a bare command with no `run_in_background`, though it runs the host's `commands.worktree_setup` and waits up to 15 minutes (`SETUP_TIMEOUT`, `plugins/factory/scripts/factory.py:8563`). The intent's Outcome says the build skill runs `gate` "and every other script step that can take minutes" with `run_in_background`, then reads its JSON when it exits; say so on this step too.

## Notes

**End-to-end path.** The intent names no command to run, since this change is docs, comments, test formatting and skill wording. I checked that nothing the scripts do has changed, and ran the tests closest to what was edited.

- **Code:** `scripts/sdlc.py`, `scripts/indicators.py`, `tests/test_train.py` and `tests/test_autopilot.py` have the same syntax tree as `HEAD`, docstrings aside.
- **Rewraps:** every rewrapped doc and agent file has the same words as `HEAD`. Only `docs/CONTRIBUTING.md` and the factory's build and land skills differ in words, which is intended.
- **Agent widths:** the lines over 100 columns left in `plugins/factory/agents/` are frontmatter descriptions and example or placeholder lines.
- **Tests:** `tests/test_skills.py` gave 513 passed. `tests/test_train.py` and `tests/test_autopilot.py` gave 319 passed, 1 skipped.
- **Whole suite and plugin validation:** the round's gate record, `build/round-1.gate.md`, is green.

**`checks.md`**, read and not run. I expect all five to pass:

1. **Agents' prose within 100 columns:** passes. The remaining long lines are in frontmatter or fences.
2. **The nits' named lines are rewrapped:** passes. The diff shows each named phrase now on a short line or split across two, and the old short `AGENTS.md` line is gone.
3. **Comments and sentences are there:** passes. The diff adds each one.
4. **At most three `# fmt: skip` per test file:** passes. Each file has exactly three, matching `notes.md`.
5. **Background sentences:** passes. All three phrases are in the build and land skills. This check doesn't cover `open-seed`.

**Outside my verdict.** The new sentences left over-long lines in `plugins/factory/skills/land/SKILL.md` at lines 108 and 178. This change pays down that kind of nit, so rewrap them during the rework.

D1 in `decisions.md` puts the `cases` and `accept` sentences in the land skill, which is where those commands run.

## Evidence

$ python3 -I -c '
import subprocess, glob
files = subprocess.run(["git","diff","--name-only"],capture_output=True,encoding="utf-8").stdout.split()
for f in files:
    if not f.endswith(".md"): continue
    old = subprocess.run(["git","show","HEAD:"+f],capture_output=True,encoding="utf-8").stdout.split()
    new = open(f,encoding="utf-8").read().split()
    print(f, "same words" if old==new else "words differ")
'
$ python3 -I -c '
import ast, subprocess
for f in ["scripts/sdlc.py","scripts/indicators.py","tests/test_train.py","tests/test_autopilot.py"]:
    old = subprocess.run(["git","show","HEAD:"+f],capture_output=True,encoding="utf-8").stdout
    new = open(f,encoding="utf-8").read()
    def norm(s):
        t = ast.parse(s)
        for n in ast.walk(t):
            if isinstance(n,(ast.FunctionDef,ast.AsyncFunctionDef,ast.ClassDef,ast.Module)) and n.body and isinstance(n.body[0],ast.Expr) and isinstance(n.body[0].value,ast.Constant):
                n.body[0].value.value = ""
        return ast.dump(t)
    print(f, "same code" if norm(old)==norm(new) else "code differs")
'
$ uv run --group dev pytest -q -n auto tests/test_skills.py
$ uv run --group dev pytest -q -n auto tests/test_train.py tests/test_autopilot.py
$ grep -nE '^.{101,}' plugins/factory/agents/*.md; grep -nE 'def _run_setup|worktree_setup|timeout' plugins/factory/scripts/factory.py
$ grep -nE '^(SETUP_TIMEOUT|GATE_TIMEOUT) *=' plugins/factory/scripts/factory.py
$ grep -nE 'run_in_background|scripts/factory\.py (open-seed|gate|shots|shoot|fresh|check|cases|accept)|worktree_setup' plugins/factory/skills/build/SKILL.md
$ grep -c 'fmt: skip' tests/test_train.py tests/test_autopilot.py
$ grep -nE '^.{101,}' plugins/factory/skills/land/SKILL.md

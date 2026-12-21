# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## The order of picks

R11: four groups in order, ten numbered picks by their lead words, the four rules, and no finding
as a pick; only rewriting the section back could fail it.

```sh
uv run --quiet --group dev python - <<'EOF'
import re
import sys
from pathlib import Path

text = Path("plugins/factory/prompts/orienting.md").read_text(encoding="utf-8")
part = text.split("### The order of picks", 1)[1].split("\n### ", 1)[0]
flat = " ".join(part.split())
groups = re.findall(r"^\*\*(To unblock|To finish|To start|For upkeep)\*\*$", part, re.M)
picks = re.findall(r"^(\d+)\. (.*(?:\n {3,}.*)*)", part, re.M)
leads = ["The pipeline is broken", "A running change waits on the person", "Land what is ready",
         "A step only the person can run after a landing", "A high bug",
         "The ranked instructions, highest first", "Other bugs, then keeping the lanes full",
         "Landed work not on the remote, or a release that is due",
         "A retrospective that is due", "Grooming the register"]
rules = ["never lift one into a higher rank", "A standing instruction may change a pick at any rank",
         "Before the person leaves", "in one dialog where it can",
         "Findings and version notes are said once and are never a pick"]
problems = []
if groups != ["To unblock", "To finish", "To start", "For upkeep"]:
    problems.append(f"groups: {groups}")
if [int(n) for n, _ in picks] != list(range(1, 11)):
    problems.append(f"numbers: {[n for n, _ in picks]}")
for (n, body), lead in zip(picks, leads):
    if not body.startswith(lead):
        problems.append(f"pick {n} doesn't lead with {lead!r}")
    if "a finding" in " ".join(body.split()).lower():
        problems.append(f"pick {n} names a finding")
bodies = [" ".join(body.split()) for _, body in picks] + [""] * 10
if "drafted spec or build question awaiting its yes" not in bodies[1]:
    problems.append("pick 2 lacks the drafted question")
if "outside work the person named" not in bodies[5]:
    problems.append("pick 6 lacks outside work")
if "/sdlc:idea" not in flat or "/sdlc:bug" not in flat or "only proposed" not in flat:
    problems.append("pick 10 lacks its skills")
problems += [f"rule missing: {r}" for r in rules if r not in flat]
if "order the items within every rank" not in flat:
    problems.append("rule missing: within every rank")
print("\n".join(problems))
sys.exit(1 if problems else 0)
EOF
```

## orienting.md trimmed

R12: no *Recording instructions*, *How to check* cut to a pointer and what the build skill doesn't
say, no example update and *The update* otherwise the fork point's, *Status is one input* following
the order of picks, and the note and *After a summary* saying the hook prints the file. Only a
revert could put them back.

```sh
uv run --quiet --group dev python - <<'EOF'
import subprocess
import sys

path = "plugins/factory/prompts/orienting.md"
base = subprocess.run(["git", "merge-base", "HEAD", "main"], capture_output=True,
                      encoding="utf-8", check=True).stdout.strip()
old = subprocess.run(["git", "show", f"{base}:{path}"], capture_output=True, encoding="utf-8",
                     check=True).stdout
new = open(path, encoding="utf-8").read()


def section(text, name):
    return text.split(f"### {name}\n", 1)[1].split("\n### ", 1)[0].split("\n## ", 1)[0]


def flat(text):
    return " ".join(text.split())


problems = []
if "### Recording instructions" in new:
    problems.append("Recording instructions is still there")
check = flat(section(new, "How to check"))
for words in ("`skills/build/words.md`", "*Words about the queue*",
              "follows the how-to-check words", "Nothing guards what it runs or reads"):
    if words not in check:
        problems.append(f"How to check lacks {words}")
if "drafts its how-to-check words" in check:
    problems.append("How to check still says how they are drafted")
if "One possible rendering" in new or "```markdown" in new:
    problems.append("the example update is still there")
was = section(old, "The update").split("One possible rendering, not a template:")[0]
if flat(section(new, "The update")) != flat(was):
    problems.append("The update changed beyond the example")
status = flat(section(new, "Status is one input"))
if "*The order of picks*" not in status or "ranked instructions first" in status:
    problems.append("Status is one input doesn't follow the order of picks")
note = flat(new.split("## Reading and judging", 1)[0])
after = flat(section(new, "After a summary"))
for name, text in (("the note", note), ("After a summary", after)):
    if "hook" not in text or "prints" not in text or "no `Read`" not in text:
        problems.append(f"{name} doesn't say the hook prints it")
print("\n".join(problems))
sys.exit(1 if problems else 0)
EOF
```

## Build's side files

R1: build's folder holds `SKILL.md` and exactly its seven side files, and `SKILL.md` names each in
the pointer sentence that states its condition; only moving the text back could fail it.

```sh
uv run --quiet --group dev python - <<'EOF'
import sys
from pathlib import Path

folder = Path("plugins/factory/skills/build")
names = sorted(p.name for p in folder.glob("*.md") if p.name != "SKILL.md")
want = sorted(["seed.md", "patch-round.md", "hold.md", "rerun.md", "park.md", "answers.md",
               "words.md"])
flat = " ".join((folder / "SKILL.md").read_text(encoding="utf-8").split())
pointers = [
    "**Given register ids rather than a change** (one or more `YYYY-MM-DD-N`), read `seed.md` and follow it in place of Steps 0 and 1: it says what runs before Step 2's question, and how Step 3 opens the change after its yes.",
    "**With `--model fable` among the arguments, or once `start` gives a `restart`, `upgraded`, `reask` or `fable`,** read `rerun.md`: it says how that run starts, is shown and is run, from Step 0 to Step 3.",
    "**Once `start` gives `patch`,** read `patch-round.md`: it says how the patch round is shown, asked and run.",
    "**Once `start` gives a `hold`, or a `released` that isn't null, or when the person answers `hold.answer` or `hold.plain`,** read `hold.md`: it says what the hold and its release mean, and what runs on its answer.",
    "**Once `start` gives a `parked`, `gate` prints `verdict` `BUSY`, `agent` prints `parked`, or `verdicts` names `parked` or a `stop` whose `way` is `parked`,** read `park.md`: it says how a park is waited on, cleared and reported.",
    "**When the person's answer to a `decide` question needs clarifying, or is or starts with `upgrade to Tier 2`, `move R<n> to Verification` or `add a requirement:`, when they answer once the reading holds a `decision`, or when `verdicts` names `move`, `amend`, `upgrade` or `spec`,** read `answers.md`: it says how each is recorded and what runs.",
    "**When the person gives words for a change at `stage: build` that answer no question asked, answers a finding, or says something about the queue (an instruction, its rank, name or check, or that it is done),** read `words.md`: it says how each is recorded.",
]
problems = [] if names == want else [f"side files: {names}"]
problems += [f"no pointer: {p[:60]}" for p in pointers if p not in flat]
print("\n".join(problems))
sys.exit(1 if problems else 0)
EOF
```

## Land's side files

R2: land's folder holds `SKILL.md`, `cases.md` and `resume.md` alone, and `SKILL.md` names each in
its pointer sentence; only moving the text back could fail it.

```sh
uv run --quiet --group dev python - <<'EOF'
import sys
from pathlib import Path

folder = Path("plugins/factory/skills/land")
names = sorted(p.name for p in folder.glob("*.md") if p.name != "SKILL.md")
flat = " ".join((folder / "SKILL.md").read_text(encoding="utf-8").split())
pointers = [
    "**When a change in the batch has `cases` with a `scope` or an `unread`,** read `cases.md` before the question: it says how its cases run before the question, and again before the train begins.",
    "**When Step 0's `train` says `under_way`, the loop's exit JSON has `stopped`, or a context summary has happened,** read `resume.md`: it says where the loop stops, and how a rerun resumes the train.",
]
problems = [] if names == ["cases.md", "resume.md"] else [f"side files: {names}"]
problems += [f"no pointer: {p[:60]}" for p in pointers if p not in flat]
print("\n".join(problems))
sys.exit(1 if problems else 0)
EOF
```

## Side files are read whole

R3: each of the two `SKILL.md` files says, before its first side file's name, where its side files
are, that one is `Read` whole when its condition holds, before the step it names, that it is part
of the skill, and that a file read before a context summary is read again after one.

```sh
uv run --quiet --group dev python - <<'EOF'
import sys
from pathlib import Path

problems = []
for skill, side in (("build", ["seed.md", "patch-round.md", "hold.md", "rerun.md", "park.md",
                               "answers.md", "words.md"]), ("land", ["cases.md", "resume.md"])):
    flat = " ".join(Path(f"plugins/factory/skills/{skill}/SKILL.md").read_text("utf-8").split())
    sentence = (
        "**This skill's side files.** What only some runs need lives in files beside this one, "
        f"`${{CLAUDE_PLUGIN_ROOT}}/skills/{skill}/<file>`, each named below with the condition "
        "that reads it. When a condition holds, `Read` that file whole before the step it names: "
        "what it says is part of this skill, as binding as what is written here. A file read "
        "before a context summary is read again when its condition holds after the summary."
    )
    if sentence not in flat:
        problems.append(f"{skill}: no sentence")
        continue
    first = min(flat.index(f"`{name}`") for name in side)
    if flat.index(sentence) > first:
        problems.append(f"{skill}: the sentence comes after its first pointer")
print("\n".join(problems))
sys.exit(1 if problems else 0)
EOF
```

## The WAITs are unchanged

R4: each skill's Step 2 WAIT is the fork point's once whitespace is squeezed and the listed
cross-references are rewritten to the side file the text they name moved to; only an edit of the
WAIT could fail it.

```sh
uv run --quiet --group dev python - <<'EOF'
import subprocess
import sys
from pathlib import Path

base = subprocess.run(["git", "merge-base", "HEAD", "main"], capture_output=True,
                      encoding="utf-8", check=True).stdout.strip()
PAIRS = {
    "build": [("Its answers are *The seed's answers*, above.",
               "Its answers are *The seed's answers*, in `seed.md`."),
              ("run Step 3's hold, and nothing after it but its wait.",
               "run `hold.md`'s hold, and nothing after it but its wait.")],
    "land": [],
}


def wait(text):
    return " ".join(text.split("## Step 2 — WAIT for explicit approval", 1)[1]
                    .split("\n## ", 1)[0].split())


problems = []
for skill, pairs in PAIRS.items():
    path = f"plugins/factory/skills/{skill}/SKILL.md"
    old = wait(subprocess.run(["git", "show", f"{base}:{path}"], capture_output=True,
                              encoding="utf-8", check=True).stdout)
    for was, now in pairs:
        if old.count(was) != 1:
            problems.append(f"{skill}: the fork point lacks {was!r}")
        old = old.replace(was, now)
    if wait(Path(path).read_text(encoding="utf-8")) != old:
        problems.append(f"{skill}: Step 2 changed")
print("\n".join(problems))
sys.exit(1 if problems else 0)
EOF
```

## Frontmatter unchanged

R5: both skills' frontmatter is byte for byte the fork point's; only an edit of it could fail it.

```sh
uv run --quiet --group dev python - <<'EOF'
import subprocess
import sys
from pathlib import Path

base = subprocess.run(["git", "merge-base", "HEAD", "main"], capture_output=True,
                      encoding="utf-8", check=True).stdout.strip()
problems = []
for skill in ("build", "land"):
    path = f"plugins/factory/skills/{skill}/SKILL.md"
    old = subprocess.run(["git", "show", f"{base}:{path}"], capture_output=True,
                         encoding="utf-8", check=True).stdout
    new = Path(path).read_text(encoding="utf-8")
    head = lambda text: text.split("\n---\n", 1)[0]  # noqa: E731
    if head(old) != head(new) or not new.startswith("---\n"):
        problems.append(f"{skill}: frontmatter changed")
print("\n".join(problems))
sys.exit(1 if problems else 0)
EOF
```

## Every command said once

R6: every command in a fenced `bash` block of the fork point's `SKILL.md` is in the skill's files
now as many times as it was then, byte for byte, and they hold no other (each command found as
`tests/test_skills.py`'s `_block_commands()` finds it, `sdlc.py`'s `bash_commands()`); only adding,
dropping or rewording a command could fail it. A command the fork point said twice (build's
`config` and `fresh`) is said twice still, each where its text moved.

```sh
uv run --quiet --group dev python - <<'EOF'
import importlib.util
import subprocess
import sys
from collections import Counter
from pathlib import Path

spec = importlib.util.spec_from_file_location("sdlc_checked", "scripts/sdlc.py")
sdlc = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sdlc)
base = subprocess.run(["git", "merge-base", "HEAD", "main"], capture_output=True,
                      encoding="utf-8", check=True).stdout.strip()
problems = []
for skill in ("build", "land"):
    folder = Path(f"plugins/factory/skills/{skill}")
    old = Counter(sdlc.bash_commands(subprocess.run(
        ["git", "show", f"{base}:{folder.as_posix()}/SKILL.md"], capture_output=True,
        encoding="utf-8", check=True).stdout))
    new = Counter()
    for path in folder.glob("*.md"):
        new.update(sdlc.bash_commands(path.read_text(encoding="utf-8")))
    if not old or old != new:
        problems.append(f"{skill}: lost {sorted(old - new)}, added {sorted(new - old)}")
print("\n".join(problems))
sys.exit(1 if problems else 0)
EOF
```

## No assertion lost

R9: no file under `tests/` has fewer `assert` statements than it had at the fork point; only a
removed assertion could fail it.

```sh
uv run --quiet --group dev python - <<'EOF'
import ast
import subprocess
import sys
from pathlib import Path


def asserts(text):
    return sum(isinstance(node, ast.Assert) for node in ast.walk(ast.parse(text)))


base = subprocess.run(["git", "merge-base", "HEAD", "main"], capture_output=True,
                      encoding="utf-8", check=True).stdout.strip()
listed = subprocess.run(["git", "ls-tree", "-r", "--name-only", base, "tests/"],
                        capture_output=True, encoding="utf-8", check=True).stdout.split()
problems = []
for rel in (r for r in listed if r.endswith(".py")):
    old = asserts(subprocess.run(["git", "show", f"{base}:{rel}"], capture_output=True,
                                 encoding="utf-8", check=True).stdout)
    now = asserts(Path(rel).read_text(encoding="utf-8")) if Path(rel).exists() else 0
    if now < old:
        problems.append(f"{rel}: {old} asserts at the fork point, {now} now")
print("\n".join(problems))
sys.exit(1 if problems else 0)
EOF
```

## The skills say the hook prints it

R15: build's *Keep the person oriented* and land's Step 0 each say to `Read` `orienting.md` at the
session's first build or landing and that after a summary the hook prints it, and neither says
the hook names it; only a revert of the wording could fail it.

```sh
tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF "at this session's first build; after a context summary the factory's hook prints it, so no \`Read\` is needed then." && tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md | grep -qF "\`Read\` it at this session's first landing; after a context summary the factory's hook prints it, so no \`Read\` is needed then." && ! tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF "hook names it" && ! tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md | grep -qF "hook names it"
```

## No doc says the hook points

R16: no tracked file outside the change folders still says the hook points the session back or
prints only `orienting.md`'s path, each doc R16 lists says it prints the file, and the retro docs
name `factory_skills`; only a revert of a doc could fail it.

```sh
! git grep -n -e "points the session back" -e "points a session back" -e "prints the path of \`prompts/orienting.md\`" -e "when the factory's hook names it" -e "the file's path and the open instructions" -- . ':!.sdlc/work' && tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "which prints the supervisor's \`prompts/orienting.md\` whole" && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF "it prints the file whole, then the open instructions" && tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "it prints \`prompts/orienting.md\` whole, then the open lines" && grep -qF "prints it whole, then the open instructions" docs/FEATURES.md && grep -qF "prints the factory's prompts/orienting.md whole" plugins/factory/hooks/hooks.json && tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF "\`instruct --hook\` prints whole" && tr -s '[:space:]' ' ' < plugins/factory/scripts/factory.py | grep -qF "and the file's text whole, so the session needs no \`Read\` of it" && tr -s '[:space:]' ' ' < tests/test_skills.py | grep -qF "which prints \`prompts/orienting.md\` whole, then the open instructions" && grep -qF "factory_skills" skills/retro/SKILL.md && grep -qF "prose.factory_skills" docs/REFERENCE.md
```

## The rules for conversations

R18 (added by D2): *The order of picks* states the four rules for conversations with the person,
each by its key phrase, and pick 2 names the open design conversation; only a revert of the section
could fail it.

```sh
uv run --quiet --group dev python - <<'EOF'
import re
import sys
from pathlib import Path

text = Path("plugins/factory/prompts/orienting.md").read_text(encoding="utf-8")
part = text.split("### The order of picks", 1)[1].split("\n### ", 1)[0]
flat = " ".join(part.split())
picks = dict(re.findall(r"^(\d+)\. (.*(?:\n {3,}.*)*)", part, re.M))
pick2 = " ".join(picks.get("2", "").split())
rules = [
    "The person's current conversation comes first, outside the ranks",
    "the picks order only what the supervisor proposes when nothing is asked",
    "A design conversation still open",
    "a seed, intent, spec answer or list being worked out with the person that waits on their word",
    "each update's *Next for you* names it until the supervisor judges it resolved",
    "A thread with nothing drafted is no pick",
    "offers to file it as a seed",
    "What a conversation settles is written down as soon as it is settled",
    "in the seed's draft folder (its `notes.md`)",
    "proposed for its register entry through `/sdlc:idea`",
]
problems = [f"rule missing: {r}" for r in rules if r not in flat]
if "a design conversation still open" not in pick2:
    problems.append(f"pick 2 doesn't name the open design conversation: {pick2}")
print("\n".join(problems))
sys.exit(1 if problems else 0)
EOF
```

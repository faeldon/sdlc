ACCEPT: PASS

## Attempt 1

Held: The order of picks: `uv run --quiet --group dev python - <<'EOF' import re import sys from pathlib import Path text = Path("plugins/factory/prompts/orienting.md").read_text(encoding="utf-8") part = text.split("### The order of picks", 1)[1].split("\n### ", 1)[0] flat = " ".join(part.split()) groups = re.findall(r"^\*\*(To unblock|To finish|To start|For upkeep)\*\*$", part, re.M) picks = re.findall(r"^(\d+)\. (.*(?:\n {3,}.*)*)", part, re.M) leads = ["The pipeline is broken", "A running change waits on the person", "Land what is ready", "A step only the person can run after a landing", "A high bug", "The ranked instructions, highest first", "Other bugs, then keeping the lanes full", "Landed work not on the remote, or a release that is due", "A retrospective that is due", "Grooming the register"] rules = ["never lift one into a higher rank", "A standing instruction may change a pick at any rank", "Before the person leaves", "in one dialog where it can", "Findings and version notes are said once and are never a pick"] problems = [] if groups != ["To unblock", "To finish", "To start", "For upkeep"]: problems.append(f"groups: {groups}") if [int(n) for n, _ in picks] != list(range(1, 11)): problems.append(f"numbers: {[n for n, _ in picks]}") for (n, body), lead in zip(picks, leads): if not body.startswith(lead): problems.append(f"pick {n} doesn't lead with {lead!r}") if "a finding" in " ".join(body.split()).lower(): problems.append(f"pick {n} names a finding") bodies = [" ".join(body.split()) for _, body in picks] + [""] * 10 if "drafted spec or build question awaiting its yes" not in bodies[1]: problems.append("pick 2 lacks the drafted question") if "outside work the person named" not in bodies[5]: problems.append("pick 6 lacks outside work") if "/sdlc:idea" not in flat or "/sdlc:bug" not in flat or "only proposed" not in flat: problems.append("pick 10 lacks its skills") problems += [f"rule missing: {r}" for r in rules if r not in flat] if "order the items within every rank" not in flat: problems.append("rule missing: within every rank") print("\n".join(problems)) sys.exit(1 if problems else 0) EOF` isn't read-only: `<` outside single quotes
Build: f4b6624b79bb364c
By: precheck

- held: The order of picks: `uv run --quiet --group dev python - <<'EOF' import re import sys from pathlib import Path text = Path("plugins/factory/prompts/orienting.md").read_text(encoding="utf-8") part = text.split("### The order of picks", 1)[1].split("\n### ", 1)[0] flat = " ".join(part.split()) groups = re.findall(r"^\*\*(To unblock|To finish|To start|For upkeep)\*\*$", part, re.M) picks = re.findall(r"^(\d+)\. (.*(?:\n {3,}.*)*)", part, re.M) leads = ["The pipeline is broken", "A running change waits on the person", "Land what is ready", "A step only the person can run after a landing", "A high bug", "The ranked instructions, highest first", "Other bugs, then keeping the lanes full", "Landed work not on the remote, or a release that is due", "A retrospective that is due", "Grooming the register"] rules = ["never lift one into a higher rank", "A standing instruction may change a pick at any rank", "Before the person leaves", "in one dialog where it can", "Findings and version notes are said once and are never a pick"] problems = [] if groups != ["To unblock", "To finish", "To start", "For upkeep"]: problems.append(f"groups: {groups}") if [int(n) for n, _ in picks] != list(range(1, 11)): problems.append(f"numbers: {[n for n, _ in picks]}") for (n, body), lead in zip(picks, leads): if not body.startswith(lead): problems.append(f"pick {n} doesn't lead with {lead!r}") if "a finding" in " ".join(body.split()).lower(): problems.append(f"pick {n} names a finding") bodies = [" ".join(body.split()) for _, body in picks] + [""] * 10 if "drafted spec or build question awaiting its yes" not in bodies[1]: problems.append("pick 2 lacks the drafted question") if "outside work the person named" not in bodies[5]: problems.append("pick 6 lacks outside work") if "/sdlc:idea" not in flat or "/sdlc:bug" not in flat or "only proposed" not in flat: problems.append("pick 10 lacks its skills") problems += [f"rule missing: {r}" for r in rules if r not in flat] if "order the items within every rank" not in flat: problems.append("rule missing: within every rank") print("\n".join(problems)) sys.exit(1 if problems else 0) EOF` isn't read-only: `<` outside single quotes

## Attempt 2

Verdict: PASS
Build: f4b6624b79bb364c

- The order of picks: exit 0, passed
    (no output)
- orienting.md trimmed: exit 0, passed
    (no output)
- Build's side files: exit 0, passed
    (no output)
- Land's side files: exit 0, passed
    (no output)
- Side files are read whole: exit 0, passed
    (no output)
- The WAITs are unchanged: exit 0, passed
    (no output)
- Frontmatter unchanged: exit 0, passed
    (no output)
- Every command said once: exit 0, passed
    (no output)
- No assertion lost: exit 0, passed
    (no output)
- The skills say the hook prints it: exit 0, passed
    (no output)
- No doc says the hook points: exit 0, passed
    (no output)
- The rules for conversations: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 059a1c119e021ac0

- The order of picks: exit 0, passed
    (no output)
- orienting.md trimmed: exit 0, passed
    (no output)
- Build's side files: exit 0, passed
    (no output)
- Land's side files: exit 0, passed
    (no output)
- Side files are read whole: exit 0, passed
    (no output)
- The WAITs are unchanged: exit 0, passed
    (no output)
- Frontmatter unchanged: exit 0, passed
    (no output)
- Every command said once: exit 0, passed
    (no output)
- No assertion lost: exit 0, passed
    (no output)
- The skills say the hook prints it: exit 0, passed
    (no output)
- No doc says the hook points: exit 0, passed
    (no output)
- The rules for conversations: exit 0, passed
    (no output)

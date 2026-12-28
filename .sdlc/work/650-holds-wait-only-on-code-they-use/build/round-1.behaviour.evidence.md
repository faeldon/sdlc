# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: b55d32bd-7a2d-4275-8390-5274a858d155
Task: review

### Call 1

Command:
    cd .sdlc/work/650-holds-wait-only-on-code-they-use && ls . build reviews 2>/dev/null; cat intent.md; cat spec.md 2>/dev/null | head -150; cat build/round-1.gate.md | head -30; cat checks.md decisions.md 2>/dev/null
Exit: 1
Output:
      if printf '%s' "$flat" | grep -qF 'it must land after'; then echo "$f: old wording"; exit 1; fi
      if printf '%s' "$flat" | grep -qF 'Ask too whether it waits on another open change'; then
        echo "$f: old question"; exit 1
      fi
    done
    ```

    ## The docs say the overlap rule and the record's kinds

    R9: the factory README no longer recommends the hold for the same code and names the record's
    `KINDS:` line, and the build skill drops the stale `(hold or yes)`; only a revert of the prose
    could fail it.

    ```sh
    ! tr -s '[:space:]' ' ' < plugins/factory/README.md \
      | grep -qF 'the hold, first, when an overlap is in the same code' \
      && tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF 'KINDS:' \
      && ! tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md \
      | grep -qF '(`hold` or `yes`)'
    ```

### Call 2

Command:
    git diff --stat $(git merge-base HEAD main)..HEAD | tail -15; for f in plugins/factory/agents/intent-writer.md skills/intent/SKILL.md; do flat=$(tr -s '[:space:]' ' ' < $f); for p in 'new code, interface or file' 'it must land after' 'Ask too whether it waits on another open change'; do printf '%s | %s: ' $f "$p"; printf '%s' "$flat" | grep -cF "$p"; done; done; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF 'the hold, first, when an overlap is in the same code'; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -cF 'KINDS:'; tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -cF '(`hold` or `yes`)'
    SDLC_CPUS=2 uv run --group dev pytest -q -n 2 tests/test_holding.py tests/test_modules.py -k "hold or held" 2>&1 | tail -5
Exit: 0
Output:
    plugins/factory/agents/intent-writer.md | new code, interface or file: 1
    plugins/factory/agents/intent-writer.md | it must land after: 0
    plugins/factory/agents/intent-writer.md | Ask too whether it waits on another open change: 0
    skills/intent/SKILL.md | new code, interface or file: 1
    skills/intent/SKILL.md | it must land after: 0
    skills/intent/SKILL.md | Ask too whether it waits on another open change: 0
    0
    1
    0

    ........................................................................ [ 47%]
    ........................................................................ [ 94%]
    .........                                                                [100%]
    153 passed in 17.74s

### Call 3

Command:
    git diff main...HEAD -- plugins/factory/scripts/holding.py scripts/run_records.py | head -220
Exit: 0
Stages: 0 0
Output:
    (Bash completed with no output)

### Call 4

Command:
    git status --short | head; git log --oneline -3; git diff HEAD --stat | tail -3; git diff HEAD -- plugins/factory/scripts/holding.py scripts/run_records.py | head -200
Exit: 0
Stages: 0 0
Output:
     HELD = Path("runs") / "held.md"
     HELD_RE = re.compile(r"^HELD: (.+?)\s*$")
    +# Each held id's kind (650 R5): `<id> dependency` (on `depends_on:`, or an unread path) or `<id>
    +# overlap` (a wait that didn't hold), comma-separated in `HELD:`'s order; a record from before 650
    +# has no such line.
    +KINDS_RE = re.compile(r"^KINDS: (.+?)\s*$")
    +HELD_KINDS = ("dependency", "overlap")
     # An approving hold (303): what its yes approves, until `hold --release` spends it.
     APPROVES_RE = re.compile(r"^APPROVES: (build|spec)\s*$")
     RELEASED_RE = re.compile(r"^RELEASED: (\S+)\s*$")
    @@ -508,6 +513,28 @@ def held_since(folder: Path) -> str | None:
         return next((m.group(1) for m in map(SINCE_RE.match, lines) if m), None)


    +def held_kinds(folder: Path) -> dict[str, str | None] | None:
    +    """Each id `held()` reads, mapped to its `KINDS:` word, `dependency` or `overlap` (650 R6), or
    +    None where the line names it with no such word or not at all; None without a readable record,
    +    a `HELD:` line or a `KINDS:` line, as a record from before 650 reads. Never raises."""
    +    ids = held(folder)
    +    if ids is None:


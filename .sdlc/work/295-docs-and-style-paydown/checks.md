# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits, and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The factory agents' prose stays within 100 columns

Only a rewrap undone, or a long line added, could fail it; the placeholder line in the builder's
`checks.md` example, inside a nested fence, is the one exception.

```sh
python3 -I -c '
import glob, re, sys
bad = []
for f in sorted(glob.glob("plugins/factory/agents/*.md")):
    lines = open(f, encoding="utf-8").read().split("\n")
    fence, front = None, lines[0] == "---"
    for i, l in enumerate(lines[1:] if front else lines, 2 if front else 1):
        if front:
            front = l != "---"
            continue
        m = re.match(r"\s*(`{3,}|~{3,})", l)
        if m:
            if fence is None:
                fence = m.group(1)
            elif l.strip() == fence:
                fence = None
            continue
        if fence is None and len(l) > 100:
            bad.append(f"{f}:{i}")
sys.exit("\n".join(bad) or 0)
'
```

## The nits' named lines are rewrapped

Each nit named a line past its file's wrap; only putting the long line back could fail it.

```sh
! awk 'length > 100' docs/REFERENCE.md | grep -qF 'Each line'"'"'s command is' && \
! awk 'length > 100' docs/REFERENCE.md | grep -qF 'The factory then parks the change' && \
! awk 'length > 100' docs/REFERENCE.md | grep -qF 'A greyed block' && \
! awk 'length > 100' docs/REFERENCE.md | grep -qF '**Building** (code being written' && \
! awk 'length > 100' plugins/factory/README.md | grep -qF 'one `land-check` excludes' && \
! awk 'length > 100' skills/intent/batch.md | grep -qF 'origin:' && \
! grep -qx 'same change. `git.attribution` has no default on' AGENTS.md
```

## The comments and sentences the nits asked for are there

Only removing a comment or sentence could fail it.

```sh
grep -qF 'only the restart is missing' scripts/sdlc.py && \
grep -qF 'kept apart from `_claimed_by` on purpose' scripts/sdlc.py && \
grep -qF 'Whether `text` names `path`'"'"'s file as a test loads one by path.' scripts/indicators.py && \
tr -s '[:space:]' ' ' < docs/CONTRIBUTING.md | grep -qF 'The pin is a guard, not only a convenience'
```

## The test files keep only the `# fmt: skip` pragmas notes.md names

Only adding pragmas back could fail it; the three kept in each file are named in `notes.md`.

```sh
test "$(grep -c 'fmt: skip' tests/test_train.py)" -le 3 && \
test "$(grep -c 'fmt: skip' tests/test_autopilot.py)" -le 3
```

## The gate, open-seed, cases and accept steps say to run in the background

Only removing the sentence could fail it.

```sh
tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF 'can take minutes, so run it with `run_in_background` and read its JSON when it exits, before carrying on' && \
tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -qF 'so run it with `run_in_background`, as every `agent` call runs, and read its JSON when it exits' && \
tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md | grep -qF 'A run takes minutes, so run it with the Bash tool'"'"'s `run_in_background`' && \
tr -s '[:space:]' ' ' < plugins/factory/skills/land/SKILL.md | grep -qF 'Each can take minutes: run it with the Bash tool'"'"'s `run_in_background`'
```

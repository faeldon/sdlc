# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
> it commits. A factory landing runs the ones its build's `precheck` already passed only as
> stacked in its train, and the rest through `factory.py accept` before the commit and again as
> stacked. A check passes when its one `sh` block exits 0 and leaves the working tree as it found
> it. `sdlc.py` reads each section's name and that block, nothing else.

## R13: the build skill's seed steps write, show and correct the design notes

Only an edit taking the sentences out of the skill's S2, S4 and *The seed's answers* could fail it.

```sh
f=plugins/factory/skills/build/SKILL.md
t=$(tr -s '[:space:]' ' ' < "$f")
printf '%s' "$t" | grep -qF 'When the seed was designed in discussion with the person beyond what its register entry says, also `Write` `<folder>/notes.md`, before S3 and S4, in prose' &&
printf '%s' "$t" | grep -qF 'the decisions and why, the options turned down and why, examples (a rendered output, a sample), and the person'"'"'s words where they matter' &&
printf '%s' "$t" | grep -qF 'A seed with nothing discussed has none.' &&
printf '%s' "$t" | grep -qF 'with `start`'"'"'s `notes.exists`, the design notes shown whole, beside the draft intent, named as the supervisor'"'"'s reading of the talk and not the person'"'"'s words' &&
printf '%s' "$t" | grep -qF '`edit the intent` may correct the notes too' &&
printf '%s' "$t" | grep -qF '; the design notes were corrected: <what changed>`' &&
printf '%s' "$t" | grep -qF '`intent.md`, `<folder>/notes.md` and `<folder>/decisions.md` are the only files this session writes before the yes'
```

## R14: the build and spec skills write the notes for an open change, and show them

Only an edit taking the paragraph out of either skill's Step 1 could fail it.

```sh
for f in plugins/factory/skills/build/SKILL.md plugins/factory/skills/spec/SKILL.md; do
  t=$(tr -s '[:space:]' ' ' < "$f")
  printf '%s' "$t" | grep -qF 'When the change was designed in discussion with the person beyond what its intent says, `Write` the notes to `start`'"'"'s `notes.path`' || exit 1
  printf '%s' "$t" | grep -qF 'after `fresh` and before the spec-writer starts' || exit 1
  printf '%s' "$t" | grep -qF 'Show them in the same turn' || exit 1
  printf '%s' "$t" | grep -qF 'They are kept, ignored, in the change'"'"'s worktree for its later spec runs' || exit 1
  printf '%s' "$t" | grep -qF 'a named write before this skill'"'"'s WAIT, by a named exception to confirm-before-writing, as the `decisions.md` revise line is' || exit 1
  printf '%s' "$t" | grep -qF 'when it is set, show the notes'"'"' path and line count beside the draft at the WAIT' || exit 1
done
```

## R15: the spec-writer reads the notes and accounts for each decision, with no Write

Only an edit of the agent's brief or its `tools:` line could fail it.

```sh
f=plugins/factory/agents/spec-writer.md
t=$(tr -s '[:space:]' ' ' < "$f")
grep -qx 'tools: Read, Grep, Glob' "$f" &&
printf '%s' "$t" | grep -qF 'When the prompt points to design notes, read them next, as they stand now' &&
printf '%s' "$t" | grep -qF '**Design notes.** Account for each decision in the notes: it becomes a requirement, goes under **Alternatives rejected**, or is named in your questions as not taken, with why' &&
printf '%s' "$t" | grep -qF 'Where the notes and the intent disagree, the intent wins' &&
printf '%s' "$t" | grep -qF 'Never copy into the spec a path outside the repo, another repo'"'"'s name or a pasted document' &&
printf '%s' "$t" | grep -qF 'name in your questions as unread'
```

## R16: the README, AGENTS.md and the four functions' docstrings name the notes

Only an edit taking the lines out of the docs or the docstrings could fail it.

```sh
tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -qF "notes.md the supervisor's design notes of the discussion, when there was one, read by the spec-writer; open-seed moves them to the worktree's ignored .sdlc/reports/notes.md, never committed" &&
tr -s '[:space:]' ' ' < AGENTS.md | grep -qF "the supervisor's design notes of the discussion it was designed in (\`notes.md\`, never committed" &&
python3 - <<'EOF'
import ast, sys
tree = ast.parse(open("plugins/factory/scripts/factory.py", encoding="utf-8").read())
docs = {n.name: ast.get_docstring(n) or "" for n in tree.body if isinstance(n, ast.FunctionDef)}
wanted = ("cmd_seed_start", "cmd_start", "_shown_refusals", "cmd_open_seed")
sys.exit(0 if all("notes" in docs[name] for name in wanted) else 1)
EOF
```

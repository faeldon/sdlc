# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 18cbcff0-10ef-4627-b010-29486e7d08a2
Task: train-resolve

### Call 1

Command:
    git diff --name-only --diff-filter=U; grep -n '<<<<<<<\|=======\|>>>>>>>' .sdlc/setup.json; git show 95ab421e8ae82b4a68c23304b3f4274a5ed8ee78 --stat | head -20
Exit: 0
Output:
    commit 95ab421e8ae82b4a68c23304b3f4274a5ed8ee78
    Author: James Faeldon <111378+altcoder@users.noreply.github.com>
    Date:   Sat Dec 26 12:00:54 2026 +0800

        Say close retires a seed, and name the bisect attempt in the gate clause

        Two texts say something the code stopped doing. See .sdlc/work/586-register-and-gate-wording/.

        How to recover:
        - templates/inbox.md: fix forward: `git revert` the change's commit, which restores the old note in the template. A host's copy of the register is never rewritten from the template, so the revert only changes new registers. Hosts that a

        Shown at landing:
        - The docs reviewer didn't read the other reviewer prompts, the arbiter, `skills/idea/SKILL.md` or `.sdlc/setup.json`. The code reviewer's and builder's reports cover them, and `checks.md` checks that the clause is in every prompt. — Th
        - The docs nit on `docs/REFERENCE.md:1199` says the sentence is long and could be split. It was weighed low value and left as it is. — It is wording only and is not filed.

        Refs #586
        Sdlc-Landed: by=person

     .sdlc/setup.json                                   |   4 +-
     .../build/land-accept.md                           |  19 +

### Call 2

Command:
    git show 95ab421e8ae82b4a68c23304b3f4274a5ed8ee78 -- .sdlc/setup.json
Exit: 0
Output:
    --- a/.sdlc/setup.json
    +++ b/.sdlc/setup.json
    @@ -67,7 +67,7 @@
         "process": {
           "path": ".sdlc/SDLC.md",
           "layout": "answers",
    -      "guide": "sha256:ce4d71956a8da292"
    +      "guide": "sha256:11baa14d884501d5"
         },
         "review": {
           "path": ".sdlc/REVIEW.md",
    @@ -92,7 +92,7 @@
         "checks.md": "sha256:4462fa717054c6c2",
         "direction.md": "sha256:f43c89be7895fdec",
         "findings.md": "sha256:3184b40a834fcc2f",
    -    "inbox.md": "sha256:77c328fccf86dfd3",
    +    "inbox.md": "sha256:78e2543777b42790",
         "intent.md": "sha256:1bd32d8e78bddd67",
         "issue.md": "sha256:8244f74828b145b1",
         "notes.md": "sha256:b7a4be5bca95078c",

### Call 3

Command:
    git show 95ab421e8ae82b4a68c23304b3f4274a5ed8ee78 --stat | grep -i guide; git log --oneline -3 -- guide/process.md; uv run --quiet --script scripts/sdlc.py drift 2>&1 | head -20
Exit: 0
Output:
    {
      "base": "none",
      "version": {
        "manifest": null,
        "plugin": "2.2.0"
      },
      "breaking": [],
      "refresh": [],
      "report": [
        {
          "what": "manifest",
          "where": ".sdlc/setup.json",
          "class": "unreadable",
          "detail": ".sdlc/setup.json won't parse: Expecting property name enclosed in double quotes: line 70 column 1 (char 1624)"
        },
        {
          "what": "doc",
          "where": ".sdlc/PRODUCT.md",
          "class": "differs",
          "unit": "#",

### Call 4

Command:
    uv run --quiet --script scripts/sdlc.py drift 2>&1 | grep -n -B3 -A8 'process\|guide' | head -60; grep -n "guide" scripts/sdlc.py | grep -i "sha\|hash" | head
Exit: 0
Output:
    20-      "path": ".sdlc/SDLC.md",
    21-      "layout": "answers",
    22:      "guide": "<path-to-clone>/.claude/worktrees/586-register-and-gate-wording/guide/process.md"
    23-    },
    24-    "review": {
    25-      "path": ".sdlc/REVIEW.md",
    26-      "layout": "answers",
    27:      "guide": "<path-to-clone>/.claude/worktrees/586-register-and-gate-wording/guide/review.md"
    28-    },
    29-    "product": {
    30-      "path": ".sdlc/PRODUCT.md",
    31-      "default": "PRODUCT.md",
    32-      "classes": {
    33-        "edited": [
    34-          "#",
    35-          "## Users",
    14672:    `layout: answers` and a hash of the whole guide, so drift can say when the guide changed,
    14673:    and no block hashes, since nothing of the guide's is in it."""
    14691:            docs[key] = {"path": rel, "layout": "answers", "guide": unit_hash(text)}
    14976:    if recorded and recorded.get("guide") not in (None, unit_hash(text)):

### Call 5

Command:
    uv run --quiet --script - <<'EOF' 2>&1 | tail -3
    # /// script
    # dependencies = ["python-frontmatter","pyyaml"]
    # ///
    import importlib.util,pathlib
    s=importlib.util.spec_from_file_location("sdlc","scripts/sdlc.py");m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
    print(m.unit_hash(pathlib.Path("guide/process.md").read_text(encoding="utf-8")))
    EOF
Exit: 0
Output:
    sha256:ff32fb8356905236

### Call 6

Command:
    uv run --quiet --script scripts/sdlc.py drift 2>&1 | grep -c 'guide-changed'; python3 -c "import json;json.load(open('.sdlc/setup.json'))" && echo ok; ! grep -n '<<<<<<<\|>>>>>>>' .sdlc/setup.json
Exit: 0
Output:
    0
    ok


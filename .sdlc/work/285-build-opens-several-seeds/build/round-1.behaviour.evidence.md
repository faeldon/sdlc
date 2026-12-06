# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 1b6e91fc-e44f-4def-b10b-5769fc8df92c
Task: review

### Call 1

Command:
    cd .sdlc/work/285-build-opens-several-seeds && ls . build reviews 2>/dev/null; cat intent.md; cat decisions.md 2>/dev/null | head -50; cat build/round-1.gate.md | head -30
Exit: 0
Output:
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent
          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
          ❯ agents: sdlc:docs
          ❯ agents: sdlc:insight

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/285-build-opens-several-seeds && sed -n 1,200p .sdlc/work/285-build-opens-several-seeds/spec.md | head -150; ls tests | grep -i seed; git status --short | head -20
Exit: 0
Output:
    - `seed B A` while folder `A` holds `[A]`: refused, since A is named elsewhere.
    - Another change takes B between `start` and the yes: `open-seed` refuses at step 2, and the folder stays for a `--discard`.
    - A stop between `new` and setup: the rerun runs setup, because `setup` was never written.
    - A stop during setup: the rerun skips it and says so.
    - A group of nits alone: `idea:` stays empty, the Approach or spec carries the ids, and ship retires them by that line, as for any change.

    **Boundaries.**
    - *Always:* nothing exists before the yes but the lead's seed folder, and `worktree_setup` runs only in `open-seed`, once.
    - *Ask first:* any widening of what a seed's yes runs beyond the command its question names.
    - *Never:* run setup from `seed`, `start`, the spec-writer, an agent or autopilot; edit the register; accept a `;` batch; or open part of a group.
    test_factory_seed.py
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/sdlc.py
     M tests/test_factory_seed.py
     M tests/test_nits.py
    ?? .sdlc/work/285-build-opens-several-seeds/

### Call 3

Command:
    uv run --group dev pytest tests/test_factory_seed.py tests/test_nits.py -q -n auto 2>&1 | tail -8
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ................................................................         [100%]
    64 passed in 21.92s

### Call 4

Command:
    ls .sdlc/work/285-build-opens-several-seeds/checks.md 2>&1; uv run --quiet --script plugins/factory/scripts/factory.py seed 'a;b' 2>&1 | head -5; echo "exit $?"
Exit: 0
Output:
    ls: .sdlc/work/285-build-opens-several-seeds/checks.md: No such file or directory
    Traceback (most recent call last):
      File "<path-to-clone>/.claude/worktrees/285-build-opens-several-seeds/plugins/factory/scripts/factory.py", line 9918, in <module>
        sys.exit(main())
                 ^^^^^^
      File "<path-to-clone>/.claude/worktrees/285-build-opens-several-seeds/plugins/factory/scripts/factory.py", line 9910, in main
    exit 0

### Call 5

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py seed 'a;b' 2>&1 | tail -8; git status --short | head
Exit: 0
Output:
               ^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "<path-to-clone>/.claude/worktrees/285-build-opens-several-seeds/plugins/factory/scripts/factory.py", line 604, in change_root
        if names_change(current_branch(root), ident):
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
      File "<path-to-clone>/.claude/worktrees/285-build-opens-several-seeds/plugins/factory/scripts/factory.py", line 581, in names_change
        if ident.isdigit():
           ^^^^^^^^^^^^^
    AttributeError: 'list' object has no attribute 'isdigit'
     M AGENTS.md
     M docs/REFERENCE.md
     M plugins/factory/README.md
     M plugins/factory/scripts/factory.py
     M plugins/factory/skills/build/SKILL.md
     M scripts/sdlc.py
     M tests/test_factory_seed.py
     M tests/test_nits.py
    ?? .sdlc/work/285-build-opens-several-seeds/

### Call 6

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py seed 'a;b' 2>&1 | grep -n "line" | head; sed -n 9885,9915p plugins/factory/scripts/factory.py; grep -n "def cmd_seed\b" -B6 plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    def main() -> int:
        _utf8_streams()
        take_markers()
        ap = _parser("The sdlc-factory layer's mechanism.", True)
        args = ap.parse_args()
        root = repo_root()
        if getattr(args, "id", None):
            root = change_root(root, args.id)
        try:
            return COMMANDS[args.cmd].run(root, args)
        except UsageError as e:
            ap.error(str(e))

    8660-                f"{', '.join(shared)} already in seed {folder.name}'s folder: build it there, or "
    8661-                f"run seed {folder.name} --discard first"
    8662-            )  # fmt: skip
    8663-    return found
    8664-
    8665-
    8666:def cmd_seed(root: Path, ids: list[str] | str, discard: bool = False) -> int:

### Call 7

Command:
    grep -n '"seed"' plugins/factory/scripts/factory.py | head; git diff plugins/factory/scripts/factory.py | grep -n "nargs" ; sed -n 590,615p plugins/factory/scripts/factory.py
Exit: 0
Output:
                found.append((path, line[len("branch refs/heads/") :]))
        return found


    def change_root(root: Path, ident: str) -> Path:
        """The checkout a command about change `ident` works in: this one when it is on the change's
        branch, else the change's own worktree, so the supervisor, a session in the main checkout,
        runs every step there. Unchanged when the change has no worktree: `find_change` refuses it."""
        if names_change(current_branch(root), ident):
            return root
        trees = [p for p in _all_checkouts(root) if names_change(current_branch(p), ident)]
        return trees[0] if trees else root


    def current_branch(root: Path) -> str:
        """The branch `root` has out, or, mid-rebase, the one being rebased, which git keeps in
        `rebase-merge/head-name` while HEAD is detached: a landing's conflict is still its change's."""
        branch = _git(root, "branch", "--show-current") or ""
        if branch:
            return branch

### Call 8

Command:
    uv run --quiet --script plugins/factory/scripts/factory.py seed 2026-12-05-7 2>&1 | tail -3; echo "exit $?"; git status --short | grep -v '^ M'
Exit: 0
Output:
        if ident.isdigit():
           ^^^^^^^^^^^^^
    AttributeError: 'list' object has no attribute 'isdigit'
    exit 0
    ?? .sdlc/work/285-build-opens-several-seeds/


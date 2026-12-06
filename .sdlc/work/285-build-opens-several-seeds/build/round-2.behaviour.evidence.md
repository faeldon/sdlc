# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: ac820e3f-c15c-4793-af20-7165216ad2f3
Task: review

### Call 1

Command:
    cat .sdlc/work/285-build-opens-several-seeds/build/round-2.gate.md | head -20; sed -n 1,200p .sdlc/work/285-build-opens-several-seeds/spec.md | head -120; grep -n "change_root" plugins/factory/scripts/factory.py | head -20
Exit: 0
Output:
    **One group, one folder, named by its lead.** `seed`, `agent --task spec`, `start`, `open-seed` and `seed --discard` already take one id (`arg("id")`). The group therefore lives in the lead's folder, and every command after `seed` takes the

    **`cmd_seed()`** takes `ids: list[str]`:
    1. Dedupe, keeping order.
    2. Refuse any argument holding `;` (the existing wording, with `/sdlc:intent` named), then any id that fails `ENTRY_ID_RE`.
    3. Run `_location_refusals()` and read `config` as today. The `worktree_setup` refusal goes, and the command is returned as `worktree_setup`.
    4. Sort the ids by kind using the register (`ENTRY_TAG_RE`). Ideas and bugs are checked against `_seed_items()` as today. Nits are checked against a new `_seed_nits(main)`, which runs `sdlc.py nits` through `_sdlc()` (R3) and accepts a nit
    5. Scan every other folder under `SEEDS` for an `entry.md` naming any of the ids. A hit refuses and names that folder's lead and its `--discard`. The lead's own folder is fine only when its ids equal the group (a rerun of the same `seed`).
    6. With no refusals, write `entry.md` and return the R1 fields.

    **Why `taken_by` in core.** A nit is claimed in two ways. `idea:` and `fixes:` claims are already `building` (`_open_claims()`). A `Nits taken in:` line or a held `Retire` line is `_nit_claims()`, which `nits` doesn't report today. The fact

    **`cmd_seed_start()`** reads `ids` from `seed_entries()` and refuses when `entry.md` is missing. R7's check reads the nits among those ids, the same way `named_nits()` does: `taken_lines(_section(text, heading))` over the draft `intent.md`'
    - `Open <ids, via _listed()> as Tier …`
    - `, set up by running `<setup>` from the main checkout` after `branch off <base>` when `setup` is set
    80:(`change_root()`).
    600:def change_root(root: Path, ident: str) -> Path:
    974:    change's own worktree (`change_root()` finds it from the main checkout), so its agents do."""
    9912:        root = change_root(root, ident)

### Call 2

Command:
    sed -n 9890,9930p plugins/factory/scripts/factory.py; sed -n 595,625p plugins/factory/scripts/factory.py; grep -n "def test.*cli\|main(\[" tests/test_factory_seed.py | head
Exit: 0
Output:
        return trees[0] if trees else root


    def current_branch(root: Path) -> str:
        """The branch `root` has out, or, mid-rebase, the one being rebased, which git keeps in
        `rebase-merge/head-name` while HEAD is detached: a landing's conflict is still its change's."""
        branch = _git(root, "branch", "--show-current") or ""
        if branch:
            return branch
        for name in ("rebase-merge", "rebase-apply"):
            where = _git(root, "rev-parse", "--git-path", f"{name}/head-name")
            path = Path(where) if where else None
            if path is not None and not path.is_absolute():
                path = root / path
            if path is not None and path.is_file():
                return path.read_text(encoding="utf-8").strip().removeprefix("refs/heads/")
        return ""


    324:def test_seed_runs_through_the_cli_for_one_id_or_several(tmp_path) -> None:

### Call 3

Command:
    uv run --group dev pytest tests/test_factory_seed.py::test_seed_runs_through_the_cli_for_one_id_or_several -q 2>&1 | tail -5; grep -n "worktree_setup" plugins/factory/README.md | sed -n 1,20p; grep -n "taken_by" docs/REFERENCE.md | head
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 1.47s
    36:the intent (its tier, `serves:` and `origin:`), the spec, the repo's `commands.worktree_setup`
    835:`[commands] worktree_setup` once after build's yes, the question naming it, and never under autopilot,
    656:name or null. `nits` also gives each a `taken_by` key, the open change that takes it on a

### Call 4

Command:
    sed -n 1,200p .sdlc/work/285-build-opens-several-seeds/checks.md | grep -n "^## \|^\$\|^ *uv\|pytest" | head -20
Exit: 0
Output:
    sed: .sdlc/work/285-build-opens-several-seeds/checks.md: No such file or directory


# Evidence: build/round-2.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 6bfa5eea-d6d6-4945-86b8-c888ff775827
Task: rework

### Call 1

Command:
    python3 - <<'EOF'
    p='tests/test_surface.py'
    s=open(p).read()
    a='''    top = s["top"]
    '''
    b='''    top = s["top"]
        def early():
            return 1
        s["after_def"]
    '''
    assert s.count(a)==1; s=s.replace(a,b)
    a='''EVERY_RUN = {"top", '''
    b='''EVERY_RUN = {"top", "after_def", '''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_surface.py::test_the_scan_tells_every_run_reads_from_branch_reads
Exit: 0
Output:
    Traceback (most recent call last):
      File "<stdin>", line 13, in <module>
    AssertionError
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed in 0.02s

### Call 2

Command:
    grep -n "after_def\|^EVERY_RUN" -A2 tests/test_surface.py | head
Exit: 0
Output:
    300:EVERY_RUN = {
    301-    "top",
    302-    "with_item",

### Call 3

Command:
    python3 - <<'EOF'
    p='tests/test_surface.py'
    s=open(p).read()
    for a,b in [('''    top = s["top"]
    ''','''    top = s["top"]
        def early():
            return 1
        s["after_def"]
    '''),('''EVERY_RUN = {
        "top",
    ''','''EVERY_RUN = {
        "top",
        "after_def",
    ''')]:
        assert s.count(a)==1,a; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev pytest -q tests/test_surface.py::test_the_scan_tells_every_run_reads_from_branch_reads 2>&1 | grep -E "^E  |passed|failed" | head -3
Exit: 0
Output:
    E       AssertionError: {'s.with_item': ('branch', 'every run'), 's.for_iter': ('branch', 'every run'), 's.match_subject': ('branch', 'every run'), 's.try_body': ('branch', 'every run'), ...}
    E       assert not {'s.with_item': ('branch', 'every run'), 's.for_iter': ('branch', 'every run'), 's.match_subject': ('branch', 'every run'), 's.try_body': ('branch', 'every run'), ...}
    1 failed in 0.14s

### Call 4

Command:
    uv run --group dev pytest -q tests/test_surface.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................                                                 [100%]
    24 passed in 54.12s

### Call 5

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    a='''none, and `hand` for a spec written with `/sdlc:spec`, which gets `requirements` and `model` alone,
    but for `drift`, `drift_reqs` and `drift_ids` when its intent has a `spec_hash:` line: `/sdlc:spec`'''
    b='''none, and `hand` for a spec written with `/sdlc:spec`. One the factory never built (no
    `decision.md`) gets `requirements` and `model` alone, but for `drift`, `drift_reqs` and `drift_ids`
    when its intent has a `spec_hash:` line; one the factory built gets the run's own fields and no
    drift. `/sdlc:spec`'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    p='scripts/metrics.py'
    s=open(p).read()
    a='''`hand` for a spec written by hand, which has `requirements` and `model` alone, but for drift when
    its intent's `spec_hash:` names the blob `sdlc.py mark-spec` recorded at its yes), drift is the'''
    b='''`hand` for a spec written by hand: one the factory never built, with no `decision.md`, has
    `requirements` and `model` alone, but for drift when its intent's `spec_hash:` names the blob
    `sdlc.py mark-spec` recorded at its yes; one the factory built has the run's own fields and no
    drift), drift is the'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    sed -n 1925,1940p docs/REFERENCE.md
Exit: 0
Output:
    drift_reqs=<n> drift_ids=R<a>,R<b> untestable=<n> escalations=<n> escalations_cited=<n>
    restarts=<n> restarts_cited=<n>`, read from the change's branch alone, so a change measured from
    history gets it too. `requirements` counts the `R<n>.` items of `spec.md`'s `## Requirements`
    (its top-level `<n>.` items when it has none). `model` is the spec-writer's, from its
    `runs/costs.jsonl` rows (`,`-joined when it ran on several), `unknown` for a run that recorded
    none, and `hand` for a spec written with `/sdlc:spec`. One the factory never built (no
    `decision.md`) gets `requirements` and `model` alone, but for `drift`, `drift_reqs` and `drift_ids`
    when its intent has a `spec_hash:` line; one the factory built gets the run's own fields and no
    drift. `/sdlc:spec`
    runs `sdlc.py mark-spec <NNN>` from the change's worktree after its yes, which writes `spec.md`
    into git's object store (`git hash-object -w`) and its blob id onto that line, replacing an earlier
    one, and refuses, writing nothing, on the base branch, for another change, a change that isn't
    Tier 2, one shipped or dropped, and a missing or unfilled `spec.md`. Close drifts the landed spec
    against that blob (0 when it is the same blob); a blob `git gc` has since pruned leaves the drift
    fields out.
    `revisions` is the person's `(person, revise)` lines before the draft's yes. `drift` is the lines

### Call 6

Command:
    python3 - <<'EOF'
    p='docs/REFERENCE.md'
    s=open(p).read()
    a='''drift. `/sdlc:spec`
    runs `sdlc.py mark-spec <NNN>` from the change's worktree after its yes, which writes `spec.md`
    into git's object store'''
    b='''drift. `/sdlc:spec` runs `sdlc.py mark-spec <NNN>` from the change's worktree after its yes,
    which writes `spec.md` into git's object store'''
    assert s.count(a)==1; s=s.replace(a,b)
    open(p,'w',newline='\n').write(s)
    EOF
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    148 files already formatted

### Call 7

Command:
    uv run --group dev pytest -q -n 4 tests/test_surface.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 52%]
    .................................................................        [100%]
    137 passed in 16.44s

## Run 2

Session: 6bfa5eea-d6d6-4945-86b8-c888ff775827
Task: mend

### Call 1

Command:
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    148 files already formatted


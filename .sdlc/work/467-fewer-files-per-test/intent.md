---
id: 467
slug: fewer-files-per-test
tier: 1
impact: none
stage: shipped
created: 2026-12-19
opened: 2026-12-19T12:06Z
updated: 2026-12-19
shipped: 2026-12-19
idea: 2026-12-19-26
depends_on:
serves: none
origin: self
---

# 467 — Each test writes fewer files: an empty git template for every repo the suite makes, and a shared template repo only where it pays

## Problem

**One full run of this repo's suite writes about 350,000 files, and much of it is the same git
scaffolding written again for every test (2026-12-19-26).** About 70 test files build a scratch
repo from nothing in a `repo` fixture of their own: `_git(root, "init", "-q", "-b", "main")`
appears 73 times in `tests/`, beside bare remotes and other inits, each followed by a first
commit. Every `git init` copies git's default template into `.git/`: 18 files, 16 of them sample
hooks, `description` and `info/exclude`, which no test reads. With an empty template the same init
writes 2. That is most of the per-test file churn, before any test's own content, and it is
written and deleted again by every gate, in several worktrees at once.

That churn is what stalled the machine on 2026-12-19: macOS's `fseventsd` logs every file event
on the volume and had grown to 8 GB, the kernel held memory pressure at level 2, and the factory's
sessions waited it out and replied UNRUN. On Linux a tmpfs `/tmp` holds the files in RAM, and on
Windows Defender scans each one as it is created. 2026-12-19-25 (466) lets a machine move the
churn to a scratch volume; this change makes less of it everywhere.

The seed proposed a template repo built once per xdist worker and copied into each test. That
means editing every fixture that builds a repo, about 70 files, each with its own content, while
465, 466 and the change for 2026-12-19-27 are building and editing tests too.

## Outcome

- Every git repo the suite creates, in its own process or in a script a test runs, is made from an
  empty git template, set once for the whole session in `tests/conftest.py` (`GIT_TEMPLATE_DIR`
  pointing at an empty folder), so no fixture changes for it.
- A test that writes a hook into `.git/hooks/` still works: the folder is made where one is needed,
  or the hook goes through `core.hooksPath`, as `tests/test_train.py` already does.
- The change records its measure, before and after, in its build report: the files a full run
  creates under its temp folder and the suite's wall time, on this machine, with the same worker
  count.
- A shared template repo copied per test is added only for fixtures whose first commit is the same
  and only if the measure after the empty template shows it still pays; any fixture edit beyond
  `tests/conftest.py` is the person's call, raised as a decision with the figures, never made
  unasked.
- No test's behaviour changes: the gate is green with the same tests collected, and the variable
  never reaches a real gate (it is set only by the suite's own `conftest.py`).

## Adds or removes

Removes files no test reads, by one session-wide setting. Nothing underneath does it instead:
git's template is copied unless told otherwise, and `--template=` on each call would mean editing
every fixture. It adds no fixture of its own unless the measure says so and the person agrees.

## Affected

- **Area:** this repo's test suite only. Nothing a host runs.
- **Files & components:** `tests/conftest.py`; a test that `GIT_TEMPLATE_DIR` is set and each init
  makes no sample hooks; any test that writes into `.git/hooks/` directly (`tests/test_train.py`
  near its `commit-msg` hook); `docs/CONTRIBUTING.md`'s *The gate*, a sentence on why.
- **Downstream:** every gate in this repo, the factory's and CI's.
- **Contracts:** tests stay independent and order-free under xdist; the scripts run on Windows,
  where CI runs the `portable` tests, so the empty template must work there; `child_env()` and
  `host_env()` pass the environment through to children, so scripts a test starts see it too;
  `tests/test_adoption.py` drops `VIRTUAL_ENV` and runs a bare scratch repo, and must keep proving
  what it proves.

## Constraints

- No change to `scripts/`, `plugins/` or any skill: the setting lives in the suite alone.
- No fixture edits beyond `tests/conftest.py` without the person's yes on a decision.
- Measure on the same machine, worker count and commit, before and after.

## Approach

In `tests/conftest.py`, a session-scoped autouse fixture makes an empty folder under the session's
temp root and sets `GIT_TEMPLATE_DIR` to it for the whole run (`os.environ`, so subprocesses
inherit it), restoring the old value at the end. Add a test that a repo the suite inits holds no
`hooks/*.sample` and no `description`. Find each test that writes into `.git/hooks/` and make the
folder first, or use `core.hooksPath`. Measure before and after: count the files a full run leaves
under a fixed `--basetemp` with `--basetemp-retention` kept, and time `./check.sh`'s pytest step,
both on the same base. If the measure after still shows repo creation dominating, raise a
decision offering the shared template repo for the fixtures that share their first commit, with
the figures and the number of files it would touch.

## Open questions

- Does any test, or any script under test, rely on a sample hook or `info/exclude` existing in a
  fresh repo?
- How is the file count best measured: a fixed `--basetemp` counted after the run, or a hook
  counting `tmp_path` sizes per test?

---
id: 620
slug: factory-git-stderr-and-spike-hint
tier: 1
impact: patch
stage: shipped
created: 2026-12-27
opened: 2026-12-27T01:38Z
updated: 2026-12-27
shipped: 2026-12-27
idea:
depends_on:
serves: [O3]
origin: self
---

# 620 — The factory's git reads drop git's stderr, and the build skill's hint names `--without-spike`

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

Two small things left undone by changes that landed, each filed as a nit.

- **2026-12-27-4.** `plugins/factory/scripts/factory.py`'s `_git_call()`, which every git read the
  factory makes goes through (`_git()`, `_git_z()`, and direct callers in `train.py`, `landing.py`
  and `autopilot.py`), runs git with `capture_output=True, encoding="utf-8"`. That decodes git's
  stderr strictly, so a git error message holding a byte that isn't UTF-8 (a path name in another
  encoding, quoted back in the error) raises `UnicodeDecodeError` instead of returning the failure.
  No caller reads that stderr: `_git_call()` returns only the exit and stdout. 617 fixed the same
  fault in `scripts/sdlc.py`'s `_git()` by sending stderr to `DEVNULL`, and left the factory's copy,
  which is on no release path.
- **2026-12-26-47.** The build skill's `argument-hint` in `plugins/factory/skills/build/SKILL.md`
  names `NNN`, register ids and `--model fable`, but not `--without-spike`, which 608 added for a
  seed group whose notes ask for a spike. The skill is at 31,478 bytes against its 31,500 budget
  (`FACTORY_BUDGETS` in `tests/test_skills.py`), so naming it needs a cut elsewhere in the file.

## Outcome

- `_git_call()` runs git with stdout piped and decoded as UTF-8, and stderr sent to
  `subprocess.DEVNULL`, as `sdlc.py`'s `_git()` does; its return value, the memo and every caller
  are unchanged. A test runs a git command whose stderr holds a byte that isn't UTF-8 through
  `_git_call()` and gets its failing exit back, with no exception; it fails if stderr is decoded
  again.
- The build skill's `argument-hint` names `--without-spike` (a seed group built without the spike
  its notes ask for), and `SKILL.md` stays within its `FACTORY_BUDGETS` figure, which is unchanged,
  by a cut that loses no rule, and within the skill's eight-file budget.
- `./check.sh` passes, the skills' tests and the Windows rules included (`encoding="utf-8"` stays on
  the text-mode call).

- **Moves O3:** a factory run no longer stops on an exception from a git error it never reads.

## Adds or removes

It removes the decoding of a stream nothing reads, and adds one phrase to a hint, paid for by a cut
of at least as many bytes. Nothing underneath would do instead: the decode is the fault, and the
budget is fixed by design.

## Affected

- **Area:** the factory's script and its build skill.
- **Files & components:** `plugins/factory/scripts/factory.py` (`_git_call()`),
  `plugins/factory/skills/build/SKILL.md` (frontmatter and one cut), `tests/test_factory*.py` or
  the git-reads tests for the new test.
- **Downstream:** every factory git read; the hint is what the person sees when typing the command.
- **Contracts:** the Windows rules (`encoding="utf-8"` on every text-mode `subprocess.run`), the
  skills' invariants (`tests/test_skills.py`: frontmatter, budgets), `tests/test_git_reads.py`'s
  hold on `_git_forget()` call sites.

## Constraints

- No caller's behaviour changes: the same exit and stdout, the same memo keys.
- The cut in `SKILL.md` removes words, never a rule, a guard or a command; a guard
  `tests/test_skills.py` pins by phrase stays in its file.

## Open questions

- Does the cut come from the description or the body? Recommended: the description, which repeats
  what the body says (its long account of the run), so no step's text moves.

## Approach

In `_git_call()`, replace `capture_output=True` with `stdout=subprocess.PIPE,
stderr=subprocess.DEVNULL`, keeping `encoding="utf-8"` and `env=git_env()`, and say why in its
docstring in a clause (617's fix, mirrored). Add a test that makes git fail with non-UTF-8 bytes on
stderr (a missing path whose name holds `\xff`, given as bytes through `os.fsdecode`, or a fake
`git` on `PATH` that writes such bytes to stderr and exits 128) and asserts the failing exit comes
back.

In the build skill's frontmatter, add `[--without-spike — a seed group built without the spike its
notes ask for]` to `argument-hint`, and trim the description by at least as many bytes, without
losing what it says the skill is and is not for. Check `wc -c` against 31,500 and the eight-file
total.

Nits taken in: 2026-12-27-4, 2026-12-26-47.

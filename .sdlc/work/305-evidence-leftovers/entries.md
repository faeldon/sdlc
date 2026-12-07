# 305-evidence-leftovers — entries

## [2026-12-08-4] [idea] Mark only the leading part of a path that reaches the checkout through a symlink

Left undone by 305-evidence-leftovers, carried forward when it landed: behaviour: plugins/factory/scripts/factory.py:4383: `_through_links()` resolves the whole path, so it also follows symlinks inside the checkout. When the checkout is reached through a symlink and the file is itself a link out of it (as `.venv/bin/python` usually is), the path is left unmarked. Citing `<path-to-clone>/venv-python -V` after running `<link>/repo/venv-python -V` is refused with "the session never ran it", while the same citation after the direct run is accepted. Outcome 2 says the checkout is marked whether it is reached directly or through a symlink. Mark only the leading part of the path that resolves to the main checkout and keep the rest as written, in this and the copy in `scripts/factory_records.py:1410`, and test a linked path to an in-checkout symlink that points outside.
See .sdlc/work/305-evidence-leftovers/notes.md in its commit.
Raised 2026-12-08.

## [2026-12-08-5] [bug] Ship's factory brief says agents' evidence holds output and exits, which it doesn't

Found by the review of 305-evidence-leftovers.
pre-existing: skills/ship/factory.md:20: it tells ship that a factory run's `## Evidence` holds "each command with its output and exit". The builder and behaviour reviewer are told to write neither (`plugins/factory/agents/builder.md:238`, `reviewer-behaviour.md:101`), so whoever ships may look for exits that aren't there, or treat their absence as a gap.

Severity: low
Paths: skills/ship/factory.md

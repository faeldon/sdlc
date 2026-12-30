# 771-a-fixed-bug-keeps-its-details-on-issues — entries

## [2026-12-31-27] [nit] prove the `rework_splits()` fill with a fixture that reaches the version horizon

Left undone by 771-a-fixed-bug-keeps-its-details-on-issues, filed as a nit when it landed: `retro()` fills the fixes on the full history it passes to `rework_splits()` (the rework links' `by_version`). No test shows that fill alone: a version row appears only once its newest change is `ESCAPE_HORIZON_DAYS` old, which the fixture doesn't build. The window's links and the escape rate over all history are both tested, and a broken run of each fails.
See .sdlc/work/771-a-fixed-bug-keeps-its-details-on-issues/notes.md in its commit.

Theme: robustness
Paths: tests/test_bugs.py, scripts/retro.py
Cost: S
Value: low
Raised by: 771-a-fixed-bug-keeps-its-details-on-issues

## [2026-12-31-28] [nit] add a train-landing case to the issues-register fix-trailer test

Left undone by 771-a-fixed-bug-keeps-its-details-on-issues, filed as a nit when it landed: A train lands each change through the same `ship` and `close`, and so through the same `fix_trailers()` call, as a direct landing does. The tests cover local, direct and pull-request landings and a rerun after the bug's retirement, but no train on issues.
See .sdlc/work/771-a-fixed-bug-keeps-its-details-on-issues/notes.md in its commit.

Theme: robustness
Paths: tests/test_register_github.py, scripts/closing.py
Cost: S
Value: low
Raised by: 771-a-fixed-bug-keeps-its-details-on-issues

## [2026-12-31-29] [nit] catch a holder with no `comments` in the cached reading (`h.get("comments") or []`), so a damaged cache can't raise past `fix_trailers()` and stop a close

Raised by the security review of 771-a-fixed-bug-keeps-its-details-on-issues, round 1: scripts/register_github.py:1708: catch a holder with no `comments` in the cached reading (`h.get("comments") or []`), so a damaged cache can't raise past `fix_trailers()` and stop a close

Theme: robustness
Paths: scripts/register_github.py
Cost: S
Value: med
Raised by: 771-a-fixed-bug-keeps-its-details-on-issues (contract)

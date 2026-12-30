# Notes

- [x] `retro()` fills the fixes on the full history it passes to `rework_splits()` (the rework links' `by_version`). No test shows that fill alone: a version row appears only once its newest change is `ESCAPE_HORIZON_DAYS` old, which the fixture doesn't build. The window's links and the escape rate over all history are both tested, and a broken run of each fails. → nit: 2026-12-31-27
- [x] A train lands each change through the same `ship` and `close`, and so through the same `fix_trailers()` call, as a direct landing does. The tests cover local, direct and pull-request landings and a rerun after the bug's retirement, but no train on issues. → nit: 2026-12-31-28

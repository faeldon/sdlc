- KEPT: docs: C1: docs/REFERENCE.md:1736: the `Sdlc-Landed` paragraph leaves out the new `impact=<part> proposed=<part|unset>` fields, which this change adds before any `unreviewed=`

## Notes
- This is not an `untouched` case in substance. The problem is a new trailer field that this change introduces and does not document in the host-facing contract, not old code. The diff documents it in `scripts/metrics.py` and `plugins/factory/README.md`, but `docs/REFERENCE.md` has no `impact=` anywhere. The `untouched` flag only means the diff doesn't edit that file.
- I ran no tests. I read the diff, `docs/REFERENCE.md` around line 1736, and grepped for `impact=` in the docs.

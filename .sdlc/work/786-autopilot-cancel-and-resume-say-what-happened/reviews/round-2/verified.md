- KEPT: docs: C1: plugins/factory/README.md:2038: "A busy file no process holds stops nothing." now follows the Windows sentences instead of the busy-lock sentence it belongs with. The line also runs past the wrap width.
- KEPT: docs: C2: plugins/factory/README.md:2181-2185: the new cancel text runs onto lines that break the wrapping. The README never says that a cancel the loop reads within `CANCEL_WAIT` is reported as cancelled (`CANCEL_DONE`), not "nothing cancelled". My grep for `CANCEL_DONE` and "nothing cancelled" in the README found nothing.

## Notes
I only read README.md and its diff. I ran no tests and no gate.

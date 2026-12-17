# Notes

- [x] A reused attempt carries no `Seconds:` line, so a gate-time reader never counts it as a run; → dropped: it is a note for a reader that might be written later, with no work to do now; a reused attempt already carries its `Reused:` line, and `_reused_attempts()` already reads it where it matters
  if a reader of `.build.md` records ever counts attempts, it should skip `Reused:` ones.

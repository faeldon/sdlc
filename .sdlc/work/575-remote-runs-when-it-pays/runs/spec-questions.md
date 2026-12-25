
- **Resolved: where the local time is read.** From `MACHINE_HISTORY`, as a `seconds` field each
  local gate and check run now adds to its row, by step, level and scope, at the 90th percentile
  (R4, R5), not the gate records' `Seconds:` (*Alternatives rejected*).
- **Resolved: how the overhead is measured.** As the remote's total, by the factory's clock, less
  its check's own time, which `tests/remote_gate.py` reports from the job steps it already polls
  (R6, R7). The factory reads no tracker.
- **Resolved: whether a round's local time is read for its scope alone.** Yes: `round`, `full` and
  `bisect` are kept apart, and nothing narrower is read, since the diff never is (R4).
- **Resolved: what the record says.** A `Weighed:` line before `Remote:`, written either way the
  rule went whenever both figures were read. An attempt kept here has no `Remote:` line, and its
  output has a `why` (R8).
- **Left for you: the overhead's percentile.** I used the median. A higher one (say the 90th) keeps
  more steps here; a lower one keeps more remote. The local side uses the 90th, as the notes
  propose.
- **Left for you: whether the comparison is strict.** Local under twice the overhead runs here;
  exactly twice runs remote. This is your constant's edge.
- **Left for you: whether `factory.py check` is in scope.** I took it (R9), because it is a step
  with `round_remote` that REFERENCE.md already says tries the remote first, and leaving it out
  would keep an agent's check remote while the round's gate ran here. The intent's *Affected*
  names only `cmd_gate()`. Strike R9 if you want the gate alone.
- **Left for you: a step that is always remote never learns it got short.** Its local figure only
  refreshes on a 75's fallback, and a host that sets a key before any local run never has one.
  Accepted in the Design. Say if you want a refresh, which would cost a local gate run now and then.
- **Left for you: gates under 2 s.** They write no history row (`HISTORY_MIN_WALL`), so they stay
  remote. Accepted, to leave fit admission as it is.
- **Nits:** the prompt offered none, and none are taken in, so the Requirements section has no
  `Nits taken in:` line.
- **Design notes, all accounted for:**
  - the person's twice-the-setup rule: R1, R2;
  - both sides from measured facts, the 90th percentile for the local one: R4-R6;
  - the overhead as queue, setup and push/poll per run: R6, R7;
  - no new switch, and the turned-down per-type on/off: R11 and *Alternatives rejected*;
  - `round_remote` covering patch rounds: R1, R4;
  - acceptance having no key: R11;
  - the wait on 572: it has already landed in this tree.

  The notes and the intent don't disagree. The notes name no file or image, only a run number,
  so nothing was left unread, and none of their figures or names are copied into the spec beyond
  what the intent already says.

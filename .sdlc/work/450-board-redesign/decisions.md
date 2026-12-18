# Decisions

- [x] D1 (builder round 1, default): The footer clock reads `run <dur>` (`run 2h 14m`) rather than a bare duration. Going ahead with `run <dur>` unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: `run <dur>` — says what the time measures beside the cost; four more characters
  - OPTION: bare `dur(run.elapsed)` — the spec's literal text; a lone `2h 14m` is ambiguous beside the step's own timing
  - WHY: the card already shows the current step's elapsed time, so an unlabelled duration reads as that
  - REASON: spec
- [x] D2 (builder round 1, default): A collapsed card with no needs, live step, badge, clock or cost shows an empty line under its title, rather than a stand-in pill. Going ahead with the empty line unless told otherwise. → settled by the approver: R8 says the collapsed pill is "the first of these the card has" (needs, live step, first badge, in that order). A card with none of them gets an empty line, as `notes.md` and the build report record.
  - OPTION: empty line — follows R8 ("the first of these the card has"); the top row and title still say what it is
  - OPTION: a stand-in pill (its stage) — never blank, but adds a pill source R8 doesn't list
  - WHY: R8 lists the pill's sources exhaustively
  - REASON: spec
- [x] D3 (builder round 1, default): The gate-ran text (`./check.sh: …, exit 0`) stays in the card's top row after the badges, where it was, rather than moving into the card's body. Going ahead unless told otherwise. → settled by the approver: R8 doesn't move the gate-ran text. It stays in the top row after the badges, as before, so the gate badge never claims more than the gate ran.
  - OPTION: top row after the badges — the badge's meaning stays beside the badge
  - OPTION: into the body — a shorter top row, but the badge and what it ran come apart
  - WHY: the comment on it says it is there so the gate badge never claims more than the gate ran
  - REASON: spec

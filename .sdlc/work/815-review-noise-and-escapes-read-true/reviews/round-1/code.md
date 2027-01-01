VERDICT: PASS

The code does what the intent asks, and I found nothing that needs rework. I read the diff and the gate record. I ran no tests myself, and the builder's evidence record isn't the gate's, so I relied on the gate's pass.

- **Drop marks:** `same` holds the id as `C<k>`, which is the form `asked_changes()` keys on, so the join resolves. `given()` and `dropped_as()` pass `joined=True` on the second hop, so a chain of `same` marks can't loop. It falls back to `wrong` for anything unmarked.
- **Trial-only guard:** marks are read only from rounds with a `trial` record, so a round without one is unchanged.
- **Escape rates:**
  - `previous_at_end` bounds bugs by `r < end`, with the same dates that bound the windows.
  - The new scorecard row takes its trend from `previous_at_end`, which gives `unknown` under five changes.
  - The existing rows keep their names, values and trends, and only their notes change.

## Notes
- NIT: plugins/factory/scripts/factory.py:5680: the `agent_findings` docstring sentence now runs "...`same C<k>` whatever C<k> was given; a pre-existing problem `recorded`", which reads as if the semicolon belonged to the drop clause. Rephrase it. {docs S low}
- Done well: each of the builder's mutation checks named the assertion that fails. `INSIGHT_ROWS` names the one extra row by `(pillar, figure)` rather than widening every bundle.
- I ran no tests. The builder's evidence record was not checked line by line.

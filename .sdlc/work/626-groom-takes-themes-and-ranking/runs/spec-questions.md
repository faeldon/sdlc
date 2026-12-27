
**Resolved**
- **How themes and priorities are written, and whether `_groom_refusals()` lets a `Set` through on
  a bug.** They are written as `Set <id> Theme:` and `Set <id> Priority:` lines, which `edit_file()`
  already takes (`SETTABLE`) and both backends already apply. A reworded idea carries them in its
  `Update` entry, since `edit_file()` refuses an id under two operations. Today `_groom_refusals()`
  refuses them on a bug: a `Set` line makes the entry an `Update` in `_inbox_commit()`, and any
  update of a bug is refused. R1 lets a bug's `RERANK_KEYS` lines alone through.
- **The retrospective's re-rank.** Left as it is. The retrospective proposes priorities right after
  the person sets the direction, in the same session, each line with a reason tied to a goal they
  just approved. The groom has no such decision behind it: it runs on code drift. The two differ
  because one ranks from a direction the person set and the other has nothing to rank from. Say if
  you'd rather the retrospective also stopped proposing.
- **How the person ranks within the one WAIT.** At `edit a row`, which the no-edit question now
  offers too (R8). The other choice was a plain-text question before the WAIT, which costs a stop at
  every groom with an unranked seed even when you rank nothing. This was my design choice; you can
  overturn it.
- **`--themes` typed after the change.** It is refused, naming `--retire` and `--groom`, by a
  general rule for any `--` argument the skill doesn't take (R9). Today the skill says only "No idea
  starts with `--`", which leaves an unknown flag's handling unsaid.
- **Nits.** None was offered in the prompt and the intent names none, so the Requirements have no
  `Nits taken in:` line.
- **Design notes.**
  - Themes folded into the groom, for every untagged idea and bug, with `--themes` and its nudge
    gone: R2, R5, R9 and R10.
  - Ranking with a limit (list the evidence, the person ranks, never fill one in): R3 and R6.
  - Tune turned down: under *Alternatives rejected*.

  The notes and the intent agree, and the notes name no image or file I couldn't read.

**Left for you**
- **Is the themes part due on its own?** The design keeps `groom_due()` as it is: untagged entries
  wait for the next groom, and `Themes:` keeps showing the `(no theme)` count. The other choice adds
  a second trigger, for example *Groom due* once five ideas and bugs lack a theme. Then a register
  where nothing lands still gets themed, but *Groom due* has two meanings.
- **What a rank does in status.** Only `Priority: high` moves a seed to *Ready to build*. `med`
  leaves it under the `idea` rule and `low` under `low`, both still *Needs a decision*, though the
  groom stops listing them as unranked. If a rank of any word should mean "a person weighed it",
  `READY_RULES` and status's split would change. That is a separate seed, outside this intent.
- **Evidence depth.** Cost and value for an unmoved, unranked seed come from its entry and cited
  code, with no Explore agent, so they are often `unknown`. Sending an agent for each would give
  firmer evidence at an agent's cost per *Needs a decision* seed per groom.

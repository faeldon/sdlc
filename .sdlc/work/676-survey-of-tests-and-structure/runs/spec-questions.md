
Resolved:
- **Workflow tool or skill?** A skill. The person decided hosts must be able to use it, a workflow
  isn't shipped by this plugin, and an install can switch workflows off.
- **The name?** `survey`. No skill or command by that name exists in `skills/`, `scripts/sdlc.py`
  or `plugins/factory/`.
- **The reader?** The built-in Explore agent, granted as `Agent(Explore)`, as `/sdlc:idea` already
  does it and `test_idea_grants_explore_alone` pins. I couldn't check the docs page myself; the
  check is in Verification as the person's.
- **May indicator row names and test file names from the committed report enter a reader's
  prompt?** Yes: they are already committed. Raw host output and `retro.evidence` never do (R6,
  R13).
- **Committed rows or a live run?** Committed rows only, with their age (R1, R6).
- **How do themes reach the register?** One printed `/sdlc:idea` line per theme, which the person
  types (R13).
- **How is the skill's use counted?** From the code: `SKILL_RUNS` marks it `outside`, so `surface`
  shows it `unmeasured`, as with `/sdlc-factory:review`. The report records its runs and its
  findings by verdict. The session's tokens aren't readable from the skill, so they are left out.
- **The default size?** Three test clusters, one harness reader and three code units, with a
  checker each: at most 14 runs. `--tests`, `--code` and `--paths` narrow it.
- **Which rows rank, where a host prints several units?** Rows are grouped by unit, and only the
  unit the person names with `--unit` ranks. The question names it, and the plugin fixes none
  (R3). That means a first run here reads no code until a unit is named.
- **Two reader scopes, and a correctness skeptic?** Two scopes, the per-cluster and code-unit
  readers plus a harness reader, justified by the hand-run's figures. No separate correctness
  skeptic: its question is a required field the checker tests. This is your call to overturn;
  adding it back costs one run and a few lines.
- **Does the end line replace the pruning seed?** Yes (R14). This is the subtraction. Drift alone
  makes `tests.due` true at almost every retrospective here, so the line will nearly always print.
  It is one line, against a seed that only says "look again".
- **Model advice?** None for now: no figure supports any wording.
- **Nits:** the prompt offered none, so none are taken in.

Left for you:
- **Build now, or after a retrospective has committed the Tests table and the cost rows?** Building
  now is safe: the tests use fixtures, and the command runs in its no-cost form here. But a first
  real run before those rows exist will mostly re-find the 2026-12-29 findings
  (2026-12-29-1 to -4).
- **Recognising a unit that already has an open seed.** It is left out, since no entry shape
  names a `<path>::<symbol>`. Say if you want seeds to start carrying that name.
- **The separate correctness skeptic** (see above): keep it out until one run, or add it now?

Where the notes and the intent (or your decisions) disagree:
- The notes' seed order, "harness and test-level seeds first, then refactors", and their rule that
  a production-code finding must cite a figure other than test cost, both go against your decision
  that code changes first where its design causes test cost. Your decision wins: a code theme is
  printed before the tests it causes.
- The notes say `survey` may join `READ_ONLY` as `tune` does. It doesn't, because that would touch
  the sensitive `.claude/settings.json` and nudge every host, for no gain.
- The notes' token estimate ("1.5 to 3 million input tokens") isn't in the question, because no
  figure computes it.

Not read: the research report the notes point to, in the main checkout outside this repo's tracked
files (its README, the tests, design and research appendices, the architecture review, and its
`data/` folder). This spec relies only on the figures as the intent and the notes quote them.

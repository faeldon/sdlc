---
id: 452
slug: train-questions-name-the-host-commands-a-batch-sets
kind: spec
created: 2026-12-18
updated: 2026-12-18
---

# 452 — A landing's question names the host commands its changes set · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-18-22, 2026-12-18-23

The six keys below are called **the close keys**, in this order: `commands.land_deploy`,
`commands.close_cleanup`, `commands.close_cleanup_runs`, `archive.target`, `archive.command`,
`git.push`. A value is rendered as `json.dumps(value, ensure_ascii=False, default=str)`. A key that
is absent is rendered as `unset`.

1. **R1. A change that sets a close key carries a `commands` signal.** `land_signals()` adds one
   signal of the new kind `commands` for a change whose own `.sdlc/config.toml` sets, changes or
   removes a close key. A key is named when its value in the change's checkout (the file on disk,
   so an uncommitted edit at `stage: test` counts) differs from its value at the fork (`git
   merge-base <base> HEAD`) and also from its value at the base branch's tip. The signal reads
   `sets what a close runs: ` followed by each named key as `<section>.<key>: <value at the base's
   tip> → <value once it lands>`, joined by `; `, in the close keys' order. Check:
   `tests/test_land.py::test_a_change_that_sets_a_close_key_carries_a_signal`. It builds a scratch
   repo where one change sets `land_deploy` and `git.push`, and runs `land-check`. It fails unless
   the signal text is exactly that, its kind is `commands`, and `clear` is false.
2. **R2. Only the change's own edit counts.** No `commands` signal is raised in any of these cases:
   - The base branch set or changed the key after the change forked and the change didn't touch it.
   - The change edits only other keys of the file, such as `[review] sensitive`.
   - The change sets a key to the value the base's tip already holds.

   In the first case the change still carries its `deploy` signal from `base_deploy()`. Check:
   `tests/test_land.py::test_a_key_only_the_base_changed_is_never_the_changes`, one scratch repo
   per case. It fails if any of them carries a `commands` signal.
3. **R3. An unreadable config is still a `commands` signal, never an exclusion.** This applies when
   the text of the change's `.sdlc/config.toml` differs from the fork's and the file at the fork,
   at the base's tip or in the change won't parse as TOML. The signal then reads `sets what a
   close runs: .sdlc/config.toml doesn't parse at <the fork | <base> | the change>: what its
   closes run can't be read`. Check: `tests/test_land.py::test_an_unparsable_config_is_a_commands_signal`
   fails if a change whose config won't parse gets no `commands` signal, or gets an `excluded`
   entry.
4. **R4. `SIGNAL_KINDS` holds `commands`, right after `deploy`.** This is the order in which
   `land_signals()` gives them. Check: `tests/test_autopilot.py::test_every_signal_has_a_kind`,
   extended to stub the new reader so that a close key is named. It fails if the kind is missing
   or out of order.
5. **R5. The close keys are `sdlc.py`'s names.** Each `(section, key)` in landing.py's
   `CLOSE_KEYS` exists in `sdlc.py`'s `CONFIG_KEYS`. Check:
   `tests/test_modules.py::test_close_keys_are_config_keys` fails on a rename or a typo.
6. **R6. The question and shown text name what the change sets.**
   - `land-check`'s entry for a change with a `commands` signal carries `commands`: a list of
     `{"key", "base", "lands"}`, with the values rendered. Only such an entry carries the key.
   - `land_shown()` lists them under the change. The heading line is `  What a close runs, as it
     sets it:`, and each key gets a line `  - <key>: <base> → <lands>`.
   - When some change in the batch has `commands`, `land_question()` adds the clause `what its
     changes set for a close to run taking effect as shown`.

   Check: the R1 test asserts the entry, the shown lines and the clause.
7. **R7. Such a batch never approves itself.** A batch holding a change with a `commands` signal
   has `clear` false. `land --by auto` refuses that change with `the gate is the person's: …`,
   naming the signal. Check:
   `tests/test_land.py::test_land_by_auto_refuses_a_change_that_sets_a_close_key`, which calls
   `_land_readiness(..., "auto")` on a change that sets `land_deploy`. It fails on a refusal of
   `None`.
8. **R8. The landing names the base's own cleanup when close runs it.**
   - A new `base_cleanup(root)` returns the base branch's `commands.close_cleanup` with its leading
     `!` dropped and `{id}` left in. It does so only when the base's `commands.close_cleanup_runs`
     is TOML `true`, and returns None otherwise.
   - `land-check` then gives each change `cleanup`, with `{id}` filled.
   - `land_shown()` adds `  Cleanup after its close: <command>` right after the deploy line.
   - `land_question(…, cleanup=…)` adds `each change's cleanup (<command>) run from the main
     checkout as its close's last step` right after the deploy clause.
   - The cleanup is not a signal: it adds nothing to `signals` or `signal_kinds`.

   Check: `tests/test_land.py::test_the_bases_cleanup_is_named_only_when_close_runs_it`. With the
   cleanup unset, or set with `close_cleanup_runs = false`, the question, `shown` and entries are
   what they are with no cleanup. With `true`, it fails unless all three name it. The base's
   cleanup and deploy commands each write a marker file, and the test fails if either marker exists
   after `land-check`, which runs no host command.
9. **R9. Autopilot's preview names the cleanup.**
   - `preview_question(goal, bounds, cfg, deploy=None, cleanup=None)` adds `, each landed change's
     cleanup (<command>) run from the main checkout as its close's last step` right after the
     deploy clause, or right after `by=autopilot` when there is no deploy.
   - `preview()` passes `base_cleanup(main)`.

   Check: `tests/test_autopilot.py::test_the_preview_question_names_the_cleanup` fails unless the
   clause appears with the cleanup on, and the question is unchanged with it unset or off.
10. **R10. Autopilot never lands a change that sets a close key.** `land_batch()` holds a batch
    entry whose `signal_kinds` holds `commands`, with the reason `it sets what a close runs: only
    the person's yes lands it: <the signal>`. It never passes that change to `train --begin`.
    Check: `tests/test_autopilot.py::test_land_batch_holds_a_change_that_sets_a_close_key`, with a
    stubbed `run_step`, fails if the change is in the `train --begin` argv or missing from `held`.
11. **R11. A batch with neither reads exactly as today.** If no change sets a close key and no
    cleanup runs, `land-check`'s entries, `question` and `shown` are byte-for-byte what they are
    now, and so is autopilot's preview question. Check: these existing tests pass unchanged:
    - `tests/test_land.py::test_the_landing_question_names_only_what_the_batch_holds`
    - `tests/test_land.py::test_a_deploy_is_a_signal_on_every_change_and_the_question_names_it`
    - `tests/test_autopilot.py::test_the_skill_quotes_the_preview_question`
    - `tests/test_autopilot.py::test_the_preview_question_names_the_deploy`
12. **R12. The skills and docs say it.** Each file below gets the text listed for it:
    - **`plugins/factory/skills/land/SKILL.md`:**
      - Step 1 names the `commands` signal and the entry keys `commands` and `cleanup`.
      - Step 1's signal list says autopilot never lands a change with a `commands` signal.
      - The fullest form quoted in Step 2 gains three clauses after `with how to recover shown`:
        the deploy clause, the cleanup clause and the clause for what the changes set.
    - **`plugins/factory/skills/autopilot/SKILL.md`:** says the cleanup clause in the same way it
      says the deploy clause.
    - **`plugins/factory/README.md`:**
      - The landing paragraph names the signal and the cleanup.
      - The autopilot holds paragraph adds `one whose own diff sets what a close runs`.
    - **`docs/REFERENCE.md`:** the `close_cleanup_runs` paragraph says the factory's landing
      question names the cleanup.

    Check: `checks.md` section `docs-name-what-a-close-runs`. Its `sh` block greps each phrase
    with each file's whitespace collapsed (`tr -s ' \n' ' '`), and exits 0 only while all are
    present.
13. **R13 (nit 2026-12-18-22).** `docs/REFERENCE.md`'s *Needs you* paragraph (the one starting
    ``status` ends with `■ Needs you``) gets this sentence: `Each open deploy comes first, a line of
    its own and not a change, in close's words for it (`land_deploy`, in *Configuration*), and
    counts in the section's total.` Check: `checks.md` section `needs-you-names-open-deploys`. It
    `awk`s that paragraph, from its first line to the next blank line, collapses its whitespace
    and greps the sentence.
14. **R14 (nit 2026-12-18-23).** A rerun of close whose deploy entry is gone or marked `failed`
    reports `ran: false` and runs nothing. Check:
    `tests/test_deploy.py::test_a_rerun_with_no_pending_deploy_reports_it_and_runs_nothing`,
    parametrized over the entry removed (`_owe(root, branch, None)`) and the entry marked `failed`.
    The test runs as follows:
    - The first close runs from inside the worktree and stops with exit 3, leaving the entry
      `pending`.
    - The test then removes the entry or marks it failed, and reruns close from the main checkout.
    - It fails unless the exit is 0, `out["deploy"]` equals `{"command": <the plan's command>,
      "ran": False, "why": "its record holds no pending deploy"}`, `"deploy"` is not in
      `out["done"]`, and the deploy's log is empty.

## Design

**Assumptions, each checked in the code:**

- **`sdlc.py close` reads two sets of keys in two ways** (`scripts/closing.py`).
  - `land_deploy`, `close_cleanup` and `close_cleanup_runs` come from `sdlc._config_at(main,
    start)`, which is the base branch just before this change's merge (`_close_preview()`, around
    line 1332).
  - `archive.target`, `archive.command` and `git.push` come from `sdlc.load_config(main)`, which
    is the main checkout as close starts (`_close_target()` line 1186, `_push_plan(main, cfg,
    "close")` line 1350).
  - In a train, an earlier change's `Close` commit has already fast-forwarded the main checkout, so
    both readings hold its edits.
  - On a rerun past a change's own merge, or in this repo's `_handoff()`, the second reading holds
    the change's own edits too.
- **`git.push` follows `archive.target` when it is unset** (`_resolve_docs()`). Changing
  `archive.target` can therefore turn pushing on with no `git.push` line, which is why the target is
  a close key.
- **Close runs no other host command.** `close_list` is run by the close skill, not by `sdlc.py
  close`, and the `land --close` path never runs it (`skills/close/SKILL.md` line 66).
- **The factory can't import `sdlc.py`** (AGENTS.md). It reads the base branch's config itself
  through `factory._git(root, "show", f"{base}:{SDLC_CONFIG}")` and `tomllib`, as
  `_base_command()` does.
- **`land_signals()` has two callers.** They are `cmd_land_check()` and `_land_readiness()`
  (`land --by`), and both run before the train stacks a change. The fork is therefore the change's
  own fork, as `_changed_with_fork()` and `_behind_base()` already take it.
- **Only TOML `true` turns the cleanup on.** `close_cleanup_runs` is a `BOOL_KEYS` entry: `sdlc.py`
  keeps a non-bool as the default `false` (`_apply_config()`), so `is True` reads it as close does.

**The reader: `close_keys_set(worktree) -> tuple[list[dict], str | None]`, in `landing.py`.**

- `CLOSE_KEYS` is the close keys as `(section, key)` tuples, a copy of names pinned to `sdlc.py`'s
  `CONFIG_KEYS` (R5).
- The base is `factory._base(worktree)`. With no base the reader returns `([], None)`, as
  `base_deploy()` does.
- It reads three texts:
  - the fork's, `git show <fork>:.sdlc/config.toml`, with the fork from `git merge-base <base>
    HEAD`;
  - the base tip's, `git show <base>:…`;
  - the change's, `(worktree / factory.SDLC_CONFIG).read_text(encoding="utf-8")`.

  A missing file is the empty text, which means every key is unset, as `_config_at()` reads a ref
  with no config. With no merge base, the fork's text is the base tip's. This errs towards naming:
  with no fork, nothing tells a base edit from the change's.
- If the change's text equals the fork's, the change touched nothing, so the reader returns
  `([], None)` before parsing anything. This is the common case, and it costs one `merge-base`
  and two `git show`s.
- Otherwise it parses all three. A parse failure returns `([], "<where>")` (R3).
- For each close key it takes the raw value from each table, or a sentinel for absent. The key is
  named when the change's value differs from the fork's and from the base tip's. Values are
  compared as parsed (raw, never resolved through `sdlc.py`'s defaults), so reformatting or
  reordering the file names nothing.
  - A change that writes a default out explicitly (`git.push = []` where it was unset) is named.
    The value moved from `unset` to `[]`, and saying so is the safer error.
- Each named key is `{"key": "<section>.<key>", "base": <rendered base-tip value>, "lands":
  <rendered change value>}`. `base` is the base's tip, not the fork, because that is what close
  would read now. Whether the edit belongs to the change was already decided against the fork.

**The signal.** In `land_signals()`, right after the `deploy` signal:

- A named list gives `add("commands", "sets what a close runs: " + "; ".join(f"{k['key']}:
  {k['base']} → {k['lands']}" …))`.
- An unread reply gives `add("commands", f"sets what a close runs: .sdlc/config.toml doesn't parse
  at {where}: what its closes run can't be read")`.
- `SIGNAL_KINDS` gains `"commands"` after `"deploy"`.
- Since the signal is in `land_signals()`, `land --by auto`'s recheck in `_land_readiness()`
  refuses the change with no extra code (R7).
- Autopilot's `_weights()` builds its accepted kinds from `SIGNAL_KINDS`. A host may therefore
  weight `commands` in `[autopilot.risk_weights]`. It weighs `RISK_OTHER` (1) by default, which
  only matters if the change ever lands under autopilot, and R10 means it never does.

**`cmd_land_check()`.** Every addition below is shaped like `deploy`'s and `probe`'s, so a batch
with none of them is unchanged (R11):

- An entry with `"commands"` in `kinds` gets `entry["commands"]`. The reader's result is kept from
  the call inside `land_signals()` and passed out through a new optional out-parameter, `named:
  list | None = None`, which works like `kinds`, so it is read once.
- `entry["cleanup"] = _deploy_for(cleanup, change)` is set only when `base_cleanup(worktree)` is
  set. `_deploy_for()` already fills `{id}`; it is reused, and its docstring widens to "a base
  command".
- The question gets `cleanup=base_cleanup(root)`.

**`base_cleanup(root)`.** It parses the base branch's config once, as `_base_command()` does, and
returns `close_cleanup` with `^!\s*` dropped. It does so only when `close_cleanup_runs is True`
and `close_cleanup` is a non-blank string; otherwise it returns None.

**`land_shown()`.** After the `Deploy after its close:` line it adds `  Cleanup after its close:
<cmd>` when the entry has `cleanup`. When the entry has `commands`, it then adds `listed("What a
close runs, as it sets it", [f"{k['key']}: {k['base']} → {k['lands']}" …])`.

**`land_question()`.** It gains `cleanup: str | None = None`. After the `deploy` clause come:

- the cleanup clause, when `cleanup` is set;
- `what its changes set for a close to run taking effect as shown`, when `any(c.get("commands")
  for c in batch)`.

**Autopilot.**

- `land_batch()` gets one more `elif` after the probe's: `elif named := [s for k, s in pairs if k
  == "commands"]`. It holds the change with `"it sets what a close runs: only the person's yes
  lands it: " + named[0]`.
- The hold is written to `runs/autopilot.md` by the existing `hold()` → `note()`. That leaves the
  change at `stage: test` with a `held` signal for the person's landing. The off-path end is
  therefore cleared by the step that already clears every other `land_batch()` hold, which is the
  person's `/sdlc-factory:land`.
- `preview_question()` gains `cleanup`, and `preview()` passes `factory.landing.base_cleanup(main)`.

**Docs.** Changed as listed in R12 and R13. AGENTS.md is unchanged: its map names neither
`land_signals()`' kinds nor `land_batch()`'s holds.

**Edge cases.**

- **A change that removes `.sdlc/config.toml`:** every key it had is named with `→ unset`.
- **A change that adds the file:** every close key it sets is named `unset → <value>`, unless the
  base's tip already holds that same value.
- **A base moved after the fork that edits the same key the change edits:** the change is still
  named, since it differs from its fork. `base` shows the tip's value, and the train's rebase
  settles the conflict as for any other path.

## Contracts touched

- **The landing's WAIT and autopilot's WAIT (what each approves): always Tier 2, as this change
  is.**
  - Both questions stay worded by the script (`land_question()`, `preview_question()`), and each
    skill asks the printed text literally.
  - The land skill's fullest form is prose for the reader, and only its answers are pinned
    (`test_land.py` line ~1454). It gains the new clauses through R12's `checks.md`.
  - `test_the_skill_quotes_the_preview_question` renders with no deploy and no cleanup, so the
    autopilot skill's quoted line is unchanged. The new clause is described beside it, as the
    deploy clause is.
  - No new answer is added, and the preview's yes options still carry `shown`.
- **`SIGNAL_KINDS` is a closed list, pinned by `test_every_signal_has_a_kind`.** It is extended,
  in `land_signals()`' order, and the test is extended with it (R4).
- **Close reads its host commands from the config as it lands, never from the change (448 R3).**
  This is untouched: `scripts/closing.py` and `scripts/sdlc.py` are not edited. The change shows
  more and holds more; it moves nothing that runs.
- **`land-check` is read-only, and `[land] probe` is the only host command it runs.** The new
  reader does `git merge-base`, `git show` and one file read. R8's test asserts the deploy and
  cleanup commands don't run.
- **`factory.py` never imports `sdlc.py`; each copy of core's names is pinned by a test.**
  `CLOSE_KEYS` is such a copy, pinned by R5.
- **The landing's WAIT approves itself only when no change carries a risk signal.** A `commands`
  signal is one, so `by=auto` can no longer land a change that turns on a deploy.
- **Autopilot's holds: it never lands what only a person weighs.** One more `land_batch()` hold,
  of the same kind as the probe's.
- **Never `main` in a git call.** The base is `factory._base()`, and the config path is
  `factory.SDLC_CONFIG`, never a literal.
- **The scripts run on Windows.** Reads use `encoding="utf-8"`, git goes through `factory._git`,
  and no new subprocess is added. The new tests that build scratch repos follow their files'
  existing markers (`needs_uv` where the neighbours have it).
- **Nothing about a project.** Test data uses neutral commands (`make deploy {id}`, `sh cleanup.sh
  {id}`).
- **`[review] sensitive`** names `landing.py` and `autopilot.py`, so ship gives this change the
  deep review. Risk never changes a tier; this change is Tier 2 on its own account.

No policy changes are needed.

## Alternatives rejected

- **Reading the close keys from the config as it stood at the yes, inside close.** This is the
  subtraction: change what's underneath so an earlier change can't affect a later close. It would
  move close's contract (448 R3: a change takes effect from the next close) and would need close to
  know about trains, which `sdlc` doesn't. The intent's Constraints rule it out, and showing what
  an earlier change sets keeps both truths: the next close runs it, and the person saw it first.
- **Adding `.sdlc/config.toml` to the default `[review] sensitive` or to autopilot's default
  `guards`.** That would be a `defaults/` edit (irreversible: it never reaches a host that already
  ran setup). It would flag every config edit, a `[docs]` tweak included, and it would still never
  say which command changes or to what, so the yes would cover a path, not a command.
- **Firing only when a later change in the same batch closes after the one that sets the key.**
  The change's own close reads `archive.*` and `git.push` live on a rerun past its merge. The next
  batch, possibly autopilot's, inherits the key with only a deploy clause to show for it. The
  narrower rule needs batch order inside `land_signals()`, which today reads one change at a time.
- **Grepping the diff for key names.** A reformatted file, a table split in two or a key moved
  between `[commands]` blocks would be named or missed by accident. Parsing and comparing values
  is exact and costs no more.
- **A recheck in `land --close` before each close that the config matches what the yes was shown.**
  This is left to the person (see the questions). It would add a new train stop, and its way off
  must be cleared on every path (REVIEW.md, *A state an off-path end leaves that no step clears*).
- **Making the base's cleanup a signal like the deploy.** This is also left to the person. The
  intent asks only to name it, and a signal would end `by=auto` landings for every host with
  `close_cleanup_runs` on.

## Verification

Runs with no person present:

- `./check.sh` should show ruff clean, the format check clean, every pytest pass and `claude
  plugin validate --strict` OK.
- `uv run --group dev pytest -q tests/test_land.py -k "close_key or base_changed or unparsable or cleanup_is_named or deploy_is_a_signal or names_only_what"` should show the R1–R3, R6–R8 and R11 tests passing.
- `uv run --group dev pytest -q tests/test_autopilot.py -k "every_signal_has_a_kind or names_the_cleanup or names_the_deploy or holds_a_change_that_sets or quotes_the_preview"` should show R4, R9, R10 and R11 passing.
- `uv run --group dev pytest -q tests/test_modules.py -k close_keys tests/test_deploy.py` should show
  R5 and R14 passing, with both of R14's parameters run and none skipped.
- `factory.py accept <NNN>` runs `checks.md`'s `docs-name-what-a-close-runs` and
  `needs-you-names-open-deploys`, and both should exit 0.

The person's, outside any requirement:

- **A real landing on a scratch host.** Use one whose base sets `land_deploy`, `close_cleanup` and
  `close_cleanup_runs = true`, and a ready change that sets `git.push = ["close"]`. Run
  `/sdlc-factory:land` and read the dialog. The question should carry the deploy clause, the
  cleanup clause and `what its changes set for a close to run taking effect as shown`. The preview
  should show `Cleanup after its close:` and `What a close runs, as it sets it:` with `git.push:
  unset → ["close"]`. Answer `no`.
- **`/sdlc-factory:autopilot --preview` on the same host.** The question should name the cleanup
  after the deploy.
- **`sdlc.py run-cases`, if the person wants the skills' cases on the land and autopilot skills.**
  It is a paid run and only theirs.


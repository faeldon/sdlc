VERDICT: PASS

## Notes

**Trust boundaries the diff touches.** I found no Critical, High or Medium findings.

1. **Records in the change's commit.** The new code reads files the change committed: `spec.md`, `runs/spec-draft.md`, `runs/costs.jsonl`, `decision*.md`, the builder reports and the restart records. Most of these were written by model agents, so they are untrusted.
   - **Close** reads them from the branch with `_branch_files()`. The **retrospective** reads them at the change's own commit with `_records_at()`.
   - Every git read is a list-argument `sdlc._git` call, with no shell. Each path is built as `<ref>:<folder>/<rel>`, and `rel` comes from `ls-tree` output under the folder. A crafted file name therefore can't become a git option or reach outside the tree (Tampering ruled out). No subprocess was added to `metrics.py` or `factory_records.py`, so both stay pure.
2. **Text from those records into an `Sdlc-*` trailer on a `Close` commit, which lands on the base branch.** This is the boundary that matters, because a bad value could inject trailer lines or leak spec text (Information disclosure, Tampering).
   - The model value goes through `_model_word()` (`[^A-Za-z0-9_.-]` becomes `-`), and the words are joined with `,`. A newline in `costs.jsonl`'s `model` can't add a trailer line.
   - `drift_ids` comes only from `requirements()` keys, which are always built as `f"R{digits}"`.
   - Every other field is an int.
   - Reasons, the Reconsider section, the draft and untestable text are only counted with regexes. They are never written out.
   - `test_the_spec_line_holds_no_text` pins this with a hostile model name (a space, `/`, `:`, `~`) and reasons that hold paths.
3. **Model output (`decision.md` reasons) as input to counting.**
   - The output is treated as data and only matched against `REQ_WORD_RE`.
   - It is limited to ids in the spec's or draft's requirement set, so an injected `R99` or ledger id isn't counted.
   - No `eval` or template rendering touches it.
4. **Close's availability (Denial of service), since `closing.py` is a sensitive path.** The edit is limited to `finish()`.
   - `_spec_trailer()` wraps all its work in `try/except Exception`, adds ` spec=failed` and returns None, so measuring still never refuses.
   - `spec_counts()` also catches every read itself.
   - A change can't use this to skip any control. The tier comes from its own intent and only decides whether the line is written.
5. **Hosts and pooling.** `spec_view()` runs only over `home`, and `hosts_figures()` and `_host_safe()` are untouched. No host's names or figures enter the new block.
6. **The retro report and the insight bundle (D2).**
   - The new `spec` key holds change names and numbers. Both are this repo's own and already appear elsewhere in the bundle.
   - `_lean_out()` strips per-change rows unless `--metrics` is given.
   - Nothing here is a secret, and the bundle stays local to the insight agent.

**Low or Info:**
- `metrics._drift()` runs `difflib.unified_diff` on the draft and the landed spec. Worst-case time on very large, highly different files grows faster than linearly, which could slow close or `retro`.
  - Only a change's own committed files can trigger it, and specs are small, so I'm not raising it as a finding.
  - If it ever matters, a size cap that writes `drift` as left out (never 0) would fit the contract.
- `_spec_text()` puts `model` values from `Close` trailers into a Markdown table. A hand-written `Sdlc-Spec` trailer holding `|` could break one row of the local report. That is cosmetic, not a security issue.

**Dependencies.** `difflib` is from the standard library, so there is no new package and no install script.

**Destructive operations.** None. The only write is the trailer, on the `Close` commit close already makes, behind its existing question.

**What I checked.**
- I read `intent.md`, `spec.md`, `decisions.md` (D1 and D2 have no security weight) and the full `scripts/` diff.
- I read `_model_word`, `_pairs`, `_branch_files`, `_records_at`, `measure_change`/`finish` and the R6 test.
- The build's gate record, `build/round-1.gate.md`, shows `./check.sh` passed with exit 0. I didn't run the gate.

**Done well:** every value that becomes a trailer field is sanitized, and a test pins it with deliberately hostile input. Citations are limited to ids in the spec's own set. The new close step follows the existing pattern: one `try`, a coverage word, and no line on failure.

# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3139574c-8331-446b-b966-0c4f6f0abb8d
Task: review

### Call 1

Command:
    cd .sdlc/work/642-evidence-informs-never-stops && ls; cat intent.md; cat spec.md 2>/dev/null | head -150; cat build/round-1.gate.md | head -30; cat checks.md; cat decisions.md 2>/dev/null | head -30
Exit: 0
Stages: 0 0
Output:
    mend session to rewrite the report, and a second failure in the round needs a paid reask. The guard
    was meant to keep a false claim of success (a red suite called green, stale text called gone) from
    reaching the reviewers and the person.

    An audit of every builder stop in history with mend cause `red-run`, `never-run` or `no-exit`
    (59 stops across 51 changes, plus 638, 639 and 640 on 2026-12-27: 62) found it never caught one:

    - 41 were true claims cited in a form the check couldn't read: a run behind a pipe or a `;` chain,
      a backgrounded run with no exit, grep's "found nothing" exit 1 cited without `! `, a deliberate
      red run to prove a test can fail followed by a green one in a wider run (640), a command under a
      `cd`-led chain.
    - 17 were the check misreading the record: 13 a command after a heredoc in the same call (fixed
      later by 352), and 607's two, where the record wrote a `git grep`'s exit 1 as 0, so a true "no
      stale docs" citation was refused and the change sent to a paid reask.
    - 3 can't be told, the refused report not kept; every sign points to a miscite.
    - 1 was false (431): a stale line still claiming a test failed after the person's fix made it pass.
      False in the safe direction; nothing broken would have reached review.

    ...
    </persisted-output>

### Call 2

Command:
    sed -n 30,200p intent.md; echo ====SPEC; cat spec.md; echo ===CHECKS; cat checks.md; ls build; head -20 build/round-1.gate.md
Exit: 0
Output:
      False in the safe direction; nothing broken would have reached review.

    Every one of those changes then passed its round gate and its reviewers. Each stop cost a mend
    (30 seconds to 11 minutes, about $0.15 to $0.20 apiece, on 2026-12-27) and some a full paid reask
    (431, 554, 607 twice). Meanwhile the rules have grown back after 550 cut them: 582, 607 and 611
    added pipes, chains and recorded stage exits, `evidence.py` is 1,763 lines again, and the builder's
    prompt carries a paragraph on how to cite. The round gate already runs the full suite on every
    build before any reviewer reads it, and the test reviewer already checks that tests can fail.

    The person's rule, from the discussion: working, high-quality code matters more than following a
    process step that adds no value to it. Showing proof is more valuable than only saying, but proof
    is neither necessary nor sufficient for working code; "shown, not said" is read that way.

    ## Outcome

    - No builder or resolver report is refused, and no change stops or is mended, for what its
      evidence citations say or how they are worded. `verdicts` never names a mend or a reask for
      evidence, and the evidence mend causes (`red-run`, `never-run`, `no-exit`, `part-run`) are no
    ...
    </persisted-output>

### Call 3

Command:
    grep -n '^## ' spec.md checks.md intent.md; wc -c spec.md; ls build; head -20 build/round-1.gate.md; cat checks.md
Exit: 0
Output:
    ## The docs drop the citation judge

    R13: only rewording the docs back to the judge could fail it.

    ```sh
    readme=$(tr -s '[:space:]' ' ' < plugins/factory/README.md)
    case "$readme" in *'**Shown, not said.** Working, high-quality code matters more than a step that adds nothing to it: proof of a claim is welcome, and never required'*) ;; *) echo "README principle"; exit 1;; esac
    for stale in 'cited as `$ <command>`' "a reply's citations" 'A citation of the command as it ran still matches' 'A citation the check refuses is a stop' 'a reply whose evidence fails'; do
      case "$readme" in *"$stale"*) echo "README still says: $stale"; exit 1;; esac
    done
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF '`record_findings`, beside them'
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'come only from changes built before 642'
    tr -s '[:space:]' ' ' < docs/RETRO-SCORECARD.md | grep -qF 'autonomy.record_findings'
    ! tr -s '[:space:]' ' ' < docs/FEATURES.md | grep -qF 'for the evidence check'
    ! tr -s '[:space:]' ' ' < .sdlc/REVIEW.md | grep -qF "evidence check's citations"
    ! tr -s '[:space:]' ' ' < plugins/factory/scripts/evidence.py | grep -qF 'cites commands in its'
    tr -s '[:space:]' ' ' < plugins/factory/scripts/evidence.py | grep -qF 'The record is written for the reviewers and the person'
    grep -qF 'for the reviewers and the person ' plugins/factory/scripts/evidence.py
    ```

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/642-evidence-informs-never-stops && sed -n 16,45p .sdlc/work/642-evidence-informs-never-stops/spec.md; sed -n 100,140p .sdlc/work/642-evidence-informs-never-stops/spec.md; git status --short | head -30; wc -l plugins/factory/scripts/evidence.py; cat .sdlc/work/642-evidence-informs-never-stops/decisions.md | head
Exit: 0
Stages: 0 0
Output:
     M tests/prompts/mend-builder.txt
     M tests/prompts/patch-mend-builder.txt
     M tests/prompts/reask-builder.txt
     M tests/test_evidence_record.py
     M tests/test_factory_agent.py
     M tests/test_factory_depth.py
     M tests/test_modules.py
     M tests/test_patch_round.py
     M tests/test_retro.py
     M tests/test_skills.py
    ?? .sdlc/work/642-evidence-informs-never-stops/
         870 plugins/factory/scripts/evidence.py
    # Decisions

    - [ ] D1 (builder round 1, default): R5 says four behaviour tests pass "with their assertions unchanged", but two of them also assert the builder's side of the citation judge, which R1, R10 and R12 remove. I kept every behaviour-check asser
      - OPTION: keep the behaviour assertions, change the builder halves — the behaviour check stays pinned as R5 asks, and R1, R10 and R12 hold; R5's wording is met for the behaviour role alone
      - OPTION: leave both tests exactly as they were — meets R5's words, but keeps `never_ran_findings` and the "Run each command named again" mend, against R1, R10 and R12
      - OPTION: split each into a behaviour test and a builder test — same result as the first, with more test renames
      - WHY: R5 is about the behaviour role, so its assertions are the ones to keep word for word
      - REASON: spec

### Call 5

Command:
    uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_evidence_record.py tests/test_patch_round.py tests/test_factory_agent.py tests/test_retro.py tests/test_modules.py 2>&1 | tail -8; git grep -n -E '^(def )?(cited_commands|citations_digest|never_ran_findings|_expected_run|CITED_[A-Z_]+|READ_NOT_RUN|replaced_digest|never_ran_line)\b' -- plugins/factory/scripts scripts | head; git grep -c 'record_findings' -- scripts docs | head
Exit: 0
Stages: 0 0
Output:
    ........................................................................ [ 59%]
    ........................................................................ [ 67%]
    ........................................................................ [ 74%]
    ........................................................................ [ 81%]
    ........................................................................ [ 89%]
    ........................................................................ [ 96%]
    ..............................                                           [100%]
    966 passed in 262.62s (0:04:22)
    docs/REFERENCE.md:1
    docs/RETRO-SCORECARD.md:1
    scripts/retro.py:5
    scripts/run_records.py:5

### Call 6

Command:
    for f in reviewer-code reviewer-test approver; do echo $f; tr -s '[:space:]' ' ' < plugins/factory/agents/$f.md | grep -o -E 'never a refusal of how the report is worded|named with the record|a claim in the report the record contradicts is a finding weighed like any other|build/<kind>-<n>.evidence.md' | sort -u | wc -l; done; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -c -F '**Shown, not said.** Working, high-quality code matters more than a step that adds nothing to it: proof of a claim is welcome, and never required'; grep -c -E 'cite a green run|cited negated|run that command again unpiped|Run each command named again|cite the search|\$ <command>' plugins/factory/agents/builder.md plugins/factory/agents/resolver.md plugins/factory/prompts/*.md; tr -s '[:space:]' ' ' < plugins/factory/prompts/mend.md | grep -c -F 'Run what your report rests on, then reply again, the whole reply, ending with ## Evidence saying what you ran and what it showed.'; tr -s '[:space:]' ' ' < plugins/factory/skills/build/SKILL.md | grep -c -F 'a report whose session ran nothing or whose evidence record is missing'
Exit: 0
Output:
    plugins/factory/prompts/build.md:0
    plugins/factory/prompts/common.md:0
    plugins/factory/prompts/decided.md:0
    plugins/factory/prompts/fix.md:0
    plugins/factory/prompts/land-arbitrate.md:0
    plugins/factory/prompts/land-checks.md:0
    plugins/factory/prompts/land-review.md:0
    plugins/factory/prompts/marshal.md:0
    plugins/factory/prompts/mend.md:0
    plugins/factory/prompts/orienting.md:0
    plugins/factory/prompts/patch-review.md:0
    plugins/factory/prompts/patch.md:0
    plugins/factory/prompts/reask.md:0
    plugins/factory/prompts/resolve.md:0
    plugins/factory/prompts/review.md:0
    plugins/factory/prompts/rework.md:0
    plugins/factory/prompts/spec.md:0
    plugins/factory/prompts/train-resolve.md:0
    1
    1


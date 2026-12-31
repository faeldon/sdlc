# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 7b0bc519-b56a-4b87-8d97-71ee6af2bd22
Task: land-review

### Call 1

Command:
    ls .sdlc/work/769-trial-code-review-beside-ours .sdlc/work/769-trial-code-review-beside-ours/build; git diff --stat 06c6066c0faf3f595d99fc25cef7d3a471c41927...HEAD | tail -20; cat .sdlc/work/769-trial-code-review-beside-ours/checks.md
Exit: 0
Output:
    grep -qzE 'after[[:space:]]+30[[:space:]]+counted[[:space:]]+changes[[:space:]]+or' .sdlc/factory.toml
    grep -qzE 'The[[:space:]]+person[[:space:]]+decides[[:space:]]+what[[:space:]]+stays' .sdlc/factory.toml
    grep -qzE 'and[[:space:]]+\[trial\][[:space:]]+differ[[:space:]]+from[[:space:]]+the[[:space:]]+defaults' .sdlc/factory.toml
    ```

    ## The trial's docs

    R21: the factory README's bullet, commented key and *Mechanism* paragraph, CONTRIBUTING.md's
    *Layout* row, and FEATURES.md's `trial` entry and build entry; only removing a doc line could fail
    it.

    ```sh
    grep -qzE -- '-[[:space:]]+\*\*A[[:space:]]+trial:[[:space:]]+`/code-review`[[:space:]]+beside[[:space:]]+our[[:space:]]+code[[:space:]]+reviewer' plugins/factory/README.md
    grep -qzE '#[[:space:]]+code-review[[:space:]]+=[[:space:]]+true' plugins/factory/README.md
    grep -qzE 'lives[[:space:]]+in[[:space:]]+`scripts/trial.py`' plugins/factory/README.md
    grep -qzE '\|[[:space:]]+`plugins/factory/scripts/trial.py`[[:space:]]+\|' docs/CONTRIBUTING.md
    grep -qzE -- '-[[:space:]]+\*\*`trial`\*\*:' docs/FEATURES.md
    grep -qzE 'round[[:space:]]+1[[:space:]]+runs[[:space:]]+`/code-review`[[:space:]]+beside[[:space:]]+the[[:space:]]+code[[:space:]]+reviewer[[:space:]]+too' docs/FEATURES.md
    grep -qzE '`command:code-review`[[:space:]]+\(keep\)' docs/FEATURES.md
    ```

### Call 2

Command:
    head -30 .sdlc/work/769-trial-code-review-beside-ours/build/land-1.gate.md; ls .sdlc/work/769-trial-code-review-beside-ours/reviews/*; grep -n "factory.py trial\|trial" .sdlc/work/769-trial-code-review-beside-ours/spec.md | head -40; git status --short | head
Exit: 0
Stages: 0 0
Output:
    96:`test_the_arbiter_is_not_told_who_raised_what` fails if the prompt holds `code-review` or `trial`, if the order follows the source, or if a deny rule is missing.
    103:`spec` means true, but against the spec or a recorded answer. Marks are read in `run_records.py` (`trial_marks()`). With the round's trial reading given, `read_verified()` adds each missing or wrong mark to its problems, so the arbiter'
    119:`test_the_trial_ends_by_itself_at_30_counted_or_150_dollars` covers both limits, in-flight changes holding places, and a dropped change.
    121:R15. The trial's identity is the hash of `TRIAL_CHANGES`, `TRIAL_SPEND`, `TRIAL_KEEP_AT` (5), `TRIAL_SAMPLE` (40), `TRIAL_DISAGREE` (8 of 40), `TRIAL_MODELS`, `TRIAL_EFFORT` and `/code-review`'s invocation (R6). A record or cost row wit
    123:R16. `factory.py trial` reads and writes nothing. For `code` and `code-review` it prints:
    136:It prints as text, and as JSON with `--json`. `test_the_report_counts_each_reviewer_from_history_and_open_folders` builds the report from a scratch repo's landed and open changes. `trial` is in `HELP_ORDER`.
    138:R17. The report gives a result only once 30 changes count. It keeps each reviewer that alone found at least 5 important problems (`keep both`, `keep code`, `keep code-review`). If neither reviewer did, it keeps the cheaper one by mean c
    140:R18. `factory.py trial --sample` prints a sample of up to 40 `code` findings of counted rounds, half kept and half dropped where there are enough. The draw uses a seed taken from the identity, so it is the same each time.
    141:- **What each finding shows:** an id (`S1`…), the change, its commit, the `HEAD` and `runs/trial.diff` to rebuild round 1's code from, and the round's other `code` findings, so joins can be judged.
    146:R19. The result is only printed: no code reads it to change a reviewer, a model, `reviewers` or `[light]`. The `checks.md` section *Nothing acts on the trial's result* runs `git grep` to show that the result function is called only from
    148:R20. This repo turns the trial on. `.sdlc/factory.toml` has `[trial]` with `code-review = true`, and a comment saying how the trial ends and that the person decides what stays. The header comment's list of tables that differ from the de
    151:- **The factory README:** a bullet in *Rounds that converge* for the trial (who runs, in what order, on what, how it ends, what it writes), the commented key in *Configuration*, and `trial.py` in *Mechanism*;
    152:- **`docs/CONTRIBUTING.md`:** a row for `trial.py` in *Layout*;
     M .sdlc/work/769-trial-code-review-beside-ours/build/land-accept.md
     M .sdlc/work/769-trial-code-review-beside-ours/runs/land-step.md
     M .sdlc/work/769-trial-code-review-beside-ours/runs/land-times.jsonl
     M .sdlc/work/769-trial-code-review-beside-ours/runs/machine-use.jsonl
     M .sdlc/work/769-trial-code-review-beside-ours/runs/reviewer-behaviour.sessions
     M .sdlc/work/769-trial-code-review-beside-ours/runs/session-start.jsonl
    ?? .sdlc/work/769-trial-code-review-beside-ours/build/land-1.gate.md

### Call 3

Command:
    F=plugins/factory/scripts/factory.py; uv run --quiet --script $F trial 2>&1 | head -50; echo EXIT $?; uv run --quiet --script $F trial --json 2>&1 | head -c 600; echo; uv run --quiet --script $F trial --sample 2>&1 | head -15; uv run --quiet --script $F config 2>&1 | grep -i trial
Exit: 0
Stages: 0 0
Output:
        },
        "code-review": {
          "alone": 0,
          "both": 0,
          "false": 0,
          "minor": 0,
          "spec": 0,
          "usd": 0.0,
          "seconds": 0.0,
          "sent": 0,
          "rework_usd": 0.0
        }
      },
      "arbiter": {
        "usd": 0.0,
        "seconds": 0.0
      },

    The /code-review trial's blind sample (2f7acd26179d966a): 0 findings.
        "trial is read from the base branch's .sdlc/factory.toml: this checkout's [trial] applies once it lands"

### Call 4

Command:
    grep -A8 -x '\[trial\]' .sdlc/factory.toml; grep -n "trial" .sdlc/factory.toml | head; grep -cE '(^|[^`.a-z_])trial\.result\(' plugins/factory/scripts/factory.py; grep -rlE --include='*.py' '(^|[^`.a-z_])trial\.result\(' plugins scripts; grep -nE '(^|[^`._a-zA-Z])result\(' plugins/factory/scripts/trial.py | grep -v 'def result(' | head
Exit: 0
Stages: 0 1 0
Output:
    [trial]
    # 769: /code-review beside our code reviewer, both on Opus, in each change's first full review
    # round, with the arbiter blind to who raised what. It ends by itself after 30 counted changes or
    # $150 of the trial's own reviewer and arbiter spend; `factory.py trial` shows the figures and the
    # rule's result. The person decides what stays: nothing removes a reviewer by itself.
    code-review = true
    2:# [models] and [trial] differ from the defaults. The machine's budget is the default, [machine]
    25:# A one-window trial, from the retrospective of 2026-11-20: the approver reads and decides without
    32:[trial]
    35:# $150 of the trial's own reviewer and arbiter spend; `factory.py trial` shows the figures and the
    1
    plugins/factory/scripts/factory.py

### Call 5

Command:

    grep -qzE -- '-[[:space:]]+\*\*A[[:space:]]+trial:[[:space:]]+`/code-review`[[:space:]]+beside[[:space:]]+our[[:space:]]+code[[:space:]]+reviewer' plugins/factory/README.md; echo a$?
    grep -qzE '#[[:space:]]+code-review[[:space:]]+=[[:space:]]+true' plugins/factory/README.md; echo b$?
    grep -qzE 'lives[[:space:]]+in[[:space:]]+`scripts/trial.py`' plugins/factory/README.md; echo c$?
    grep -qzE '\|[[:space:]]+`plugins/factory/scripts/trial.py`[[:space:]]+\|' docs/CONTRIBUTING.md; echo d$?
    grep -qzE -- '-[[:space:]]+\*\*`trial`\*\*:' docs/FEATURES.md; echo e$?
    grep -qzE 'round[[:space:]]+1[[:space:]]+runs[[:space:]]+`/code-review`[[:space:]]+beside[[:space:]]+the[[:space:]]+code[[:space:]]+reviewer[[:space:]]+too' docs/FEATURES.md; echo f$?
    grep -qzE '`command:code-review`[[:space:]]+\(keep\)' docs/FEATURES.md; echo g$?
    grep -A6 -x '\[trial\]' .sdlc/factory.toml | grep -qx 'code-review = true'; echo h$?
    grep -E '^def |(^|[^`.a-z_])trial\.result\(' plugins/factory/scripts/factory.py | grep -B1 -E 'trial\.result\(' | grep -qF 'def cmd_trial('; echo i$?
    uv run --quiet --script plugins/factory/scripts/factory.py verdicts --help >/dev/null 2>&1; echo v$?
Exit: 0
Output:
    a0
    b0
    c0
    d0
    e0
    f0
    g0
    h0
    i1
    v0

### Call 6

Command:
    grep -E '^def |(^|[^`.a-z_])trial\.result\(' plugins/factory/scripts/factory.py | grep -B1 -E 'trial\.result\(' ; grep -n 'trial\.result(' plugins/factory/scripts/factory.py
Exit: 0
Output:
        said = trial.result(out)
    14679:    printed and nothing reads it (R19): `trial.result()` is called here alone."""
    14692:    said = trial.result(out)

### Call 7

Command:
    sed -n 14670,14694p plugins/factory/scripts/factory.py; grep -n 'def cmd_trial' plugins/factory/scripts/factory.py
Exit: 0
Output:
    def cmd_trial(root: Path, as_json: bool = False, blind: bool = False) -> int:
        """The `/code-review` trial's report (769 R16, R17), or with `blind` its sample (R18):
        read-only, from the run's records alone (`trial.report()`, `trial.sample()`). Its result is
        printed and nothing reads it (R19): `trial.result()` is called here alone."""
        if blind:
            drawn = trial.sample(root)
            if as_json:
                return emit({"identity": trial.IDENTITY, "sample": drawn})
            print(f"The /code-review trial's blind sample ({trial.IDENTITY}): {len(drawn)} findings.")
            for e in drawn:
                print(f"\n{e['id']}. {e['change']} (commit {e['commit'] or 'not landed'}; round 1 "
                      f"rebuilt from {e['head']} with {e['diff']}): {e['text']}")  # fmt: skip
                for other in e["others"]:
                    print(f"   beside it: {other}")
            return 0
        out = trial.report(root)
        said = trial.result(out)
        if as_json:
            return emit({**out, **said})
    14676:def cmd_trial(root: Path, as_json: bool = False, blind: bool = False) -> int:

### Call 8

Command:
    grep -E '^def |(^|[^`.a-z_])trial\.result\(' plugins/factory/scripts/factory.py | grep -n -B2 'trial\.result(' ; grep -c '^def cmd_trial' plugins/factory/scripts/factory.py; grep -n '^def ' plugins/factory/scripts/factory.py | awk -F: '$1>14670 && $1<14700'
Exit: 0
Stages: 0 0
Output:
    1:    said = trial.result(out)
    1
    14671:def cli_escapes(root: Path, args) -> int:
    14676:def cmd_trial(root: Path, as_json: bool = False, blind: bool = False) -> int:

### Call 9

Command:
    which grep; grep --version | head -1; grep -E '^def |(^|[^`.a-z_])trial\.result\(' plugins/factory/scripts/factory.py | wc -l; grep -E '^def |zzzz' plugins/factory/scripts/factory.py | wc -l; grep -E '^def |(^|x)trial\.result\(' plugins/factory/scripts/factory.py | wc -l;  git show HEAD:.sdlc/work/769-trial-code-review-beside-ours/checks.md | head -0; cat .sdlc/work/769-trial-code-review-beside-ours/build/land-accept.md | head -40
Exit: 0
Stages: 0 0
Output:
    - Nothing acts on the trial's result: exit 0, passed, 0.1s
        (no output)
    - The trial is on here: exit 0, passed, 0.0s
        (no output)
    - The trial's docs: exit 0, passed, 0.0s
        (no output)

    ## Attempt 3

    Verdict: PASS
    Build: 11f9d7f5739e67f7
    By: train

    - Nothing acts on the trial's result: exit 0, passed, 0.1s
        (no output)
    - The trial is on here: exit 0, passed, 0.0s
        (no output)
    - The trial's docs: exit 0, passed, 0.0s
        (no output)

### Call 10

Command:
    /usr/bin/grep -E '^def |(^|[^`.a-z_])trial\.result\(' plugins/factory/scripts/factory.py | /usr/bin/grep -B1 -E 'trial\.result\(' | /usr/bin/grep -F 'def cmd_trial(' ; echo $?
Exit: 0
Output:
    def cmd_trial(root: Path, as_json: bool = False, blind: bool = False) -> int:
    0


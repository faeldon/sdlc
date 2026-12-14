# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 4cbd115f-c74d-4eeb-85cf-5233bd179214
Task: review

### Call 1

Command:
    ls -R .sdlc/work/373-round-gate-narrows && git log --oneline -8 && git status --short && echo "$SDLC_CPUS"
Exit: 0
Output:
    reviewer-test.sessions
    spec-draft.md
    spec-questions.md
    spec-writer.sessions
    step.md
    4b8ad63d Close 372-record-the-machine
    c3b5c6e2 Record the machine each change ran on, so the retrospective compares durations like with like
    1358bf70 Close 371-undone-notes-as-nits
    f8de5461 The approver files nit-sized undone notes as nits, and the factory offers them to the next change on their paths
    46f743f3 Close 370-gates-share-the-turn
    e0c17982 Let gates admitted by measured fit share or skip the gate turn
    f870aba5 File 2026-12-14-21
    a2c0b9a4 File 2026-12-14-20
     M .sdlc/round-tests.py
     M tests/test_round_tests.py
     M tests/test_windows.py
    ?? .sdlc/round-corpus.json
    ?? .sdlc/round-corpus.py
    ?? .sdlc/work/373-round-gate-narrows/
    1

### Call 2

Command:
    git diff --stat HEAD && wc -l .sdlc/round-tests.py tests/test_round_tests.py && cat .sdlc/work/373-round-gate-narrows/plan.md | tail -40 && cat .sdlc/work/373-round-gate-narrows/notes.md && cat round-check.sh
Exit: 0
Output:
      fi
    done <<< "$SDLC_CHANGED"
    if (( ${#py[@]} )); then
      uv run --quiet --group dev ruff check --force-exclude "${py[@]}"
      uv run --quiet --group dev ruff format --check --force-exclude "${py[@]}"
    fi

    # The tests `.sdlc/round-tests.py` picks for the changed paths, the always-run set among them, or
    # `tests/` for all. No tolerance for pytest's exit 5, as in `check.sh`.
    picked=$(uv run --quiet --script .sdlc/round-tests.py)
    tests=()
    while IFS= read -r path; do
      if [[ -n "$path" ]]; then
        tests+=("$path")
      fi
    done <<< "$picked"
    uv run --quiet --group dev pytest -q -n "${SDLC_CPUS:-auto}" "${tests[@]}"

    claude plugin validate --strict .
    claude plugin validate --strict plugins/factory

### Call 3

Command:
    grep -n "def main" -A45 .sdlc/round-tests.py; sed -n '/^"""/,/^"""$/p' .sdlc/round-tests.py; ls /tmp/tmp.* 2>/dev/null | head
Exit: 0
Output:
      `tests/`) runs the tests naming the path, its file name, or a
      folder name below its top level (`ship` in `skills/ship/SKILL.md`; `plugins/factory/` removed
      first), never the top-level folder's (`docs`); and the tests whose code lists a checkout folder
      holding it (`lists()`: `glob`, `rglob`, `iterdir`, `os.walk`, …, the folder read as an argv
      is, a scratch folder such as `tmp_path` listing nothing, and a part, a pattern or a listed
      name it can't read any folders or files under what it can), itself or through a tests'
      helper's function it reads (`helper_listers()`). A path below the top level whose file name
      another tracked path shares (`plugins/factory/README.md`, `README.md`) matches its name only
      in a test reading it by its path (`_shared_name_read()`): a string constant naming its parent
      folder or ending in `<parent>/<name>`, or the name joined onto a module's own folder, itself
      or through a tests' helper's function it reads (`helper_path_readers()`).
    - `ALWAYS` runs every time.

    It runs nothing but `git`, and writes nothing. What it reads from a file's text is cached
    in-process on that text alone, and what it reads from the whole checkout on every text it read,
    never on a path, a time or a git call, so a second selection on the same tree parses nothing and a
    changed file is read anew. `.sdlc/round-corpus.py` draws the real gate failures it is checked
    against from history.
    """
    (eval):1: no matches found: /tmp/tmp.*

### Call 4

Command:
    S=$(mktemp -d) && git clone -q --shared . "$S/repo" && cat > "$S/replay.sh" <<'EOF'
    set -e
    W="$PWD"
    R="$(dirname "$0")/repo"
    for c in c02ef28b 46f743f3 1358bf70 4b8ad63d; do
      git -C "$R" checkout -q "$c^1"
      changed=$(git -C "$R" diff --name-only "$c^1^" "$c^1" | grep -v '^\.sdlc/work/')
      (cd "$R" && SDLC_FORK="$c^1^" SDLC_CHANGED="$changed" uv run --quiet --script "$W/.sdlc/round-tests.py" > ../pick.txt)
      echo "$c picked $(wc -l < "$R/../pick.txt" | tr -d ' ') first=$(head -1 "$R/../pick.txt")"
    done
    git -C "$R" checkout -q 4b8ad63d
    for p in templates/spec.md templates/plan.md plugins/factory/README.md README.md; do
      (cd "$R" && SDLC_FORK=HEAD SDLC_CHANGED="$p" uv run --quiet --script "$W/.sdlc/round-tests.py" > ../pick.txt)
      echo "$p picked $(wc -l < "$R/../pick.txt" | tr -d ' ')"
      case "$p" in templates/*) grep -E 'test_factory_(depth|loop|decisions)\.py' "$R/../pick.txt";; plugins/*) grep -E 'test_factory_(docs|depth)\.py' "$R/../pick.txt";; esac
    done
    EOF
    echo "$S"
Exit: 0
Output:
    <tmp>/tmp.3R0f2s1inh

### Call 5

Command:
    S=<tmp>/tmp.3R0f2s1inh; bash "$S/replay.sh"
Exit: 0
Output:
    c02ef28b picked 26 first=tests/test_autopilot.py
    46f743f3 picked 56 first=tests/test_acceptance.py
    1358bf70 picked 66 first=tests/test_acceptance.py
    4b8ad63d picked 67 first=tests/test_acceptance.py
    templates/spec.md picked 16
    tests/test_factory_decisions.py
    tests/test_factory_depth.py
    tests/test_factory_loop.py
    templates/plan.md picked 16
    tests/test_factory_decisions.py
    tests/test_factory_depth.py
    tests/test_factory_loop.py
    plugins/factory/README.md picked 36
    tests/test_factory_depth.py
    tests/test_factory_docs.py
    README.md picked 53

### Call 6

Command:
    S=<tmp>/tmp.3R0f2s1inh; uv run --quiet --script .sdlc/round-corpus.py > "$S/corpus.json" && diff "$S/corpus.json" .sdlc/round-corpus.json
Exit: 0
Output:
    round-corpus: dropped 0: test file gone
    round-corpus: dropped 0: definitions gone

### Call 7

Command:
    uv run --group dev pytest -q -n 1 tests/test_round_tests.py tests/test_windows.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 19%]
    ........................................................................ [ 39%]
    ........................................................................ [ 59%]
    ........................................................................ [ 79%]
    ........................................................................ [ 99%]
    ...                                                                      [100%]
    363 passed in 49.33s


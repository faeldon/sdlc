# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A builder's or a resolver's reply cites commands in its `## Evidence`, and the script checks each against this record's last run of it; a behaviour reviewer's record is judged alone, by what it ran. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d028a445-5971-4b39-bf03-f84929e4b183
Task: land-review

### Call 1

Command:
    ls .sdlc/work/612-tracker-sends-bodies-as-bytes .sdlc/work/612-tracker-sends-bodies-as-bytes/build; cat .sdlc/work/612-tracker-sends-bodies-as-bytes/intent.md; cat .sdlc/work/612-tracker-sends-bodies-as-bytes/checks.md; git diff 19c9fa89059f9ad20d7a009f99b75380b3d3686b...HEAD --stat
Exit: 0
Output:
     .../reviews/round-1/security.md                    |  22 ++
     .../reviews/round-1/test.md                        |  21 ++
     .../runs/approver.sessions                         |   1 +
     .../runs/builder.sessions                          |   1 +
     .../runs/costs.jsonl                               |   7 +
     .../runs/land-step.md                              |   7 +
     .../runs/land-times.jsonl                          |   1 +
     .../runs/machine-use.jsonl                         |  34 +++
     .../612-tracker-sends-bodies-as-bytes/runs/owed.md |   5 +
     .../runs/ready-waits.jsonl                         |   1 +
     .../runs/reviewer-behaviour.sessions               |   1 +
     .../runs/reviewer-code.sessions                    |   1 +
     .../runs/reviewer-docs.sessions                    |   1 +
     .../runs/reviewer-security.sessions                |   1 +
     .../runs/reviewer-test.sessions                    |   1 +
     .../runs/session-start.jsonl                       |   7 +
     .../612-tracker-sends-bodies-as-bytes/runs/step.md |   6 +
     scripts/trackers/github.py                         |  17 +-
     tests/test_windows.py                              |  41 +++
     32 files changed, 899 insertions(+), 3 deletions(-)

### Call 2

Command:
    git diff 19c9fa89059f9ad20d7a009f99b75380b3d3686b...HEAD -- scripts tests; head -30 .sdlc/work/612-tracker-sends-bodies-as-bytes/build/round-1.gate.md; uv run --group dev pytest tests/test_windows.py -q -k "gh or tracker or bytes" 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 428.8
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:publish
          ❯ skills: sdlc:release
          ❯ skills: sdlc:retro
          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
          ❯ skills: sdlc:spec
          ❯ skills: sdlc:status
          ❯ skills: sdlc:triage
          ❯ skills: sdlc:uninstall
          ❯ skills: sdlc:update
    ........                                                                 [100%]
    8 passed, 369 deselected in 0.54s

### Call 3

Command:
    grep -n "TimeoutExpired" scripts/trackers/github.py scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
    scripts/trackers/github.py:288:                except (OSError, subprocess.TimeoutExpired):
    scripts/trackers/github.py:308:        except subprocess.TimeoutExpired:
    scripts/trackers/github.py:336:        except subprocess.TimeoutExpired:
    scripts/closing.py:1991:    except subprocess.TimeoutExpired as e:
    scripts/closing.py:1999:    """What a timed-out run captured, as text: `TimeoutExpired` holds bytes whatever the text
    scripts/closing.py:2019:    except subprocess.TimeoutExpired:
    scripts/retro.py:300:        except subprocess.TimeoutExpired:
    scripts/retro.py:6684:    except subprocess.TimeoutExpired:
    scripts/retro.py:7185:    except subprocess.TimeoutExpired:
    scripts/sdlc.py:3709:    except subprocess.TimeoutExpired as e:


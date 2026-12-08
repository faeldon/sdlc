VERDICT: PASS

## Notes

I found no Critical or High problems. The change only adds a signal, an exclusion and some reworded stop text. The one new place it writes is `_say_fixed()`, which amends the change's own landing commit. That amend runs with no shell, and the message goes in on stdin.

**Trust boundaries checked (STRIDE)**
- **Reviewer output going into the preview and the offer** (`kept_at_landing()`, `land_shown()`): the CHANGE lines come from a model, so they can't be trusted. Each line has its whitespace collapsed (`" ".join(...split())`) before it goes into the preview, so a reviewer can't fake a heading, a `Kept by…` block or another change's lines inside `shown`. The offer only goes to the builder after the person answers `yes, with a change` and accepts or edits the words. Those words go into `decisions.md` through the skill's `Write`. `--fix` carries only the id, so no words reach a command line, and `test_the_land_skill_passes_a_fixs_id_never_its_words` still holds.
- **Commit message** (`_say_fixed()`): the ask's words are put on one line inside a paragraph of their own, placed before the last paragraph. That means they can't add a new paragraph or a trailer, and they can't push `Sdlc-Landed:` out of the trailer paragraph. `Fixed while landing (land-k):` has spaces and parentheses in it, so git won't read it as a trailer key. The call is `git commit --amend -F -` with `input=` and `encoding="utf-8"`, and it runs in the same root, with the same inherited environment, as `_amend_record()`'s amend. Like that amend, it doesn't pass `--no-verify`, so it doesn't change how hooks behave. It only runs after `_amend_record()` has confirmed that HEAD is the landing commit, and it never pushes.
- **Escalation of privilege / self-approval**: the change makes landing stricter. Before, a change whose review kept something and that had no other signal could land with `clear` and approve itself (`by=auto`). Now that change always gets the `kept` signal, or is excluded once it has already been tried. Autopilot can't ask for a fix, because `--fix` needs `--by person`, and the new kind adds to its risk budget at the default weight.
- **Tampering with `reviews/land-*`**: `kept_at_landing()` and `_fix_tried()` read `verified.md` and the replies without checking the records ledger. A forged `- KEPT:` line can only add a signal or an exclusion, which makes landing stricter. A newer round that a builder session forged could hide the `kept` offer. Even then, the round after the fix is still reviewed fresh, at the run's depth, and none of the gate, build or accept verdicts depend on these files. That is Info only, with no fix needed.
- **Decision D1** (`land --close` still refuses a fix under `by=auto`): leaving it as it is keeps an existing control in place, and I agree with that default.

**Low**
- `_say_fixed()` calls `subprocess.run` directly, unlike `factory._git`, which also catches `FileNotFoundError`. If git were missing, it would raise an error instead of returning a reason. It's unreachable in practice, because `_amend_record()` has just run git.

**What I checked and ran**
- I read `intent.md`, `spec.md`, `decisions.md`, the full diff of `landing.py`, the land skill and the README, and how `_amend_record()` and `factory._git` call git.
- The gate record `build/round-1.gate.md` shows PASS (`./check.sh`, exit 0).
- I ran `pytest tests/test_land.py -k "said_in_the_commit or kept_at_landing or points_back"`: 3 passed.

**Done well:** the commit message goes in on stdin, never as an argument; the offer always comes from the script; and a kept change gets only one fix before it goes to the person, so the factory can't fix the same change again and again.

VERDICT: PASS

## Notes

**Trust boundaries.** This change puts more of one untrusted input into two places. The approver model writes `decision.md`, and its `- RECOVER:` items now reach (a) the landing's `recover` / `land_shown` preview, which the person approves, and (b) the commit message from `land_message()`, which later readers parse for `Sdlc-*` trailers. No shell, path or `eval` sink is involved: the subjects go only to `fnmatch` and `startswith` in `risk_paths()`, and the text goes only into strings. I went through STRIDE for this boundary. Spoofing and tampering are possible against the commit's trailers (Medium, below). Elevation would mean a weaker irreversible-path gate; it isn't weaker (below). Denial of service is possible through brace expansion (Low).

**Medium: a step line can forge an `Sdlc-*` trailer in the landing commit.**
- Where: `plugins/factory/scripts/landing.py`, `read_recover()` / `recover_item()` and `land_message()`.
- What happens: step lines are dedented and given two leading spaces. `metrics.parse_trailers()` strips every line of the body before matching `^Sdlc-…:`. So a step written as `Sdlc-Findings: blocking=0 fixed=0` under an item is read as a trailer on the change's own commit. `land_message` deliberately writes no `Sdlc-Findings`, so the forged line becomes the record that `sdlc.py`'s closed-change walk (`rec["findings"]`) and retro read.
- Proof: I ran a body built that way through `parse_trailers`. It returned `findings: {blocking: 0, fixed: 0}`.
- What is not affected:
  - A forged `Sdlc-Landed` loses, because the real one comes last and wins.
  - `Sdlc-Triaged` can't be forged, because `_verdicts()` runs `git log --grep=^Sdlc-Triaged:`, and an indented line doesn't match.
  - Before this change it was impossible: each item was one line starting with `- `.
- Why Medium, not High: a model has to write the line, the person sees it in the preview before approving, and the damage is limited to retro's figures.
- Fix: in `read_recover()`, send an item to `unread` (so it is refused, quoting its line) when any line under it, stripped, matches `^Sdlc-[A-Za-z]+:`. Add a test for it. Alternatively, have `parse_trailers` read only the final paragraph, but that is a wider change than this one.

**Low: brace expansion has no bound.** `recover_subjects()` expands every `{…}` group, so a subject with n two-way groups produces 2^n paths. A malformed or hostile approver line with about 30 groups would hang `land-check`. Fix: cap the expansion (for example at 256 paths) and treat a subject over the cap as unreadable (return `None`), so the refusal quotes it.

- NIT: plugins/factory/scripts/landing.py:384: brace expansion in `recover_subjects()` has no cap; a subject with many `{a,b}` groups grows exponentially; return None past a fixed count so the refusal quotes it {robustness S med}

**What holds:**
- **The irreversible-path gate isn't weakened.** These subjects cover nothing:
  - an unbalanced bracket (`None`)
  - `{,}`, which expands to empty strings that neither `in` nor `fnmatch` matches
  - a lone `(note)`, which is stripped to nothing and skipped

  An item with no way back on its line and nothing under it is refused (`unread` → `excluded`), and coverage is still computed per path. A note in brackets after a path now covers that path, which is the intended widening. A bare `*` already covered everything before this change.
- **The preview matches the commit.** Both are built from `read_recover()`, so the person approves the same steps that get committed. Blank lines are dropped from items, so a step can't start a new paragraph and get past the real trailer block.
- **The new refusal text** quotes the approver's subject inside backticks and is only displayed or returned as data; nothing executes it.
- **No new dependency, secret or destructive operation.** D1 (list every uncovered path) carries no security risk.

**What I checked:** I read the intent, `decisions.md`, the diff (`approver.md`, `factory.py` `RECOVER_RE`, `landing.py`), `risk_paths()`, `land_message()`, `metrics.parse_trailers()`, `_verdicts()`, and the readers of `landed` and `findings` in `closing.py` and `sdlc.py`. The gate record `build/round-1.gate.md` is PASS (`./check.sh`, exit 0). The only thing I ran was a `parse_trailers` check on a hand-built commit body, isolated with `-I`.

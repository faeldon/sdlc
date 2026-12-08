---
id: 320
slug: ugrep-o-ext
tier: 1
impact: patch
stage: shipped
created: 2026-12-08
opened: 2026-12-08T01:05Z
updated: 2026-12-08
shipped: 2026-12-08
idea: 2026-11-21-24
depends_on:
serves: [O3]
origin: self
---

# 320 — The read-only check lets ugrep's `-O EXT` through, and still refuses BSD grep's `-O`

> Stage 1: why this change is worth making, in its originator's words. Read by `/sdlc:spec` at
> Tier 2, or by plan mode at Tier 1; `/sdlc:status` counts the open questions not yet struck.

## Problem

`read_only_command()` in `plugins/factory/scripts/landing.py` decides which acceptance-check
commands may run with no prompt. It refuses every grep flag in `GREP_FOLLOWS` (`R`, `S`, `O`),
because BSD grep's `-O` follows symlinks and so could read outside the checkout. ugrep's `-O EXT`
means something harmless (search files by extension), but the check sees only `grep`, so a
ugrep check is refused too and stops for the person. That is overly strict, not a hole
(2026-11-21-24, left by 212-landing-gaps).

## Outcome

- A grep command whose binary is proven to be ugrep may use `-O EXT` and still pass the read-only
  check; the proof is one the check can make without running anything a check names (for example,
  the command word itself is `ug`/`ugrep`, or a resolved path to the ugrep binary).
- Every grep that can't be proven ugrep refuses `-O` as today, as do `-R`, `-S` and the long
  `--dereference-*` forms for every grep.
- A test for each: ugrep's `-O EXT` passes, BSD's `-O` (and an unproven `grep -O`) is refused.
- **Moves O3:** one fewer stop for a host whose checks use ugrep.

## Affected

- **Area:** the read-only check the landing and the build's `precheck` use
- **Files & components:** `plugins/factory/scripts/landing.py` (`read_only_command()`,
  `GREP_FOLLOWS`), its tests
- **Downstream:** which acceptance checks run with no prompt, at the build and at the landing
- **Contracts:** `landing.py` is `[review] sensitive`; the read-only list must never admit a
  command that writes or reads outside the checkout

## Constraints

- Never weaker for BSD or GNU grep: when in doubt, refuse.
- The check runs nothing to decide (no `grep --version` of an agent-named binary).

## Open questions

- Is the command word alone (`ug`, `ugrep`) enough proof, or must `grep` that resolves to ugrep
  also pass? The safer first cut takes only the explicit `ug`/`ugrep` words.

## Approach

In `read_only_command()`, treat `ug` and `ugrep` as their own command, allowed on the same terms
as grep but with `-O` read as ugrep's extension filter; keep refusing `-O` for `grep`. Add tests for
both, and for a `grep` that only looks like ugrep. Run the gate.

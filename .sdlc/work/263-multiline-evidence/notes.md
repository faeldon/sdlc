# Notes

> What the build noticed and left alone, as unticked lines.

## Left for later

- [x] Under `set -o pipefail` a red pipeline is read as each stage's red (263). That is right → seed: 2026-12-04-56
  for a plain citation (it fails either way), but a negated `! X` citation whose pipeline failed
  in a later stage (`set -o pipefail; X | head`, `head` failing) would pass. No reply has cited
  one; if one ever does, read a non-zero pipefail exit as telling only for the last stage.
- [x] `_pipefail()` counts only a `set` reached unconditionally (every separator before it `;` → dropped: the refusal is deliberate, since an `&&` before the `set` could skip it, and the refusal's advice already says how to cite the command.
  or none); `cd wt && set -o pipefail && X | tail` is read as no pipefail and refused with the
  pipe's advice. Conservative on purpose: an `&&` before the `set` could skip it.

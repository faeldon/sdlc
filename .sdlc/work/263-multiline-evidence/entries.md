# 263-multiline-evidence — entries

## [2026-12-04-56] [idea] Read a non-zero pipefail exit as telling only for the last stage in a negated citation

Left undone by 263-multiline-evidence, carried forward when it landed: Under `set -o pipefail` a red pipeline is read as each stage's red (263). That is right for a plain citation (it fails either way), but a negated `! X` citation whose pipeline failed in a later stage (`set -o pipefail; X | head`, `head` failing) would pass. No reply has cited one; if one ever does, read a non-zero pipefail exit as telling only for the last stage.
See .sdlc/work/263-multiline-evidence/notes.md in its commit.
Raised 2026-12-04.

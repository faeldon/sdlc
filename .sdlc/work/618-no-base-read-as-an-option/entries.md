# 618-no-base-read-as-an-option — entries

## [2026-12-27-5] [idea] `/sdlc:setup` offers to fix a refused `git.base`

Left undone by 618-no-base-read-as-an-option, carried forward when it landed: `/sdlc:setup` asks for `git.base` only when `git.base_source` is `unset` (`skills/setup/drafts.md`, Step 2). A refused base (`refused: <why>`) is now a `config` warning, but setup doesn't offer to fix it; it could ask then too.
See .sdlc/work/618-no-base-read-as-an-option/notes.md in its commit.
Raised 2026-12-27.

# 671-sdlc-commands-read-git-once — entries

## [2026-12-29-10] [idea] Fold the docs pass's file listing into the shared diff reading

Left undone by 671-sdlc-commands-read-git-once, carried forward when it landed: `_docs_applies()` lists every file in the change's checkout (`ls-files --cached --others`) once in each `preflight` and `ship`, beside the diff those commands now read once. It answers another question than the diff's, so 671 left it; a reading that holds both could fold it in.
See .sdlc/work/671-sdlc-commands-read-git-once/notes.md in its commit.
Raised 2026-12-29.

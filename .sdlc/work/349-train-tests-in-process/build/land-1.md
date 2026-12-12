I removed the R10 section, "No plugin script or adoption test changes", from `.sdlc/work/349-train-tests-in-process/checks.md`: its heading, its sentence and its `sh` block. Nothing else in the file changed, and I ran no git command.

The file now has two checks: R11 (no test deleted) and R12 (the in-process mode and its marker are documented). "R10" no longer appears anywhere in it.

## Evidence

$ ! grep -n "R10" .sdlc/work/349-train-tests-in-process/checks.md
$ grep -c "^## " .sdlc/work/349-train-tests-in-process/checks.md

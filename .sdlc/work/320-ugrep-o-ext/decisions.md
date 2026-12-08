# Decisions

- [x] D1 (builder round 1, default): Allow only `ugrep` by name, and leave `ug` refused. Going ahead with this unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: `ugrep` only — `ug` loads a `.ugrep` config file from the checkout or the home folder, and that file can run a program (`filter=`), so `ug` isn't read-only; a check using `ug` still stops for the person
  - OPTION: `ug` and `ugrep` — one fewer stop for `ug` users, but a `.ugrep` the change adds, or one in the home folder, could run a program or follow symlinks
  - WHY: the intent's rule "when in doubt, refuse", and the contract that the read-only list never lets in a command that runs a program

# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 19dd38bf-cb5c-4adc-89df-8dc10bba526c
Task: train-resolve

### Call 1

Command:
    grep -n -E '^(<<<<<<<|=======|>>>>>>>)' docs/CONTRIBUTING.md
Exit: 0
Output:
    679:<<<<<<< HEAD
    694:=======
    703:>>>>>>> f1dd3aed (Setup names the GitHub repo whose auto-merge it turns on, and says when it does)

### Call 2

Command:
    cat > /tmp/fix.py <<'E'
    p="docs/CONTRIBUTING.md"
    L=open(p).read().split("\n")
    # lines idx: 679..703 1-based
    new=L[:678]
    new+=["  auto_merge, delete_branch, repo, signed_in, why}`, each None when it couldn't be read.",
    "  `delete_branch` is whether the host deletes a merged branch itself, and `repo` the `owner/name`",
    "  whose settings these are, read in the same call (794);"]
    new+=L[681:693]
    new+=L[703:]
    open(p,"w",newline="\n").write("\n".join(new))
    E
    python3 /tmp/fix.py; rm /tmp/fix.py; sed -n 676,698p docs/CONTRIBUTING.md; grep -c '^<<<<<<<\|^>>>>>>>' docs/CONTRIBUTING.md
Exit: 0
Output:
      `delete_branch` is whether the host deletes a merged branch itself, and `repo` the `owner/name`
      whose settings these are, read in the same call (794);
    - `open_proposals(base, limit, timeout)`: the open pull requests into `base`, a fork's among them,
      from one listing of the newest `limit`: `{open, more, why}`, each of `open` in `proposal()`'s
      shape with its `branch` and `title`, `more` whether the limit cut it, and `why` when it couldn't
      be read. Each may also give `fork` (true for a fork's), `author` (the login), `bot`, `draft`,
      `review_required` (a required review still to come) and `auto_method` (the method its auto-merge
      is on by, where `auto_merge` names a rebase alone). A tracker that leaves forks out, or gives none
      of these keys, still works: each entry reads as the repo's own and a person's, its auto-merge on
      only as `auto_merge` says. Two callers read it: `pr_reading.py`, within `timeout` seconds and
      cached beside the others, for the teammates' changes and the pull requests no change owns that
      `status`, the board and `intake` show, and `land_record.py`, for a teammate's open
      retrospective; both leave a fork's out of a change's or a record's. A tracker without it shows
      none;
    - `closing(numbers)`: the lines that close those issues as the pull request holding them merges,
      since the keyword is the host's: core puts them at the top of its text. Reads no network;
    - `defused(text)`: `text` with nothing left in it that the host would close an issue by, and the rest
      as it was. Core passes a pull request's prose through it, the intent and the findings, before it
      adds `closing()`'s lines. Pure, and a second pass changes nothing;
    0


# Decisions

- [x] D1 (builder round 1, default): Only name a recognised sed backup in the refusal, never delete it from the script. Going ahead unless told otherwise. → settled by the approver: the intent's Outcome says the refusal names "the backups to delete" and its Constraints never have the script touch a worktree. The build only names the backup, which deletes nothing.
  - OPTION: name only — the resolution check never deletes a file in a change's worktree; the person, or the train run, runs one `rm`
  - OPTION: delete it automatically — no stop on a `-E` file; but the script would delete a file it only guessed is a backup, and a real `foo-e` beside `foo` would be lost
  - WHY: the intent's Outcome says "naming the backups to delete", and the script has never deleted files in a worktree

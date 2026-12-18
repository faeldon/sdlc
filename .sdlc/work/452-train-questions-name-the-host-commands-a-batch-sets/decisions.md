# Decisions

- [x] D1 (builder round 1, default): Should an entry whose config won't parse carry `commands: []`, with no question clause? Going ahead with that unless told otherwise. → settled by the approver: The spec's R6 and Design say `commands: []` and write the clause's condition as `any(c.get("commands"))`. The build follows that, the `commands` signal still shows for an unparsable config (R3), and the batch is never clear.
  - OPTION: `commands: []` with no clause — follows R6 and the spec's `any(c.get("commands"))` word for word; the signal still shows and the batch is never clear, but the question doesn't say the yes covers the change taking effect
  - OPTION: add the clause for an unparsable config too — the yes names it plainly, but it departs from the spec's design text
  - WHY: the spec writes the clause's condition out, and the signal already stops the batch passing itself
  - REASON: spec
- [x] D2 (security round 1, default): Should `release.remote` count as a close key? Close's push goes to `cfg["release"]["remote"]`, read from the main checkout as close starts (`scripts/closing.py:1715`, `_push_plan()`), the same way it reads `git.push`. So a change that sets `release.remote` to another remote already configured on the host (an `upstream` beside a private `origin`, say) changes where every later close pushes the base branch, and no question names it. That falls short of the intent's "a landing's yes covers every command its closes run". Assuming yes: add `("release", "remote")` to `CLOSE_KEYS`, which R5's test already pins against `CONFIG_KEYS`. → decided: the assumed default, confirmed
  - OPTION: add `release.remote` to `CLOSE_KEYS` — one tuple, and it is named like `git.push`; the cost is that the signal list in the spec and README grows by one key
  - OPTION: leave the six keys as the spec lists them — no spec drift; a change can still move where a later close pushes without anyone being shown it, though only to a remote git already has (config can't add one)
  - WHY: it is the same kind of gap as `git.push` (where close's one git push goes), the fix is one line, and the pin already exists
  - REASON: spec
- [x] D3 (builder round 2, finding): `spec.md` still says "The six keys below are called the close keys" and lists six, and R12's README key list follows it. Since D2 the code and docs have seven. `spec.md` isn't mine to edit, so D2 is the only record of the seventh key until someone updates the spec. → decided: okay read

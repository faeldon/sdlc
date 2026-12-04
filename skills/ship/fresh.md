# Ship — the fresh-context review

`preflight`'s `branches` names this file when its `risk` part says `deep`: the diff touches a path
`config`'s `review.sensitive` names.

## Step 3

**A fresh-context review too,** after your own passes. First ask the script what it reads:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py preflight <NNN> --fixes --shipping
```

On `scope: full` (round 1, or `why` says why not), spawn the plugin's reviewer with the `Agent`
tool, `subagent_type: "sdlc:reviewer"`, and a prompt holding only the diff (`git diff HEAD`, the
untracked files' paths with it), the change's folder, and the paths of `docs.review.guide` and
`docs.review`. On `scope: fixes`, a fix round whose fixes touch only paths an earlier round read,
its prompt holds instead the printed `diff`, the `findings.md` section of each id in `answers`,
the change's folder and the review docs' paths, and asks whether those findings are fixed and what
the fix itself broke: a fault only in lines that diff adds or changes, or newly reaches. Either
way, nothing of this session's reasoning, which is what it is there to be free of. It
reads and returns text; it writes nothing. Each finding it returns joins the file below with a
`By: fresh` line. One your own passes confirm, or that you confirm now by reading its evidence,
takes the disposition you'd propose for any finding; one you can't confirm is proposed `wrong`,
with a `Reason:` saying why, for the person to overturn. Never drop one: the person sees every
fresh finding. On a deep diff the file's note always says which happened: `Fresh review: ran`
(`Fresh review: ran, on the fixes since round <since>` on a `fixes` round), or,
**when the reviewer can't run** (no `Agent` tool here, or the run fails), `Fresh review: skipped,
<why>`, said in Step 4 too. The script reads that line: the question names a skip, and `sdlc.py
ship` refuses a deep diff whose note says neither, so it never lands with its fresh review
silently missing.

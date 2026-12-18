
Questions I resolved:
- **Does the deploy belong to `sdlc.py close` or to the factory's train alone?** To close. Every landing, the factory's included, goes through `sdlc.py close` (`_land_close_step()` calls it), and close already runs `close_cleanup` the same way. Close's question names the deploy, so a hand close runs it too, and the factory gets it with no new host command of its own.
- **How does the host mark "a person's step is owed"?** With a last stdout line `SDLC-OWED: <command>`, not an exit code in config. The command the person types has to come from the host's output anyway, and `[land] probe` already uses a line of this shape (`SDLC-PROBE:`).
- **How does a builder mark a step needed before the slow gate?** With a marker inside the line, `- PERSON: [before build] <step>`, not a new line shape. A reader that doesn't know the marker still sees a person's step. The script files the step as a blocking line that autopilot refuses to answer, so it stops the build through the existing `decide` step.
- **What does autopilot do at an owed deploy?** It ends the run, the intent's default. Its preview question names the deploy so its yes covers it, and it never answers a before-build step.
- **The key's name.** I kept `land_deploy`, the name the host already set, so its config works as is. It sits in `[commands]` beside `close_list` and `close_cleanup`.

Left for you:
- **A deploy makes every change in a batch a risk signal (R12).** So a host that sets `land_deploy` never gets a landing that passes itself (`[land] auto`). That is the strict reading of "no deploy runs without the landing's yes naming it". The other choice is to let an auto-approved landing run deploys, which means a deploy with no person having seen the question.
- **Should a refused push leave the deploy unrun (R6)?** I chose yes, so unpushed code is never deployed. The other choice is to deploy from the main checkout regardless, which suits a host whose deploy never reads the remote.
- **`DEPLOY_TIMEOUT` is a fixed 1800 s.** A `[commands] land_deploy_timeout` key could come later if a host's deploys run longer; I didn't add one unasked.
- **The factory's landing already runs `close_cleanup` without naming it.** When a host sets `close_cleanup_runs`, `land --close` runs the cleanup through `sdlc.py close`, but `land_question()` never names it. That gap was there before this change and isn't in scope here, but you may want to file it as a bug.
- **No nits were offered, and the intent names none,** so none are taken in.

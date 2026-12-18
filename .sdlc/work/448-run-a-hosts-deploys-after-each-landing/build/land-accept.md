ACCEPT: PASS

## Attempt 1

Held: REFERENCE.md documents the host's deploy: `t=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) && for s in 'commands.land_deploy' 'land_deploy = "make deploy {id}"' '`SDLC-OWED: <command>`' '`pending`' '`owed`' '`failed`' 'sdlc.py deployed <NNN>' 'Close never retries a deploy'; do printf '%s' "$t" | grep -qF -- "$s" || exit 1; done` isn't read-only: `$` outside single quotes
Build: f6003cc9f38649d2
By: precheck

- held: REFERENCE.md documents the host's deploy: `t=$(tr -s '[:space:]' ' ' < docs/REFERENCE.md) && for s in 'commands.land_deploy' 'land_deploy = "make deploy {id}"' '`SDLC-OWED: <command>`' '`pending`' '`owed`' '`failed`' 'sdlc.py deployed <NNN>' 'Close never retries a deploy'; do printf '%s' "$t" | grep -qF -- "$s" || exit 1; done` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: f6003cc9f38649d2

- REFERENCE.md documents the host's deploy: exit 0, passed
    (no output)
- AGENTS.md's Closing paragraph names the deploy step and its record: exit 0, passed
    (no output)
- AGENTS.md's factory paragraph says land --close runs the deploy through close: exit 0, passed
    (no output)
- The factory README names the before-build marker and the deploy stop: exit 0, passed
    (no output)
- The builder's prompt says when to write the marker: exit 0, passed
    (no output)
- The build skill says a before-build step is filed as a blocking line: exit 0, passed
    (no output)
- The land skill reports the deploy stop: exit 0, passed
    (no output)
- The close skill's question names the deploy and its report says each state: exit 0, passed
    (no output)
- landing.py's docstring names the deploy: exit 0, passed
    (no output)
- The feature map has the deploy, and deployed is a command: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 6d13cff085e65bcd
By: train

- REFERENCE.md documents the host's deploy: exit 0, passed
    (no output)
- AGENTS.md's Closing paragraph names the deploy step and its record: exit 0, passed
    (no output)
- AGENTS.md's factory paragraph says land --close runs the deploy through close: exit 0, passed
    (no output)
- The factory README names the before-build marker and the deploy stop: exit 0, passed
    (no output)
- The builder's prompt says when to write the marker: exit 0, passed
    (no output)
- The build skill says a before-build step is filed as a blocking line: exit 0, passed
    (no output)
- The land skill reports the deploy stop: exit 0, passed
    (no output)
- The close skill's question names the deploy and its report says each state: exit 0, passed
    (no output)
- landing.py's docstring names the deploy: exit 0, passed
    (no output)
- The feature map has the deploy, and deployed is a command: exit 0, passed
    (no output)

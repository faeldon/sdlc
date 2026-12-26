STOPPED: hand
NEXT: ship it by hand: /sdlc:ship 607

A reply still won't read after the agent was asked again and then asked afresh, so no rerun can change it. Ship it by hand with /sdlc:ship 607, which reviews the change afresh.

- PROBLEM: build/round-1.md: `! git grep -n -e "--log" -e "command-log-" -e "COMMAND_LOG" -- docs README.md plugins/factory/README.md AGENTS.md`: its last run exited 0, where `!` expects a non-zero exit
- PROBLEM: build/round-1.md: `! git grep -n "or after \`set -o pipefail\`" -- docs README.md plugins AGENTS.md`: its last run exited 0, where `!` expects a non-zero exit

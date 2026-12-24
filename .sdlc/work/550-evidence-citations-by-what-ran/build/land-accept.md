ACCEPT: PASS

## Attempt 1

Held: The committed records replay: `uv run --quiet --script .sdlc/work/550-evidence-citations-by-what-ran/replay.py` isn't read-only: `uv` isn't a read-only program the list names
Build: 1e7805b8c1a0cf19
By: precheck

- held: The committed records replay: `uv run --quiet --script .sdlc/work/550-evidence-citations-by-what-ran/replay.py` isn't read-only: `uv` isn't a read-only program the list names

## Attempt 2

Verdict: PASS
Build: 1e7805b8c1a0cf19

- The committed records replay: exit 0, passed
    
    # Each recorded never-ran citation, on the runs before its mend
    passes: 543-release-removes-a-closed-proposals-branch behaviour 1 (cd): `cd <path-to-clone>/.claude/worktrees/543-release-removes-a-closed-proposals-branch && uv run --group dev pytest -q -p no:cacheprovider tests/test_release_pull_request.py -k 'closed_one or somebody_pushed or without_its_yes or git_push_off or refuses_deletions or leftover or record_missed or no_pull_`
    passes: 543-release-removes-a-closed-proposals-branch behaviour 1 (cd): `cd <path-to-clone>/.claude/worktrees/543-release-removes-a-closed-proposals-branch && S=<tmp>/tmp.lmiTpzCZbt && printf '\nfake, remote = t.fake, t.remote\n' >> "$S/test_e2e.py" && PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -s -p no:cacheprovider -p conftest -W ignore --rootdir "$S" -c /dev`
    passes: 542-github-remote-through-ssh-alias behaviour land-1 (inside): `S=$(mktemp -d) && mkdir "$S/bin" && printf 'Host github-work github.com-work\n HostName github.com\nHost gitlab-work\n HostName gitlab.com\n' > "$S/ssh_config" && printf '#!/bin/sh\necho "$*" >> "%s/ssh.log"\nexec /usr/bin/ssh -F "%s/ssh_config" "$@"\n' "$S" "$S" > "$S/bin/ssh" && chmod +x "$S/bin/s`
    passes: 542-github-remote-through-ssh-alias behaviour land-1 reask (alike): `S=/tmp/sdlc542-behaviour-land1-retry; mkdir "$S" "$S/bin" && printf 'Host github-work github.com-work\n HostName github.com\nHost gitlab-work\n HostName gitlab.com\n' > "$S/ssh_config" && printf '#!/bin/sh\necho "$*" >> "%s/ssh.log"\nexec /usr/bin/ssh -F "%s/ssh_config" "$@"\n' "$S" "$S" > "$S/bin/s`
    passes: 541-shipped-change-holds-its-seed behaviour land-1 (pipe): `grep -rnE "next_up\(|\[.holding.\]|next_up\b.*seeds" scripts plugins/factory/scripts skills plugins/factory/skills | grep -v "^Binary" | cut -c1-220`
    passes: 540-fenced-prompts-arent-a-scaffold behaviour 1 (chain): `cd <tmp>/tmp.mkgbK9w8Hn/host && python3 -I <tmp>/tmp.sHglLXdhVB/fill.py .sdlc/work/001-reopen-drafts && cat .sdlc/work/001-reopen-drafts/intent.md`
    passes: 540-fenced-prompts-arent-a-scaffold behaviour 1 (chain): `cd <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold && uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py::test_is_unfilled_skips_a_fenced_example tests/test_sdlc.py::test_is_unfilled_counts_the_prompts_around_a_fence tests/test_sdlc.py::test_is_unfilled_reads_t`
    passes: 540-fenced-prompts-arent-a-scaffold behaviour 1 reask (chain): `cd <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold && uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py::test_is_unfilled_skips_a_fenced_example tests/test_sdlc.py::test_is_unfilled_counts_the_prompts_around_a_fence tests/test_sdlc.py::test_is_unfilled_reads_t`
    passes: 535-checkout-from-remote behaviour land-2 (chain): `cd <path-to-clone> && uv run --group dev pytest tests/test_checkout.py -q -n 1`
    passes: 535-checkout-from-remote behaviour land-2 (chain): `cd <path-to-clone> && git diff --numstat e3861269574f5688103ea197ba4236caf134dbc3...HEAD -- tests; grep -c 'sdlc.py checkout' skills/status/SKILL.md docs/REFERENCE.md docs/FEATURES.md AGENTS.md; git log --oneline f42d4078748a9dec5d6231003663b62525b9455b..e3861269574f5688103ea197ba4236caf134dbc3; gre`
    passes: 535-checkout-from-remote behaviour land-2 (cd): `cd <path-to-clone> && grep -n -i 'fixup' .sdlc/work/535-checkout-from-remote/findings.md .sdlc/work/inbox.md | cut -c1-300`
    passes: 535-checkout-from-remote behaviour land-2 reask (chain): `cd <path-to-clone> && uv run --group dev pytest tests/test_checkout.py -q -n 1`
    passes: 535-checkout-from-remote behaviour land-2 reask (chain): `cd <path-to-clone> && git diff --numstat e3861269574f5688103ea197ba4236caf134dbc3...HEAD -- tests; grep -c 'sdlc.py checkout' skills/status/SKILL.md docs/REFERENCE.md docs/FEATURES.md AGENTS.md; git log --oneline f42d4078748a9dec5d6231003663b62525b9455b..e3861269574f5688103ea197ba4236caf134dbc3; gre`
    passes: 535-checkout-from-remote behaviour land-2 reask (chain): `cd <path-to-clone> && grep -c -i 'fixup' .sdlc/work/535-checkout-from-remote/findings.md .sdlc/work/inbox.md; true`
    passes: 534-release-through-a-pull-request behaviour 1 (chain): `grep -nE '^##+ (Releases|Landing through)|sdlc-release|A release goes the same way|A release still pushes' docs/REFERENCE.md; awk '/^## Releases/{f=NR} f && NR>f && /^##* /{print f, NR, $0; exit}' docs/REFERENCE.md; awk '/^### Landing through a pull request/{f=NR} f && NR>f && /^##* /{print f, NR, $`
    passes: 526-ranking-cut-says-judged behaviour land-1 (inside): `S=$(mktemp -d /tmp/behav526l.XXXXXX) && cat > "$S/run.sh" <<'EOF' set -e S="$1"; W="$2" git init -q -b main "$S/repo"; cd "$S/repo" git config user.email t@example.com; git config user.name t mkdir -p .sdlc/work .sdlc/reports printf '[autopilot]\nenabled = true\nguards = []\n' > .sdlc/config.toml { `
    passes: 518-ready-wait-has-a-cause behaviour 1 (pipe): `uv run --group dev pytest -q -n 2 tests/test_metrics.py tests/test_retro.py -k "late or handback or depends or handed" tests/test_archive.py tests/test_factory_loop.py 2>&1 | tail -15`
    passes: 518-ready-wait-has-a-cause behaviour 1 (pipe): `grep -n 'wait_depends\|wait_handed' scripts/metrics.py | head; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -o 'rows, and a handback row, {"mark": "handback"\|rows and its handback row, which close reads'`
    passes: 517-retire-factory-spec behaviour 1 (pipe): `uv run --quiet --script plugins/factory/scripts/factory.py start --help | head -8`
    passes: 514-tests-502-left behaviour 1 (inside): `git diff $(git merge-base HEAD main) --stat -- scripts/board.html`
    passes: 514-tests-502-left behaviour 1 (inside): `git diff $(git merge-base HEAD main) --stat`
    passes: 513-autopilot-takes-scoped-seeds behaviour 1 (pipe): `uv run --quiet --script plugins/factory/scripts/factory.py autopilot --preview --seeds 2026-12-21-8 2>&1 | head -30`
    passes: 511-checks-know-their-base behaviour 1 (pipe): `uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_acceptance.py tests/test_train.py tests/test_land.py -k "base or SDLC or merge_base or warning or stack" 2>&1 | tail -15`
    passes: 511-checks-know-their-base behaviour 1 (chain): `grep -cF 'names `"$SDLC_BASE"`, quoted, and never `git merge' plugins/factory/agents/builder.md; grep -cF '`git diff --quiet "$SDLC_BASE" -- <file>`' plugins/factory/agents/builder.md; grep -cF 'HEAD <base>) sh -c' plugins/factory/agents/builder.md; grep -cF 'compares against the index instead and p`
    passes: 508-supervisor-reads-less behaviour land-2 (pipe): `uv run --quiet --script plugins/factory/scripts/factory.py instruct --hook | head -20; echo EXIT $?`
    passes: 507-docs-point-at-the-code behaviour 1 (pipe): `uv run --group dev pytest -q -n 2 tests/test_feature_map.py::test_agents_md_architecture_stays_a_map tests/test_feature_map.py::test_docs_spell_each_constant_as_the_code_does tests/test_modules.py::test_the_docs_name_every_factory_module tests/test_modules.py::test_agents_md_names_every_state_write `
    passes: 507-docs-point-at-the-code behaviour land-1 (pipe): `uv run --group dev pytest -q -n 2 tests/test_feature_map.py tests/test_metrics.py tests/test_factory_docs.py -k "agents_md or every_factory_module or reference or run_record or constant or reads_of" 2>&1 | tail -8`
    passes: 507-docs-point-at-the-code behaviour land-1 (pipe): `uv run --group dev pytest -q tests/test_modules.py -k every_factory_module 2>&1 | tail -3`
    passes: 505-tests-nits-from-502 behaviour 1 (pipe): `uv run --group dev pytest -q tests/test_train.py -k "landing_reask_with_no_mend or takes_every_step" -rs 2>&1 | tail -5`
    passes: 503-remove-older-deploy-shim behaviour 1 (unseen): `grep -rn "older_deploy" scripts tests docs AGENTS.md; grep -nE 'older-deploy-record' .sdlc/deprecations.toml; grep -n "test_a_deploy_record_from_before" tests/test_deploy.py; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -oF "An entry in any other state, which only an earlier plugin wrote, is rea`
    
    # Taken by the base's judge and refused by this one: 0
    
    
    # Refused as never ran, though a call ran it: 0
    
    
    1107 records, 0 no reply, 3837 citations, 3790 both take, 47 both refuse
- The wording rules are gone: exit 0, passed
    evidence.py:     1762 lines, now     1554
- The prompts are shorter: exit 0, passed
    the three prompts: 7326 words, now 6188
- The docs match: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: fb21d27c7c8d1835
By: train

- The committed records replay: exit 0, passed
    
    # Each recorded never-ran citation, on the runs before its mend
    passes: 543-release-removes-a-closed-proposals-branch behaviour 1 (cd): `cd <path-to-clone>/.claude/worktrees/543-release-removes-a-closed-proposals-branch && uv run --group dev pytest -q -p no:cacheprovider tests/test_release_pull_request.py -k 'closed_one or somebody_pushed or without_its_yes or git_push_off or refuses_deletions or leftover or record_missed or no_pull_`
    passes: 543-release-removes-a-closed-proposals-branch behaviour 1 (cd): `cd <path-to-clone>/.claude/worktrees/543-release-removes-a-closed-proposals-branch && S=<tmp>/tmp.lmiTpzCZbt && printf '\nfake, remote = t.fake, t.remote\n' >> "$S/test_e2e.py" && PYTHONPATH="$PWD/tests" uv run --group dev pytest -q -s -p no:cacheprovider -p conftest -W ignore --rootdir "$S" -c /dev`
    passes: 542-github-remote-through-ssh-alias behaviour land-1 (inside): `S=$(mktemp -d) && mkdir "$S/bin" && printf 'Host github-work github.com-work\n HostName github.com\nHost gitlab-work\n HostName gitlab.com\n' > "$S/ssh_config" && printf '#!/bin/sh\necho "$*" >> "%s/ssh.log"\nexec /usr/bin/ssh -F "%s/ssh_config" "$@"\n' "$S" "$S" > "$S/bin/ssh" && chmod +x "$S/bin/s`
    passes: 542-github-remote-through-ssh-alias behaviour land-1 reask (alike): `S=/tmp/sdlc542-behaviour-land1-retry; mkdir "$S" "$S/bin" && printf 'Host github-work github.com-work\n HostName github.com\nHost gitlab-work\n HostName gitlab.com\n' > "$S/ssh_config" && printf '#!/bin/sh\necho "$*" >> "%s/ssh.log"\nexec /usr/bin/ssh -F "%s/ssh_config" "$@"\n' "$S" "$S" > "$S/bin/s`
    passes: 541-shipped-change-holds-its-seed behaviour land-1 (pipe): `grep -rnE "next_up\(|\[.holding.\]|next_up\b.*seeds" scripts plugins/factory/scripts skills plugins/factory/skills | grep -v "^Binary" | cut -c1-220`
    passes: 540-fenced-prompts-arent-a-scaffold behaviour 1 (chain): `cd <tmp>/tmp.mkgbK9w8Hn/host && python3 -I <tmp>/tmp.sHglLXdhVB/fill.py .sdlc/work/001-reopen-drafts && cat .sdlc/work/001-reopen-drafts/intent.md`
    passes: 540-fenced-prompts-arent-a-scaffold behaviour 1 (chain): `cd <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold && uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py::test_is_unfilled_skips_a_fenced_example tests/test_sdlc.py::test_is_unfilled_counts_the_prompts_around_a_fence tests/test_sdlc.py::test_is_unfilled_reads_t`
    passes: 540-fenced-prompts-arent-a-scaffold behaviour 1 reask (chain): `cd <path-to-clone>/.claude/worktrees/540-fenced-prompts-arent-a-scaffold && uv run --group dev pytest -q -p no:cacheprovider tests/test_sdlc.py::test_is_unfilled_skips_a_fenced_example tests/test_sdlc.py::test_is_unfilled_counts_the_prompts_around_a_fence tests/test_sdlc.py::test_is_unfilled_reads_t`
    passes: 535-checkout-from-remote behaviour land-2 (chain): `cd <path-to-clone> && uv run --group dev pytest tests/test_checkout.py -q -n 1`
    passes: 535-checkout-from-remote behaviour land-2 (chain): `cd <path-to-clone> && git diff --numstat e3861269574f5688103ea197ba4236caf134dbc3...HEAD -- tests; grep -c 'sdlc.py checkout' skills/status/SKILL.md docs/REFERENCE.md docs/FEATURES.md AGENTS.md; git log --oneline f42d4078748a9dec5d6231003663b62525b9455b..e3861269574f5688103ea197ba4236caf134dbc3; gre`
    passes: 535-checkout-from-remote behaviour land-2 (cd): `cd <path-to-clone> && grep -n -i 'fixup' .sdlc/work/535-checkout-from-remote/findings.md .sdlc/work/inbox.md | cut -c1-300`
    passes: 535-checkout-from-remote behaviour land-2 reask (chain): `cd <path-to-clone> && uv run --group dev pytest tests/test_checkout.py -q -n 1`
    passes: 535-checkout-from-remote behaviour land-2 reask (chain): `cd <path-to-clone> && git diff --numstat e3861269574f5688103ea197ba4236caf134dbc3...HEAD -- tests; grep -c 'sdlc.py checkout' skills/status/SKILL.md docs/REFERENCE.md docs/FEATURES.md AGENTS.md; git log --oneline f42d4078748a9dec5d6231003663b62525b9455b..e3861269574f5688103ea197ba4236caf134dbc3; gre`
    passes: 535-checkout-from-remote behaviour land-2 reask (chain): `cd <path-to-clone> && grep -c -i 'fixup' .sdlc/work/535-checkout-from-remote/findings.md .sdlc/work/inbox.md; true`
    passes: 534-release-through-a-pull-request behaviour 1 (chain): `grep -nE '^##+ (Releases|Landing through)|sdlc-release|A release goes the same way|A release still pushes' docs/REFERENCE.md; awk '/^## Releases/{f=NR} f && NR>f && /^##* /{print f, NR, $0; exit}' docs/REFERENCE.md; awk '/^### Landing through a pull request/{f=NR} f && NR>f && /^##* /{print f, NR, $`
    passes: 526-ranking-cut-says-judged behaviour land-1 (inside): `S=$(mktemp -d /tmp/behav526l.XXXXXX) && cat > "$S/run.sh" <<'EOF' set -e S="$1"; W="$2" git init -q -b main "$S/repo"; cd "$S/repo" git config user.email t@example.com; git config user.name t mkdir -p .sdlc/work .sdlc/reports printf '[autopilot]\nenabled = true\nguards = []\n' > .sdlc/config.toml { `
    passes: 518-ready-wait-has-a-cause behaviour 1 (pipe): `uv run --group dev pytest -q -n 2 tests/test_metrics.py tests/test_retro.py -k "late or handback or depends or handed" tests/test_archive.py tests/test_factory_loop.py 2>&1 | tail -15`
    passes: 518-ready-wait-has-a-cause behaviour 1 (pipe): `grep -n 'wait_depends\|wait_handed' scripts/metrics.py | head; tr -s '[:space:]' ' ' < plugins/factory/README.md | grep -o 'rows, and a handback row, {"mark": "handback"\|rows and its handback row, which close reads'`
    passes: 517-retire-factory-spec behaviour 1 (pipe): `uv run --quiet --script plugins/factory/scripts/factory.py start --help | head -8`
    passes: 514-tests-502-left behaviour 1 (inside): `git diff $(git merge-base HEAD main) --stat -- scripts/board.html`
    passes: 514-tests-502-left behaviour 1 (inside): `git diff $(git merge-base HEAD main) --stat`
    passes: 513-autopilot-takes-scoped-seeds behaviour 1 (pipe): `uv run --quiet --script plugins/factory/scripts/factory.py autopilot --preview --seeds 2026-12-21-8 2>&1 | head -30`
    passes: 511-checks-know-their-base behaviour 1 (pipe): `uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_acceptance.py tests/test_train.py tests/test_land.py -k "base or SDLC or merge_base or warning or stack" 2>&1 | tail -15`
    passes: 511-checks-know-their-base behaviour 1 (chain): `grep -cF 'names `"$SDLC_BASE"`, quoted, and never `git merge' plugins/factory/agents/builder.md; grep -cF '`git diff --quiet "$SDLC_BASE" -- <file>`' plugins/factory/agents/builder.md; grep -cF 'HEAD <base>) sh -c' plugins/factory/agents/builder.md; grep -cF 'compares against the index instead and p`
    passes: 508-supervisor-reads-less behaviour land-2 (pipe): `uv run --quiet --script plugins/factory/scripts/factory.py instruct --hook | head -20; echo EXIT $?`
    passes: 507-docs-point-at-the-code behaviour 1 (pipe): `uv run --group dev pytest -q -n 2 tests/test_feature_map.py::test_agents_md_architecture_stays_a_map tests/test_feature_map.py::test_docs_spell_each_constant_as_the_code_does tests/test_modules.py::test_the_docs_name_every_factory_module tests/test_modules.py::test_agents_md_names_every_state_write `
    passes: 507-docs-point-at-the-code behaviour land-1 (pipe): `uv run --group dev pytest -q -n 2 tests/test_feature_map.py tests/test_metrics.py tests/test_factory_docs.py -k "agents_md or every_factory_module or reference or run_record or constant or reads_of" 2>&1 | tail -8`
    passes: 507-docs-point-at-the-code behaviour land-1 (pipe): `uv run --group dev pytest -q tests/test_modules.py -k every_factory_module 2>&1 | tail -3`
    passes: 505-tests-nits-from-502 behaviour 1 (pipe): `uv run --group dev pytest -q tests/test_train.py -k "landing_reask_with_no_mend or takes_every_step" -rs 2>&1 | tail -5`
    passes: 503-remove-older-deploy-shim behaviour 1 (unseen): `grep -rn "older_deploy" scripts tests docs AGENTS.md; grep -nE 'older-deploy-record' .sdlc/deprecations.toml; grep -n "test_a_deploy_record_from_before" tests/test_deploy.py; tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -oF "An entry in any other state, which only an earlier plugin wrote, is rea`
    
    # Taken by the base's judge and refused by this one: 0
    
    
    # Refused as never ran, though a call ran it: 0
    
    
    1120 records, 0 no reply, 3895 citations, 3848 both take, 47 both refuse
- The wording rules are gone: exit 0, passed
    evidence.py:     1762 lines, now     1554
- The prompts are shorter: exit 0, passed
    the three prompts: 7326 words, now 6188
- The docs match: exit 0, passed
    (no output)

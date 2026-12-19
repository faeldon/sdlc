# Evidence: reviews/round-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 5953938c-0b96-48ae-ac59-fa9317f0fd7b
Task: review

### Call 1

Command:
    cd .sdlc/work/477-ansi-c-citation-matches && ls; cat intent.md; cat spec.md 2>/dev/null | head -80; cat checks.md 2>/dev/null; git log --oneline -3; git diff --stat $(git merge-base HEAD main)..HEAD
Exit: 0
Output:
    - No command a session never ran passes.
    - A command with no `$'…'` and no non-ASCII space has exactly today's key.
    - Pure, no subprocess: the decode is done in Python, never by asking a shell.

    ## Open questions

    - Does the evidence record (`build/*.evidence.md`) store calls as the session ran them, so the
      decode must run on both sides at compare time, or is there a stored key that would also change?

    ## Approach

    Replace `_command_key()`'s `split()` with a small quote-aware tokenizer: <redacted> the command, keep
    quoted spans whole (decoding a `$'…'` span by bash's ANSI-C rules into its value, re-quoted in one
    canonical form), and collapse only ASCII whitespace outside quotes. Use the same key on both
    sides, the citation and each recorded call and each `command_parts()` part. Show a refusal's
    calls with non-ASCII spaces escaped. Test the escape on either side, each quote kind, an unclosed
    quote (keys as today's text), and a near miss.
    4339791b File 2026-12-19-36
    ed293950 Close 473-unsplit-citation-says-why
    90403783 A citation inside a call the evidence check can't split says so, and what to run instead

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/477-ansi-c-citation-matches && git status --short | head; git diff HEAD --stat; git log --oneline -3; ls .sdlc/work/477-ansi-c-citation-matches/build; cat .sdlc/work/477-ansi-c-citation-matches/build/round-1.gate.md | head -20
Exit: 0
Output:
    GATE: PASS

    ## Attempt 1

    Verdict: PASS
    Command: ./check.sh --round
    Scope: round
    Build: 76a16b339575721e
    Exit: 0
    Python: /opt/homebrew/anaconda3/bin/python
    Seconds: 242.9
    Waited: 20.1
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:drop
          ❯ skills: sdlc:health
          ❯ skills: sdlc:idea
          ❯ skills: sdlc:intent

### Call 3

Command:
    git diff HEAD -- plugins/factory/scripts/evidence.py
Exit: 0
Output:
                     # Only a call refused whole is a refusal of the citation (402).
                     problems.append(f"{where}: `{shown}`: {CITED_HOOK_REFUSED} ({call['why']}), "
    @@ -1201,7 +1342,7 @@ def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[
             if call is None and copied:
                 problems.append(f"{where}: `{shown}`: {CITED_COPIED}")
             elif call is None and (inside := _unsplit_run(calls, key, folder.name)):
    -            whole = " ".join(inside[0]["command"].split())
    +            whole = _shown(inside[0]["command"])
                 problems.append(f"{where}: `{shown}`: {CITED_NEVER_RAN} on its own: it ran inside "
                                 f"`{whole}`, {CITED_UNSPLIT} ({inside[1]}): run it on its own and "
                                 "cite that run")  # fmt: skip
    @@ -1209,7 +1350,7 @@ def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[
                 first = key.removeprefix(NEGATED).split()[:1]
                 alike = [k for k in dict.fromkeys(reversed(last))
                          if k.removeprefix(NEGATED).split()[:1] == first]  # fmt: skip
    -            ran = f"; it ran {', '.join(f'`{k}`' for k in alike[:3])}" if alike else ""
    +            ran = f"; it ran {', '.join(f'`{_shown(k)}`' for k in alike[:3])}" if alike else ""
                 read = f"; {READ_NOT_RUN}" if _reads_a_file(command) else ""
                 problems.append(f"{where}: `{shown}`: {CITED_NEVER_RAN}{ran}{read}")
             elif _hook_refused(call):

### Call 4

Command:
    cat > /tmp/e477.py <<'EOF'
    import importlib.util,sys
    s=importlib.util.spec_from_file_location("ev","plugins/factory/scripts/evidence.py");m=importlib.util.module_from_spec(s);sys.modules["ev"]=m;s.loader.exec_module(m)
    k=m._command_key
    nb="\u00a0"
    cases=[("echo $'\\u00a0'","echo $'"+nb+"'",True),("echo $'\\u00a0'","echo $'\\u00a1'",False),
    ("echo '"+nb+"'","echo '\\u00a0'",False),("echo a  b","echo a b",True),("echo $'x","echo $'x",True),
    ('echo "a'+nb+'b"','echo "a'+nb+'b"',True),("echo $'\\x41\\101\\t'","echo $'A\tA\t'",True),("echo $'\\u00a0'","echo '"+nb+"'",True),
    ("echo a"+nb+"b","echo a b",None)]
    for a,b,e in cases: print(repr(a),repr(b),k(a)==k(b),e)
    EOF
    python3 -I /tmp/e477.py
Exit: 0
Output:
    "echo $'\\u00a0'" "echo $'\xa0'" True True
    "echo $'\\u00a0'" "echo $'\\u00a1'" False False
    "echo '\xa0'" "echo '\\u00a0'" False False
    'echo a  b' 'echo a b' True True
    "echo $'x" "echo $'x" True True
    'echo "a\xa0b"' 'echo "a\xa0b"' True True
    "echo $'\\x41\\101\\t'" "echo $'A\tA\t'" False True
    "echo $'\\u00a0'" "echo '\xa0'" False True
    'echo a\xa0b' 'echo a b' True None

### Call 5

Command:
    uv run --group dev pytest tests/test_evidence_record.py -q -n 2 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 75%]
    .......................                                                  [100%]
    95 passed in 31.32s


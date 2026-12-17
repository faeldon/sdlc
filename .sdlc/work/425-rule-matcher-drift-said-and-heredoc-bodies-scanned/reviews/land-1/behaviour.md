VERDICT: PASS

## Notes

- **Guard, end to end:** I piped `PreToolUse` calls to `scripts/guard.py`, with `/sdlc:status` as the newest slash command.
  - In a quoted shell heredoc with an apostrophe in prose, a guarded `sdlc.py new` was denied behind `sudo`, behind `env` under `sh <<"EOF"`, and behind a path to `sudo` under `zsh <<-'EOF'`. It was also denied after a comment ending in a backslash and between two quoted strings that span lines.
  - Prose alone got no output. So did prose followed by a quoted `-m` mention, as settled in D1, and the same body fed to `cat`.
  - An unquoted heredoc with a plain-form run was still denied.
- **Newer-`claude` note, end to end:** I ran `sdlc.py status` in a scratch repo with a recorded version. 2.1.345 and 2.1.346 printed no Machine section. 2.1.400 printed `■ Machine` with the one-line note and the recheck pointer.
- **`start` and `agent`:** checked through the change's named tests only (42 selected tests passed). I started no live `claude` session. The whole suite's result is the landing gate record, `build/land-1.gate.md`, which is green.
- **Settled:** the looser reading outside the heredoc (D1, D3) is answered, so I haven't raised it again.
- **checks.md:** the change has none, so there was no acceptance check to read.

## Evidence

```
$ uv run --quiet --group dev python -B -c '
import json, subprocess, sys, tempfile, pathlib, shutil
d = pathlib.Path(tempfile.mkdtemp(prefix="beh425-"))
t = d / "t.jsonl"
t.write_text(json.dumps({"type":"user","message":{"role":"user","content":"<command-name>/sdlc:status</command-name>"}}) + "\n", encoding="utf-8", newline="\n")
R = "uv run --quiet --script /x/sdlc.py new x"
q = chr(39)
P = "echo we don" + q + "t wait"
def h(*l, sh="bash", o="<<" + q + "EOF" + q): return "\n".join([sh + " " + o, *l, "EOF"])
cases = [("sudo", h(P, "sudo " + R)), ("env dq sh", h(P, "env A=1 " + R, sh="sh", o="<<\"EOF\"")), ("tab zsh path", h(P, "/usr/bin/sudo " + R, sh="zsh", o="<<-" + q + "EOF" + q)), ("comment-backslash", h(P, "# clean up \\", R)), ("spanning", h("echo " + q + "a", "b" + q + "; " + R + "; echo " + q + "c", "d" + q, P)), ("prose only", h(P)), ("prose then mention", h(P) + "\ngit commit -m \"a; sdlc.py new x\""), ("unquoted plain", h(P, R, o="<<EOF")), ("cat", h(P, "sudo " + R, sh="cat"))]
for name, c in cases:
    p = subprocess.run([sys.executable, "-B", "scripts/guard.py"], input=json.dumps({"hook_event_name":"PreToolUse","tool_name":"Bash","tool_input":{"command":c},"transcript_path":str(t),"cwd":str(pathlib.Path.cwd())}), capture_output=True, text=True, encoding="utf-8")
    out = p.stdout.strip()
    print(name, p.returncode, json.loads(out)["hookSpecificOutput"]["permissionDecision"] if out else "(silent)", p.stderr[-300:])
shutil.rmtree(d)
'
$ uv run --quiet --group dev python -B -c '
import json, subprocess, tempfile, pathlib, shutil
d = pathlib.Path(tempfile.mkdtemp(prefix="beh425-"))
run = lambda *a: subprocess.run(a, cwd=d, capture_output=True, text=True, encoding="utf-8")
run("git","init","-q","-b","main")
(d/".sdlc").mkdir(); (d/".sdlc/config.toml").write_text("", encoding="utf-8", newline="\n")
run("git","add","."); run("git","-c","user.email=x@x","-c","user.name=x","commit","-qm","init")
s = str(pathlib.Path("scripts/sdlc.py").resolve())
for v in ["2.1.345", "2.1.346", "2.1.400"]:
    (d/".git/sdlc-factory-claude-seen.json").write_text(json.dumps({"version": v}), encoding="utf-8", newline="\n")
    p = run("uv","run","--quiet","--script",s,"status")
    lines = p.stdout.splitlines()
    i = next((k for k, l in enumerate(lines) if "Machine" in l), None)
    print(v, p.returncode, lines[i:i+2] if i is not None else "no Machine section")
shutil.rmtree(d)
'
$ uv run --quiet --group dev pytest -q -p no:cacheprovider tests/test_guard.py tests/test_machine.py tests/test_gate_queue.py tests/test_modules.py -k "heredoc or unparsed or newer or confirmed_version or per_command_holds_record or start_says_a_newer or machine_records_names"
```

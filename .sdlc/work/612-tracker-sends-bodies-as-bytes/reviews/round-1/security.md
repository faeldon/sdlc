VERDICT: PASS

## Notes

I found nothing Critical, High or Medium. The change keeps every trust boundary it touches as it was, and the boundary it exists for now holds the text exactly.

**Trust boundaries checked (STRIDE)**

- **Untrusted text going to `gh` (`adopt()` / `sync()` bodies, issue and pull request bodies).** This is the filer's text, which nobody controls. It now goes to `gh`'s stdin as its exact UTF-8 bytes. This closes a tampering gap: today, on Windows, a filer's `\r\n` reaches GitHub as `\r\r\n`. The body is only ever stdin. It never becomes part of a command, and `gh` still runs as a list of arguments, so there is no shell and no injection path. The change doesn't touch how the arguments are built.
- **What `gh` prints, which comes from the network.** It is still decoded as strict UTF-8, as before. The old `encoding="utf-8"` set no `errors=`, so a non-UTF-8 byte raises `UnicodeDecodeError` either way, and a bad response doesn't get through any more than it did. The JSON parsing in `_read()`, the CI reading and the other callers is unchanged. `_text()` turns `\r\n` and a lone `\r` into `\n`, the same as text mode's universal newlines, so callers see the same `str` and nothing that compares or slices it behaves differently.
- **Timeouts.** When `timeout=` runs out, `TimeoutExpired` is raised exactly as before. The callers (`_read()` and the CI reading at about lines 304–340) only catch it and never read `.output`, which would now be bytes rather than `str`. So nothing changes for them.
- **When there is no body (`stdin=None`).** `input=None` keeps the inherited stdin, as before. No new way to read from or write to the terminal opens up.
- **Secrets and data.** Nothing new is logged. The test fixture holds no credential. `gh auth token` (line 623) is untouched.
- **Dependencies.** There are none.
- **Destructive operations.** There are none new. The calls that write issues and pull requests are the same commands with the same gates.
- **Platform rules.** A bytes-mode call names no `encoding=` and decodes its output itself, which is what the intent's Contracts line says. The gate's run of `test_every_text_subprocess_names_its_encoding` was green.

**Done well:** the return type stays exactly what it was, so no caller had to change on a `[review] sensitive` path. The test sends the body through a real pipe to a real child process. It checks the bytes received byte for byte, using both `\r\n` and `\n` and non-ASCII text, and it checks the decoding of the output too. It doesn't depend on a shebang, so it can run on Windows.

**What I checked and ran:** I read `intent.md`, the diff (`scripts/trackers/github.py`, `tests/test_windows.py`) and every `_gh()` call site, including the `TimeoutExpired` handlers. The gate record `build/round-1.gate.md` says PASS (round scope, exit 0). I ran `tests/test_windows.py::test_the_github_tracker_sends_a_body_byte_for_byte` and it passed.

- NIT: tests/test_windows.py:257: the new test isn't marked `@pytest.mark.portable` the way the intent's Outcome asks (unless the module marks it portable as a whole), so CI's Windows job might skip the one platform where the bug happens {tests S med}

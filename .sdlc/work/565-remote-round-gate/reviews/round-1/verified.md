The code has no private check, and the spec says the push goes only to a private mirror. This is a real gap.

- KEPT: security: C1: tests/remote_gate.py:325-338: nothing checks that the gate mirror is private before `scratch_commit()` and the push. The spec says the push goes only to a private mirror.

## Notes
I read `tests/remote_gate.py` and grepped the spec and the helper for "private". The helper has no privacy check. I ran no tests. One shell call was refused because the machine's slots stayed short, so I read the files with `Read` instead. I did not read the docs section *The round gate off this machine*, step 3. The builder should add the privacy statement there as the change asks.

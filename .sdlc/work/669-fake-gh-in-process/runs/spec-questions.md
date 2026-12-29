
Resolved:

- **How the stand-in reaches each copy of `sdlc.py`:** the `gh` fixture wraps every loaded copy's `_tracker_module`, found by a walk like `_scripts_that_read_memory()` (R3, R9). Each file handing its module in would miss `tests/test_register_github.py:683`, which drives `test_pull_request`'s copy. This is the notes' recommendation.
- **Is the fake still written to PATH for every test, with `shutil.which` left alone:** yes (R4). The stand-in answers only where `which("gh")` is this test's fake and otherwise calls the real `_gh`, so hidden-`gh` tests and real children behave as today. This is the notes' recommendation, made exact.
- **What a hang knob does in-process:** it waits for nothing. It answers exit 1 naming `real_gh` and `REAL_GH_TESTS`, and the fixture's teardown fails the test (R8). This keeps the intent's constraint that a fault is an exit, never an exception inside the tracker. It still fails a moved timeout test, even one whose expected `unknown` the exit would otherwise satisfy.
- **Does the `gh auth token` edit ride in this change:** yes (R11). The intent's Outcome lists it, and the notes recommended landing it first, apart. Where they disagree the intent wins. Cost: a `[review] sensitive` path puts the whole change under the deep review.
- **Is the remote gate's fake part of this change:** yes (R12, R16). The intent's Affected names it and its Outcome's count includes its 656 calls. The notes recommended it last and apart, after a re-measure. If you'd rather keep it apart, drop R12, R16 and the two remote-gate names in R10, and the Outcome's count keeps the 656 shim calls until that change lands.

Notes' decisions, accounted for:

- **Taken:** one fake with two transports (R1, R2, R5–R7); the seam on every copy (R3, R4, R9); the named set (R10); the production tidy (R11); the remote gate's stand-in (R12); the build constraints (R13, R14, R16, Design).
- **Taken differently:** the whole of `test_a_failed_reading_is_said_and_kept` is marked, not only its `hangs` case (see Alternatives). The signal tests are marked too, since their `gh` runs only in a child, which fits the intent's "a child process that runs gh itself".
- **Not taken as a requirement:** switching one file at a time with `test_register_github.py` first. The fixture switches all at once, and the equivalence test does the comparing.
- **Not in the named set**, per the notes' reading of the code: the skeptic's `tests/test_archive.py:321` and the `REAL_PROCESS_TESTS` landing tests. Neither starts a `gh` through the fixture. R4 keeps the hidden-`gh` tests passing on either transport.
- **Left to other seeds**, as the notes say: the lifecycle files' `_state()` oracle (its `gh` start goes in-process here anyway), the shared-setup findings, and marking converted tests `portable`.

Not read: the test-speed report the notes name (its README, appendices, architecture review and `data/` folder, including the spawn profiler, `spawn_rows.json` and `files.tsv`), kept outside the repo. Every figure in the spec is from the intent or the notes as written.

Nits: none were offered, and none are taken in, so the Requirements section has no `Nits taken in:` line.

Left for you:

- Whether the remote gate's piece stays in this change (above), or goes apart.
- Whether to mark the whole `test_a_failed_reading_is_said_and_kept` (as drafted) or rebuild its cases so only `hangs` keeps a process.

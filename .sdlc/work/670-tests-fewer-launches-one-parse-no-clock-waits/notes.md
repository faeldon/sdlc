# Notes

- [x] `tests/test_host_cases.py`'s `test_a_timed_out_scope_takes_its_children_with_it` keeps its → seed: 2026-12-29-7
      real 3 s limit: `sdlc.py` calls `proc.communicate()` there directly, with no
      `_communicate_whole` seam a test could wrap, and R22 keeps `scripts/` unchanged. A seam
      there would let it shorten only the hanging scope's limit, as the acceptance tests now do.
- [x] `tests/test_factory_tune.py` still sends `REAL_SDLC` through a real launcher in the tests → nit: 2026-12-29-8
      past `_no_core_run`, beyond the one R5 keeps; they could go through `sdlc_stand_in` too.
- [x] Three of R2's five tests (`test_open_seed_writes_the_approved_intent`, → seed: 2026-12-29-9
      `test_spike_check_holds_the_pool_and_writes_no_record`, `test_spike_runs_only_git_and_sdlc`)
      pass unmarked under the in-process mode, because their child is a `sh -c`, the stand-in, or
      their own `Popen`. Only `test_the_boundary_set_is_named` holds their mark. A guard that
      also refused `sh -c "…sdlc.py…"` would catch the first two.

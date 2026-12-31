VERDICT: PASS

The rework made the kept change. `cancel_after_probe()` now says `CANCEL_DONE` ("run X is cancelled: its loop read the cancel and ended it") when the ended reason is `CANCELLED_REASON`. A different end reason still gets `CANCEL_ENDED`. `tests/test_autopilot.py:5426-5441` covers the cancelled case. I did not run it. The wording check in this review is a read of the diff. I ran no tests or commands beyond reading the diff and checking line widths.

The `resume()` race from the nit is also fixed. `resume()` builds its `said` from `CANCELLED_REASON`, and `end_reason()` uses the same constant, so the two strings can't drift apart.

## Notes
- NIT: plugins/factory/README.md:2038: the reflowed paragraph still has a line far past the file's usual width (about 166 characters, the one starting "started without, and `said` adds…"). The same goes for the lines of about 137 and 133 characters in the other 786 additions, including the one at 2184. Rewrap them. {style S low}
- Done well: the cancel file is written before the lock is tried again, so a holder that lets go can't leave it unread. The state is also re-read under the lock in `--run` and `--resume`.

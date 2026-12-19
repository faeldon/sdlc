VERDICT: PASS

The screenshots show the change only in its empty state: the Machine strip reads `mem –`, with no reading to age. The `· 3m ago` suffix and the `stale` words never appear in either shot, so I judged them from `scripts/board.html`.

## Notes
- **Screenshots read:** `index-1280x800.png` and `index-390x844.png`.
- **Fits at both widths:** The Machine strip, with the meter and the "no step waits" line, sits cleanly at 1280px. At 390px it stacks above Gate queue and Waiting on others with nothing overflowing or clipping. The headline row has `flex-wrap`, so the longer `mem ok · 12m ago` or `cpu stale` text should wrap instead of overflowing.
- **Styling:** The new `.m-cpu.stale, .m-mem.stale` rule (`board.html:183`) uses the existing `--muted` token and adds only an italic style. It adds no hard-coded colour and no one-off class. It follows the `.over` pattern beside it.
- **Readability:** A stale reading says `stale` in words, not by colour or italics alone. The `title` still gives the exact read time. The stale case drops the CPU bar, so an old reading doesn't look live.
- **Minor, not required:** `--muted` text is the same colour as the normal `.m-cpu` and `.m-mem` text, so the italic and the word `stale` are the only differences. That is enough, but it is the only cue besides the word.
- **Done well:** An old reading can't pass for a current one. The `stale` words replace `ok` and `pressure`, the warning colour is dropped, and the bar is left out.

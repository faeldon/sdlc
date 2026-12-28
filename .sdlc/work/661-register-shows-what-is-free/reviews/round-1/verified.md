Real: when filter is free and all seeds are held, groups empty though seeds exist.

- KEPT: ux: C1: scripts/board.html:1347: with Not taken chosen and every open seed held, the page says "no open seeds" though open seeds exist; the line should read "nothing free to start", point to All, and keep "no open seeds" for an empty register

## Notes
I ran nothing and only read `scripts/board.html`. Line 1347 prints "no open seeds" whenever the chosen filter leaves no groups, so it also fires for Not taken while the All count is above zero. The builder should check whether the other filters (Ready, Needs a decision) have the same wording problem. I didn't check that.

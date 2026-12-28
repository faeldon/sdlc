VERDICT: PASS

No CHANGE needed. A person can tell the waits apart from the queue's own words. The queue has no failing state.

## Notes
- **Read:** both screenshots (1280 and 390 wide), `intent.md`, and `scripts/board.html` (`machineWait()`, `gateQueue()`, `waitingRows()`). I did not open the Python, the tests or the gate record, and did not check the spec's R14 wording.
- **Screenshots:** they show only the empty queue. The Machine strip reads "Gate queue · 0 / no step waits for a slot". At 390 wide it stacks under the Machine row and stays readable. A populated row is not in the shots, so I judged it from the code.
- **Populated row:** each row reads `place. change step-kind step-name · why · waited N`. The `why` is the new `said` text and falls back to the four old words when `said` is missing. That fallback covers tickets older code wrote. The tooltip adds weight, level, whether it was marked or aged, dependents and the folder name. Everything the person needs is in the visible text. Rows use `textContent` through `h()`, and `white-space: normal` is set on the culprit text, so a long sentence should wrap at phone width.
- **Small finding:** the waiting card's line (`machineWait`) shows only an icon, the place, the slot count and the duration. The full `said` text is only in its `title` tooltip. That text isn't reachable by keyboard or touch. The strip row above it does carry the words visibly, so the information is still on the page. For the card, consider putting a short `said` in the line itself, or in an `aria-label`.
- **Small finding:** the icon's accessible name is still the old cause word, for example "cores reserved". A screen reader then says the old, vaguer word instead of "cores booked". Consider using `w.said` as its label.
- **Done well:** every wait now says which kind it is and who holds things up. The old cause words stay as a fallback, so an unknown or older ticket still renders. The empty state says what is happening ("no step waits for a slot").

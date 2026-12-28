# Decisions

- [x] D1 (builder round 1, default): Open on Not taken when the page loads, and keep the filter the person picks, across polls and reopens, until the page reloads? Going ahead with this unless told otherwise. → settled by the approver: The intent's Outcome has the drawer open on Not taken and keep the picked filter "as today". Its Approach makes Not taken the default. Round 2's builder report confirms that code was built and left alone. The open question is answered by the spec, and the choice is local to the board's UI.
  - OPTION: default on load, held after a pick — same as how the filter behaves today; a person who picked All keeps seeing All
  - OPTION: Not taken on every open — the drawer always starts at what's free; a picked filter is lost when the drawer closes
  - WHY: the intent asks that the picked filter is still held as today, and today nothing resets it
  - REASON: spec

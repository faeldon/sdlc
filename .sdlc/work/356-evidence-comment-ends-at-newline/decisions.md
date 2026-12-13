# Decisions

- [x] D1 (builder round 1, default): Should blank lines keep their current behaviour (a blank line or `a;\nb` keeps the whole call as one part) and go to a follow-up? Going ahead with keeping them unchanged unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: keep blank lines as they are — matches the Outcome's "what still keeps a call whole stays whole"; a call with a blank line between steps still reads as one part
  - OPTION: a whitespace-only line adds no part, in this change — more calls split; widens the scope past the Approach
  - WHY: the Outcome says to keep whatever keeps a call whole, and the intent only assumed blank lines already split

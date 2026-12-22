VERDICT: PASS

## Notes

**What I read**
- Both screenshots (1280×800 and 390×844).
- `intent.md`, `spec.md` and `plan.md`.
- The new `instruct/SKILL.md`, `words.md`'s *Words about the queue*, `instructionsBand()` in `scripts/board.html`, and the `instruct` commands in `factory.py`.
- Searches of the changed docs for the skill and the panel's name. There is no `decisions.md`.

**States I couldn't see**
- Neither screenshot shows the instructions panel, so I judged the retitle from the code. The heading and `aria-label` both read `Your instructions`, and the panel stays hidden with no open lines. Each row is a `details`/`summary`, so it can be opened from the keyboard.
- The skill's dialogs aren't screens, so I judged them from the skill's text:
  - With no words it lists the lines, or says there are none, and stops.
  - A stale line is given with the command that closes it.
  - A refusal from the script is reported as printed, with nothing retried.
  - Every write has its own question, and the preview shows what will be recorded.

**Smaller findings**
1. `instruct/SKILL.md`, *An effect that belongs to another step*: "name the step and stop, until the person says it is done or asks for the line alone" doesn't tell the agent to offer those two replies. The person may not know they can ask for the line alone.
2. Same section: "The ledger line alone stops nothing" is written for the agent. In the case where no step carries the effect (*hold 431 until we've read 430's design*), nothing says to tell the person that 431 isn't held. They could reasonably think it is.

**Done well**
The question previews the whole line, including the short name and how-to-check words the person used to get without being asked. `words.md` sends plain words to the same rules and question, so nobody has to retype an instruction as a command.

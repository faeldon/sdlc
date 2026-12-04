
**Resolved**

- *Does the builder or the script raise the round-1 decision?* The builder, as a blocking `- DECISION:` with fixed options. A pending blocking line already pauses the run before the gate and review (`run_state.loop_state()`, the `pending` branch comes before build and gate), while the script only reads `- UNTESTABLE:` after the round is reviewed (`early_stop()`). R7.
- *Does the draft check also cover a Tier 1's Approach?* No. The factory never drafts an Approach (`/sdlc:intent` does, with the person), so there is no draft to check. A Tier 1's untestable line keeps today's path, and `upgrade to Tier 2` already exists for one that needs numbered requirements.
- *Where does this repo answer the new slot?* In `.sdlc/SDLC.md`, under `## Running the stages > ### Stage 4 — Test > #### Checks only a person runs`, naming `sdlc.py run-cases` (paid) and ship's behaviour and UI checks run at the person's prompt. R4.

**Left for you**

- *How does a yes to "move R<n> to Verification" reach the spec?* The spec recommends `factory.py move`: a mechanical, fixed-text edit made on your `decide` answer. It's cheap, no model touches the approved prose, and the spec numbering stays as it was. The other choice is to re-draft with the spec-writer and ask the build WAIT again, as an upgrade does. You would then see and approve the whole revised spec, at the cost of a model run, a second full approval, and a draft that may change more than the one line. Choosing it would replace R9–R14 with a `move`-flavoured spec step modelled on `spec`/`write-spec`.
- *Should `move` be in `PAUSES`, so the board shows the change as waiting?* The spec follows `upgrade`'s precedent and adds it, though the supervisor runs `move` itself straight after your answer. Leaving it out of `PAUSES` would mean the board shows the step at the build position as running, not paused.

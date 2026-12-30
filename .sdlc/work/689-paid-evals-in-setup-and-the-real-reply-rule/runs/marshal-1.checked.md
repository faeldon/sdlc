CALL: 1 plan 689-paid-evals-in-setup-and-the-real-reply-rule
FAILURE: none
RULING: ORDER 689-paid-evals-in-setup-and-the-real-reply-rule, 720-hand-gate-says-it-waits-before-giving-up, 718-workflow-agents-are-counted-in-what-a-session-cost
WHY: 689 is the one both others overlap (718 on docs/REFERENCE.md, 720 on scripts/sdlc.py), so it goes first; 720 is small and next; 718 is the largest and goes last; no dependencies or sensitive paths constrain the order
OUTCOME: acted

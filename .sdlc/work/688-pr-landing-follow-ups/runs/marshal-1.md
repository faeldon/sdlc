698 is small (+15 −2, no sensitive paths) and 688 is large (+335 −50) and touches four sensitive paths. The two overlap only in `plugins/factory/README.md`. Neither depends on the other. Stacking 698 first lets the small docs change settle the shared README. 688 then stacks on top, so if the tip goes red, the fault is more clearly 688's. No change has become ready since the train began, so there is nothing to add.

RULING: ORDER 698-workflow-tool-weighed, 688-pr-landing-follow-ups
WHY: 698 is a small docs-only change with no sensitive paths and 688 is large with four sensitive paths, so the large, risky one goes last; they share only plugins/factory/README.md and neither depends on the other

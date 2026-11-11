Run the image-qa agent (Opus, six checklists in one pass) on $ARGUMENTS (a world name plus a list of images or a round folder).
One world per agent, at most two in parallel. Then give its JSON to that world's world-expert agent to rule on every FAIL and
QUESTION. Summarise counts, every accepted critical/major defect with its fix, and the single-panel re-renders to queue in
docs/15-render-backlog.md.

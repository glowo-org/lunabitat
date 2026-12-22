# Briefs the owner has approved

The text given to agents, word for word, for work whose result the owner approved. **Use them as they are.** Fill in only `{branch}`, `{scratchpad}`, the problem, and the kind of problem where the text says "linear-algebra". To change anything else, propose it to the owner first, with the reason, and wait for a yes; then change the file here, in a commit that names the approval.

| Work | Briefs | Approved by its result | Process |
|---|---|---|---|
| Revise a problem: figures, a plainer voice, Vietnamese (D-020, D-021) | `revise.md`, `revise-review.md`, and per problem `revise-prompts.md` | PRs 41 and 42, 13 linear-algebra problems | Opus, effort high. One agent revises (phase 1); a fresh one reviews, one reviewer at a time; the agent that revised applies the review and translates (phase 2; the owner, 2026-12-19) |
| Compose a new problem (M-007) | `compose.md`, `compose-review.md`, and per problem `compose-prompts.md` | PR 45, 6 problems of blocks 4 and 5 | Fable composes, Opus reviews, a fresh Opus agent applies the review and translates (the owner, 2026-12-18) |
| Shorten a problem that is already on prod: its own lesson only, prerequisites as concepts in the panel (D-022) | `shorten.md`, `shorten-review.md`, and per problem `shorten-prompts.md` | the pilot of 2026-12-22: `contrast-stretch`, `convex-hull`, six concepts | Opus, effort high. First copy `tools/*` and each statement of `main` (as `<slug>.main.md`) into `{scratchpad}`. The orchestrator runs `judge.py concept-catalog --page` on each problem, reads the whole catalog, and names the concepts the batch lacks. One agent per problem, one for those concepts (phase 1); what the writers report as missing the orchestrator looks up in the whole catalog: if it is there, the words they searched go into its `ALSO`; if not, the agent of the concepts writes it; either way the link is added in phase 2; one fresh reviewer for the batch; the agents that wrote apply the review and translate (phase 2) |
| Shorts (F-012) | `shorts/README.md` | PRs 46 to 48 | One agent per job, as that file says |

Changed since: `shorten.md` and `shorten-review.md` look for the concepts there are, and report the missing ones; `shorten.md` links a skill the problem only uses (`assumes:`), after `sobel-magnitude` had been left without its clearest prerequisite (the owner, 2026-12-22, evening); both search the bank by words, in English, and the writer reads a concept before linking it (the owner, 2026-12-22, night).

Before work on many problems: find the row it belongs to and say to the owner which brief will be used. No row: write the brief, try it on a few problems, and let the owner approve the result before going on; then save it here, not in a scratchpad.

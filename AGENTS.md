# AGENTS.md

## Project knowledge

At session start and after compaction, load the `wayfold` skill, read `docs/project/STORY.md` and `docs/project/PROJECT.md`, then run `node ~/.agents/skills/wayfold/check.mjs docs/project --start` from the repository root. Read relevant items by id. Propose owner-level decisions and wait for the owner to decide.

Read `REPO.md` for commands and architecture. Use the task table in PROJECT.md and the **Now** section of W-026. If the startup hook already supplied the current Wayfold report, use it. If hooks are unavailable run `python3 problems/briefs/tools/brief.py map` manually. Follow the same rules for compaction, privacy, approvals and approved prompts as Claude Code. Never substitute a different agent model without the owner's agreement. Do not print secrets or private email addresses.

---
id: W-024
kind: work
title: Delete the stale branches of the repository
summary: The owner wants an agent to delete the stalled branches, local and on GitHub; almost all are merged, five hold a commit main lacks and need the owner's word, and the branch of PR 53 stays.
level: tech
status: blocked
links: [W-016, W-023]
updated: 2026-12-22
---
Asked by the owner (2026-12-22), to be done after the compaction. Counted that day against `origin/main` (2df2a28); count again first: `git rev-list --count origin/main..<branch>` and `git cherry origin/main <branch>`.

**Keep**: `main`; `claude/linalg-last-four`, local and remote, while PR 53 is open; the branch these notes are on, until it is merged.

**Merged, nothing to lose** (0 commits that `main` lacks): 23 local branches and 49 on GitHub, every other `claude/*` and `deploy-org-runner`. The local `claude/linalg-style` has one commit more, but its content is on `main`.

**Hold something `main` lacks, ask the owner by name**:
- `origin/claude/cv-style`, 21 commits: PR 51, closed, not merged; a copy is in `/home/glowo/Programming/lunabitat-nhap/`.
- local `claude/vi-warning`, 1 commit (2026-12-17), never pushed: a Warnings box on the problem page for a missing translation.
- `origin/claude/problems-batch-1-rest`, `origin/claude/v2-picks`, `origin/gpt/shorts-metrics-otsu`, 1 commit each: look at what it is before asking.

A deletion on GitHub cannot be taken back from here: show the owner the list, and write the last commit of each into the answer. The worktree of `claude/linalg-last-four` is prunable (its folder is gone): `git worktree prune`.

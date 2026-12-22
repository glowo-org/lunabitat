---
id: W-024
kind: work
title: Delete the stale branches of the repository
summary: Every branch whose content is on main is deleted, 25 local and 52 on GitHub; only claude/cv-style (PR 51, closed) waits for the owner's word, and the branch of PR 53 stays until it is merged.
level: tech
status: blocked
links: [W-016, W-023]
updated: 2026-12-22
---
Asked by the owner (2026-12-22). Done that day: a branch was deleted when `git cherry origin/main <branch>` showed no commit of its own. Four of the five thought to hold something `main` lacks turned out to be on `main` as other commits (`claude/vi-warning` as e51ce09 + 359ead9). The last commit of each deleted branch is in `data/drafts/deleted-branches-2026-12-22.txt` (git-ignored, dev machine); `git branch <name> <commit>` brings one back.

**Waits for the owner**: `origin/claude/cv-style`, 21 commits that `main` lacks (PR 51, closed, not merged; the CV problems were redone in PR 52). A whole copy is in `/home/glowo/Programming/lunabitat-nhap/cv-lan-1/cv-style.bundle`, verified, same last commit cc84da2.

**Keep**: `main`; `claude/linalg-last-four`, local and remote, while PR 53 is open; the branch these notes are on, until it is merged.

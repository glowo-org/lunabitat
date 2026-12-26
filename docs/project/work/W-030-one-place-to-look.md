---
id: W-030
kind: work
title: One place to look, and a check that keeps it true
summary: After compactions Claude wrote prompts anew where approved ones existed; the approved texts move to one place, a table says what to open before which job, and a script fails when either is out of date.
level: tech
status: active
links: [W-026, W-029, W-017, M-007]
updated: 2026-12-26
---
**Why** (the owner, 2026-12-26): "mỗi lần compaction là một lần bạn quên hết và tự làm theo ý của bạn". They agreed to the four steps, with one condition: a table that nobody is made to update is a broken one. This comes **before** the ideas for the new ways of answering (W-029), whose prompt is ready and waits (`data/drafts/ideas-2/brief.md`).

1. **One place**: every prompt in use lives in `problems/briefs/`; `data/drafts/<batch>/` holds only what was sent and what came back.
2. **The table** "before this job, open this" stands in `docs/project/PROJECT.md`, which every session and every compaction loads.
3. **The check** `problems/briefs/tools/brief.py`: `map` fails when a guide or a prompt is not in the table, or the table names a file that is gone (also in CI); `fill` writes a prompt from an approved text, with its additions set apart; `check` says of a prompt what it changes of the approved text, before it is sent.
4. **Less to read**: the lines proposed for the briefs, spread over W-026, become one proposal the owner answers once; W-026 and W-029 keep only what is next.

**Done**: 1 (six prompts and five tools moved into `problems/briefs/`), 2 and 3 (table, `brief.py`, a CI step), 4 (D-033 is the one proposal; W-026 a third shorter, W-029 without what is built).

**Left**: the owner's answer to D-033; and whether the check also runs by itself inside Claude Code: a hook in `.claude/settings.json` that refuses to start an agent whose prompt file names no approved text, and shows the table's state when a session starts. That is a standing setting, so only with their yes.

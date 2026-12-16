---
id: W-014
kind: work
title: Vietnamese translations of problem pages, and a content-language switch
summary: D-021: every page may have a Vietnamese translation beside it; the learner picks English or Vietnamese for the content, the interface stays English. First the three D-020 problems, by three Opus translators.
level: tech
status: active
links: [D-021, D-020, W-013]
updated: 2026-12-16
---
**Goal**: D-021. Branch `claude/vietnamese` (on top of `claude/libraries-when-code`, not pushed yet).

**Plan**:
1. Judge: `problem.vi.md`, `checkpoint.vi.md`, `after.vi.md` beside the English files; a `.vi.md` frontmatter may override `title` and `label_<f>`, nothing else. `page --lang vi`; `list` adds the Vietnamese overview (and the pages of problems without variants). Figure functions and `show` may take `lang`. Verify: same page breaks as the English file, same field labels, every variant renders, figures draw.
2. Three Opus translators: `columns-of-a-matrix`, `build-a-transform`, `warp-affine`.
3. Web: a content-language switch (English / Tiếng Việt) on problem and attempt pages, kept in a cookie; pages fall back to English where no translation exists; proof sheets take `?lang=vi`.
4. Check the Vietnamese pages (proof sheets, a walk), commit, then a PR when the owner asks.

**Done**: steps 1–3. The judge reads `*.vi.md` beside each page and checks them in verify; `page --lang vi`; `list` carries each problem's translations. The web keeps the choice in a `content_lang` cookie, switches with `/lang?to=vi`, shows an EN/VI toggle next to the username in the top bar (owner, 2026-12-16; it was a line on problem and attempt pages), and falls back to English page by page. Three Opus translators did `columns-of-a-matrix`, `build-a-transform` and `warp-affine` (figure words through `name(p, lang)`, template words through `show(p, lang)`; English output byte-identical). Bank verify, `pnpm check`, English walks and a Vietnamese attempt as the test account pass.

**Next**: the owner tries the Vietnamese pages; a PR when they ask. `Row` captions do not wrap, so long Vietnamese captions had to be shortened by hand: a wrapping caption in `draw.py` would help the next translations. A translated label must not contain " #" (the frontmatter parser cuts there).

**Traps**: template variables that hold English words (`sense`, `frame`, a `show(p)` text) leak English into a Vietnamese page; translate them in the template or in `show(p, lang)`.

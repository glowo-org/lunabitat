**The same for every problem of this batch.**
- Read the opening once more after the change, as somebody who has seen none of the checkpoints: it must not tell how a step is done, nor count the steps.
- The locked variants stay as they are if the rules allow: run `lock` again only if a rule rejects one or a decision above asks for it (nobody has attempted this problem yet), and say so.
- New wrong answers get their rules in `variants.py`, written out, never imported.
- An exact value is written with "=", a rounded one with "≈" and four digits where the form wants four.
- Run `uv run judge/judge.py verify <slug>` and the web walk (`node --env-file=web/.env web/scripts/e2e-attempt-refs.mjs http://localhost:5173 . <slug>`). All agents share one test account and one judge there: a wait of a minute is normal, and if a walk dies with a socket error, wait and run it again. Never print `web/.env`.
- Add `reviewer: Opus 5.6` under `composer:` in `problem.md`.
- Translate as AUTHORING §2 **Translations** says. The words of the bank for these two subjects, set by `problems/contrast-is-a-slope/`, `problems/one-token-at-a-time/` and the concepts `derivative-as-slope`, `differentiation-rules`, `exponentials-and-sigmoid`, `conditional-probability`, `bayes-rule` (all have Vietnamese; read those your pages touch):
  - "độ dốc (slope)", "đạo hàm (derivative)", "tiếp tuyến (tangent)", "bước", "tiến dần về", "tỉ giá"; "quy tắc tích", "quy tắc thương", "quy tắc chuỗi (chain rule)", "luỹ thừa";
  - "xác suất", "biến cố (event)", "xác suất có điều kiện (conditional probability)", "khi biết" for the bar, "khả năng" for the chance of one line or one case, "đường đi" in a tree, "nguyên nhân" and "dấu hiệu" for cause and sign, "phổ biến đến đâu" for how common a cause is, "gạch bỏ" for crossing out;
  - "Lỗi hay gặp là …" for "The slip is …"; "Cần nộp" for "What to submit"; "Tiếp theo" for "Next"; "Gõ phân số như `7/3`. Số thập phân cũng được, nếu đúng đến bốn chữ số thập phân."; large numbers with a thin space, "10 000".
  Models of the voice: the two problems just named, their `*.vi.md`. Words inside figures through `name(p, lang)`, template words through `show(p, lang)`. Keep the English output unchanged: snapshot `page` for all 30 variants once the English fixes are done, before you add `lang`, and compare after.
- Report as the brief's phase 2 says, with the words on every page, and what you did not apply and why.
- Edit only the folder of your problem. Other agents work beside you on other problems: complaints of verify about those are not yours. Download nothing, delete nothing you did not create, start no dev server of your own. Do the work yourself, without starting other agents. Do not commit.

**Phase 2 of your five concepts: apply the review, then translate.**

The review is in `{batch}/review-concepts.md`. Nothing is blocking.

1. Apply every "Should fix" and every nit. Both of your doubts are settled there: the mirror of the sigmoid and the figure of `bayes-rule` stay. Where a replacement reads worse to you than what stands there, or takes a text over 150 words, find your own wording that says the same, and tell me.
2. Look at each concept at the panel's width again.
3. Write the Vietnamese, natural rather than literal, in the words the two finished problems have set (`problems/contrast-is-a-slope/` and `problems/one-token-at-a-time/`, their `*.vi.md`):
   - "đạo hàm (derivative)", "độ dốc (slope)", "tiếp tuyến (tangent)", "bước", "tiến dần về"; "đạo hàm cấp hai (second derivative)";
   - "quy tắc đạo hàm (differentiation rules)", "quy tắc tích", "quy tắc thương", "quy tắc dây chuyền (chain rule)": look at what `concepts/multivariable-chain-rule.py` calls it, and keep to that;
   - "hàm mũ (exponential)", "logarit tự nhiên (natural logarithm)", "hàm sigmoid", "điểm số" for a score; "tràn số" for overflow: look at how `softmax-and-cross-entropy` and `float-precision` say it;
   - "xác suất có điều kiện (conditional probability)", "biến cố (event)", "khi biết" for the bar;
   - "quy tắc Bayes (Bayes' rule)", "nguyên nhân" and "dấu hiệu" for cause and sign, "xác suất tiên nghiệm (prior)", "xác suất hậu nghiệm (posterior)".
   Words in figures through `figures(p, lang)`. The English stays as you leave it in step 1.
4. `uv run judge/judge.py verify-concepts` passes. Look at the Vietnamese at the panel's width too (`… concept-shot.sh <id> vi`), and take the folder `problems/briefs/tools/shots/` away again when you are done.
5. Add `REVIEWER = "Opus 5.6"` under `COMPOSER` in each file.

Report: what you worded yourself, the words in each text, 3–5 Vietnamese terms you were unsure of, and the paths of the pictures. Do not commit.

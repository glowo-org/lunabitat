"""Count the entries when a column meets a one-dimensional array."""
KIND = "number"
SECONDS = 15
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    n, m = rng.choice([2, 3, 4, 5, 6, 7], 2, replace=False).tolist()
    return {"n": n, "m": m, "answer": n * m, "listed": n + m, "matched": min(n, m)}


def check(p):
    import numpy as np

    assert (np.zeros((p["n"], 1)) - np.zeros(p["m"])).size == p["answer"]
    assert len({p["answer"], p["listed"], p["matched"]}) == 3


ASK = {
    "en": "`a` has shape `({{ n }}, 1)` and `b` has shape `({{ m }},)`. How many numbers does `a - b` hold?",
    "vi": "`a` có kích thước `({{ n }}, 1)`, còn `b` có kích thước `({{ m }},)`. Mảng `a - b` chứa bao nhiêu số?",
}
ANSWER = "answer"
SLIPS = [
    ("listed", {"en": "That counts the numbers that go in. Each number of `a` meets all {{ m }} numbers of `b`.", "vi": "Đó là số phần tử của hai mảng cộng lại. Mỗi số của `a` được ghép với cả {{ m }} số của `b`."}),
    ("matched", {"en": "That pairs the numbers one by one. `a` is a column, so each of its numbers meets all of `b`.", "vi": "Cách này ghép từng số với một số. `a` là một cột, nên mỗi số của nó được ghép với cả `b`."}),
]
WHY = {
    "en": "The missing axis of `b` counts as 1, so `({{ n }}, 1)` meets `(1, {{ m }})`. The result has shape `({{ n }}, {{ m }})`: {{ n }} × {{ m }} = {{ answer }} numbers.",
    "vi": "Trục bị thiếu của `b` được coi là dài 1, nên `({{ n }}, 1)` ghép với `(1, {{ m }})`. Kết quả có kích thước `({{ n }}, {{ m }})`: {{ n }} × {{ m }} = {{ answer }} số.",
}
HINTS = [
    {"en": "`b` is one axis short. How long does that axis count as?", "vi": "`b` thiếu một trục. Trục đó được coi là dài bao nhiêu?"},
]

"""Track an edited entry shared by two windows with different maxima."""
KIND = "choice"
SECONDS = 20
SEED = "pooling/edits-with-same-maximum"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    middle = int(rng.integers(2, 7))
    edges = rng.permutation([middle - 1, middle + 1]).tolist()
    affected = edges.index(middle - 1)
    return {"row": [edges[0], middle, edges[1]], "new": middle - 2,
            "right": "AB"[affected], "wrong": "AB"[1 - affected], "high": middle + 1}


def check(p):
    import numpy as np

    before = np.array([p["row"], [0, 0, 0]])
    after = before.copy()
    after[0, 1] = p["new"]
    windows = np.lib.stride_tricks.sliding_window_view
    changed = windows(before, (2, 2)).max(axis=(-1, -2)) != windows(after, (2, 2)).max(axis=(-1, -2))
    assert [name for name, flag in zip("AB", changed[0]) if flag] == [p["right"]]
    assert [name for name, flag in zip("AB", changed[0]) if not flag] == [p["wrong"]]


ASK = {
    "en": "Max pool $ {{ [row, [0, 0, 0]] | tex }}$ with 2 × 2 windows and stride 1. Call the outputs A and B, from left to right. Change the top middle entry to {{ new }}. Which outputs change?",
    "vi": "Áp dụng max pooling cho $ {{ [row, [0, 0, 0]] | tex }}$ với cửa sổ 2 × 2 và bước 1. Gọi hai ô đầu ra lần lượt từ trái sang phải là A và B. Đổi ô giữa hàng trên thành {{ new }}. Ô đầu ra nào đổi giá trị?",
}
RIGHT = {"en": "Only {{ right }}", "vi": "Chỉ {{ right }}"}
WRONG = [
    ({"en": "Only {{ wrong }}", "vi": "Chỉ {{ wrong }}"},
     {"en": "{{ wrong }} still sees {{ high }}, the higher value.",
      "vi": "Cửa sổ của {{ wrong }} vẫn chứa giá trị lớn hơn là {{ high }}."}),
    ({"en": "Both A and B", "vi": "Cả A và B"},
     {"en": "Both windows see the edit, but {{ wrong }} keeps {{ high }}.",
      "vi": "Cả hai cửa sổ chứa ô vừa đổi, nhưng {{ wrong }} vẫn giữ giá trị {{ high }}."}),
    ({"en": "Neither A nor B", "vi": "Cả A và B đều giữ nguyên"},
     {"en": "{{ right }} loses the only copy of its previous maximum.",
      "vi": "Cửa sổ của {{ right }} mất ô duy nhất có giá trị lớn nhất cũ."}),
]
WHY = {
    "en": "The middle entry belongs to both windows. It was the maximum only in the window for {{ right }}.",
    "vi": "Ô ở giữa thuộc cả hai cửa sổ. Giá trị cũ của nó chỉ lớn nhất trong cửa sổ cho ra {{ right }}.",
}


HINTS = [
    {"en": "Which windows contain the edited entry?", "vi": "Cửa sổ nào chứa ô vừa đổi?"},
    {"en": "What was each window's maximum before?", "vi": "Trước khi đổi, giá trị lớn nhất của từng cửa sổ là gì?"},
]

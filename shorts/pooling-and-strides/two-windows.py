"""Take a separate maximum for each window in a tiny map."""
KIND = "choice"
SECONDS = 20
SEED = "pooling/two-windows"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    left, right = rng.choice([2, 3, 4, 5, 6, 7, 8], size=2, replace=False).tolist()
    a, b, c, d = rng.permutation([left, left - 1, left - 1, left - 2]).tolist()
    e, f, g, h = rng.permutation([right, right - 1, right - 1, right - 2]).tolist()
    return {"tile": [[a, b, e, f], [c, d, g, h]], "out": [max(a, b, c, d), max(e, f, g, h)],
            "whole": [max(left, right)] * 2, "mean": [left - 1, right - 1]}


def check(p):
    import numpy as np

    halves = np.array(p["tile"]).reshape(2, 2, 2).transpose(1, 0, 2)
    assert halves.max(axis=(1, 2)).tolist() == p["out"]
    assert halves.mean(axis=(1, 2)).tolist() == p["mean"]
    assert p["out"] != p["whole"]


ASK = {
    "en": "Max pool ${{ tile | tex }}$ with one $2 \\times 2$ window on the left and one on the right. What are the two outputs, left to right?",
    "vi": "Áp dụng max pooling cho ${{ tile | tex }}$ với một cửa sổ $2 \\times 2$ bên trái và một cửa sổ bên phải. Hai kết quả từ trái sang phải là gì?",
}
RIGHT = "$[{{ out | join(', ') }}]$"
WRONG = [
    ("$[{{ whole | join(', ') }}]$", {"en": "You used the maximum of the whole map for both windows.",
                                      "vi": "Bạn dùng giá trị lớn nhất của cả ảnh cho cả hai cửa sổ."}),
    ("$[{{ mean | join(', ') }}]$", {"en": "Those are the two window means, computed by averaging their four entries.",
                                     "vi": "Đó là hai giá trị trung bình, mỗi giá trị lấy từ bốn ô của một cửa sổ."}),
]
WHY = {
    "en": "The largest of the four values on the left is {{ out[0] }}. On the right it is {{ out[1] }}.",
    "vi": "Giá trị lớn nhất trong bốn ô bên trái là {{ out[0] }}. Bên phải, giá trị lớn nhất là {{ out[1] }}.",
}
HINTS = [
    {"en": "Which four numbers does each window see?", "vi": "Mỗi cửa sổ thấy bốn số nào?"},
]

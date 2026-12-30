"""Find the smallest box radius that sees the entire image at every centre."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    longer = int(rng.integers(4, 8))
    shorter = int(rng.integers(2, longer))
    h, w = (longer, shorter) if rng.integers(2) else (shorter, longer)
    return {"h": h, "w": w, "answer": max(h - 1, w - 1),
            "half": longer // 2, "diagonal": h + w - 2}


def check(p):
    import numpy as np

    h, w = p["h"], p["w"]
    image = np.zeros((h, w))
    image[-1, -1] = 1
    for r in range(max(h, w)):
        outputs = [image[max(0, y - r):y + r + 1, max(0, x - r):x + r + 1].mean()
                   for y in range(h) for x in range(w)]
        assert all(value == image.mean() for value in outputs) == (r >= p["answer"])


ASK = {
    "en": "An image has {{ h }} rows and {{ w }} columns. What is the smallest box filter radius that makes every window include the whole image, even at the corners?",
    "vi": "Ảnh có {{ h }} hàng và {{ w }} cột. Bán kính nhỏ nhất của bộ lọc hộp là bao nhiêu để cửa sổ luôn chứa cả ảnh, kể cả khi tâm ở góc?",
}
ANSWER = "answer"
SLIPS = [
    ("half", {"en": "That radius covers the image from a middle pixel. A corner window has to reach farther.", "vi": "Bán kính đó đủ để phủ cả ảnh từ một điểm ảnh ở giữa. Cửa sổ ở góc phải vươn xa hơn."}),
    ("diagonal", {"en": "The radius reaches independently along rows and columns, so adding the two distances overstates the needed radius.", "vi": "Cửa sổ vuông vươn theo cả hàng và cột. Cộng hai khoảng cách cho bán kính lớn hơn mức cần thiết."}),
]
WHY = {
    "en": "From a corner the window must reach {{ h - 1 }} rows and {{ w - 1 }} columns. A square window needs a radius equal to the larger distance, {{ answer }}.",
    "vi": "Từ một góc, cửa sổ phải vươn {{ h - 1 }} hàng và {{ w - 1 }} cột. Bán kính của cửa sổ vuông bằng khoảng cách lớn hơn, tức {{ answer }}.",
}

HINTS = [
    {"en": "The row and column gaps from one corner to the opposite corner.", "vi": "Khoảng cách theo hàng và theo cột giữa hai góc đối diện."},
]

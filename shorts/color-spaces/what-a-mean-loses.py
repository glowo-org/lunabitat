"""Recognise a brightness difference lost to an equal-channel average."""
KIND = "choice"
SECONDS = 20
SEED = "luma/what-a-mean-loses"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

CHANNELS = {"en": ["red", "green", "blue"], "vi": ["đỏ", "xanh lá", "xanh dương"]}


def make(rng):
    a, b = rng.choice(3, 2, replace=False).tolist()
    level = int(rng.choice([60, 90, 120, 150, 180, 210]))
    weights = [299, 587, 114]
    sums = [level * weights[a], level * weights[b]]
    brighter = "AB"[int(sums[1] > sums[0])]
    return {"channels": {lang: [names[a], names[b]] for lang, names in CHANNELS.items()},
            "level": level, "a": a, "b": b, "right": brighter, "other": "BA"["AB".index(brighter)]}


def check(p):
    import numpy as np

    pixels = (np.eye(3, dtype=int) * p["level"])[[p["a"], p["b"]]]
    gray = (pixels @ [299, 587, 114] + 500) // 1000
    assert pixels[0].mean() == pixels[1].mean()
    assert gray[0] != gray[1] and "AB"[int(gray.argmax())] == p["right"]


ASK = {
    "en": "Pixel A is pure {{ channels.en[0] }} and B is pure {{ channels.en[1] }}, each with its active channel at {{ level }}. Which is brighter under an RGB mean, then under BT.601 luma?",
    "vi": "Điểm ảnh A có màu {{ channels.vi[0] }} thuần, B có màu {{ channels.vi[1] }} thuần. Kênh duy nhất khác 0 ở mỗi điểm đều bằng {{ level }}. Điểm nào sáng hơn khi lấy trung bình RGB, rồi khi dùng luma BT.601?",
}
RIGHT = {"en": "Tie, then {{ right }}.", "vi": "Bằng nhau, rồi {{ right }}."}
WRONG = [
    ({"en": "Tie, then {{ other }}.", "vi": "Bằng nhau, rồi {{ other }}."},
     {"en": "The mean ties, but luma weights the active channel of {{ right }} more.",
      "vi": "Khi lấy trung bình thì bằng nhau, nhưng luma cho kênh khác 0 của {{ right }} trọng số lớn hơn."}),
    ({"en": "Tie in both cases.", "vi": "Bằng nhau trong cả hai trường hợp."},
     {"en": "That treats the channels as equally important even under luma.",
      "vi": "Cách này coi các kênh có trọng số bằng nhau ngay cả khi dùng luma."}),
    ({"en": "{{ right }} in both cases.", "vi": "{{ right }} trong cả hai trường hợp."},
     {"en": "The mean gives each channel the same weight, so it ties here.",
      "vi": "Trung bình cho các kênh cùng trọng số, nên ở đây hai điểm bằng nhau."}),
]
WHY = {
    "en": "The mean sees the same total at both pixels. Luma weights green most, then red, then blue, so {{ right }} is brighter.",
    "vi": "Hai điểm có tổng ba kênh bằng nhau. Luma cho trọng số lớn nhất ở xanh lá, rồi đỏ, rồi xanh dương, nên {{ right }} sáng hơn.",
}


HINTS = [
    {"en": "Same RGB total. Same channel weights?", "vi": "Cùng tổng RGB. Trọng số các kênh có như nhau không?"},
]

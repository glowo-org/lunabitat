"""Saturation from an RGB triple."""
KIND = "number"
SECONDS = 15
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    while True:
        top = int(rng.choice([4, 5, 8, 10]))
        low = int(rng.integers(0, top))
        mid = int(rng.integers(low, top + 1))
        s = (top - low) / top
        if low and round(s, 2) == s and all(abs(s - v) > 1e-9 for v in (top / 10, (top - low) / 10, low / top)):
            order = [int(i) for i in rng.permutation(3)]
            rgb = [[top, mid, low][i] / 10 for i in order]
            return {"rgb": rgb, "mx": top / 10, "mn": low / 10, "answer": s, "chroma": (top - low) / 10, "ratio": low / top}


def check(p):
    import colorsys

    assert abs(colorsys.rgb_to_hsv(*p["rgb"])[1] - p["answer"]) < 1e-9


ASK = {
    "en": "A pixel has $(R, G, B) = ({{ rgb | map('num') | join(', ') }})$. What is its saturation $S$ in HSV?",
    "vi": "Một điểm ảnh có $(R, G, B) = ({{ rgb | map('num') | join(', ') }})$. Độ bão hoà $S$ của nó trong HSV là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("chroma", {"en": "Divide that by the maximum.", "vi": "Còn phải chia số đó cho giá trị lớn nhất."}),
    ("mx", {"en": "That is the value $V$.", "vi": "Đó là độ sáng $V$."}),
    ("ratio", {"en": "That is $\\min / \\max$. The saturation is 1 minus that.", "vi": "Đó là $\\min / \\max$. Độ bão hoà bằng 1 trừ số đó."}),
]
WHY = {
    "en": r"$S = \tfrac{\max - \min}{\max} = \tfrac{ {{ mx | num }} - {{ mn | num }} }{ {{ mx | num }} } = {{ answer | num }}$. The middle channel does not matter.",
    "vi": r"$S = \tfrac{\max - \min}{\max} = \tfrac{ {{ mx | num }} - {{ mn | num }} }{ {{ mx | num }} } = {{ answer | num }}$. Kênh ở giữa không ảnh hưởng.",
}
HINTS = [
    {"en": "You need only the largest and the smallest channel.", "vi": "Bạn chỉ cần kênh lớn nhất và kênh nhỏ nhất."},
    {"en": "Their difference, divided by the largest.", "vi": "Lấy hiệu của chúng chia cho kênh lớn nhất."},
]

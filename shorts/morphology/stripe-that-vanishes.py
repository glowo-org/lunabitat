"""The thickest white stripe an opening wipes out, or the widest black gap a closing fills."""
from draw import canvas

KIND = "number"
SECONDS = 25
COMPOSER = "Opus 5.5"
COUNT = 8


def make(rng):
    r, closing = int(rng.integers(1, 5)), bool(rng.integers(2))
    return {"k": 2 * r + 1, "r": r, "closing": closing, "answer": 2 * r}


def check(p):
    import numpy as np

    r = p["r"]

    def window(m, how):  # positions outside the image are ignored
        return np.array([how(m[max(0, i - r):i + r + 1]) for i in range(m.size)])

    def works(width):
        m = np.zeros(80, bool)
        m[35:35 + width] = True
        if p["closing"]:
            return window(window(~m, np.any), np.all).all()
        return not window(window(m, np.all), np.any).any()

    assert works(p["answer"]) and not works(p["answer"] + 1)


def scene(p, lang, inside):
    """The stripe, its width named d, and the square: beside it, or laid over it where it must fit."""
    wide, high, d, side = 300, 130, 76, {3: 34, 5: 44, 7: 54, 9: 62}[p["k"]]
    f = canvas(wide, high + 30)
    stripe, ground = ("#2b3036", "#ffffff") if p["closing"] else ("#ffffff", "#2b3036")
    f._rect(1, 29, wide - 1, high + 29, ground, 1, "#2b3036", 1.4, 0)
    x = 60
    f._rect(x, 29.7, x + d, high + 28.3, stripe, 1, None, 0, 1)
    f._arrow((x + d / 2, 16), (x + 2, 16), "orange", 1.6)
    f._arrow((x + d / 2, 16), (x + d - 2, 16), "orange", 1.6)
    f._label((x + d / 2, 6), "d", "orange")
    at = x + d / 2 - side / 2 if inside else 205
    f._rect(at, 94 - side / 2, at + side, 94 + side / 2, "purple", 0.25, "purple", 2.2, 3)
    if not inside:
        f._label((at + side / 2, 14), f"{p['k']} × {p['k']}", "purple", upright=True)
    return f


def figures(p, lang):
    return {"stripe": scene(p, lang, False), "fits": scene(p, lang, True)}


ASK = {
    "en": "![](figure:stripe)\n\n{% if closing %}A black gap, $d$ pixels wide, runs through a white area. You apply a **closing** with the purple square. What is the largest $d$ for which the gap fills up completely?{% else %}A white stripe, $d$ pixels wide, runs through a black image. You apply an **opening** with the purple square. What is the largest $d$ for which the stripe disappears?{% endif %}",
    "vi": "![](figure:stripe)\n\n{% if closing %}Một khe đen rộng $d$ điểm ảnh chạy dọc qua vùng trắng. Bạn dùng **phép đóng (closing)** với hình vuông màu tím. $d$ lớn nhất là bao nhiêu để khe vẫn được lấp kín?{% else %}Một dải trắng rộng $d$ điểm ảnh chạy dọc qua ảnh đen. Bạn dùng **phép mở (opening)** với hình vuông màu tím. $d$ lớn nhất là bao nhiêu để dải trắng vẫn bị xoá hết?{% endif %}",
}
ANSWER = "answer"
SLIPS = [
    ("k", {"en": "At {{ k }} pixels the square just fits into the {{ 'gap' if closing else 'stripe' }}, so the {{ 'gap' if closing else 'stripe' }} stays.", "vi": "Rộng {{ k }} thì hình vuông vừa lọt vào {{ 'khe' if closing else 'dải' }}, nên {{ 'khe' if closing else 'dải' }} còn nguyên."}),
    ("r", {"en": "The {{ 'gap' if closing else 'stripe' }} shrinks from both sides at once, {{ r }} from each.", "vi": "{{ 'Khe' if closing else 'Dải' }} hẹp lại từ cả hai phía cùng lúc, mỗi phía {{ r }}."}),
]
WHY = {
    "en": "![](figure:fits)\n\nAsk whether the square fits into the {{ 'gap' if closing else 'stripe' }}. It needs {{ k }} pixels. With {{ answer }} or fewer it does not fit, and the {{ 'gap is filled' if closing else 'stripe is wiped out' }}.",
    "vi": "![](figure:fits)\n\nHãy hỏi: hình vuông có lọt vào {{ 'khe' if closing else 'dải' }} không? Nó cần {{ k }} điểm ảnh. Với {{ answer }} điểm ảnh trở xuống thì không lọt, và {{ 'khe bị lấp' if closing else 'dải bị xoá' }}.",
}

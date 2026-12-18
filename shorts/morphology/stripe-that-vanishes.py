"""The thickest white stripe an opening wipes out, or the widest black gap a closing fills."""
KIND = "number"
SECONDS = 25
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"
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


ASK = {
    "en": "{% if closing %}A black gap runs from top to bottom through a white area. It is $d$ pixels wide. You apply a **closing** with a ${{ k }} \\times {{ k }}$ square. What is the largest $d$ for which the gap fills up completely?{% else %}A white stripe runs from top to bottom through a black image. It is $d$ pixels wide. You apply an **opening** with a ${{ k }} \\times {{ k }}$ square. What is the largest $d$ for which the stripe disappears?{% endif %}",
    "vi": "{% if closing %}Một khe đen chạy từ trên xuống dưới qua một vùng trắng, rộng $d$ điểm ảnh. Bạn dùng **phép đóng (closing)** với hình vuông ${{ k }} \\times {{ k }}$. $d$ lớn nhất là bao nhiêu để khe vẫn được lấp kín?{% else %}Một dải trắng chạy từ trên xuống dưới qua ảnh đen, rộng $d$ điểm ảnh. Bạn dùng **phép mở (opening)** với hình vuông ${{ k }} \\times {{ k }}$. $d$ lớn nhất là bao nhiêu để dải trắng vẫn bị xoá hết?{% endif %}",
}
ANSWER = "answer"
SLIPS = [
    ("k", {"en": "At {{ k }} pixels the square just fits into the {{ 'gap' if closing else 'stripe' }}, so the {{ 'gap' if closing else 'stripe' }} stays.", "vi": "Rộng {{ k }} thì hình vuông vừa lọt vào {{ 'khe' if closing else 'dải' }}, nên {{ 'khe' if closing else 'dải' }} còn nguyên."}),
    ("r", {"en": "The {{ 'gap' if closing else 'stripe' }} shrinks from both sides at once, {{ r }} from each.", "vi": "{{ 'Khe' if closing else 'Dải' }} hẹp lại từ cả hai phía cùng lúc, mỗi phía {{ r }}."}),
]
WHY = {
    "en": "Ask whether the square fits into the {{ 'gap' if closing else 'stripe' }}. It needs {{ k }} pixels. With {{ answer }} or fewer it does not fit, and the {{ 'gap is filled' if closing else 'stripe is wiped out' }}.",
    "vi": "Hãy hỏi: hình vuông có lọt vào {{ 'khe' if closing else 'dải' }} không? Nó cần {{ k }} điểm ảnh. Với {{ answer }} điểm ảnh trở xuống thì không lọt, và {{ 'khe bị lấp' if closing else 'dải bị xoá' }}.",
}
HINTS = [
    {"en": "Does the ${{ k }} \\times {{ k }}$ square fit into the {{ 'black gap' if closing else 'white stripe' }}? That decides whether the {{ 'gap' if closing else 'stripe' }} stays.", "vi": "Hình vuông ${{ k }} \\times {{ k }}$ có lọt vào {{ 'khe đen' if closing else 'dải trắng' }} không? Điều đó quyết định {{ 'khe' if closing else 'dải' }} có còn lại hay không."},
    {"en": "At which width does the square just fit in? You want the widest {{ 'gap' if closing else 'stripe' }} where it still does not.", "vi": "Rộng bao nhiêu thì hình vuông vừa lọt vào? Bạn cần {{ 'khe' if closing else 'dải' }} rộng nhất mà nó vẫn chưa lọt."},
]

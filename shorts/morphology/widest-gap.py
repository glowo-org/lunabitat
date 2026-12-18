"""The widest gap a closing can bridge, or the thickest bar an opening removes."""
KIND = "number"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

COUNT = 10


def make(rng):
    r, closing = int(rng.integers(1, 7)), bool(rng.integers(2))
    return {"k": 2 * r + 1, "r": r, "closing": closing, "answer": 2 * r}


def check(p):
    import numpy as np

    k, r = p["k"], p["r"]

    def window(m, how):  # positions outside the image are ignored
        return np.array([how(m[max(0, i - r):i + r + 1]) for i in range(m.size)])

    def works(width):
        m = np.zeros(80, bool)
        m[35:35 + width] = True
        if p["closing"]:
            m = ~m
            return window(window(m, np.any), np.all).all()
        return not window(window(m, np.all), np.any).any()

    assert works(p["answer"]) and not works(p["answer"] + 1)


ASK = {
    "en": "{% if closing %}A straight vertical crack runs through a large white area. What is the widest it can be, in pixels, so that a closing with a{{ 'n' if k == 11 }} ${{ k }} \\times {{ k }}$ square still fills it?{% else %}A long vertical white bar crosses a black image. What is the thickest it can be, in pixels, so that an opening with a{{ 'n' if k == 11 }} ${{ k }} \\times {{ k }}$ square still removes it?{% endif %}",
    "vi": "{% if closing %}Một vết nứt thẳng đứng chạy qua vùng trắng lớn. Nó rộng nhất bao nhiêu điểm ảnh để phép đóng (closing) với hình vuông ${{ k }} \\times {{ k }}$ vẫn lấp được?{% else %}Một thanh trắng dài, thẳng đứng, vắt qua ảnh đen. Nó dày nhất bao nhiêu điểm ảnh để phép mở (opening) với hình vuông ${{ k }} \\times {{ k }}$ vẫn xoá được?{% endif %}",
}
ANSWER = "answer"
SLIPS = [
    ("k", {"en": "{% if closing %}At {{ k }} pixels the square fits into the crack, and the crack stays.{% else %}At {{ k }} pixels the square fits inside the bar, and the bar stays.{% endif %}", "vi": "{% if closing %}Rộng {{ k }} điểm ảnh thì hình vuông lọt vào vết nứt, và vết nứt còn nguyên.{% else %}Dày {{ k }} điểm ảnh thì hình vuông nằm lọt trong thanh, và thanh còn nguyên.{% endif %}"}),
    ("r", {"en": "It works from both sides at once, {{ r }} from each.", "vi": "Nó làm từ cả hai phía cùng lúc, mỗi phía {{ r }}."}),
]
WHY = {
    "en": "{% if closing %}The dilation grows both banks by {{ r }}, so up to $2 \\cdot {{ r }} = {{ answer }}$ closes.{% else %}The erosion takes {{ r }} from each side, so up to $2 \\cdot {{ r }} = {{ answer }}$ vanishes.{% endif %} Only where the whole square fits does something stay.",
    "vi": "{% if closing %}Phép giãn nới mỗi bờ thêm {{ r }}, nên khe rộng tới $2 \\cdot {{ r }} = {{ answer }}$ sẽ khép lại.{% else %}Phép co lấy đi {{ r }} ở mỗi phía, nên dày tới $2 \\cdot {{ r }} = {{ answer }}$ sẽ biến mất.{% endif %} Chỉ chỗ nào hình vuông nằm lọt thì mới còn lại.",
}

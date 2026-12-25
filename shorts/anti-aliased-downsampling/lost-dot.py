"""Whether a single white pixel survives when the blur comes before or after halving."""
KIND = "choice"
SECONDS = 25
SEED = "image-pyramid/lost-dot"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    y, x = int(rng.integers(5, 25)), int(rng.integers(5, 25))
    if rng.random() < 0.15:  # both even a little more often than one time in four
        y, x = 2 * (y // 2), 2 * (x // 2)
    kept = y % 2 == 0 and x % 2 == 0
    odd = [n for n, v in (("row", y), ("column", x)) if v % 2]
    return {"y": y, "x": x, "kept": kept, "odd": odd[0] if odd else "", "at": y if y % 2 else x}


def check(p):
    import numpy as np

    k = np.array([1, 4, 6, 4, 1]) / 16

    def blur(m):
        q = np.pad(m, 2, mode="reflect")
        return np.array([[(q[a:a + 5, b:b + 5] * np.outer(k, k)).sum() for b in range(m.shape[1])] for a in range(m.shape[0])])

    image = np.zeros((32, 32))
    image[p["y"], p["x"]] = 1
    a, b = blur(image[::2, ::2]).max() > 0, blur(image)[::2, ::2].max() > 0
    assert b and a == p["kept"]


ASK = {
    "en": "A black image has one white pixel, in row {{ y }}, column {{ x }}. Method A keeps rows and columns 0, 2, 4, …, then blurs ($5 \\times 5$ Gaussian). Method B blurs first, then keeps those. Which small image still shows a trace of the white pixel?",
    "vi": "Một ảnh toàn đen, trừ một điểm ảnh trắng ở hàng {{ y }}, cột {{ x }}. Cách A: giữ các hàng và cột 0, 2, 4, …, rồi làm mờ bằng kernel Gauss $5 \\times 5$. Cách B: làm mờ trước, rồi mới giữ các hàng và cột đó. Ảnh nhỏ nào còn dấu vết của điểm trắng?",
}
RIGHT = {"en": "{{ 'both' if kept else 'only the one from B' }}", "vi": "{{ 'cả hai' if kept else 'chỉ ảnh của B' }}"}
WRONG = [
    ({"en": "{{ 'only the one from B' if kept else 'both' }}", "vi": "{{ 'chỉ ảnh của B' if kept else 'cả hai' }}"},
     {"en": "{% if kept %}Row {{ y }} and column {{ x }} are both even, so A keeps the white pixel too.{% else %}A drops {{ odd }} {{ at }} before it blurs, and the white pixel with it. Nothing is left to blur.{% endif %}",
      "vi": "{% if kept %}Hàng {{ y }} và cột {{ x }} đều chẵn, nên A cũng giữ lại điểm trắng.{% else %}A bỏ {{ 'hàng' if odd == 'row' else 'cột' }} {{ at }} trước khi làm mờ, và điểm trắng mất theo. Không còn gì để làm mờ.{% endif %}"}),
    ({"en": "only the one from A", "vi": "chỉ ảnh của A"},
     {"en": "In B, the blur spreads the white pixel over its neighbours, and some of those are always kept.", "vi": "Ở B, phép làm mờ dàn điểm trắng ra các điểm lân cận, và luôn có vài điểm trong số đó được giữ lại."}),
    ({"en": "neither", "vi": "không ảnh nào"},
     {"en": "In B, the blur spreads the white pixel over $5 \\times 5$ pixels, and some of those are always kept.", "vi": "Ở B, phép làm mờ dàn điểm trắng ra $5 \\times 5$ điểm ảnh, và luôn có vài điểm trong số đó được giữ lại."}),
]
WHY = {
    "en": "Blurring first lets every pixel leave something in the ones that are kept. Without it, a pixel counts only if its row and column are both even: {% if kept %}this one was lucky.{% else %}this one is lost.{% endif %}",
    "vi": "Làm mờ trước thì điểm ảnh nào cũng để lại một phần trong các điểm được giữ. Không làm mờ trước thì một điểm chỉ được tính khi cả hàng lẫn cột của nó đều chẵn: {% if kept %}điểm này gặp may.{% else %}điểm này bị mất.{% endif %}",
}
HINTS = [
    {"en": "Which pixels does halving throw away?", "vi": "Khi giảm một nửa, điểm ảnh nào bị bỏ đi?"},
    {"en": "Blur first: how far does the dot spread?", "vi": "Làm mờ trước: điểm trắng lan ra xa đến đâu?"},
]

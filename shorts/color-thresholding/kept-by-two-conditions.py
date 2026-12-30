"""Infer why both a red-channel floor and a red-contrast floor are needed."""
KIND = "choice"
SECONDS = 25
SEED = "color-segmentation/kept-by-two-conditions"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    bright = int(rng.integers(8, 11))
    dark = int(rng.integers(4, 7))
    rival = int(rng.integers(1, 3))
    # The dull sample ties the dot's red contrast; the neutral sample ties its R.
    rows = [(bright, bright - dark + rival, bright - dark + rival),
            (bright, bright, bright), (dark, rival, rival)]
    masks = [[r > dark, r - max(g, b) > 0] for r, g, b in rows]
    rules = [[r for r, _ in masks], [c for _, c in masks],
             [r and c for r, c in masks], [r or c for r, c in masks]]
    return {"rgb": [[v / 10 for v in row] for row in rows], "key": RULES[rules.index([True, False, False])]}


RULES = [
    {"en": "Require high $R$ alone.", "vi": "Chỉ đòi $R$ cao."},
    {"en": "Require high redness alone.", "vi": "Chỉ đòi độ đỏ cao."},
    {"en": "Require both high $R$ and high redness.", "vi": "Đòi cả $R$ và độ đỏ đều cao."},
    {"en": "Require high $R$ or high redness.", "vi": "Chỉ cần $R$ cao hoặc độ đỏ cao."},
]


def check(p):
    import numpy as np

    r, g, b = np.rint(np.array(p["rgb"]) * 10).astype(int).T
    expected = (True, False, False)
    possible = [set() for _ in RULES]
    for t in range(-1, 11):
        for u in range(-1, 11):
            high = r > t
            red = (r - g > u) & (r - b > u)
            for results, mask in zip(possible, [high, red, high & red, high | red]):
                results.add(tuple(mask))
    assert [i for i, results in enumerate(possible) if expected in results] == [RULES.index(p["key"])]


ASK = {
    "en": "A red mask keeps RGB $({{ rgb[0] | join(', ') }})$ but drops $({{ rgb[1] | join(', ') }})$ and $({{ rgb[2] | join(', ') }})$. Which rule can match all three decisions?",
    "vi": "Mask màu đỏ giữ điểm ảnh RGB $({{ rgb[0] | join(', ') }})$ nhưng loại $({{ rgb[1] | join(', ') }})$ và $({{ rgb[2] | join(', ') }})$. Quy tắc nào cho đúng cả ba kết quả?",
}
RIGHT = {"en": "{{ key.en }}", "vi": "{{ key.vi }}"}
WRONG = [
    (RULES[0], {"en": "The first two pixels tie on $R$, so this treats them alike.",
                "vi": "Hai điểm ảnh đầu có cùng $R$, nên quy tắc này xử lý chúng giống nhau."}),
    (RULES[1], {"en": "The first and last pixels have the same redness score.",
                "vi": "Điểm ảnh đầu và cuối có cùng điểm độ đỏ."}),
    (RULES[3], {"en": "Either test would also admit the rejected pixel that ties with the kept pixel on that test.",
                "vi": "Chỉ cần đạt một ngưỡng thì điểm ảnh có cùng giá trị ở ngưỡng đó với điểm được giữ cũng sẽ lọt."}),
]
WHY = {
    "en": "Demand a red advantage to reject the gray pixel with the same $R$. Demand high $R$ as well to reject the darker pixel with the same red advantage.",
    "vi": "Đòi kênh đỏ trội hơn hai kênh kia để loại điểm xám có cùng $R$. Đòi thêm $R$ cao để loại điểm tối hơn có cùng độ đỏ.",
}


HINTS = [
    {"en": "Each rejected pixel shares what with the kept one?", "vi": "Mỗi điểm bị loại giống điểm được giữ ở đặc điểm nào?"},
]

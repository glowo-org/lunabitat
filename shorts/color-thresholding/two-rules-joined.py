"""Identify what leaks into a bright-red mask when AND becomes OR."""
KIND = "choice"
SECONDS = 20
SEED = "color-segmentation/two-rules-joined"
COMPOSER = "GPT-6.2 Sol"

def make(rng):
    dim = int(rng.integers(5, 8)) / 10
    gray = int(rng.integers(2, 5)) / 10
    pixels = [(1, 1, 1), (dim, 0.1, 0.1), (gray, gray, gray)]
    tests = [(r > 0.8, r - max(g, b) > 0.3) for r, g, b in pixels]
    added = [name for name, (bright, red) in zip("ABC", tests) if bright != red]
    return {"pixels": pixels, "added": " + ".join(added)}


def check(p):
    import numpy as np

    r, g, b = np.array(p["pixels"]).T
    bright = r > 0.8
    red = (r - g > 0.3) & (r - b > 0.3)
    together = bright & red
    either = bright | red
    assert p["added"] == " + ".join(np.array(list("ABC"))[either & ~together])


ASK = {
    "en": "A mask requires $R > 0.8$ AND redness above 0.3. Change AND to OR. Which rejected RGB pixels now get in? A $({{ pixels[0] | join(', ') }})$, B $({{ pixels[1] | join(', ') }})$, C $({{ pixels[2] | join(', ') }})$.",
    "vi": "Mask đòi $R > 0.8$ VÀ độ đỏ trên 0.3. Đổi VÀ thành HOẶC. Những điểm ảnh RGB nào trước đây bị loại, nay lọt vào? A $({{ pixels[0] | join(', ') }})$, B $({{ pixels[1] | join(', ') }})$, C $({{ pixels[2] | join(', ') }})$.",
}
RIGHT = "{{ added }}"
WRONG = [
    ("A", {"en": "The dark red patch B now gets in too, through redness alone.",
           "vi": "Mảng đỏ sẫm B cũng lọt vào nhờ đủ đỏ."}),
    ("B", {"en": "The white highlight A also gets in, through brightness alone.",
           "vi": "Đốm trắng A cũng lọt vào nhờ đủ sáng."}),
    ("A + B + C", {"en": "Dark gray C still fails both tests.",
                   "vi": "Màu xám tối C vẫn không đạt ngưỡng nào."}),
]
WHY = {
    "en": "A has a high red channel but no red advantage. B has a red advantage but lower brightness. C has neither.",
    "vi": "A có kênh đỏ cao nhưng không trội hơn hai kênh kia. B có kênh đỏ trội nhưng kém sáng. C không có đặc điểm nào trong hai đặc điểm đó.",
}


HINTS = [
    {"en": "Which tests does each pixel pass?", "vi": "Mỗi điểm ảnh đạt những ngưỡng nào?"},
    {"en": "What if the two tests disagree?", "vi": "Nếu chỉ đạt một trong hai ngưỡng thì sao?"},
]

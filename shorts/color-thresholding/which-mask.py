"""Read a mask's white leak and choose the gate that explains it."""
from draw import bitmap, canvas, rgb

KIND = "choice"
SECONDS = 20
SEED = "color-segmentation/which-mask"
COMPOSER = "GPT-6.2 Sol"

COLOURS = [(0.9, 0.1, 0.1), (1, 1, 1), (0.6, 0.1, 0.1), (0.3, 0.4, 0.5)]


def make(rng):
    order = rng.permutation([0, 1, 2]).tolist()
    offsets = rng.integers(1, 4, 3).tolist()
    scene = [[3] * 13 for _ in range(7)]
    for i, colour in enumerate(order):
        for y in range(offsets[i], offsets[i] + colour + 1):
            for x in range(1 + 4 * i, 2 + 4 * i + colour):
                scene[y][x] = colour
    bright = [r > 0.7 for r, _, _ in COLOURS]
    return {"scene": scene, "mask": [[int(bright[c]) for c in row] for row in scene]}


def check(p):
    import numpy as np

    image = np.array(COLOURS)[p["scene"], :]
    r, g, b = np.moveaxis(image, -1, 0)
    bright = r > 0.7
    red = (r - g > 0.4) & (r - b > 0.4)
    predicates = [bright, red, bright & red, bright | red]
    assert [np.array_equal(mask, p["mask"]) for mask in predicates] == [True, False, False, False]


def figures(p, lang):
    cell = 15
    picture = canvas(13 * cell + 8, 7 * cell + 8)
    for i, row in enumerate(p["scene"]):
        for j, c in enumerate(row):
            x, y = 4 + j * cell, 4 + i * cell
            picture.polygon([(x, y), (x + cell, y), (x + cell, y + cell), (x, y + cell)],
                            color=rgb(COLOURS[c]), opacity=1, stroke=False)
    names = ("Image", "Mask") if lang == "en" else ("Ảnh", "Mask")
    picture.title = names[0]
    return {"a": picture, "b": bitmap(p["mask"], cell=cell, title=names[1])}


ASK = {
    "en": "Image ![Bright red, white and dark red patches](figure:a)\n\nMask ![The mask keeps the bright red and white patches](figure:b)\n\nHere white is bright, and dark red passes the redness test. Which rule made the mask?",
    "vi": "Ảnh ![Các mảng đỏ tươi, trắng và đỏ sẫm](figure:a)\n\nMask ![Mask giữ mảng đỏ tươi và mảng trắng](figure:b)\n\nỞ đây màu trắng đạt ngưỡng sáng, còn đỏ sẫm đạt ngưỡng độ đỏ. Quy tắc nào tạo ra mask này?",
}
RIGHT = {"en": "Test brightness alone.", "vi": "Chỉ xét độ sáng."}
WRONG = [
    ({"en": "Test redness alone.", "vi": "Chỉ xét độ đỏ."},
     {"en": "A redness test rejects white and would keep the dark red patch here.",
      "vi": "Xét độ đỏ thì loại màu trắng và giữ mảng đỏ sẫm trong ảnh này."}),
    ({"en": "Require both tests.", "vi": "Đòi đạt cả hai ngưỡng."},
     {"en": "Requiring redness as well as brightness would drop white.",
      "vi": "Nếu đòi vừa sáng vừa đỏ thì màu trắng bị loại."}),
    ({"en": "Require either test.", "vi": "Đạt một trong hai ngưỡng là đủ."},
     {"en": "Either test would also keep the dark red patch because it passes the redness test.",
      "vi": "Chỉ cần đạt một ngưỡng thì mảng đỏ sẫm cũng được giữ, vì nó đạt ngưỡng độ đỏ."}),
]
WHY = {
    "en": "The white patch goes through even though its red channel has no advantage over green or blue. The dark red patch is too dim for the brightness test.",
    "vi": "Mảng trắng lọt qua dù kênh đỏ không cao hơn kênh xanh lá hay xanh dương. Mảng đỏ sẫm không đủ sáng nên bị loại.",
}


HINTS = [
    {"en": "White and dark red as test cases.", "vi": "Thử xét hai mảng trắng và đỏ sẫm."},
]

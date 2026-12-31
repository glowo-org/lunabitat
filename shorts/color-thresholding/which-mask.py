"""Read a mask's white leak and choose the gate that explains it."""
from draw import bitmap, canvas, rgb

KIND = "choice"
SECONDS = 20
SEED = "color-segmentation/which-mask"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

COLOURS = [(0.9, 0.2, 0.2), (0.9, 0.5, 0.6), (0.7, 0.2, 0.2), (0.6, 0.2, 0.3)]


def make(rng):
    order = rng.permutation([0, 1, 2]).tolist()
    offsets = rng.integers(1, 4, 3).tolist()
    scene = [[3] * 13 for _ in range(7)]
    for i, colour in enumerate(order):
        for y in range(offsets[i], offsets[i] + colour + 1):
            for x in range(1 + 4 * i, 2 + 4 * i + colour):
                scene[y][x] = colour
    bright = [round(10 * r) > 7 for r, _, _ in COLOURS]
    red = [round(10 * (r - max(g, b))) > 4 for r, g, b in COLOURS]
    gates = [bright, red, [a and b for a, b in zip(bright, red)], [a or b for a, b in zip(bright, red)]]
    used = int(rng.integers(4))
    others = [i for i in range(4) if i != used]
    errors = [next(c for c in (1, 2) if gates[i][c] != gates[used][c]) for i in others]
    return {"scene": scene, "mask": [[int(gates[used][c]) for c in row] for row in scene],
            "used": used, "others": others, "errors": [COLOURS[i] for i in errors],
            "wrong_keeps": [gates[i][c] for i, c in zip(others, errors)],
            "triples": [COLOURS[i] for i in order]}


def check(p):
    import numpy as np

    image = np.array(COLOURS)[p["scene"], :]
    r, g, b = np.moveaxis(image, -1, 0)
    r, g, b = np.rint(np.array([r, g, b]) * 10).astype(int)
    bright = r > 7
    red = (r - g > 4) & (r - b > 4)
    predicates = [bright, red, bright & red, bright | red]
    assert [np.array_equal(mask, p["mask"]) for mask in predicates] == [i == p["used"] for i in range(4)]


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
    "en": "Patches, left to right: ${{ triples | tex }}$. The laser mask uses brightness and redness cutoffs 0.7 and 0.4 (strictly above). Which rule made it?\n\n![Color scene](figure:a) ![Output mask](figure:b)",
    "vi": "RGB các mảng từ trái sang phải: ${{ triples | tex }}$. Mask laser dùng ngưỡng sáng 0.7 và ngưỡng độ đỏ 0.4 (phải vượt ngưỡng). Quy tắc nào tạo mask?\n\n![Ảnh màu](figure:a) ![Mask đầu ra](figure:b)",
}
RULES = [
    {"en": "Brightness only.", "vi": "Chỉ xét độ sáng."},
    {"en": "Redness only.", "vi": "Chỉ xét độ đỏ."},
    {"en": "Both tests.", "vi": "Đòi đạt cả hai."},
    {"en": "At least one test.", "vi": "Đòi đạt ít nhất một."},
]
RULE_LABELS = {lang: [rule[lang] for rule in RULES] for lang in ("en", "vi")}
RIGHT = {lang: "{{ (['" + "', '".join(RULE_LABELS[lang]) + "'])[used] }}" for lang in ("en", "vi")}
WRONG = [
    ({lang: "{{ (['" + "', '".join(RULE_LABELS[lang]) + "'])[others[" + str(i) + "]] }}" for lang in ("en", "vi")},
     {"en": "That rule would {{ 'keep' if wrong_keeps[%d] else 'drop' }} RGB $({{ errors[%d] | join(', ') }})$, which disagrees with the mask." % (i, i),
      "vi": "Quy tắc đó sẽ {{ 'giữ' if wrong_keeps[%d] else 'loại' }} RGB $({{ errors[%d] | join(', ') }})$, trái với mask." % (i, i)})
    for i in range(3)
]
WHY = {
    "en": "RGB $(0.9,0.5,0.6)$ passes brightness only. RGB $(0.7,0.2,0.2)$ passes redness only. Which of these two the mask keeps distinguishes the four rules.",
    "vi": "RGB $(0.9,0.5,0.6)$ chỉ đủ sáng. RGB $(0.7,0.2,0.2)$ chỉ đủ đỏ. Mask giữ mảng nào trong hai mảng này sẽ phân biệt được bốn quy tắc.",
}
HINTS = [
    {"en": "Which patch passes only one test?", "vi": "Mảng nào chỉ đạt một điều kiện?"},
]

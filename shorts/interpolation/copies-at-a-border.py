"""Read which marked output centres copy a highlighted input pixel."""
from draw import canvas

KIND = "multi"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    source = int(rng.choice([4, 6, 8]))
    target = 3 * source // 2
    marked = int(rng.choice(list(range(1, source - 1, 2))))
    hits, misses = [], []
    for i in range(target):
        cell = ((2 * i + 1) * source) // (2 * target)
        if cell == marked:
            hits.append(i)
        elif abs(cell - marked) == 1:
            misses.append(i)
    return {"source": source, "target": target, "marked": marked, "positions": hits + misses[:2],
            "labels": [str(s) for s in rng.permutation(list("ABCD"))]}


def check(p):
    from fractions import Fraction

    width = Fraction(p["source"], p["target"])
    left = p["marked"]
    centres = [width * (i + Fraction(1, 2)) for i in p["positions"]]
    assert [left <= x < left + 1 for x in centres] == [True, True, False, False]
    assert left in centres


def figures(p, lang):
    source, target = p["source"], p["target"]
    cell, x0 = 36, 14
    f = canvas(2 * x0 + source * cell, 160)
    f.note((x0 + source * cell / 2, 14), "Input row" if lang == "en" else "Hàng đầu vào")
    f.matrix([[""] * source], at=(x0, 25), cell=cell, brackets=False, fills={(0, p["marked"]): "orange"})
    width = source * cell / target
    f.matrix([[""] * target], at=(x0, 88), cell=width, brackets=False)
    for i, label in zip(p["positions"], p["labels"]):
        x = x0 + (i + 0.5) * width
        f.segment((x, 62), (x, 99), dashed=True)
        f.point((x, 99), color="blue")
        f.label((x, 125), label, upright=True)
    f.note((x0 + source * cell / 2, 145), "Output row" if lang == "en" else "Hàng đầu ra")
    return {"rows": f}


ASK = {
    "en": "Which marked output pixels copy the orange input pixel in nearest-neighbour resizing? A centre exactly on a border copies from the right. Tick all.\n\n![](figure:rows)",
    "vi": "Khi đổi kích thước bằng láng giềng gần nhất, điểm ảnh ra nào được đánh dấu sẽ chép điểm ảnh màu cam? Tâm nằm đúng trên ranh giới thì chép điểm ảnh bên phải. Chọn tất cả.\n\n![](figure:rows)",
}
RIGHT = ["{{ labels[0] }}", "{{ labels[1] }}"]
WRONG = [
    ("{{ labels[2] }}", {"en": "That centre still falls to the left of the orange pixel.", "vi": "Tâm này vẫn nằm bên trái điểm ảnh màu cam."}),
    ("{{ labels[3] }}", {"en": "That centre reaches the pixel just after the orange one.", "vi": "Tâm này rơi vào điểm ảnh ngay sau điểm màu cam."}),
]
WHY = {
    "en": "{{ labels[0] }} lies on the orange pixel's left border and takes the pixel on its right. {{ labels[1] }} falls inside the orange pixel.",
    "vi": "Tâm {{ labels[0] }} nằm đúng mép trái của điểm ảnh màu cam, nên chép điểm ảnh bên phải mép đó. Tâm {{ labels[1] }} nằm bên trong điểm ảnh màu cam.",
}

HINTS = [
    {"en": "Where do the dashed lines meet the input row?", "vi": "Các nét đứt chạm hàng đầu vào ở đâu?"},
]

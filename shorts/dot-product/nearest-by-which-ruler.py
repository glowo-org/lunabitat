"""The nearest candidate by angle, and the nearest by distance, read off a picture."""
from draw import Plane

KIND = "choice"
SECONDS = 20
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    import math

    dot = lambda a, b: a[0] * b[0] + a[1] * b[1]  # noqa: E731
    while True:
        short = bool(rng.integers(2))  # the candidate of the smallest angle: much shorter than q, or much longer
        heading, size, side = rng.uniform(0, 360), rng.uniform(4.1, 4.4) if short else rng.uniform(2.8, 3.4), int(rng.choice([-1, 1]))
        at = lambda turn, length: [round(float(length * f(math.radians(heading + turn))), 1) for f in (math.cos, math.sin)]  # noqa: E731
        q, close = at(0, size), at(side * rng.uniform(30, 36), rng.uniform(0.8, 1) * size)
        along = at(-side * rng.uniform(15, 18), rng.uniform(1.3, 1.5)) if short else at(int(rng.choice([-1, 1])) * rng.uniform(7, 13), rng.uniform(4.8, 5.3))
        long = at(-side * rng.uniform(38, 50), rng.uniform(6.4, 7)) if short else at(-side * rng.uniform(32, 40), rng.uniform(6.5, 7.2))
        if math.dist(q, close) * 1.2 > min(math.dist(q, along), math.dist(q, long)) or dot(q, long) <= max(dot(q, along), dot(q, close)) + 1:
            continue
        names = [int(v) + 1 for v in rng.permutation(3)]  # the numbers of along, close, long
        by_angle = bool(rng.integers(2))
        order = [0, 1, 2] if by_angle else [1, 0, 2]
        return {"q": q, "c": [along, close, long], "names": names, "by_angle": by_angle, "right": names[order[0]], "wrong": [names[k] for k in order[1:]]}


def check(p):
    import numpy as np

    q = np.array(p["q"], float)
    c = {n: np.array(v, float) for n, v in zip(p["names"], p["c"])}
    cosine = {n: q @ v / np.linalg.norm(q) / np.linalg.norm(v) for n, v in c.items()}
    distance = {n: np.linalg.norm(q - v) for n, v in c.items()}
    best = max(cosine, key=cosine.get), min(distance, key=distance.get), max(c, key=lambda n: q @ c[n])
    assert len(set(best)) == 3 and best[0 if p["by_angle"] else 1] == p["right"] and sorted(p["wrong"] + [p["right"]]) == [1, 2, 3]


def figures(p, lang):
    ends = [p["q"], *p["c"]]
    span = lambda i: (min(0, *(v[i] for v in ends)) - 0.8, max(0, *(v[i] for v in ends)) + 0.8)  # noqa: E731
    f = Plane(x=span(0), y=span(1), scale=32, pad=8)
    arms = [([0, 0], v) for v in ends]
    for n, v in zip(p["names"], p["c"]):
        f.vector(v, color="orange")
        f.label(v, f"c_{n}", "orange", **f.place(v, f"c_{n}", arms, axes=False))
    f.vector(p["q"], color="blue", width=2.8)
    f.label(p["q"], "q", "blue", **f.place(p["q"], "q", arms, axes=False))
    f.point((0, 0), r=3)
    return {"arrows": f}


ASK = {
    "en": "![](figure:arrows)\n\nWhich of the arrows $c_1$, $c_2$, $c_3$ has {% if by_angle %}the largest **cosine similarity** with $q$ (the cosine of the angle between the two){% else %}the smallest **distance** to $q$ (from tip to tip){% endif %}?",
    "vi": "![](figure:arrows)\n\nTrong ba mũi tên $c_1$, $c_2$, $c_3$, mũi tên nào có {% if by_angle %}**độ tương đồng cosin** với $q$ (tức là cosin của góc giữa nó và $q$) lớn nhất{% else %}**khoảng cách** tới $q$ (đo từ đầu mũi tên này tới đầu mũi tên kia) nhỏ nhất{% endif %}?",
}
RIGHT = "$c_{{ right }}$"
WRONG = [
    ("$c_{{ wrong[0] }}$", {
        "en": "{% if by_angle %}Its tip is the nearest to the tip of $q$, but its direction is further off.{% else %}Its direction is the closest to that of $q$, but its tip is further away.{% endif %}",
        "vi": "{% if by_angle %}Đầu mũi tên này gần đầu mũi tên $q$ nhất, nhưng hướng của nó lệch nhiều hơn.{% else %}Hướng của nó sát với hướng của $q$ nhất, nhưng đầu mũi tên lại ở xa hơn.{% endif %}"}),
    ("$c_{{ wrong[1] }}$", {
        "en": "It has the largest dot product with $q$, but only because it is long.{% if by_angle %} The cosine divides by the length.{% else %} Its tip is far from that of $q$.{% endif %}",
        "vi": "Nó có tích vô hướng với $q$ lớn nhất, nhưng chỉ vì nó dài.{% if by_angle %} Cosin thì chia cho độ dài.{% else %} Đầu của nó ở xa đầu mũi tên $q$.{% endif %}"}),
]
WHY = {
    "en": "{% if by_angle %}The smaller the angle, the larger its cosine, and $c_{{ right }}$ makes the smallest angle with $q$. How long the arrows are does not matter.{% else %}The distance is the gap between the two tips, and the tip of $c_{{ right }}$ is the nearest. Directions and lengths both count.{% endif %}",
    "vi": "{% if by_angle %}Góc càng nhỏ thì cosin càng lớn, và $c_{{ right }}$ tạo với $q$ góc nhỏ nhất. Mũi tên dài hay ngắn không quan trọng.{% else %}Khoảng cách là khoảng hở giữa hai đầu mũi tên, và đầu của $c_{{ right }}$ gần nhất. Cả hướng lẫn độ dài đều ảnh hưởng.{% endif %}",
}
HINTS = [
    {"en": "{% if by_angle %}Only the angle with $q$ counts, not how long the arrow is. Does the cosine grow or shrink when the angle gets larger?{% else %}An arrow can point almost where $q$ points and still end far from it. Compare only the gaps between the tips.{% endif %}",
     "vi": "{% if by_angle %}Chỉ góc với $q$ là quan trọng, mũi tên dài hay ngắn thì không. Góc lớn lên thì cosin tăng hay giảm?{% else %}Một mũi tên có thể gần như cùng hướng với $q$ mà đầu của nó vẫn ở xa đầu mũi tên $q$. Chỉ so các khoảng hở giữa những đầu mũi tên.{% endif %}"},
]

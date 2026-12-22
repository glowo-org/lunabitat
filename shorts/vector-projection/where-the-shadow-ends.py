"""The tip of a projection, among four points on the line."""
from draw import Plane

KIND = "choice"
SECONDS = 15
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    import math

    above = bool(rng.integers(2))  # v above the line, or below it: then the point straight up from its tip is past the foot
    while True:
        slope, lift = math.radians(rng.uniform(18, 38)), math.radians(rng.uniform(32, 52))  # of the line, and between it and v
        heading = slope + lift if above else slope - lift
        size = rng.uniform(4.2, 5)
        foot, turned, down = size * math.cos(lift), size, size * math.cos(heading) / math.cos(slope)  # along the line
        tip = float(rng.choice([rng.uniform(1.2, 2), rng.uniform(5.6, 6.4), -rng.uniform(1.6, 2.6)]))  # of d
        spots = [foot, turned, down, tip]
        if min(abs(a - b) for i, a in enumerate(spots) for b in spots[:i]) < 0.75 or down < 0.7:
            continue
        flip = int(rng.choice([-1, 1]))
        at = lambda along, angle: [round(float(flip * along * math.cos(angle)), 3), round(float(along * math.sin(angle)), 3)]  # noqa: E731
        letters = [str(s) for s in rng.permutation(list("ABCD"))]
        return {"v": at(size, heading), "points": [at(s, slope) for s in spots], "letters": letters, "behind": tip < 0, "above": above}


def check(p):
    import numpy as np

    v, points = np.array(p["v"]), np.array(p["points"])
    d = points[3]
    assert np.allclose(v @ d / (d @ d) * d, points[0], atol=5e-3)
    assert np.argmin(np.linalg.norm(points - v, axis=1)) == 0
    assert np.isclose(np.linalg.norm(points[1]), np.linalg.norm(v), atol=5e-3) and np.isclose(points[2][0], v[0], atol=5e-3)


def figures(p, lang):
    v, points = p["v"], p["points"]
    ends = [v, *points, [0, 0]]
    span = lambda i: (min(e[i] for e in ends) - 0.9, max(e[i] for e in ends) + 0.9)  # noqa: E731
    f = Plane(x=span(0), y=span(1), scale=40, pad=6)
    f.line([0, 0], points[0], "gray", width=1.2)
    f.vector(points[3], color="blue", width=2.8)
    f.vector(v, color="orange", width=2.6)
    arms = [([0, 0], v), f.visible([0, 0], points[0])]
    f.label(v, "v", "orange", **f.place(v, "v", arms, axes=False))
    side = 1 if p["above"] else -1  # the letters go on the side of the line where v is not
    long = abs(points[3][0]) > abs(points[1][0])  # then the name of d goes on the other side, past the letters
    f.label([(a + b) / 2 for a, b in zip(points[3], points[1])] if long else [c / 2 for c in points[3]], "d", "blue", offset=(0, 16 if (side > 0) != long else -15))
    f.point([0, 0], r=3)
    for s, q in zip(p["letters"], points):
        f.point(q, color="ink", r=4)
        f.label(q, s, "ink", upright=True, offset=(0, 18 if side > 0 else -16))
    return {"line": f}


ASK = {
    "en": "![](figure:line)\n\n$v$ is projected onto the direction $d$. At which point does the projection end?",
    "vi": "![](figure:line)\n\nChiếu $v$ lên hướng $d$. Đầu mút của hình chiếu là điểm nào?",
}
RIGHT = "{{ letters[0] }}"
WRONG = [
    ("{{ letters[1] }}", {"en": "This is as far from the origin as the tip of $v$: you turned $v$ onto the line. A projection gets shorter.", "vi": "Điểm này cách gốc toạ độ đúng bằng đầu mút của $v$: bạn đã xoay $v$ cho nằm trên đường thẳng. Hình chiếu thì phải ngắn đi."}),
    ("{{ letters[2] }}", {"en": "This is straight {% if above %}down{% else %}up{% endif %} from the tip of $v$ on the page. The way to the line has to meet the line at a right angle.", "vi": "Trên trang giấy, điểm này nằm thẳng đứng phía {% if above %}dưới{% else %}trên{% endif %} đầu mút của $v$. Đường nối tới đường thẳng phải vuông góc với đường thẳng đó."}),
    ("{{ letters[3] }}", {"en": "This is the tip of $d$. It only tells you the line; the projection ends where $v$ casts its shadow.", "vi": "Đây là đầu mút của $d$, mà $d$ chỉ cho biết đường thẳng; hình chiếu kết thúc ở chỗ $v$ đổ bóng lên đường đó."}),
]
WHY = {
    "en": "The projection ends at the point of the line nearest to the tip of $v$. There, the way from the tip of $v$ meets the line at a right angle.{% if behind %} Here the projection points against $d$.{% endif %}",
    "vi": "Hình chiếu kết thúc ở điểm của đường thẳng gần đầu mút của $v$ nhất. Ở đó, đoạn nối từ đầu mút của $v$ vuông góc với đường thẳng.{% if behind %} Ở đây hình chiếu ngược hướng với $d$.{% endif %}",
}
HINTS = [
    {"en": "From the tip of $v$, how do you reach the line by the shortest way?",
     "vi": "Từ đầu mút của $v$, đi tới đường thẳng theo đường ngắn nhất thì đi thế nào?"},
    {"en": "Turn the picture in your head until the line is flat. Then go straight {% if above %}down{% else %}up{% endif %} to it from the tip of $v$.",
     "vi": "Hình dung xoay hình cho đến khi đường thẳng nằm ngang. Rồi từ đầu mút của $v$ đi thẳng {% if above %}xuống{% else %}lên{% endif %} tới đường đó."},
]

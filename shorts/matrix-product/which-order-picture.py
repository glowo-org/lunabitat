"""What a product of a rotation and a stretch does to a letter F: pick the picture."""
from draw import Plane

KIND = "choice"
SECONDS = 30
ALSO = ["transforms-2d"]
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"
COUNT = 8

F = [(0, 0), (0.4, 0), (0.4, 0.8), (1, 0.8), (1, 1.2), (0.4, 1.2), (0.4, 1.6), (1.3, 1.6), (1.3, 2), (0, 2)]


def times(X, Y):
    return [[sum(X[i][k] * Y[k][j] for k in (0, 1)) for j in (0, 1)] for i in (0, 1)]


def make(rng):
    left, wide, stretch_first = [bool(v) for v in rng.integers(0, 2, 3)]
    R, back = [[0, -1], [1, 0]], [[0, 1], [-1, 0]]
    if not left:
        R, back = back, R
    S = [[2, 0], [0, 1]] if wide else [[1, 0], [0, 2]]
    pair = lambda turn, first: times(turn, S) if first else times(S, turn)  # noqa: E731
    return {"R": R, "S": S, "left": left, "wide": wide, "stretch_first": stretch_first, "product": "RS" if stretch_first else "SR",
            "maps": [pair(R, stretch_first), pair(R, not stretch_first), pair(back, stretch_first), pair(back, not stretch_first)]}


def check(p):
    import numpy as np

    # follow the outline of the F through the two steps, the one next to the vector first
    points = np.array(F).T
    for name in reversed(p["product"]):
        points = np.array(p[name]) @ points
    assert [np.allclose(np.array(M) @ np.array(F).T, points) for M in p["maps"]] == [True, False, False, False]


def figures(p, lang):
    def shape(M):
        f = Plane(x=(-4.4, 4.4), y=(-4.4, 4.4), scale=17, pad=4)
        f.grid()
        f.axes(names=("", ""))
        f.polygon(F, color="gray", opacity=0.08, width=1, dashed=True)
        f.polygon([(M[0][0] * x + M[0][1] * y, M[1][0] * x + M[1][1] * y) for x, y in F], color="green", opacity=0.3)
        return f

    return {"right": shape(p["maps"][0]), **{f"wrong{k}": shape(M) for k, M in enumerate(p["maps"][1:])}}


ASK = {
    "en": "$R$ turns by $90^\\circ$ {% if left %}counterclockwise{% else %}clockwise{% endif %} about the origin ($y$ points up). $S$ doubles every ${{ 'x' if wide else 'y' }}$ coordinate. The dashed F goes through the matrix ${{ product }}$. Which picture shows the result?",
    "vi": "$R$ quay $90^\\circ$ {% if left %}ngược{% else %}cùng{% endif %} chiều kim đồng hồ quanh gốc toạ độ ($y$ hướng lên). $S$ nhân đôi mọi toạ độ ${{ 'x' if wide else 'y' }}$. Chữ F nét đứt đi qua ma trận ${{ product }}$. Hình nào cho thấy kết quả?",
}
RIGHT = "![](figure:right)"
WRONG = [
    ("![](figure:wrong0)", {"en": "That is the other order: ${{ product[0] }}$ first, then ${{ product[1] }}$. The matrix next to the vector acts first.", "vi": "Đó là thứ tự ngược lại: ${{ product[0] }}$ trước, rồi ${{ product[1] }}$. Ma trận đứng sát vectơ tác động trước."}),
    ("![](figure:wrong1)", {"en": "The order is right, but $R$ turned the F the wrong way.", "vi": "Thứ tự đúng, nhưng chữ F bị quay sai chiều."}),
    ("![](figure:wrong2)", {"en": "Two slips: the order of the steps, and the way $R$ turns.", "vi": "Sai hai chỗ: thứ tự của hai bước, và chiều quay của $R$."}),
]
WHY = {
    "en": "$({{ product }})x = {{ product[0] }}({{ product[1] }}x)$, so ${{ product[1] }}$ acts first. {% if stretch_first %}The F is stretched while it still stands upright, then turned.{% else %}The F is already lying down when it is stretched.{% endif %}",
    "vi": "$({{ product }})x = {{ product[0] }}({{ product[1] }}x)$, nên ${{ product[1] }}$ tác động trước. {% if stretch_first %}Chữ F được kéo giãn khi còn đứng thẳng, rồi mới bị quay.{% else %}Khi được kéo giãn, chữ F đã nằm ngang rồi.{% endif %}",
}
HINTS = [
    {"en": "In $({{ product }})x$, which of the two matrices meets the point $x$ first?",
     "vi": "Trong $({{ product }})x$, ma trận nào trong hai ma trận tác động lên điểm $x$ trước?"},
    {"en": "First ${{ product[1] }}$, then ${{ product[0] }}$. Follow only the stem of the F: where does it point, and how long is it?",
     "vi": "${{ product[1] }}$ trước, rồi ${{ product[0] }}$. Chỉ theo dõi nét thẳng dài của chữ F: nó chỉ hướng nào, dài bao nhiêu?"},
]

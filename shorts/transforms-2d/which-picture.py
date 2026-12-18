"""What a 2D map does to a letter F: pick the picture."""
from draw import Plane

KIND = "choice"
SECONDS = 25
COMPOSER = "Opus 5.5"
COUNT = 9

F = [(0, 0), (0.5, 0), (0.5, 1), (1.2, 1), (1.2, 1.5), (0.5, 1.5), (0.5, 2), (1.6, 2), (1.6, 2.5), (0, 2.5)]
MAPS = {
    "turn": [[0, -1], [1, 0]],
    "back": [[0, 1], [-1, 0]],
    "half": [[-1, 0], [0, -1]],
    "left": [[-1, 0], [0, 1]],
    "down": [[1, 0], [0, -1]],
    "lean": [[1, 1], [0, 1]],
    "climb": [[1, 0], [1, 1]],
    "wide": [[2, 0], [0, 1]],
    "swap": [[0, 1], [1, 0]],
}
# the maps most easily taken for each one
NEAR = {
    "turn": ["back", "swap", "half"], "back": ["turn", "swap", "down"], "half": ["down", "left", "turn"],
    "left": ["down", "half", "turn"], "down": ["left", "half", "back"], "lean": ["climb", "wide", "swap"],
    "climb": ["lean", "swap", "wide"], "wide": ["lean", "climb", "down"], "swap": ["turn", "back", "climb"],
}


def make(rng):
    name = str(rng.choice(list(MAPS)))
    return {"M": MAPS[name], "maps": [MAPS[name], *(MAPS[n] for n in NEAR[name])]}


def check(p):
    assert p["maps"][0] == p["M"] and len({str(m) for m in p["maps"]}) == 4


def figures(p, lang):
    def shape(M):
        f = Plane(x=(-3.4, 4.4), y=(-3, 4.4), scale=20, pad=4)
        f.grid()
        f.axes(names=("", ""))
        f.polygon(F, color="gray", opacity=0.08, width=1, dashed=True)
        f.polygon([(M[0][0] * x + M[0][1] * y, M[1][0] * x + M[1][1] * y) for x, y in F], color="green", opacity=0.3)
        return f

    return {"right": shape(p["maps"][0]), **{f"wrong{k}": shape(m) for k, m in enumerate(p["maps"][1:])}}


ASK = {
    "en": r"The dashed F goes through ${{ M | tex }}$, with $y$ pointing up. Which picture shows the result?",
    "vi": r"Chữ F nét đứt đi qua ${{ M | tex }}$, với $y$ hướng lên. Hình nào cho thấy kết quả?",
}
RIGHT = "![](figure:right)"
WRONG = ["![](figure:wrong0)", "![](figure:wrong1)", "![](figure:wrong2)"]
WHY = {
    "en": "Follow two directions. The arms of the F point along $(1, 0)$, so now they point along the first column, $({{ M[0][0] }}, {{ M[1][0] }})$. Its stem points along the second, $({{ M[0][1] }}, {{ M[1][1] }})$.",
    "vi": "Theo dõi hai hướng. Các nét ngang của chữ F nằm theo $(1, 0)$, nên giờ chúng nằm theo cột thứ nhất, $({{ M[0][0] }}, {{ M[1][0] }})$. Nét đứng nằm theo cột thứ hai, $({{ M[0][1] }}, {{ M[1][1] }})$.",
}

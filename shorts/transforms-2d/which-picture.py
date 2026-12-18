"""What a 2D map does to a letter F: pick the picture."""
from draw import Plane

KIND = "choice"
SECONDS = 25
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"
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
    import numpy as np

    # where the tip of the top arm and the foot of the stem land, as drawn
    tip, M = np.array([1.6, 2.5]), np.array(p["M"])
    land = [tuple(np.round([m[0][0] * tip[0] + m[0][1] * tip[1], m[1][0] * tip[0] + m[1][1] * tip[1]], 6)) for m in p["maps"]]
    assert land[0] == tuple(np.round(M @ tip, 6)) and len(set(land)) == 4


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
WRONG = [
    ("![](figure:wrong%d)" % (k - 1),
     {"en": "In that picture the arms point along $({{ maps[%d][0][0] }}, {{ maps[%d][1][0] }})$ and the stem along $({{ maps[%d][0][1] }}, {{ maps[%d][1][1] }})$." % (k, k, k, k),
      "vi": "Trong hình đó, các nét ngang hướng theo $({{ maps[%d][0][0] }}, {{ maps[%d][1][0] }})$ và nét đứng hướng theo $({{ maps[%d][0][1] }}, {{ maps[%d][1][1] }})$." % (k, k, k, k)})
    for k in (1, 2, 3)
]
WHY = {
    "en": "Follow two directions. The arms of the F point along $(1, 0)$, so now they point along the first column, $({{ M[0][0] }}, {{ M[1][0] }})$. Its stem points along the second, $({{ M[0][1] }}, {{ M[1][1] }})$.",
    "vi": "Theo dõi hai hướng. Các nét ngang của chữ F nằm theo $(1, 0)$, nên giờ chúng nằm theo cột thứ nhất, $({{ M[0][0] }}, {{ M[1][0] }})$. Nét đứng nằm theo cột thứ hai, $({{ M[0][1] }}, {{ M[1][1] }})$.",
}
HINTS = [
    {"en": "The arms of the F point along $(1, 0)$ and its stem along $(0, 1)$. Where does the matrix send these two directions?", "vi": "Các nét ngang của chữ F hướng theo $(1, 0)$, nét đứng hướng theo $(0, 1)$. Ma trận đưa hai hướng đó tới đâu?"},
    {"en": "Read the columns: the arms now point along $({{ M[0][0] }}, {{ M[1][0] }})$, the stem along $({{ M[0][1] }}, {{ M[1][1] }})$.", "vi": "Đọc các cột: giờ các nét ngang hướng theo $({{ M[0][0] }}, {{ M[1][0] }})$, nét đứng hướng theo $({{ M[0][1] }}, {{ M[1][1] }})$."},
]

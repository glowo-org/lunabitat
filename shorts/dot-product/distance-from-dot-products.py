"""The distance between two vectors from three dot products, without their entries."""
KIND = "number"
SECONDS = 25
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    while True:
        d, once = int(rng.integers(2, 8)), int(rng.integers(3, 10))  # once: the root when a . b goes off only one time
        ab, total = once * once - d * d, 2 * once * once - d * d  # total: a . a + b . b
        if once <= d or once == d * d or total > 70:
            continue
        aa = int(rng.integers(total // 3, total // 2 + 1))
        bb = total - aa
        if aa * bb <= ab * ab or len({aa, bb, ab}) < 3:  # no two vectors have these numbers
            continue
        if rng.random() < 0.5:
            aa, bb = bb, aa
        return {"aa": aa, "bb": bb, "ab": ab, "d": d, "squared": d * d, "once": once}


def check(p):
    import numpy as np

    # two arrows of the plane with these three dot products
    a = np.array([np.sqrt(p["aa"]), 0])
    x = p["ab"] / a[0]
    b = np.array([x, np.sqrt(p["bb"] - x * x)])
    assert np.isclose(a @ b, p["ab"]) and np.isclose(b @ b, p["bb"])
    assert np.isclose(np.linalg.norm(a - b), p["d"])


ASK = {
    "en": "For two vectors, $a \\cdot a = {{ aa }}$, $b \\cdot b = {{ bb }}$ and $a \\cdot b = {{ ab }}$. What is the distance $\\lVert a - b \\rVert$?",
    "vi": "Hai vectơ có $a \\cdot a = {{ aa }}$, $b \\cdot b = {{ bb }}$ và $a \\cdot b = {{ ab }}$. Khoảng cách $\\lVert a - b \\rVert$ bằng bao nhiêu?",
}
ANSWER = "d"
SLIPS = [
    ("squared", {"en": "That is the squared distance. Take the square root.", "vi": "Đó là bình phương khoảng cách. Còn phải lấy căn bậc hai."}),
    ("once", {"en": "$a \\cdot b$ is subtracted twice: once as $a \\cdot b$ and once as $b \\cdot a$.", "vi": "$a \\cdot b$ phải bị trừ hai lần: một lần là $a \\cdot b$, một lần là $b \\cdot a$."}),
]
WHY = {
    "en": "Multiply out: $(a - b) \\cdot (a - b) = a \\cdot a - 2\\,a \\cdot b + b \\cdot b = {{ aa }} - {{ 2 * ab }} + {{ bb }} = {{ squared }}$. The distance is its square root.",
    "vi": "Khai triển ra: $(a - b) \\cdot (a - b) = a \\cdot a - 2\\,a \\cdot b + b \\cdot b = {{ aa }} - {{ 2 * ab }} + {{ bb }} = {{ squared }}$. Khoảng cách là căn bậc hai của số này.",
}
HINTS = [
    {"en": "You do not need the entries. Can the squared length of $a - b$ be written as a dot product?",
     "vi": "Không cần biết các phần tử. Bình phương độ dài của $a - b$ có viết được thành một tích vô hướng không?"},
    {"en": "Multiply out $(a - b) \\cdot (a - b)$ like brackets with numbers, and count every $a \\cdot b$. Then take the square root.",
     "vi": "Khai triển $(a - b) \\cdot (a - b)$ như với các số, và đếm đủ mọi $a \\cdot b$. Rồi lấy căn bậc hai."},
]

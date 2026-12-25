"""Which of four edge kernels gives a positive number on a given edge."""
KIND = "choice"
SECONDS = 20
SEED = "cross-correlation/positive-at-the-edge"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

GX = [[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]
GY = [[-1, -2, -1], [0, 0, 0], [1, 2, 1]]
SIDES = {"right": (GX, "bên phải"), "left": ([[-v for v in r] for r in GX], "bên trái"),
         "bottom": (GY, "phía dưới"), "top": ([[-v for v in r] for r in GY], "phía trên")}
ACROSS = {"right": "left", "left": "right", "top": "bottom", "bottom": "top"}


def make(rng):
    bright = str(rng.choice(list(SIDES)))
    dark = ACROSS[bright]
    others = [s for s in SIDES if s not in (bright, dark)]
    low, high = [(0, 1), (1, 3), (2, 5)][int(rng.integers(3))]
    return {"bright": bright, "dark": dark, "bright_vi": SIDES[bright][1], "dark_vi": SIDES[dark][1], "low": low, "high": high,
            "upright": bright in ("left", "right"), "value": 4 * (high - low),
            "kernels": [SIDES[s][0] for s in (bright, dark, *others)]}


def check(p):
    import numpy as np

    image = np.full((4, 4), p["low"])
    image[{"right": np.s_[:, 2:], "left": np.s_[:, :2], "bottom": np.s_[2:], "top": np.s_[:2]}[p["bright"]]] = p["high"]
    for y in (0, 1):  # the windows on both sides of the edge
        for x in (0, 1):
            got = [int((image[y:y + 3, x:x + 3] * np.array(K)).sum()) for K in p["kernels"]]
            assert got == [p["value"], -p["value"], 0, 0]


ASK = {
    "en": "An image is {{ low }} everywhere in its {{ dark }} half and {{ high }} everywhere in its {{ bright }} half. Which kernel gives a **positive** number at a pixel next to the edge between them? Cross-correlation, no flipping.",
    "vi": "Trong một ảnh, nửa {{ dark_vi }} toàn {{ low }}, nửa {{ bright_vi }} toàn {{ high }}. Tại một điểm ảnh sát ranh giới giữa hai nửa, kernel nào cho số **dương**? Dùng tương quan chéo (cross-correlation), không lật kernel.",
}
RIGHT = "${{ kernels[0] | tex }}$"
WRONG = [
    ("${{ kernels[1] | tex }}$", {"en": "This gives ${{ -value }}$: its negative weights lie on the bright side.", "vi": "Kernel này cho ${{ -value }}$: các trọng số âm của nó nằm ở phía sáng."}),
    *(("${{ kernels[%d] | tex }}$" % k,
       {"en": "This gives 0: it compares {% if upright %}the rows above and below{% else %}the columns left and right{% endif %}, and here they are the same.",
        "vi": "Kernel này cho 0: nó so {% if upright %}hàng trên với hàng dưới{% else %}cột trái với cột phải{% endif %}, mà ở đây chúng giống nhau."}) for k in (2, 3)),
]
WHY = {
    "en": "The kernel is not flipped, so its positive weights must lie on the brighter side, here the {{ bright }}. The output is $4 \\cdot {{ high }} - 4 \\cdot {{ low }} = {{ value }}$.",
    "vi": "Kernel không bị lật, nên các trọng số dương phải nằm ở phía sáng hơn, ở đây là {{ bright_vi }}. Kết quả là $4 \\cdot {{ high }} - 4 \\cdot {{ low }} = {{ value }}$.",
}
HINTS = [
    {"en": "Which kernels can see this edge at all?", "vi": "Kernel nào thấy được ranh giới này?"},
    {"en": "Which side should their positive weights be on?", "vi": "Các trọng số dương của chúng nên nằm ở phía nào?"},
]

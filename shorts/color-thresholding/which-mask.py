"""The mask that one rule on the channels gives, as pictures."""
from draw import bitmap, canvas, rgb

KIND = "choice"
SECONDS = 30
SEED = "color-segmentation/which-mask"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

H, W = 7, 13
COLOURS = {"wall": (0.3, 0.4, 0.5), "dot": (1, 0.1, 0.1), "white": (1, 1, 1), "dull": (0.5, 0.1, 0.1)}
#: the rule, what it keeps, and why
RULES = {
    "bright": (["R > 0.7", "R > 0.8"], ["dot", "white"], "White has $R = 1$, just like the red square. This rule never looks at $G$ and $B$.", "Màu trắng cũng có $R = 1$ như ô đỏ tươi. Quy tắc này không hề xét $G$ và $B$."),
    "red": ([r"R - \max(G, B) > 0.2", r"R - \max(G, B) > 0.3"], ["dot", "dull"], "White gives $1 - 1 = 0$ and drops out. Dark red gives $0.5 - 0.1 = 0.4$ and passes.", "Màu trắng cho $1 - 1 = 0$ nên bị loại. Đỏ sẫm cho $0.5 - 0.1 = 0.4$ nên lọt qua."),
    "strict": ([r"R - \max(G, B) > 0.5", r"R - \max(G, B) > 0.6"], ["dot"], "Only bright red gives $1 - 0.1 = 0.9$. Dark red gives 0.4 and white gives 0.", "Chỉ đỏ tươi cho $1 - 0.1 = 0.9$. Đỏ sẫm cho 0.4, còn trắng cho 0."),
    "any": (["R > 0.4"], ["dot", "white", "dull"], "All three have $R$ of 0.5 or more. Only the wall, with $R = 0.3$, is below.", "Cả ba đều có $R$ từ 0.5 trở lên. Chỉ bức tường, với $R = 0.3$, là thấp hơn."),
}
NAMES = {"white": ("White", "Màu trắng"), "dull": ("Dark red", "Đỏ sẫm")}


def slip(rule, right, shown):
    """Why a mask is not what the rule gives: the squares on which the two differ, with their numbers."""
    en, vi, t = [], [], rule.split(" > ")[1]
    for s in ("white", "dull"):
        if (s in right) == (s in shown):
            continue
        r, other = COLOURS[s][0], max(COLOURS[s][1:])
        value = f"${r:g} - {other:g} = {r - other:g}$" if "max" in rule else f"$R = {r:g}$"
        if s in right:
            en.append(f"{NAMES[s][0]} has {value}, above {t}, so it stays.")
            vi.append(f"{NAMES[s][1]} có {value}, lớn hơn {t}, nên được giữ.")
        else:
            en.append(f"{NAMES[s][0]} has {value}, not above {t}, so it drops out.")
            vi.append(f"{NAMES[s][1]} có {value}, không vượt {t}, nên bị loại.")
    return " ".join(en), " ".join(vi)


def make(rng):
    # three squares side by side, 2, 3 and 4 pixels wide, in any order
    sizes, order = {"dot": 2, "white": 3, "dull": 4}, [str(s) for s in rng.permutation(["dot", "white", "dull"])]
    scene, at = [["wall"] * W for _ in range(H)], 1
    for s in order:
        top = int(rng.integers(1, H - sizes[s]))
        for i in range(sizes[s]):
            for j in range(sizes[s]):
                scene[top + i][at + j] = s
        at += sizes[s] + 1
    kind = str(rng.choice(list(RULES)))
    kinds = [kind, *(k for k in RULES if k != kind)]
    texts, kept, en, vi = RULES[kind]
    rule = str(rng.choice(texts))
    slips = [slip(rule, kept, RULES[k][1]) for k in kinds[1:]]
    return {"scene": scene, "rule": rule, "masks": [[[int(c in RULES[k][1]) for c in row] for row in scene] for k in kinds],
            "en": en, "vi": vi, "slip_en": [a for a, _ in slips], "slip_vi": [b for _, b in slips]}


def check(p):
    import numpy as np

    image = np.array([[COLOURS[c] for c in row] for row in p["scene"]])
    value = image[..., 0] - (np.sort(image[..., 1:])[..., -1] if "max" in p["rule"] else 0)
    mask = value > float(p["rule"].split(">")[1])
    assert [bool((np.array(m, bool) == mask).all()) for m in p["masks"]] == [True, False, False, False]


def figures(p, lang):
    cell = 22
    f = canvas(W * cell + 8, H * cell + 8)
    for i, row in enumerate(p["scene"]):
        for j, c in enumerate(row):
            x, y = 4 + j * cell, 4 + i * cell
            f.polygon([(x, y), (x + cell, y), (x + cell, y + cell), (x, y + cell)], color=rgb(COLOURS[c]), opacity=1, width=0.4)
    return {"scene": f, **{f"r{k}": bitmap(m, cell=14) for k, m in enumerate(p["masks"])}}


ASK = {
    "en": "![](figure:scene)\n\nIn $(R, G, B)$: bright red $(1, 0.1, 0.1)$, dark red $(0.5, 0.1, 0.1)$, white $(1, 1, 1)$, wall $(0.3, 0.4, 0.5)$. Which mask does the rule ${{ rule }}$ give?",
    "vi": "![](figure:scene)\n\nTheo $(R, G, B)$: đỏ tươi $(1, 0.1, 0.1)$, đỏ sẫm $(0.5, 0.1, 0.1)$, trắng $(1, 1, 1)$, tường $(0.3, 0.4, 0.5)$. Quy tắc ${{ rule }}$ cho ra mask nào?",
}
RIGHT = "![](figure:r0)"
WRONG = [("![](figure:r%d)" % (k + 1), {"en": "{{ slip_en[%d] }}" % k, "vi": "{{ slip_vi[%d] }}" % k}) for k in range(3)]
WHY = {"en": "{{ en }}", "vi": "{{ vi }}"}
HINTS = [
    {"en": "What number does each colour get?", "vi": "Mỗi màu cho ra con số nào?"},
]

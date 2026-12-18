"""The name of a 2D map from its matrix."""
KIND = "choice"
SECONDS = 15
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

NAMES = {
    "turn": ("a rotation", "phép quay"),
    "flip": ("a reflection", "phép đối xứng"),
    "shear": ("a shear", "phép trượt"),
    "zoom": ("a scaling", "phép co giãn"),
}

SLIP = {
    "turn": ("A rotation keeps every length and never flips the plane.", "Phép quay giữ mọi độ dài và không bao giờ lật mặt phẳng."),
    "flip": ("A reflection keeps every length and flips the plane.", "Phép đối xứng giữ mọi độ dài và lật mặt phẳng."),
    "shear": ("A shear leaves one unit arrow in place and slides the other parallel to it.", "Phép trượt giữ yên một vectơ đơn vị và trượt vectơ kia song song với nó."),
    "zoom": ("A scaling along the axes has zeros off the diagonal, and positive numbers on it.", "Phép co giãn theo các trục có số 0 ngoài đường chéo và số dương trên đường chéo."),
}


def make(rng):
    # no half turn and no flip of one axis: those are scalings by -1 as well
    kind = str(rng.choice(list(NAMES)))
    k = int(rng.choice([2, 3, -2]))
    M = {
        "turn": [[[0, -1], [1, 0]], [[0, 1], [-1, 0]], [["0.6", "-0.8"], ["0.8", "0.6"]], [["0.8", "0.6"], ["-0.6", "0.8"]]],
        "flip": [[[0, 1], [1, 0]], [[0, -1], [-1, 0]], [["0.6", "0.8"], ["0.8", "-0.6"]], [["-0.6", "0.8"], ["0.8", "0.6"]]],
        "shear": [[[1, k], [0, 1]], [[1, 0], [k, 1]]],
        "zoom": [[[abs(k), 0], [0, abs(k)]], [[abs(k), 0], [0, 1]], [[1, 0], [0, abs(k) + 1]]],
    }[kind]
    others = [n for n in NAMES if n != kind]
    return {"M": M[int(rng.integers(len(M)))], "kind": kind,
            "en": [NAMES[n][0] for n in [kind, *others]], "vi": [NAMES[n][1] for n in [kind, *others]],
            "slip_en": [SLIP[n][0] for n in others], "slip_vi": [SLIP[n][1] for n in others]}


def check(p):
    import numpy as np

    M = np.array(p["M"], float)
    rigid = np.allclose(M.T @ M, np.eye(2))
    det = np.linalg.det(M)
    kind = ("turn" if det > 0 else "flip") if rigid else "zoom" if np.allclose(M, np.diag(np.diag(M))) else "shear"
    assert kind == p["kind"]


ASK = {"en": r"What kind of map is ${{ M | tex }}$?", "vi": r"${{ M | tex }}$ là loại ánh xạ nào?"}
RIGHT = {"en": "{{ en[0] }}", "vi": "{{ vi[0] }}"}
WRONG = [
    ({"en": "{{ en[%d] }}" % k, "vi": "{{ vi[%d] }}" % k}, {"en": "{{ slip_en[%d] }}" % (k - 1), "vi": "{{ slip_vi[%d] }}" % (k - 1)})
    for k in (1, 2, 3)
]
WHY = {
    "en": "{% if kind == 'turn' %}Its columns are perpendicular, of length 1, and the second is a quarter turn counterclockwise from the first.{% elif kind == 'flip' %}Its columns are perpendicular and of length 1, but the second is a quarter turn *clockwise* from the first: mirrored.{% elif kind == 'shear' %}One unit arrow stays where it was, the other slides parallel to it.{% else %}Each unit arrow keeps its direction and only its length can change, so there is nothing off the diagonal.{% endif %}",
    "vi": "{% if kind == 'turn' %}Hai cột vuông góc, dài 1, và cột thứ hai là cột thứ nhất quay một phần tư vòng ngược chiều kim đồng hồ.{% elif kind == 'flip' %}Hai cột vuông góc và dài 1, nhưng cột thứ hai là cột thứ nhất quay một phần tư vòng *cùng* chiều kim đồng hồ: như soi gương.{% elif kind == 'shear' %}Một vectơ đơn vị đứng yên, vectơ kia trượt song song với nó.{% else %}Mỗi vectơ đơn vị giữ nguyên hướng, chỉ độ dài có thể đổi, nên không có gì ngoài đường chéo.{% endif %}",
}
HINTS = [
    {"en": "Where do $(1, 0)$ and $(0, 1)$ land? Read it off the columns.", "vi": "$(1, 0)$ và $(0, 1)$ rơi vào đâu? Đọc từ các cột."},
    {"en": "Do they keep their length? Their direction? Does one of them stay in place?", "vi": "Chúng có giữ độ dài không? Giữ hướng không? Có vectơ nào đứng yên không?"},
]

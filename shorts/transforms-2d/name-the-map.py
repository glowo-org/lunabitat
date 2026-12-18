"""The name of a 2D map from its matrix."""
KIND = "choice"
SECONDS = 15
COMPOSER = "Opus 5.5"

NAMES = {
    "turn": ("a rotation", "phép quay"),
    "flip": ("a reflection", "phép đối xứng"),
    "shear": ("a shear", "phép trượt"),
    "zoom": ("a scaling", "phép co giãn"),
}


def make(rng):
    kind = str(rng.choice(list(NAMES)))
    k = int(rng.choice([2, 3, -2]))
    M = {
        "turn": [[[0, -1], [1, 0]], [[0, 1], [-1, 0]], [[-1, 0], [0, -1]], [["0.6", "-0.8"], ["0.8", "0.6"]]],
        "flip": [[[-1, 0], [0, 1]], [[1, 0], [0, -1]], [[0, 1], [1, 0]], [["0.6", "0.8"], ["0.8", "-0.6"]]],
        "shear": [[[1, k], [0, 1]], [[1, 0], [k, 1]]],
        "zoom": [[[abs(k), 0], [0, abs(k)]], [[abs(k), 0], [0, 1]], [[1, 0], [0, abs(k) + 1]]],
    }[kind]
    others = [n for n in NAMES if n != kind]
    return {"M": M[int(rng.integers(len(M)))], "kind": kind, "en": [NAMES[n][0] for n in [kind, *others]], "vi": [NAMES[n][1] for n in [kind, *others]]}


def check(p):
    import numpy as np

    M = np.array(p["M"], float)
    rigid = np.allclose(M.T @ M, np.eye(2))
    det = np.linalg.det(M)
    kind = ("turn" if det > 0 else "flip") if rigid else "zoom" if np.allclose(M, np.diag(np.diag(M))) else "shear"
    assert kind == p["kind"]


ASK = {"en": r"What kind of map is ${{ M | tex }}$?", "vi": r"${{ M | tex }}$ là loại ánh xạ nào?"}
RIGHT = {"en": "{{ en[0] }}", "vi": "{{ vi[0] }}"}
WRONG = [{"en": "{{ en[%d] }}" % k, "vi": "{{ vi[%d] }}" % k} for k in (1, 2, 3)]
WHY = {
    "en": "{% if kind == 'turn' %}Its columns are perpendicular, of length 1, and the second is a quarter turn counterclockwise from the first.{% elif kind == 'flip' %}Its columns are perpendicular and of length 1, but the second is a quarter turn *clockwise* from the first: mirrored.{% elif kind == 'shear' %}One unit arrow stays where it was, the other slides sideways.{% else %}Each axis is stretched along itself, so there is nothing off the diagonal.{% endif %}",
    "vi": "{% if kind == 'turn' %}Hai cột vuông góc, dài 1, và cột thứ hai là cột thứ nhất quay một phần tư vòng ngược chiều kim đồng hồ.{% elif kind == 'flip' %}Hai cột vuông góc và dài 1, nhưng cột thứ hai là cột thứ nhất quay một phần tư vòng *cùng* chiều kim đồng hồ: như soi gương.{% elif kind == 'shear' %}Một vectơ đơn vị đứng yên, vectơ kia trượt sang bên.{% else %}Mỗi trục được kéo dọc theo chính nó, nên không có gì ngoài đường chéo.{% endif %}",
}

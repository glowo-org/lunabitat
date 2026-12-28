"""Choose what to change when the RGB differences do not fit in memory."""
KIND = "choice"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    n = int(rng.choice([10, 20, 25, 50]))
    k = int(rng.choice([100, 200, 250, 400]))
    table = n * k * 8 // 1000
    budget = 5 * table // 4
    approaches = {"expand": table, "swap": 3 * table, "float32": 3 * table // 2}
    right, = [name for name, size in approaches.items() if size <= budget]
    return {"n": n, "k": k, "table": table, "budget": budget, "tensor": 3 * table, "half": 3 * table // 2, "right": right}


def check(p):
    import numpy as np

    pixels = np.array([[1, 3, 5], [2, 4, 6]], dtype=np.float64)
    centres = np.array([[2, 1, 0], [3, 4, 5]], dtype=np.float64)
    direct = ((pixels[:, None] - centres) ** 2).sum(axis=2)
    expanded = (pixels ** 2).sum(1)[:, None] + (centres ** 2).sum(1) - 2 * (pixels @ centres.T)
    assert np.array_equal(expanded, direct)

    n, k = p["n"] * 1000, p["k"]
    # The largest array each change builds, from its shape and the bytes of one number.
    largest = {"expand": ((n, 1), (1, k), np.float64), "swap": ((n, 3), (k, 1, 3), np.float64),
               "float32": ((n, 1, 3), (k, 3), np.float32)}
    size = {name: int(np.prod(np.broadcast_shapes(a, b))) * np.dtype(kind).itemsize
            for name, (a, b, kind) in largest.items()}
    assert [name for name in size if size[name] <= p["budget"] * 1_000_000] == [p["right"]]
    assert size["swap"] == p["tensor"] * 1_000_000 and size["float32"] == p["half"] * 1_000_000


ASK = {
    "en": "You need the table of squared distances from {{ n }},000 pixels to the centres of {{ k }} colour groups, all RGB in float64. It fits the {{ budget }} MB limit, but the array of RGB differences takes {{ tensor }} MB. Which change keeps every array within the limit?",
    "vi": "Bạn cần bảng bình phương khoảng cách từ {{ n }} nghìn điểm ảnh tới tâm của {{ k }} nhóm màu, tất cả là RGB ở float64. Bảng này nằm trong giới hạn {{ budget }} MB, nhưng mảng hiệu theo ba kênh chiếm {{ tensor }} MB. Cách nào giữ được mọi mảng trong giới hạn?",
}
RIGHT = {
    "en": "{% if right == 'expand' %}Expand the square and use a matrix product.{% endif %}",
    "vi": "{% if right == 'expand' %}Khai triển bình phương rồi dùng phép nhân ma trận.{% endif %}",
}
WRONG = [
    ({"en": "Swap the pixel and centre axes.", "vi": "Đổi chỗ trục điểm ảnh và trục tâm."},
     {"en": "Swapping axes leaves the same three differences per pair.",
      "vi": "Đổi trục xong, mỗi cặp vẫn có ba hiệu."}),
    ({"en": "Compute the RGB differences in float32.", "vi": "Tính các hiệu RGB bằng float32."},
     {"en": "Half of {{ tensor }} MB is {{ half }} MB, still over the limit.",
      "vi": "Một nửa của {{ tensor }} MB là {{ half }} MB, vẫn vượt giới hạn."}),
]
WHY = {
    "en": r"The differences hold three numbers per pair ({{ tensor }} MB), the table only one ({{ table }} MB). In $\lVert x \rVert^2 - 2\,x \cdot c + \lVert c \rVert^2$ no term needs more than one number per pair.",
    "vi": r"Mảng hiệu giữ ba số cho mỗi cặp ({{ tensor }} MB), bảng khoảng cách chỉ giữ một ({{ table }} MB). Trong $\lVert x \rVert^2 - 2\,x \cdot c + \lVert c \rVert^2$, không số hạng nào cần quá một số cho mỗi cặp.",
}
HINTS = [
    {"en": "Which axis do the differences have and the table does not?", "vi": "Mảng hiệu có trục nào mà bảng khoảng cách không có?"},
    {"en": "A dot product of one pixel and one centre: how many numbers?", "vi": "Tích vô hướng của một điểm ảnh với một tâm: mấy số?"},
]

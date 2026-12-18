"""A small row enlarged by nearest neighbour."""
ALSO = ["pixel-centres"]
KIND = "choice"
SECONDS = 25
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

COUNT = 10


def make(rng):
    while True:
        a, b = [(2, 3), (2, 5), (3, 4), (3, 5), (3, 7), (4, 6), (4, 7), (2, 7), (4, 5)][int(rng.integers(9))]
        row = [int(v) for v in rng.choice(range(1, 10), a, replace=False)]
        pick = lambda f: [row[f(i)] for i in range(b)]  # noqa: E731
        right = pick(lambda i: ((2 * i + 1) * a) // (2 * b))
        corner = pick(lambda i: (i * a) // b)
        tail = row + [row[-1]] * (b - a)
        tiled = [row[i % a] for i in range(b)]
        if all(((2 * i + 1) * a) % (2 * b) for i in range(b)) and len({tuple(r) for r in (right, corner, tail, tiled)}) == 4:
            return {"row": row, "n_out": b, "rows": [right, corner, tail, tiled]}


def check(p):
    import numpy as np

    a, b = len(p["row"]), p["n_out"]
    centres = (np.arange(b) + 0.5) * a / b - 0.5
    nearest = [p["row"][int(np.abs(np.arange(a) - c).argmin())] for c in centres]
    assert [r == nearest for r in p["rows"]] == [True, False, False, False]


ASK = {
    "en": "The row $({{ row | join(', ') }})$ is enlarged to {{ n_out }} pixels by nearest neighbour, with half-pixel centres. What comes out?",
    "vi": "Hàng $({{ row | join(', ') }})$ được phóng thành {{ n_out }} điểm ảnh theo điểm gần nhất (nearest), với tâm lệch nửa điểm ảnh. Kết quả là gì?",
}
RIGHT = "$({{ rows[0] | join(', ') }})$"
WRONG = [
    ("$({{ rows[1] | join(', ') }})$", {"en": "That follows the left corners, so the first pixels get too large a share.", "vi": "Cách đó theo góc trái, nên các điểm đầu được phần quá lớn."}),
    ("$({{ rows[2] | join(', ') }})$", {"en": "That pads the row. Enlarging spreads every pixel.", "vi": "Cách đó là đệm thêm vào cuối hàng. Phóng to thì mọi điểm đều giãn ra."}),
    ("$({{ rows[3] | join(', ') }})$", {"en": "That repeats the whole row. Each pixel should stay next to its own copies.", "vi": "Cách đó lặp lại cả hàng. Mỗi điểm phải đứng cạnh các bản sao của chính nó."}),
]
WHY = {
    "en": "Centres are symmetric, so the copies are shared out the same way from both ends of the row.",
    "vi": "Các tâm nằm đối xứng, nên các bản sao được chia đều như nhau từ hai đầu của hàng.",
}
HINTS = [
    {"en": "Lay the {{ n_out }} output pixels over the {{ row | length }} input pixels, both rows equally long. Which input pixel lies under the centre of each output pixel?", "vi": "Đặt {{ n_out }} điểm ảnh ra chồng lên {{ row | length }} điểm ảnh vào, hai hàng dài bằng nhau. Dưới tâm của mỗi điểm ảnh ra là điểm ảnh vào nào?"},
    {"en": "Count from 0. The centre of output pixel $i$ is $(i + 0.5) \\cdot \\tfrac{ {{ row | length }} }{ {{ n_out }} }$ from the left edge. Round down to get the input pixel.", "vi": "Đếm từ 0. Tâm của điểm ảnh ra số $i$ cách mép trái $(i + 0.5) \\cdot \\tfrac{ {{ row | length }} }{ {{ n_out }} }$. Làm tròn xuống thì được số của điểm ảnh vào."},
]

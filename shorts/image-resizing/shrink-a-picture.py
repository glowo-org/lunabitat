"""The result of shrinking a small black and white image 3 times, as pictures."""
from draw import bitmap

KIND = "choice"
SECONDS = 30
SEED = "nearest-interpolation/shrink-a-picture"
COMPOSER = "Opus 5.6"
REVIEWER = "GPT-6.2 Sol"

H, W = 6, 9


def make(rng):
    aligned = bool(rng.integers(2))
    while True:
        image = (rng.random((H, W)) < 0.5).astype(int)
        blocks = image.reshape(H // 3, 3, W // 3, 3)
        aligned_sample = image[[0, 5]][:, [0, 4, 8]]
        half_sample = blocks[:, 1, :, 1]
        results = [aligned_sample, half_sample] if aligned else [half_sample, aligned_sample]
        results.extend([blocks[:, 0, :, 0], (blocks.sum((1, 3)) > 4).astype(int)])
        if len({str(r.tolist()) for r in results}) == 4 and all(1 < r.sum() < r.size - 1 for r in results):
            return {"image": image.tolist(), "results": [r.tolist() for r in results], "aligned": aligned}


def check(p):
    import numpy as np

    def samples(n, m):
        if p["aligned"]:
            targets = np.linspace(0.5, n - 0.5, m)
        else:
            edges = np.linspace(0, n, m + 1)
            targets = (edges[:-1] + edges[1:]) / 2
        return np.searchsorted(np.arange(1, n), targets, side="right")

    rows, cols = samples(H, 2), samples(W, 3)
    want = np.array(p["image"])[np.ix_(rows, cols)].tolist()
    assert [r == want for r in p["results"]] == [True, False, False, False]


def figures(p, lang):
    return {"image": bitmap(p["image"], cell=22), **{f"r{k}": bitmap(r, cell=26) for k, r in enumerate(p["results"])}}


ASK = {
    "en": "![](figure:image)\n\nShrink this 6 × 9 image to 2 × 3 using nearest neighbour and {{ 'align corners' if aligned else 'half-pixel centres' }}. Which image results?",
    "vi": "![](figure:image)\n\nThu ảnh 6 × 9 này còn 2 × 3 bằng cách lấy điểm gần nhất, theo quy ước {{ 'align corners' if aligned else 'tâm lệch nửa điểm ảnh' }}. Kết quả là hình nào?",
}
RIGHT = "![](figure:r0)"
WRONG = [
    ("![](figure:r1)", {"en": "That uses {{ 'half-pixel centres' if aligned else 'align corners' }}.",
                        "vi": "Hình đó dùng quy ước {{ 'tâm lệch nửa điểm ảnh' if aligned else 'align corners' }}."}),
    ("![](figure:r2)", {"en": "That samples the top left of every 3 × 3 block.",
                        "vi": "Hình đó lấy điểm trên cùng bên trái của mỗi khối 3 × 3."}),
    ("![](figure:r3)", {"en": "That votes for the most common colour in each block. Nearest neighbour copies just one pixel.",
                        "vi": "Hình đó lấy màu chiếm đa số trong mỗi khối. Phép lấy điểm gần nhất chỉ chép một điểm ảnh."}),
]
WHY = {
    "en": "{% if aligned %}The outside output centres line up with the outside input centres, so read rows 0 and 5 and columns 0, 4 and 8.{% else %}The output centres land in the middles of the 3 × 3 blocks, so read rows 1 and 4 and columns 1, 4 and 7.{% endif %} Count from 0.",
    "vi": "{% if aligned %}Các tâm ngoài cùng của hai lưới trùng nhau, nên đọc hàng 0, 5 và cột 0, 4, 8.{% else %}Các tâm ra rơi giữa các khối 3 × 3, nên đọc hàng 1, 4 và cột 1, 4, 7.{% endif %} Đếm từ 0.",
}
HINTS = [
    {"en": "Where do the outside centres land?", "vi": "Các tâm ngoài cùng của ảnh ra rơi vào đâu?"},
]

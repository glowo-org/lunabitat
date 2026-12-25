"""The picture a kernel makes of a single white pixel."""
from draw import bitmap

KIND = "choice"
SECONDS = 25
SEED = "cross-correlation/one-bright-pixel"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def turned(K):
    return [row[::-1] for row in K[::-1]]


def make(rng):
    while True:
        K = rng.integers(0, 2, (3, 3)).tolist()
        # the answer (turned half round), the kernel as it stands, and the two single mirrors
        results = [turned(K), K, [row[::-1] for row in K], K[::-1]]
        if 4 <= sum(map(sum, K)) <= 5 and len({str(r) for r in results}) == 4:
            return {"K": K, "results": results}


def check(p):
    import numpy as np

    image, K = np.zeros((5, 5)), np.array(p["K"])
    image[2, 2] = 1
    padded = np.pad(image, 1)
    out = [[(padded[y:y + 3, x:x + 3] * K).sum() for x in range(5)] for y in range(5)]
    assert [np.array_equal(out, np.pad(r, 1)) for r in p["results"]] == [True, False, False, False]


def figures(p, lang):
    framed = lambda r: [[0] * 5, *([0, *row, 0] for row in r), [0] * 5]  # noqa: E731
    return {f"r{k}": bitmap(framed(r), cell=22) for k, r in enumerate(p["results"])}


ASK = {
    "en": "A black image (0) has one white pixel (1) in its centre. You cross-correlate it with $K = {{ K | tex }}$, without flipping $K$. Which picture comes out?",
    "vi": "Một ảnh đen (0) có đúng một điểm ảnh trắng (1) ở chính giữa. Bạn tính tương quan chéo (cross-correlation) của nó với $K = {{ K | tex }}$, không lật $K$. Kết quả là hình nào?",
}
RIGHT = "![](figure:r0)"
WRONG = [
    ("![](figure:r1)", {"en": "That is $K$ as it stands. Convolution gives this, because it flips $K$ first.", "vi": "Đó là $K$ để nguyên. Tích chập (convolution) mới cho hình này, vì nó lật $K$ trước."}),
    ("![](figure:r2)", {"en": "That is $K$ mirrored left to right only. Top and bottom change places too.", "vi": "Đó là $K$ chỉ lật trái sang phải. Trên và dưới cũng đổi chỗ cho nhau."}),
    ("![](figure:r3)", {"en": "That is $K$ mirrored top to bottom only. Left and right change places too.", "vi": "Đó là $K$ chỉ lật trên xuống dưới. Trái và phải cũng đổi chỗ cho nhau."}),
]
WHY = {
    "en": "The output pixel to the left of the centre has the white pixel under its **right** weight. The same holds for every direction, so $K$ comes out turned by half a turn.",
    "vi": "Với điểm ảnh ra nằm bên trái tâm, điểm trắng rơi vào trọng số bên **phải** của kernel. Hướng nào cũng vậy, nên $K$ hiện ra sau khi quay nửa vòng.",
}
HINTS = [
    {"en": "Pick one output pixel beside the centre.", "vi": "Chọn một điểm ảnh ra nằm cạnh tâm."},
    {"en": "Which weight of $K$ lies on the white pixel there?", "vi": "Ở đó, trọng số nào của $K$ rơi vào điểm trắng?"},
]

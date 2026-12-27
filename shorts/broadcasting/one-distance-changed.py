"""Tell what one changed entry in a pixel-by-centre distance table shows."""
KIND = "choice"
SECONDS = 23
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    pixel, centre = rng.integers(0, 2, size=2).tolist()
    step = int(rng.integers(1, 5))
    r = step
    pixels = [r, r]
    pixels[pixel] = r + step
    old = [r + 2 * step, r + 2 * step]
    old[centre] = r - step
    new = old.copy()
    new[centre] = r + step
    before = [[(x - c) ** 2 for c in old] for x in pixels]
    after = [[(x - c) ** 2 for c in new] for x in pixels]
    changes = [(i, j) for i in range(2) for j in range(2) if before[i][j] != after[i][j]]
    (i, j), = changes
    return {"pixels": pixels, "old": old, "new": new, "before": before, "after": after,
            "i": i, "j": j, "steady": after[1 - i][j],
            "first": before[i][j], "last": after[i][j]}


def check(p):
    import numpy as np

    pixels = np.array(p["pixels"])[:, None]
    before = (pixels - np.array(p["old"])) ** 2
    after = (pixels - np.array(p["new"])) ** 2
    assert before.tolist() == p["before"] and after.tolist() == p["after"]
    changed = before != after
    assert np.argwhere(changed).tolist() == [[p["i"], p["j"]]]
    # The other pixel's entry has the same value in both tables even when recomputed.
    assert before[1 - p["i"], p["j"]] == after[1 - p["i"], p["j"]] == p["steady"]
    # The other centre's entry for this pixel stays put, so the whole row did not change.
    assert before[p["i"], 1 - p["j"]] == after[p["i"], 1 - p["j"]]
    assert before[p["i"], p["j"]] == p["first"] != p["last"] == after[p["i"], p["j"]]


ASK = {
    "en": "A pixel-by-centre table of squared distances goes from ${{ before | tex }}$ to ${{ after | tex }}$ after one centre moves. “Only one pixel was compared with that centre.” What do the tables show?",
    "vi": "Bảng khoảng cách bình phương có hàng là điểm ảnh, cột là tâm. Khi một tâm dời chỗ, bảng đổi từ ${{ before | tex }}$ thành ${{ after | tex }}$. “Chỉ có một điểm ảnh được so với tâm đó.” Hai bảng cho thấy gì?",
}
RIGHT = {"en": "One distance changed, even if both pixels were compared.",
         "vi": "Một khoảng cách đổi, dù có thể đã so cả hai điểm ảnh."}
WRONG = [
    ({"en": "Only one pixel could have been compared.", "vi": "Chỉ có thể đã so một điểm ảnh."},
     {"en": "A distance can stay the same when the centre moves.",
      "vi": "Tâm dời chỗ mà khoảng cách vẫn có thể giữ nguyên."}),
    ({"en": "Both distances for one pixel changed.", "vi": "Cả hai khoảng cách của một điểm ảnh đều đổi."},
     {"en": "You counted the whole row, which includes the distance to the other centre.",
      "vi": "Bạn tính cả hàng, trong đó có khoảng cách đến tâm còn lại."}),
]
WHY = {
    "en": "In column {{ j }} (counting from 0), one distance goes from {{ first }} to {{ last }} and the other stays {{ steady }}. Both entries could have been computed again.",
    "vi": "Ở cột {{ j }} (đếm từ 0), một khoảng cách đổi từ {{ first }} thành {{ last }}, khoảng cách kia vẫn là {{ steady }}. Cả hai ô đều có thể đã được tính lại.",
}
HINTS = [
    {"en": "Which column belongs to the moved centre?", "vi": "Cột nào là của tâm vừa dời chỗ?"},
    {"en": "A centre moves, a distance stays: possible?", "vi": "Tâm dời chỗ mà một khoảng cách không đổi: có thể không?"},
]

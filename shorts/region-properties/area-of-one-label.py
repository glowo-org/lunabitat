"""Count label pixels rather than the space in their box."""
KIND = "number"
SECONDS = 15
SEED = "region-stats/area-of-one-label"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    label = int(rng.integers(1, 3))
    count = int(rng.integers(2, 6))
    grid = [[0] * 3 for _ in range(3)]
    corners = [0, 8] if rng.integers(2) else [2, 6]
    free = rng.permutation([i for i in range(9) if i not in corners]).tolist()
    for i in corners + free[:count - 2]:
        grid[i // 3][i % 3] = label
    for i in free[count - 2:count]:
        grid[i // 3][i % 3] = 3 - label
    return {"grid": grid, "label": label, "answer": count, "box_area": 9,
            "foreground": count + 2}


def check(p):
    import numpy as np

    grid = np.array(p["grid"])
    y, x = np.nonzero(grid == p["label"])
    assert len(x) == p["answer"]
    assert (np.ptp(x) + 1) * (np.ptp(y) + 1) == p["box_area"]
    assert np.count_nonzero(grid) == p["foreground"]


ASK = {
    "en": "In this label map, ${{ grid | tex }}$, what is the area of label {{ label }}, in pixels?",
    "vi": "Trong bản đồ nhãn ${{ grid | tex }}$, vùng mang nhãn {{ label }} có diện tích bao nhiêu điểm ảnh?",
}
ANSWER = "answer"
SLIPS = [
    ("box_area", {"en": "That counts the whole box, including pixels with other labels or background.",
                  "vi": "Đó là diện tích cả hộp, kể cả điểm ảnh mang nhãn khác hoặc thuộc nền."}),
    ("foreground", {"en": "That includes the two pixels of label {{ 3 - label }}.",
                    "vi": "Bạn đã đếm thêm hai điểm ảnh mang nhãn {{ 3 - label }}."}),
]
WHY = {
    "en": "The map has {{ answer }} entries equal to {{ label }}. Each contributes one pixel to its area.",
    "vi": "Có {{ answer }} ô mang nhãn {{ label }}. Mỗi ô góp một điểm ảnh vào diện tích vùng.",
}
HINTS = [
    {"en": "A region's area: its box, or its pixels?", "vi": "Diện tích vùng: tính cả hộp, hay chỉ điểm ảnh của vùng?"},
]

"""Measure the inclusive width or height of a region's tight box."""
KIND = "number"
SECONDS = 20
SEED = "region-stats/width-or-height"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    x, y = rng.integers(1, 6, size=2).tolist()
    w, h = rng.choice([2, 3, 4], 2, replace=False).tolist()
    points = [(x, y + j) for j in range(1, h)] + [(x + i, y) for i in range(w)]
    rng.shuffle(points)
    axis = int(rng.integers(2))
    lo, size = (x, w) if axis == 0 else (y, h)
    return {"points": points,
            "axis": axis, "lo": lo, "hi": lo + size - 1, "answer": size, "exclusive": size - 1}


def check(p):
    import numpy as np

    grid = np.zeros((10, 10), dtype=bool)
    for x, y in p["points"]:
        grid[y, x] = True
    rows, cols = np.where(grid)
    a = (cols, rows)[p["axis"]]
    assert (a.min(), a.max()) == (p["lo"], p["hi"])
    assert len(range(a.min(), a.max() + 1)) == p["answer"]
    assert a.max() - a.min() == p["exclusive"]


ASK = {
    "en": "A label's pixels are at column–row coordinates {% for x, y in points %}$({{ x }},{{ y }})${{ ', ' if not loop.last }}{% endfor %}. How many {{ 'columns' if axis == 0 else 'rows' }} does its tight bounding box span?",
    "vi": "Các điểm ảnh của một nhãn có tọa độ (cột, hàng) là {% for x, y in points %}$({{ x }},{{ y }})${{ ', ' if not loop.last }}{% endfor %}. Hộp bao sát nhãn chiếm bao nhiêu {{ 'cột' if axis == 0 else 'hàng' }}?",
}
ANSWER = "answer"
SLIPS = [
    ("exclusive", {"en": "That is the difference between the two extreme indices. Both endpoint pixels belong to the box.", "vi": "Đó là hiệu giữa hai chỉ số ngoài cùng. Hộp bao tính cả hai đầu."}),
]
WHY = {
    "en": "The bounding box covers indices {{ lo }} through {{ hi }} on that axis, including both ends. That makes {{ answer }}.",
    "vi": "Trên trục đó, hộp bao đi từ chỉ số {{ lo }} đến {{ hi }}, tính cả hai đầu. Vậy có {{ answer }}.",
}
HINTS = [
    {"en": "The first and last occupied indices.", "vi": "Chỉ số đầu và cuối có điểm ảnh mang nhãn đó."},
]

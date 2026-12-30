"""Find the box bound that clips a region."""
KIND = "choice"
SECONDS = 20
SEED = "region-stats/width-or-height"
COMPOSER = "GPT-6.2 Sol"
BOUNDS = ["x_0", "y_0", "x_1", "y_1"]


def make(rng):
    x, y = rng.choice(range(1, 6), 2, replace=False).tolist()
    points = [(x, y), (x + 1, y), (x + 1, y + 1), (x + 1, y + 2), (x + 2, y + 1)]
    tight = [x, y, x + 2, y + 2]
    box = tight.copy()
    bad = int(rng.integers(4))
    box[bad] += 1 if bad < 2 else -1
    return {"points": points, "coords": ", ".join(f"({a},{b})" for a, b in points),
            "box": box, "tight": tight, "right": BOUNDS[bad], "wrong": BOUNDS[:bad] + BOUNDS[bad + 1:]}


def check(p):
    xs, ys = zip(*p["points"])
    tight = [min(xs), min(ys), max(xs), max(ys)]
    assert tight == p["tight"]
    assert [b for b, a, z in zip(BOUNDS, p["box"], tight) if a != z] == [p["right"]]


ASK = {
    "en": "The pixels of a label have coordinates $(x,y)$ at ${{ coords }}$. The proposed box $[x_0,y_0,x_1,y_1]=[{{ box | join(', ') }}]$ misses part of the label. Both ends are included. Which bound needs fixing?",
    "vi": "Các điểm ảnh của một nhãn có tọa độ $(x,y)$ tại ${{ coords }}$. Hộp bao đề xuất $[x_0,y_0,x_1,y_1]=[{{ box | join(', ') }}]$ bỏ sót một phần nhãn. Hộp tính cả hai đầu. Cần sửa biên nào?",
}
RIGHT = "${{ right }}$"
WRONG = [
    ("${{ wrong[" + str(i) + "] }}$", {
        "en": "This bound already matches the corresponding extreme of the label.",
        "vi": "Biên này đã trùng với tọa độ ngoài cùng tương ứng của nhãn.",
    })
    for i in range(3)
]
WHY = {
    "en": "The tight box is $[{{ tight | join(', ') }}]$. Only ${{ right }}$ differs from the proposed box.",
    "vi": "Hộp bao sát nhãn là $[{{ tight | join(', ') }}]$. Chỉ biên ${{ right }}$ khác hộp đề xuất.",
}


HINTS = [
    {"en": "Which pixel falls outside the box?", "vi": "Điểm ảnh nào nằm ngoài hộp?"},
]

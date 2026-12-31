"""Find a label's tight box among boxes that all fit the image."""
KIND = "choice"
SECONDS = 20
SEED = "region-stats/box-from-label-map"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    label = int(rng.integers(1, 3))
    x, y = rng.integers(0, 2, size=2).tolist()
    right = bool(rng.integers(2))
    edge = x + 2 if right else x
    grid = [[0] * 4 for _ in range(4)]
    grid[y][edge] = label
    grid[y + 1][x + int(not right):x + 3 - int(right)] = [label] * 2
    grid[y + 2][x + 1] = 3 - label
    return {"grid": grid, "label": label, "box": [x, y, x + 2, y + 1],
            "all": [x, y, x + 2, y + 2], "last": [x + int(not right), y + 1, x + 2 - int(right), y + 1]}


def check(p):
    import numpy as np

    labels = np.array(p["grid"])
    y, x = np.where(labels == p["label"])
    assert [x.min(), y.min(), x.max(), y.max()] == p["box"]
    for name in ("all", "last"):
        x0, y0, x1, y1 = p[name]
        assert 0 <= x0 <= x1 < 4 and 0 <= y0 <= y1 < 4
        assert p["box"] != p[name]


ASK = {
    "en": "In the label map ${{ grid | tex }}$, which is the tight bounding box of label {{ label }}? Use $[x_0,y_0,x_1,y_1]$ with column before row, indices starting at 0, and both ends included.",
    "vi": "Trong bản đồ nhãn ${{ grid | tex }}$, hộp nào bao sát nhãn {{ label }}? Dùng $[x_0,y_0,x_1,y_1]$ theo thứ tự cột trước hàng sau. Chỉ số bắt đầu từ 0 và hộp tính cả hai đầu.",
}
RIGHT = "$[{{ box | join(', ') }}]$"
WRONG = [
    ("$[{{ all | join(', ') }}]$", {"en": "This extends the box down to include the other label.", "vi": "Hộp này kéo dài xuống để chứa cả nhãn kia."}),
    ("$[{{ last | join(', ') }}]$", {"en": "This uses only the lower row of the target label.", "vi": "Hộp này chỉ tính hàng dưới của nhãn cần tìm."}),
]
WHY = {
    "en": "Label {{ label }} spans columns {{ box[0] }} through {{ box[2] }} and rows {{ box[1] }} through {{ box[3] }}. Those four extremes set the box.",
    "vi": "Nhãn {{ label }} trải từ cột {{ box[0] }} đến cột {{ box[2] }} và từ hàng {{ box[1] }} đến hàng {{ box[3] }}. Đó là bốn biên của hộp.",
}


HINTS = [
    {"en": "The outermost pixels of the target label.", "vi": "Những điểm ảnh ngoài cùng của nhãn cần tìm."},
]

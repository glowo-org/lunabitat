"""Find exactly which box bounds move when a label gains a pixel."""
KIND = "multi"
SECONDS = 20
SEED = "region-stats/one-extra-pixel"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    x0, y0 = rng.integers(2, 5, size=2).tolist()
    x1, y1 = x0 + 2, y0 + 2
    left, top = rng.integers(0, 2, size=2).tolist()
    x = x0 - 1 if left else x1 + 1
    y = y0 - 1 if top else y1 + 1
    return {"box": [x0, y0, x1, y1], "x": x, "y": y,
            "x_change": "x_0" if x < x0 else "x_1", "x_stay": "x_1" if x < x0 else "x_0",
            "y_change": "y_0" if y < y0 else "y_1", "y_stay": "y_1" if y < y0 else "y_0"}


def check(p):
    import numpy as np

    x0, y0, x1, y1 = p["box"]
    points = np.array([[x0, y0], [x1, y1], [p["x"], p["y"]]])
    new = [*points.min(axis=0), *points.max(axis=0)]
    names = ("x_0", "y_0", "x_1", "y_1")
    changed = {k for k, a, b in zip(names, p["box"], new) if a != b}
    assert changed == {p["x_change"], p["y_change"]}
    assert set(names) - changed == {p["x_stay"], p["y_stay"]}


ASK = {
    "en": "In a label map, the bounding box of one label goes from column $x_0 = {{ box[0] }}$ to column $x_1 = {{ box[2] }}$ and from row $y_0 = {{ box[1] }}$ to row $y_1 = {{ box[3] }}$, both ends included. Add a pixel of that label at column {{ x }}, row {{ y }}. Which bounds change? Tick all.",
    "vi": "Trên bản đồ nhãn, hộp bao của một nhãn đi từ cột $x_0 = {{ box[0] }}$ đến cột $x_1 = {{ box[2] }}$ và từ hàng $y_0 = {{ box[1] }}$ đến hàng $y_1 = {{ box[3] }}$, kể cả hai đầu. Thêm một điểm ảnh cùng nhãn ở cột {{ x }}, hàng {{ y }}. Những biên nào thay đổi? Chọn tất cả.",
}
RIGHT = ["${{ x_change }}$", "${{ y_change }}$"]
WRONG = [
    ("${{ x_stay }}$", {"en": "Column {{ x }} extends the box at ${{ x_change }}$ only.",
                        "vi": "Cột {{ x }} chỉ nới hộp ở biên ${{ x_change }}$."}),
    ("${{ y_stay }}$", {"en": "Row {{ y }} extends the box at ${{ y_change }}$ only.",
                        "vi": "Hàng {{ y }} chỉ nới hộp ở biên ${{ y_change }}$."}),
]
WHY = {
    "en": "Column {{ x }} is outside {{ box[0] }}–{{ box[2] }} and becomes ${{ x_change }}$. Row {{ y }} is outside {{ box[1] }}–{{ box[3] }} and becomes ${{ y_change }}$.",
    "vi": "Cột {{ x }} nằm ngoài khoảng {{ box[0] }}–{{ box[2] }} nên thành biên ${{ x_change }}$. Hàng {{ y }} nằm ngoài khoảng {{ box[1] }}–{{ box[3] }} nên thành biên ${{ y_change }}$.",
}
HINTS = [
    {"en": "Column, then row: outside on which side?", "vi": "Xét cột, rồi hàng: điểm mới vượt ra phía nào?"},
]

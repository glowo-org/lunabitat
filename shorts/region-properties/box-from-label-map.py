"""Read the inclusive extremes of a label in a small map."""
KIND = "choice"
SECONDS = 20
SEED = "region-stats/box-from-label-map"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    while True:
        corners = rng.choice(12, size=3, replace=False).tolist()
        ys, xs = zip(*(divmod(i, 4) for i in corners))
        x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
        box = [x0, y0, x1, y1]
        swapped = [y0, x0, y1, x1]
        if box != swapped:
            break
    label = int(rng.integers(1, 3))
    grid = [[0] * 4 for _ in range(3)]
    for y, x in zip(ys, xs):
        grid[y][x] = label
    free = next(i for i in range(12) if i not in corners)
    y, x = divmod(free, 4)
    grid[y][x] = 3 - label
    return {"grid": grid, "label": label, "box": box, "swapped": swapped,
            "exclusive": [x0, y0, x1 + 1, y1 + 1]}


def check(p):
    import numpy as np

    y, x = np.where(np.array(p["grid"]) == p["label"])
    box = [x.min(), y.min(), x.max(), y.max()]
    assert box == p["box"]
    assert box not in (p["swapped"], p["exclusive"])


ASK = {
    "en": "In the label map ${{ grid | tex }}$, what is the bounding box of label {{ label }}? Use $[x_0,y_0,x_1,y_1]$ in column, row order, starting at 0 and including the last column and row.",
    "vi": "Trong bản đồ nhãn ${{ grid | tex }}$, hộp bao của nhãn {{ label }} là gì? Viết $[x_0,y_0,x_1,y_1]$ theo thứ tự cột, hàng. Chỉ số bắt đầu từ 0 và hộp gồm cả cột, hàng cuối.",
}
RIGHT = "$[{{ box | join(', ') }}]$"
WRONG = [
    ("$[{{ swapped | join(', ') }}]$", {"en": "You gave row before column. Each $x$ is a column index.",
                                        "vi": "Bạn viết hàng trước cột. Mỗi $x$ là một chỉ số cột."}),
    ("$[{{ exclusive | join(', ') }}]$", {"en": "You went one past the final column and row. The box includes those last pixels.",
                                          "vi": "Bạn lấy cột và hàng ngay sau điểm cuối. Hộp lấy chính cột và hàng cuối có điểm ảnh."}),
]
WHY = {
    "en": "Label {{ label }} spans columns {{ box[0] }} to {{ box[2] }} and rows {{ box[1] }} to {{ box[3] }}. These are the four bounds.",
    "vi": "Nhãn {{ label }} trải từ cột {{ box[0] }} đến cột {{ box[2] }} và từ hàng {{ box[1] }} đến hàng {{ box[3] }}. Đó là bốn biên của hộp.",
}
HINTS = [
    {"en": "Which columns does label {{ label }} touch? Which rows?", "vi": "Nhãn {{ label }} nằm ở những cột nào? Những hàng nào?"},
]

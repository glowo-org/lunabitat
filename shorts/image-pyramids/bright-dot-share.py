"""Compute a single bright pixel's contribution to a retained pyramid pixel."""
KIND = "number"
SECONDS = 25
ALSO = ["separable-filters"]
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

WEIGHTS = [6, 4, 1]
OFFSETS = [(dy, dx) for dy in range(-2, 3) for dx in range(-2, 3) if dy or dx]


def make(rng):
    dy, dx = OFFSETS[int(rng.integers(len(OFFSETS)))]
    y, x = (int(v) for v in rng.integers(2, 4, size=2))
    wy, wx = WEIGHTS[abs(dy)], WEIGHTS[abs(dx)]
    return {"y": y, "x": x, "dy": abs(dy), "dx": abs(dx), "sy": 2 * y + dy, "sx": 2 * x + dx,
            "wy": wy, "wx": wx, "answer": wy * wx, "plus": wy + wx, "skipped": 0}


def check(p):
    import numpy as np

    image = np.zeros((11, 11))
    image[p["sy"], p["sx"]] = 256
    k = np.array([1, 4, 6, 4, 1]) / 16
    padded = np.pad(image, ((0, 0), (2, 2)), mode="reflect")
    across = np.lib.stride_tricks.sliding_window_view(padded, 5, axis=1) @ k
    padded = np.pad(across, ((2, 2), (0, 0)), mode="reflect")
    blurred = np.lib.stride_tricks.sliding_window_view(padded, 5, axis=0) @ k
    assert blurred[::2, ::2][p["y"], p["x"]] == p["answer"]


ASK = {
    "en": "An $11 \\times 11$ image is zero except for 256 at ({{ sy }}, {{ sx }}). Build level 1 of its Gaussian pyramid, using `[1,4,6,4,1]/16` for each blur pass. What is the level-1 value at ({{ y }}, {{ x }})? Use (row, column), from 0.",
    "vi": "Ảnh $11 \\times 11$ có giá trị 0 ở mọi nơi, trừ điểm ({{ sy }}, {{ sx }}) có giá trị 256. Tạo mức 1 của kim tự tháp Gauss, dùng `[1,4,6,4,1]/16` cho mỗi lượt làm mờ. Điểm ({{ y }}, {{ x }}) ở mức 1 có giá trị bao nhiêu? Toạ độ là (hàng, cột), tính từ 0.",
}
ANSWER = "answer"
SLIPS = [
    ("plus", {"en": "The row pass and column pass multiply their weights for the same input pixel.", "vi": "Hai trọng số theo hàng và theo cột được nhân với nhau cho cùng một điểm ảnh đầu vào."}),
    ("skipped", {"en": "The bright pixel contributes to its neighbours through the blur before the grid is halved.", "vi": "Điểm ảnh sáng góp vào các điểm lân cận qua bước làm mờ trước khi giảm nửa lưới."}),
]
WHY = {
    "en": "The retained centre was ({{ 2 * y }}, {{ 2 * x }}). The dot is {{ dy }} rows and {{ dx }} columns away, giving $256({{ wy }}/16)({{ wx }}/16) = {{ answer }}$.",
    "vi": "Tâm được giữ vốn ở ({{ 2 * y }}, {{ 2 * x }}). Điểm sáng cách tâm {{ dy }} hàng và {{ dx }} cột, nên giá trị là $256({{ wy }}/16)({{ wx }}/16) = {{ answer }}$.",
}

HINTS = [
    {"en": "The output centre on the original grid.", "vi": "Tâm đầu ra trên lưới ban đầu."},
    {"en": "A blur weight in each direction.", "vi": "Một trọng số làm mờ theo mỗi chiều."},
]

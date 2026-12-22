"""Find the line that drops empty bins at the end."""
KIND = "line"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    bins = int(rng.integers(3, 9))
    low = int(rng.integers(bins - 1))
    lines = [f"bins = {bins}", f"idx = np.array([{low}, {low}])",
             f"counts = np.bincount(idx, minlength={bins - 1})"]
    bad = next(i for i, line in enumerate(lines) if "minlength" in line)
    return {"bins": bins, "lines": lines, "bad": bad, "low": low}


def check(p):
    import numpy as np

    scope = {"np": np}
    exec("\n".join(p["lines"]), scope)
    expected = [0] * p["bins"]
    for ix in scope["idx"]:
        expected[ix] += 1
    assert scope["bins"] == p["bins"]
    assert scope["counts"].tolist() == expected[:-1]
    assert np.bincount(scope["idx"], minlength=p["bins"]).tolist() == expected


ASK = {
    "en": "The output must give counts for all {{ bins }} bins, even if some are empty. `idx` already holds the correct indices of the two pixels. Which line makes the histogram too short?",
    "vi": "Kết quả phải đếm đủ {{ bins }} khoảng (bin), kể cả khoảng trống. `idx` đã chứa đúng chỉ số của hai điểm ảnh. Dòng nào làm biểu đồ tần suất bị thiếu khoảng?",
}
LINES = [
    "`{{ lines[0] }}`",
    "`{{ lines[1] }}`",
    "`{{ lines[2] }}`",
]
BAD = "bad"
WHY = {
    "en": "Set `minlength=bins` so the result has room for all bins, including the empty ones after the last index that occurs.",
    "vi": "Đặt `minlength=bins` để mảng có đủ chỗ cho mọi khoảng, kể cả những khoảng trống sau chỉ số lớn nhất xuất hiện.",
}
HINTS = [
    {"en": "What decides the length of the result when the last bins are empty? Work out that length and compare it with {{ bins }}.", "vi": "Khi các khoảng cuối trống, điều gì quyết định độ dài của kết quả? Tính độ dài đó rồi so với {{ bins }}."},
    {"en": "The largest index is only {{ low }}, so the pixels alone do not lead to {{ bins }} places. The code has to ask for them. How many does it ask for?", "vi": "Chỉ số lớn nhất chỉ là {{ low }}, nên riêng các điểm ảnh không tạo ra đủ {{ bins }} vị trí. Đoạn mã phải yêu cầu đủ chỗ. Nó đang yêu cầu bao nhiêu?"},
]

"""Find the line that drops empty bins at the end."""
KIND = "line"
SECONDS = 20
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    bins, bad = int(rng.integers(4, 9)), int(rng.integers(2))
    high = int(rng.integers(1, bins - 1))
    idx = rng.permutation([high, int(rng.integers(high + 1))]).tolist()
    right = [f"bins = {bins}", "counts = np.bincount(idx, minlength=bins)", "share = counts / counts.sum()"]
    slipped = ["bins = idx.max() + 1", "counts = np.bincount(idx)"]
    lines = [slipped[i] if i == bad else line for i, line in enumerate(right)]
    return {"bins": bins, "idx": idx, "high": high, "bad": bad, "lines": lines, "right": right, "fixed": right[bad]}


def check(p):
    import numpy as np

    expected = [0] * p["bins"]
    for i in p["idx"]:
        expected[i] += 1

    def correct(lines):
        scope = {"np": np, "idx": np.array(p["idx"])}
        exec("\n".join(lines), scope)
        return scope["counts"].tolist() == expected

    assert not correct(p["lines"])
    assert [i for i in range(3) if correct(p["lines"][:i] + [p["right"][i]] + p["lines"][i + 1:])] == [p["bad"]]


ASK = {
    "en": "`idx` holds the bin indices of two pixels, {{ idx[0] }} and {{ idx[1] }}. `counts` must have {{ bins }} entries, one for each bin, even the empty ones. Which line makes it too short?",
    "vi": "`idx` chứa chỉ số khoảng (bin) của hai điểm ảnh, {{ idx[0] }} và {{ idx[1] }}. `counts` phải có {{ bins }} phần tử, mỗi khoảng một phần tử, kể cả khoảng trống. Dòng nào làm `counts` thiếu phần tử?",
}
LINES = [
    "`{{ lines[0] }}`",
    "`{{ lines[1] }}`",
    "`{{ lines[2] }}`",
]
BAD = "bad"
WHY = {
    "en": "Use `{{ fixed }}`. The empty bins after the largest index leave no trace in `idx`, so the code has to say how many bins there are.",
    "vi": "Dòng đúng là `{{ fixed }}`. Các khoảng trống sau chỉ số lớn nhất không để lại dấu vết nào trong `idx`, nên đoạn mã phải nói rõ có bao nhiêu khoảng.",
}
HINTS = [
    {"en": "What decides the length of the result when the last bins are empty? Follow the lines with this `idx`.", "vi": "Khi các khoảng cuối trống, điều gì quyết định độ dài của kết quả? Đi theo từng dòng với `idx` này."},
    {"en": "The largest index is {{ high }}, so the pixels alone lead to only {{ high + 1 }} places. Something must ask for all {{ bins }}. Where does that go wrong?", "vi": "Chỉ số lớn nhất là {{ high }}, nên riêng các điểm ảnh chỉ tạo ra {{ high + 1 }} vị trí. Phải có chỗ yêu cầu đủ {{ bins }} vị trí. Việc đó hỏng ở đâu?"},
]

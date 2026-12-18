"""Find the line that mishandles values right at the threshold."""
KIND = "line"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.5"

SPLIT = ["low = pixels[pixels <= t]", "high = pixels[pixels > t]"]


def make(rng):
    t = int(rng.integers(10, 240))
    lines = SPLIT.copy()
    if rng.integers(2):
        lines[0] = "low = pixels[pixels < t]"
    else:
        lines[1] = "high = pixels[pixels >= t]"
    i = next(i for i, line in enumerate(lines) if line != SPLIT[i])
    return {"t": t, "pixels": [t - 1, t, t + 1], "lines": lines, "bad": i + 1, "fixed": SPLIT[i]}


def check(p):
    import numpy as np

    # First two pixels belong to class 0; only the final pixel is brighter than t.
    want = [p["pixels"][:2], p["pixels"][2:]]

    def split(lines):
        scope = {"pixels": np.array(p["pixels"]), "t": p["t"]}
        exec("\n".join(lines), scope)
        return [scope["low"].tolist(), scope["high"].tolist()]

    got = split(p["lines"])
    assert [i + 1 for i, (a, b) in enumerate(zip(got, want)) if a != b] == [p["bad"]]
    assert split(SPLIT) == want


ASK = {
    "en": "The pixels are {{ pixels | join(', ') }}. This code should split them into Otsu's two classes at threshold {{ t }}. Which line is wrong?",
    "vi": "Ba điểm ảnh có giá trị {{ pixels | join(', ') }}. Đoạn mã này cần chia chúng thành hai lớp của Otsu ở ngưỡng {{ t }}. Dòng nào sai?",
}
LINES = ["`t = {{ t }}`", "`{{ lines[0] }}`", "`{{ lines[1] }}`"]
BAD = "bad"
WHY = {
    "en": "Use `{{ fixed }}`. The pixel equal to the threshold belongs to class 0.",
    "vi": "Dòng đúng là `{{ fixed }}`. Điểm ảnh có giá trị đúng bằng ngưỡng thuộc lớp 0.",
}
HINTS = [
    {"en": "Class 0 takes the pixels with value at most $t$.", "vi": "Lớp 0 lấy các điểm ảnh có giá trị không lớn hơn $t$."},
    {"en": "So follow the pixel of value {{ t }}: it must land in exactly one class.", "vi": "Hãy theo dõi điểm ảnh có giá trị {{ t }}: nó phải rơi vào đúng một lớp."},
]

"""Find the bin-index multiplication that wraps an unsigned byte."""
KIND = "line"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    bins = int(rng.choice([2, 3, 4, 5, 6, 8, 10]))
    value = int(rng.integers(130, 250))
    lines = [f"pixels = np.array([{value}], dtype=np.uint8)", f"scaled = (pixels * {bins}).astype(int)",
             "idx = scaled // 256", f"counts = np.bincount(idx, minlength={bins})"]
    if rng.integers(2):  # the same in other lines, so that the slip does not always stand second
        lines = [f"bins = {bins}", lines[0], "idx = (pixels * bins).astype(int) // 256", "counts = np.bincount(idx, minlength=bins)"]
    bad = next(i for i, line in enumerate(lines) if ".astype" in line)
    return {"bins": bins, "v": value, "lines": lines, "bad": bad}


def check(p):
    import numpy as np

    expected, _ = np.histogram([p["v"]], np.linspace(0, 256, p["bins"] + 1))
    scope = {"np": np}
    exec("\n".join(p["lines"]), scope)
    assert not np.array_equal(scope["counts"], expected)
    for i in range(len(p["lines"])):
        lines = p["lines"].copy()
        for by in (str(p["bins"]), "bins"):
            lines[i] = lines[i].replace(f"(pixels * {by}).astype(int)", f"pixels.astype(int) * {by}")
        exec("\n".join(lines), scope)
        assert np.array_equal(scope["counts"], expected) == (i == p["bad"])


ASK = {
    "en": "Image pixels come as `uint8`. This code should count them with the bin index `v * {{ bins }} // 256`. Which line has the mistake?",
    "vi": "Điểm ảnh của ảnh vốn có kiểu `uint8`. Đoạn mã này phải đếm chúng theo chỉ số khoảng (bin) `v * {{ bins }} // 256`. Dòng nào sai?",
}
LINES = [
    "`{{ lines[0] }}`",
    "`{{ lines[1] }}`",
    "`{{ lines[2] }}`",
    "`{{ lines[3] }}`",
]
BAD = "bad"
WHY = {
    "en": "Convert the pixels to a wider integer type before multiplying. Converting the product comes too late: it has already overflowed.",
    "vi": "Đổi điểm ảnh sang kiểu số nguyên rộng hơn trước khi nhân. Nếu đổi kiểu sau khi nhân thì giá trị đã bị tràn.",
}
HINTS = [
    {"en": "A `uint8` holds at most 255. Follow the value {{ v }} through the lines: where does it become too large?", "vi": "Kiểu `uint8` chỉ chứa được tới 255. Theo dõi giá trị {{ v }} qua từng dòng: nó trở nên quá lớn ở đâu?"},
    {"en": "Inside a line, the brackets are worked out first. Which type does the number still have when it grows past 255?", "vi": "Trong một dòng, phần trong ngoặc được tính trước. Lúc con số vượt quá 255, nó vẫn đang ở kiểu nào?"},
]

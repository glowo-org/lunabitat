"""Diagnose a laser mask that accepts a bright white pixel."""
KIND = "line"
SECONDS = 25
SEED = "color-segmentation/find-the-bug"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


CODE = ["r, g, b = pixel", "bright = r > 0.7", "red = r - max(g, b) > 0.4", "keep = bright and red"]
BUGS = [
    (0, "b, g, r = pixel", CODE[0]),
    (2, "red = r - min(g, b) > 0.4", CODE[2]),
    (2, "red = r - (g + b) / 2 > 0.4", CODE[2]),
    (2, "red = r - b > 0.4", CODE[2]),
    (2, "red = r - g > 0.4", CODE[2]),
    (3, "keep = bright or red", CODE[3]),
]


def make(rng):
    case = int(rng.integers(len(BUGS)))
    bad, wrong, fix = BUGS[case]
    lines = CODE.copy()
    lines[bad] = wrong
    pixel = [0.1, 0.2, 0.9] if case == 0 else [0.9, 0.1, 0.6] if case == 4 else [0.9, 0.6, 0.1]
    return {"lines": lines, "bad": bad, "fix": fix, "pixel": pixel}


def check(p):
    def run(lines, pixel):
        scope = {"pixel": pixel}
        exec("\n".join(lines), scope)
        return scope["keep"]

    samples = [p["pixel"], (0.9, 0.1, 0.1), (0.6, 0.1, 0.1)]
    expected = [r > 0.7 and r - g > 0.4 and r - b > 0.4 for r, g, b in samples]
    assert expected == [False, True, False]
    assert run(p["lines"], samples[0])
    repairs = []
    for i, line in enumerate(CODE):
        fixed = p["lines"][:i] + [line] + p["lines"][i + 1:]
        if [run(fixed, pixel) for pixel in samples] == expected:
            repairs.append(i)
    assert repairs == [p["bad"]]


ASK = {
    "en": "This laser mask should keep bright red pixels. It wrongly keeps the normalized RGB pixel $({{ pixel | join(', ') }})$. Which line is wrong?",
    "vi": "Mask dò laser cần giữ điểm ảnh đỏ tươi. Nó giữ nhầm điểm ảnh RGB $({{ pixel | join(', ') }})$ với giá trị kênh từ 0 đến 1. Dòng nào sai?",
}
LINES = ["`{{ lines[%d] }}`" % i for i in range(4)]
BAD = "bad"
WHY = {
    "en": "Use `{{ fix }}`. {% if bad == 0 %}Read the input channels in RGB order.{% elif bad == 2 %}Red must beat the larger of green and blue by more than 0.4.{% else %}High $R$ alone admits this pixel, which fails the redness test.{% endif %}",
    "vi": "Dùng `{{ fix }}`. {% if bad == 0 %}Đọc các kênh đầu vào theo thứ tự RGB.{% elif bad == 2 %}Kênh đỏ phải vượt kênh lớn hơn trong hai kênh kia trên 0.4.{% else %}Chỉ xét $R$ cao thì điểm này lọt qua dù không đủ độ đỏ.{% endif %}",
}


HINTS = [
    {"en": "Which channel is red competing with?", "vi": "Kênh nào cạnh tranh mạnh nhất với kênh đỏ?"},
]

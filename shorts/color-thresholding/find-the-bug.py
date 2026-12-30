"""Diagnose a laser mask that accepts a bright white pixel."""
KIND = "line"
SECONDS = 25
SEED = "color-segmentation/find-the-bug"
COMPOSER = "GPT-6.2 Sol"


CODE = ["r, g, b = pixel", "bright = r > 0.7", "red = r - max(g, b) > 0.4", "keep = bright and red"]
BUGS = [
    (2, "red = r > 0.4"),
    (2, "red = r + max(g, b) > 0.4"),
    (2, "red = r + min(g, b) > 0.4"),
    (3, "keep = bright or red"),
    (3, "keep = bright"),
    (3, "keep = bright and (red or r > 0.95)"),
]


def make(rng):
    bad, wrong = BUGS[int(rng.integers(len(BUGS)))]
    lines = CODE.copy()
    lines[bad] = wrong
    return {"lines": lines, "bad": bad, "fix": CODE[bad]}


def check(p):
    def run(lines, pixel):
        scope = {"pixel": pixel}
        exec("\n".join(lines), scope)
        return scope["keep"]

    samples = [(1, 1, 1), (0.9, 0.1, 0.1), (0.6, 0.1, 0.1)]
    fixed = p["lines"].copy()
    fixed[p["bad"]] = p["fix"]
    assert run(p["lines"], samples[0])
    assert [run(fixed, pixel) for pixel in samples] == [False, True, False]


ASK = {
    "en": "This code should keep bright, saturated red pixels. It also keeps RGB $(1,1,1)$. Which line has the bug?",
    "vi": "Đoạn mã này cần giữ các điểm ảnh đỏ tươi, bão hoà. Nó giữ cả điểm ảnh RGB $(1,1,1)$. Dòng nào có lỗi?",
}
LINES = ["`{{ lines[%d] }}`" % i for i in range(4)]
BAD = "bad"
WHY = {
    "en": "Use `{{ fix }}`. {% if bad == 2 %}White has no red advantage over either other channel.{% else %}White passes the brightness test, so it must also pass the red test to get through.{% endif %}",
    "vi": "Dùng `{{ fix }}`. {% if bad == 2 %}Ở điểm ảnh trắng, kênh đỏ không cao hơn hai kênh kia.{% else %}Màu trắng qua được ngưỡng sáng, nên phải đòi nó đạt cả điều kiện về độ đỏ mới được giữ.{% endif %}",
}


HINTS = [
    {"en": "Where does the white pixel slip through?", "vi": "Điểm ảnh trắng lọt qua ở đâu?"},
]

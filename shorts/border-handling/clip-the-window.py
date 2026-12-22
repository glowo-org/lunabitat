"""Find the slip in the mean of a window cut by the end of a row."""
KIND = "line"
SECONDS = 30
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

RIGHT_LINES = ["start = max(0, x - {r})", "stop = min(W, x + {r} + 1)", "total = row[start:stop].sum()", "mean = total / (stop - start)"]
SLIPPED = {"start": (0, "start = x - {r}"), "stop": (1, "stop = x + {r} + 1"), "last": (1, "stop = min(W, x + {r})"), "whole": (3, "mean = total / {k}")}


def make(rng):
    r = int(rng.integers(1, 4))
    slip = str(rng.choice(list(SLIPPED)))
    bad, line = SLIPPED[slip]
    right = [t.format(r=r) for t in RIGHT_LINES]
    lines = right.copy()
    lines[bad] = line.format(r=r, k=2 * r + 1)
    return {"r": r, "k": 2 * r + 1, "slip": slip, "bad": bad, "lines": lines, "fixed": right[bad]}


def check(p):
    import numpy as np

    r = p["r"]
    row = np.array([3, 8, 1, 9, 4, 7, 2, 6, 5])

    def right(lines):
        for x in range(len(row)):
            scope = {"row": row, "W": len(row), "x": x}
            exec("\n".join(lines), scope)
            if abs(scope["mean"] - np.mean([v for i, v in enumerate(row) if abs(i - x) <= r])) > 1e-9:
                return False
        return True

    assert not right(p["lines"])
    repairs = [i for i, t in enumerate(RIGHT_LINES) if right(p["lines"][:i] + [t.format(r=r)] + p["lines"][i + 1:])]
    assert repairs == [p["bad"]]


ASK = {
    "en": "A box filter runs along `row`, which has `W` pixels. At `x` it should give the mean of the pixels at most {{ r }} away from `x`, only those inside the row. Which line has the mistake?",
    "vi": "Bộ lọc trung bình chạy dọc theo `row`, một hàng có `W` điểm ảnh. Tại `x`, nó phải cho trung bình các điểm ảnh cách `x` không quá {{ r }}, chỉ tính những điểm nằm trong hàng. Dòng nào sai?",
}
LINES = [
    "`{{ lines[0] }}`",
    "`{{ lines[1] }}`",
    "`{{ lines[2] }}`",
    "`{{ lines[3] }}`",
]
BAD = "bad"
WHY = {
    "en": "Use `{{ fixed }}`. {% if slip == 'start' %}Near the left end, `x - {{ r }}` is below 0, and a negative start counts from the other end of the row.{% elif slip == 'stop' %}Near the right end, `stop` passes `W`, so the mean divides by pixels that are not there.{% elif slip == 'last' %}A slice ends before `stop`, so the last pixel of the window was left out.{% else %}Near an end, part of the window is outside, so fewer than {{ k }} pixels are added up.{% endif %}",
    "vi": "Dòng đúng là `{{ fixed }}`. {% if slip == 'start' %}Gần đầu bên trái, `x - {{ r }}` nhỏ hơn 0, mà chỉ số âm thì đếm từ cuối hàng.{% elif slip == 'stop' %}Gần đầu bên phải, `stop` vượt quá `W`, nên trung bình chia cho cả những điểm ảnh không có thật.{% elif slip == 'last' %}Lát cắt dừng trước `stop`, nên điểm ảnh cuối của cửa sổ bị bỏ sót.{% else %}Gần hai đầu hàng, một phần cửa sổ nằm ngoài, nên số điểm ảnh được cộng ít hơn {{ k }}.{% endif %}",
}
HINTS = [
    {"en": "Try the first pixel of the row, one in the middle and the last one. Which pixels should count at each place? Do the lines take exactly those?", "vi": "Thử điểm ảnh đầu hàng, một điểm ở giữa và điểm cuối hàng. Ở mỗi chỗ, những điểm ảnh nào phải được tính? Các dòng có lấy đúng những điểm đó không?"},
    {"en": "Both bounds must stay inside the row, and `stop` is one past the last pixel to add. The sum is divided by how many pixels were added. Which line breaks one of these?", "vi": "Hai biên phải nằm trong hàng, và `stop` đứng ngay sau điểm ảnh cuối cùng cần cộng. Tổng được chia cho số điểm ảnh đã cộng. Dòng nào phạm một trong các điều này?"},
]

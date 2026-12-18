"""Spot the line that breaks IoU on two boolean masks."""
KIND = "line"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.5"
COUNT = 6

CORRECT = [
    "both = pred & truth",
    "either = pred | truth",
    "iou = both.sum() / either.sum() if either.any() else 1",
]
BUGS = [
    (0, "both = pred | truth"),
    (0, "both = pred ^ truth"),
    (1, "either = pred & truth"),
    (1, "either = pred ^ truth"),
    (2, "iou = both.sum() / either.sum() if either.any() else 0"),
    (2, "iou = 2 * both.sum() / (pred.sum() + truth.sum()) if either.any() else 1"),
]


def make(rng):
    index, line = BUGS[int(rng.integers(len(BUGS)))]
    lines = CORRECT.copy()
    lines[index] = line
    bad = next(i for i, (a, b) in enumerate(zip(lines, CORRECT)) if a != b)
    return {"lines": lines, "bad": bad, "fixed": CORRECT[bad]}


def check(p):
    from itertools import product

    import numpy as np

    def matches(lines):
        for a, b in product(range(4), repeat=2):
            pred = {i for i in range(2) if a & (1 << i)}
            truth = {i for i in range(2) if b & (1 << i)}
            want = len(pred & truth) / len(pred | truth) if pred or truth else 1
            scope = {"pred": np.isin(range(2), list(pred)), "truth": np.isin(range(2), list(truth))}
            exec("\n".join(lines), scope)
            if scope["iou"] != want:
                return False
        return True

    fixes = [i for i, line in enumerate(CORRECT)
             if matches(p["lines"][:i] + [line] + p["lines"][i + 1:])]
    assert fixes == [p["bad"]]


ASK = {
    "en": "`pred` and `truth` are Boolean masks of one class. A class missing from both should get IoU 1. Which line makes the IoU wrong?",
    "vi": "`pred` và `truth` là hai mask Boolean của cùng một lớp. Lớp vắng mặt ở cả hai mask phải có IoU bằng 1. Dòng nào làm IoU bị sai?",
}
LINES = ["`{{ lines[0] }}`", "`{{ lines[1] }}`", "`{{ lines[2] }}`"]
BAD = "bad"
WHY = {
    "en": "Use `{{ fixed }}`. {% if bad == 0 %}The intersection needs a pixel in both masks.{% elif bad == 1 %}The union includes a pixel in either mask, including in both.{% else %}IoU divides the overlap by the union and is 1 when the union is empty.{% endif %}",
    "vi": "Dòng đúng là `{{ fixed }}`. {% if bad == 0 %}Phần giao chỉ gồm các điểm ảnh có mặt trong cả hai mask.{% elif bad == 1 %}Phần hợp gồm các điểm ảnh có mặt trong ít nhất một mask.{% else %}IoU lấy phần giao chia cho phần hợp và bằng 1 khi phần hợp rỗng.{% endif %}",
}
HINTS = [
    {"en": "IoU divides the pixels that are in both masks by the pixels that are in at least one. Which line computes which part?", "vi": "IoU lấy số điểm ảnh có ở cả hai mask chia cho số điểm ảnh có ở ít nhất một mask. Dòng nào tính phần nào?"},
    {"en": "`&` means in both masks, `|` in at least one, `^` in exactly one. Then read the last line: what is divided by what, and what comes out for two empty masks?", "vi": "`&` nghĩa là có ở cả hai mask, `|` là ở ít nhất một, `^` là ở đúng một. Rồi đọc dòng cuối: lấy gì chia cho gì, và hai mask rỗng thì ra bao nhiêu?"},
]

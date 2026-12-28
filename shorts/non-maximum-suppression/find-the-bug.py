"""The line of code that breaks greedy NMS."""
KIND = "line"
SECONDS = 30
SEED = "nms/find-the-bug"
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

BUGS = {
    0: ("order = np.argsort(scores)  # best first", "np.argsort sorts upwards, so the worst box would be kept first.", "np.argsort xếp tăng dần, nên hộp tệ nhất lại được giữ trước."),
    3: ("    kept.append(rest[0])", "The best box left is the one to keep.", "Hộp tốt nhất còn lại mới là hộp được giữ."),
    4: ("    order = rest[iou(best, rest) > {t}]", "That keeps the overlapping boxes and drops the others.", "Cách đó giữ lại các hộp chồng nhau và bỏ các hộp khác."),
}


def code(t):
    return ["order = np.argsort(-scores)  # best first", "while order.size:", "    best, rest = order[0], order[1:]", "    kept.append(best)", f"    order = rest[iou(best, rest) <= {t}]"]


def make(rng):
    t, bad = float(rng.choice([0.3, 0.4, 0.5, 0.6, 0.7])), int(rng.choice(list(BUGS)))
    line, en, vi = BUGS[bad]
    lines = code(t)
    return {"t": t, "lines": [line.format(t=t) if k == bad else c for k, c in enumerate(lines)], "bad": bad, "fixed": lines[bad].strip(), "en": en, "vi": vi}


def check(p):
    import numpy as np

    # A and B overlap by 0.9, C stands alone; the scores are listed out of order
    table = np.array([[1, 0, 0.9], [0, 1, 0], [0.9, 0, 1]])

    def run(lines):
        body = [lines[0], "while order.size and len(kept) < 5:", "    best, rest = order[0], order[1:]", "    if not rest.size and 'rest[0]' in LINE: break", lines[3], lines[4]]
        scope = {"np": np, "scores": np.array([0.8, 0.5, 0.9]), "kept": [], "iou": lambda b, r: table[b, r], "LINE": lines[3]}
        exec("\n".join(body), scope)
        return [int(k) for k in scope["kept"]]

    assert run(code(p["t"])) == [2, 1] and run(p["lines"]) != [2, 1]


ASK = {"en": "A detector returned several boxes around each object; `scores` holds one score per box. This should drop the duplicates by greedy NMS and put the boxes it keeps in `kept`. Which line has the bug?", "vi": "Mô hình phát hiện vật trả về nhiều hộp quanh mỗi vật; `scores` giữ điểm của từng hộp. Đoạn này phải bỏ các hộp trùng bằng NMS tham lam, và đưa các hộp được giữ vào `kept`. Dòng nào có lỗi?"}
# no-break spaces keep the indentation on the page
LINES = ["`{{ lines[%d] | replace('    ', '\u00a0' * 4) }}`" % k for k in range(5)]
BAD = "bad"
WHY = {"en": "{{ en }} It should be `{{ fixed }}`.", "vi": "{{ vi }} Dòng đúng là `{{ fixed }}`."}
HINTS = [
    {"en": "Check the sort, the pick and the filter.", "vi": "Soát bước xếp thứ tự, bước chọn hộp và bước lọc."},
    {"en": "Run it on two boxes that nearly coincide, scores 0.9 and 0.8.", "vi": "Chạy thử với hai hộp gần trùng nhau, điểm 0.9 và 0.8."},
]

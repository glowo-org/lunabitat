"""Whether a line survives a median filter."""
KIND = "number"
SECONDS = 20
SEED = "rank-filter/thin-line"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

COUNT = 8


def make(rng):
    k = int(rng.choice([3, 5, 7, 9]))
    t = int(rng.integers(1, k))
    return {"k": k, "t": t, "answer": t if 2 * t > k else 0, "other": 0 if 2 * t > k else t}


def check(p):
    import numpy as np

    k, t = p["k"], p["t"]
    m = np.zeros((31, 31))
    m[:, 12:12 + t] = 1
    out = np.median(np.lib.stride_tricks.sliding_window_view(m, (k, k)), axis=(2, 3))[10]
    wide = int(out.sum())
    assert set(out) <= {0.0, 1.0} and wide == p["answer"] != p["other"]


ASK = {
    "en": "Far from its ends, a vertical white strip is {{ t }} pixel{{ 's' if t > 1 }} wide on black. How wide is the result, in pixels, after a ${{ k }} \\times {{ k }}$ median filter? Ignore image borders.",
    "vi": "Xa hai đầu, một dải trắng dọc rộng {{ t }} điểm ảnh trên nền đen. Dải trắng còn rộng bao nhiêu điểm ảnh sau khi dùng bộ lọc trung vị ${{ k }} \\times {{ k }}$? Bỏ qua biên ảnh.",
}
ANSWER = "answer"
SLIPS = [
    ("other", {"en": "A centred window at the strip edge sees enough white only if {{ t }} is more than half of {{ k }}.",
               "vi": "Cửa sổ đặt tâm ở rìa dải chỉ có đa số trắng nếu {{ t }} lớn hơn một nửa của {{ k }}."}),
]
WHY = {
    "en": "A window at either strip edge sees {{ t if t <= (k+1)//2 else (k+1)//2 }} white columns out of {{ k }}, while the next black column sees at most {{ k//2 }}. If the edge loses the majority, the whole strip is too narrow to survive.",
    "vi": "Cửa sổ ở mỗi rìa dải thấy {{ t if t <= (k+1)//2 else (k+1)//2 }} cột trắng trong {{ k }} cột. Cột đen sát rìa thấy tối đa {{ k//2 }} cột trắng. Nếu rìa thiếu đa số trắng thì cả dải quá hẹp để còn lại.",
}
HINTS = [
    {"en": "Centre a window on a white edge pixel.", "vi": "Đặt tâm cửa sổ ở một điểm trắng sát rìa."},
]

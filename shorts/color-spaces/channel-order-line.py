"""Find which channel was read from the wrong slot before weighting."""
KIND = "line"
SECONDS = 20
SEED = "luma/channel-order-line"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"
COUNT = 6


def make(rng):
    bgr = bool(rng.integers(2))
    indices = [2, 1, 0] if bgr else [0, 1, 2]
    bad = int(rng.integers(3))
    wrong = indices.copy()
    wrong[bad] = indices[(bad + 1) % 3]
    rgb = [100, 200, 0]
    pixel = [rgb[i] for i in indices]
    return {"order": "BGR" if bgr else "RGB", "indices": indices,
            "wrong": wrong, "bad": bad, "channel": "RGB"[bad],
            "slot": indices[bad], "pixel": pixel, "value": rgb[bad]}


def check(p):
    from fractions import Fraction

    pixel = p["pixel"]
    rgb = [pixel[p["order"].index(channel)] for channel in "RGB"]
    weights = [Fraction(w, 1000) for w in (299, 587, 114)]
    want = sum(w * v for w, v in zip(weights, rgb))
    actual = sum(w * pixel[i] for w, i in zip(weights, p["wrong"]))
    assert actual != want
    changed = [i for i, (a, b) in enumerate(zip(p["indices"], p["wrong"])) if a != b]
    assert changed == [p["bad"]] and pixel[p["slot"]] == p["value"]
    assert sum(w * pixel[i] for w, i in zip(weights, p["indices"])) == want


ASK = {
    "en": "Pixel `p` stores its three channels in {{ order }} order, starting at index 0. Which line reads the wrong channel for the grayscale sum?",
    "vi": "Điểm ảnh `p` lưu ba kênh theo thứ tự {{ order }}, chỉ số bắt đầu từ 0. Dòng nào lấy nhầm kênh khi tính mức xám?",
}
LINES = [
    "`r = p[{{ wrong[0] }}]`", "`g = p[{{ wrong[1] }}]`", "`b = p[{{ wrong[2] }}]`",
]
BAD = "bad"
WHY = {
    "en": "In {{ order }} order, channel {{ channel }} is at index {{ slot }}. For `p = {{ pixel }}` it must read {{ value }}.",
    "vi": "Theo thứ tự {{ order }}, kênh {{ channel }} nằm ở chỉ số {{ slot }}. Với `p = {{ pixel }}`, dòng đó phải lấy giá trị {{ value }}.",
}
HINTS = [
    {"en": "{{ order }}: which letter sits at 0, 1, 2?", "vi": "{{ order }}: chữ nào ở chỉ số 0, 1, 2?"},
]

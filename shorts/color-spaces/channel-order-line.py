"""Find which channel was read from the wrong slot before weighting."""
KIND = "line"
SECONDS = 20
SEED = "luma/channel-order-line"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"
COUNT = 12


def make(rng):
    order = "".join(rng.permutation(list("RGB")).tolist())
    indices = [order.index(c) for c in "RGB"]
    bad = int(rng.integers(3))
    wrong = indices.copy()
    wrong[bad] = (indices[bad] + int(rng.integers(1, 3))) % 3
    rgb = [100, 200, 0]
    pixel = [rgb["RGB".index(c)] for c in order]
    return {"order": order, "indices": indices,
            "wrong": wrong, "bad": bad, "channel": "RGB"[bad],
            "slot": indices[bad], "pixel": pixel, "value": rgb[bad]}


def check(p):
    from fractions import Fraction

    pixel = p["pixel"]
    rgb = [pixel[p["order"].index(channel)] for channel in "RGB"]
    weights = [Fraction(w, 1000) for w in (299, 587, 114)]
    want = sum(w * v for w, v in zip(weights, rgb))
    per_slot = [weights["RGB".index(c)] for c in p["order"]]
    assert per_slot.index(max(per_slot)) == p["indices"][1]
    assert per_slot.index(min(per_slot)) == p["indices"][2]
    actual = sum(w * pixel[i] for w, i in zip(weights, p["wrong"]))
    assert actual != want
    changed = [i for i, (a, b) in enumerate(zip(p["indices"], p["wrong"])) if a != b]
    assert changed == [p["bad"]] and pixel[p["slot"]] == p["value"]
    assert sum(w * pixel[i] for w, i in zip(weights, p["indices"])) == want


ASK = {
    "en": "Pixel `p` stores RGB values in an unknown order. Setting each slot alone to the same value (others zero) gives the highest BT.601 luma at slot {{ indices[1] }}, the lowest at {{ indices[2] }}. Which line reads the wrong channel?",
    "vi": "Chưa biết thứ tự kênh của điểm ảnh `p`. Khi đặt riêng từng kênh cùng một giá trị (hai kênh kia bằng 0), luma BT.601 cao nhất ở ô {{ indices[1] }}, thấp nhất ở ô {{ indices[2] }}. Dòng nào đọc nhầm kênh?",
}
LINES = [
    "`r = p[{{ wrong[0] }}]`", "`g = p[{{ wrong[1] }}]`", "`b = p[{{ wrong[2] }}]`",
]
BAD = "bad"
WHY = {
    "en": "The largest response identifies green and the smallest identifies blue. The order is {{ order }}, so {{ channel }} is at index {{ slot }}.",
    "vi": "Kênh xanh lá cho luma cao nhất, kênh xanh dương cho luma thấp nhất. Thứ tự là {{ order }}, nên kênh {{ channel }} ở chỉ số {{ slot }}.",
}
HINTS = [
    {"en": "Which BT.601 weight is largest?", "vi": "Kênh nào có trọng số BT.601 lớn nhất?"},
]

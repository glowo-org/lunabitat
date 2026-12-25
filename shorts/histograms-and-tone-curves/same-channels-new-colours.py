"""Keep each channel histogram while changing which channels go together."""
KIND = "choice"
SECONDS = 30
SEED = "histogram/same-channels-new-colours"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    a, b = [int(x) for x in rng.choice([0, 64, 128, 192], 2, replace=False)]
    c, d = [int(x) for x in rng.choice([0, 64, 128, 192], 2, replace=False)]
    base = [[a, c, 0], [b, d, 0]]
    candidates = [[[a, d, 0], [b, c, 0]], base[::-1], [[a, d, 0], [b, c, 64]]]
    per_channel = [sorted(column) for column in zip(*base)]
    good = [i for i, image in enumerate(candidates)
            if [sorted(column) for column in zip(*image)] == per_channel
            and all(pixel not in base for pixel in image)]
    assert len(good) == 1
    return {"base": base, "right": candidates[good[0]], "same": candidates[1], "changed": candidates[2]}


def check(p):
    import numpy as np

    def hist(image):
        return [np.bincount(channel // 64, minlength=4).tolist()
                for channel in np.array(image).T]

    key = [name for name in ("right", "same", "changed")
           if hist(p[name]) == hist(p["base"]) and not any(pixel in p["base"] for pixel in p[name])]
    assert key == ["right"]
    assert hist(p["same"]) == hist(p["base"])
    assert hist(p["changed"]) != hist(p["base"])


ASK = {
    "en": "Two RGB pixels are ({{ base[0] | join(', ') }}) and ({{ base[1] | join(', ') }}). Each channel uses four equal bins for 0 to 255. Which pair keeps all three histograms but contains neither original RGB pixel?",
    "vi": "Hai điểm ảnh RGB là ({{ base[0] | join(', ') }}) và ({{ base[1] | join(', ') }}). Mỗi kênh có bốn khoảng (bin) bằng nhau cho dải 0 đến 255. Cặp nào giữ nguyên cả ba biểu đồ tần suất mà không chứa điểm ảnh RGB ban đầu nào?",
}
RIGHT = "({{ right[0] | join(', ') }}), ({{ right[1] | join(', ') }})"
WRONG = [
    ("({{ same[0] | join(', ') }}), ({{ same[1] | join(', ') }})", {"en":"That swaps the positions of the two pixels but keeps both original RGB values.","vi":"Cách này đổi chỗ hai điểm ảnh nhưng giữ nguyên cả hai bộ giá trị RGB ban đầu."}),
    ("({{ changed[0] | join(', ') }}), ({{ changed[1] | join(', ') }})", {"en":"The red and green counts stay the same, but one blue value moves to a new bin.","vi":"Số đếm ở kênh đỏ và lục giữ nguyên, nhưng một giá trị kênh lam chuyển sang khoảng khác."}),
]
WHY = {
    "en": "Swapping green values alone keeps the counts of every channel. It changes which red and green values occur together.",
    "vi": "Chỉ đổi chỗ hai giá trị kênh lục thì số đếm ở từng kênh vẫn giữ nguyên. Các giá trị đỏ và lục được ghép lại theo cách khác.",
}
HINTS = [
    {"en": "Each histogram sees only one channel.", "vi": "Mỗi biểu đồ tần suất chỉ nhìn thấy một kênh."},
    {"en": "Forgotten: which values shared a pixel.", "vi": "Điều bị quên: giá trị nào chung một điểm ảnh."},
]

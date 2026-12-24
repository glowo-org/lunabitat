"""Use a broadcast row of box areas to find which unions meet a threshold."""
KIND = "multi"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"
ALSO = ["iou"]


def make(rng):
    from numpy import array

    area = int(rng.integers(4, 9))
    extra = (rng.permutation(4) + int(rng.integers(1, 4))).tolist()
    overlap = rng.integers(0, 3, 4).tolist()
    other = [x + i for x, i in zip(extra, overlap)]
    cutoff = sorted(extra)[2]
    unions = (area + array(other) - overlap).tolist()
    good = [i for i, u in enumerate(unions) if u < area + cutoff]
    bad = [i for i, u in enumerate(unions) if u >= area + cutoff]
    return {
        "a": area, "areas": other, "overlap": overlap, "unions": unions,
        "limit": area + cutoff, "good": good, "bad": bad,
        "rejected": [unions[i] for i in bad],
    }


def check(p):
    a = set(range(p["a"]))
    boxes = [set(range(i)) | set(range(p["a"], p["a"] + b - i)) for b, i in zip(p["areas"], p["overlap"])]
    sizes = [len(a | b) for b in boxes]
    assert sizes == p["unions"]
    assert p["good"] == [i for i, size in enumerate(sizes) if size < p["limit"]]
    assert p["bad"] == [i for i, size in enumerate(sizes) if size >= p["limit"]]


ASK = {
    "en": "One box has area {{ a }}. Four other boxes have areas `{{ areas }}` and overlap it by areas `{{ overlap }}`, in the same order. Which of the four gives a union area below {{ limit }}? Tick all.",
    "vi": "Một hộp có diện tích {{ a }}. Bốn hộp khác có diện tích `{{ areas }}` và chồng lên hộp đó với diện tích `{{ overlap }}` theo cùng thứ tự. Hộp nào trong bốn hộp cho diện tích hợp nhỏ hơn {{ limit }}? Chọn tất cả.",
}
RIGHT = [
    {"en": "Box {{ good[0] + 1 }}", "vi": "Hộp {{ good[0] + 1 }}"},
    {"en": "Box {{ good[1] + 1 }}", "vi": "Hộp {{ good[1] + 1 }}"},
]
WRONG = [
    (
        {"en": f"Box {{{{ bad[{i}] + 1 }}}}", "vi": f"Hộp {{{{ bad[{i}] + 1 }}}}"},
        {
            "en": "This union has area {{ rejected[%d] }}, which is at least {{ limit }}." % i,
            "vi": "Diện tích hợp của cặp này là {{ rejected[%d] }}, từ {{ limit }} trở lên." % i,
        },
    )
    for i in range(2)
]
WHY = {
    "en": "Add {{ a }} to all four box areas and subtract their overlaps. The union areas are {{ unions | join(', ') }}, in order.",
    "vi": "Cộng {{ a }} vào cả bốn diện tích hộp rồi trừ phần chồng lấn tương ứng. Diện tích hợp lần lượt là {{ unions | join(', ') }}.",
}
HINTS = [
    {"en": "Two areas added: what is counted twice?", "vi": "Cộng hai diện tích thì phần nào bị đếm hai lần?"},
]

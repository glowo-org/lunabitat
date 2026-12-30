"""Use grayscale outputs to distinguish a swapped-channel implementation."""
KIND = "choice"
SECONDS = 20
SEED = "luma/channel-order-line"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    intensity = int(rng.choice([100, 150, 200, 220, 240, 250]))
    order = rng.permutation([0, 1, 2]).tolist()
    # Each implementation weights the same stored triples with a different channel order.
    candidates = [[299, 587, 114], [114, 587, 299], [587, 299, 114]]
    used = int(rng.integers(3))
    gray = [(intensity * candidates[used][c] + 500) // 1000 for c in order]
    right = next(i for i, w in enumerate(candidates)
                 if [(intensity * w[c] + 500) // 1000 for c in order] == gray)
    return {"order": order, "gray": gray, "level": intensity, "right": right,
            "others": [i for i in range(len(candidates)) if i != right]}


OPTIONS = ["RGB", "BGR", "GRB"]
SLIPS = [
    {"en": "RGB weighting would make the middle channel brightest and the last channel darkest.",
     "vi": "Nếu đọc theo RGB, kênh giữa cho mức xám cao nhất và kênh cuối cho mức thấp nhất."},
    {"en": "BGR weighting would make the middle channel brightest and the first channel darkest.",
     "vi": "Nếu đọc theo BGR, kênh giữa cho mức xám cao nhất và kênh đầu cho mức thấp nhất."},
    {"en": "GRB weighting would make the first channel brightest and the last channel darkest.",
     "vi": "Nếu đọc theo GRB, kênh đầu cho mức xám cao nhất và kênh cuối cho mức thấp nhất."},
]


def check(p):
    import numpy as np

    stored = np.eye(3, dtype=int)[p["order"]] * p["level"]
    good = []
    for i, order in enumerate(OPTIONS):
        rgb = stored[:, [order.index(c) for c in "RGB"]]
        if np.array_equal((rgb @ [299, 587, 114] + 500) // 1000, p["gray"]):
            good.append(i)
    assert good == [p["right"]]


ASK = {
    "en": "Only one stored channel is set to {{ level }} at a time. Setting slots {{ order | join(', ') }} (from 0) gives BT.601 gray values {{ gray | join(', ') }}, respectively. Which channel order was used?",
    "vi": "Mỗi lần chỉ đặt một kênh thành {{ level }}, hai kênh kia bằng 0. Với các vị trí {{ order | join(', ') }} (đánh số từ 0), BT.601 cho mức xám lần lượt là {{ gray | join(', ') }}. Thứ tự kênh là gì?",
}
RIGHT = "{{ ['RGB', 'BGR', 'GRB'][right] }}"
WRONG = [
    ("{{ ['RGB', 'BGR', 'GRB'][others[%d]] }}" % i,
     {lang: "{%% if others[%d] == 0 %%}%s{%% elif others[%d] == 1 %%}%s{%% else %%}%s{%% endif %%}"
      % (i, SLIPS[0][lang], i, SLIPS[1][lang], SLIPS[2][lang]) for lang in ("en", "vi")})
    for i in range(2)
]
WHY = {
    "en": "The slot that gives the largest gray value was read as green. The smallest was read as blue, leaving red in the other slot.",
    "vi": "Ô cho mức xám cao nhất được đọc là xanh lá. Ô cho mức thấp nhất được đọc là xanh dương, còn lại là đỏ.",
}


HINTS = [
    {"en": "How do the BT.601 weights rank?", "vi": "Trọng số BT.601 của các kênh lớn nhỏ ra sao?"},
]

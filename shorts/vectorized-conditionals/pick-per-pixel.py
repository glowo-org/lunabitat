"""Read a where selection one pixel at a time."""
KIND = "choice"
SECONDS = 20
SEED = "vector-branches/pick-per-pixel"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    pixels = rng.permutation(8).tolist()
    a, b = pixels[:4], pixels[4:]
    take_a = rng.choice(4, size=2, replace=False).tolist()
    mask = [i in take_a for i in range(4)]
    return {"a": a, "b": b, "mask": mask,
            "answer": [x if take else y for x, y, take in zip(a, b, mask)],
            "reversed": [y if take else x for x, y, take in zip(a, b, mask)],
            "positions": [i + 1 for i in sorted(take_a)]}


def check(p):
    import numpy as np

    result = np.where(p["mask"], p["a"], p["b"]).tolist()
    assert result == p["answer"] and result not in (p["reversed"], p["a"])


ASK = {
    "en": "For four pixels, `mask = {{ mask }}`, `a = {{ a }}`, and `b = {{ b }}`. What does `np.where(mask, a, b)` return?",
    "vi": "Với bốn điểm ảnh, `mask = {{ mask }}`, `a = {{ a }}` và `b = {{ b }}`. `np.where(mask, a, b)` trả về gì?",
}
RIGHT = "`{{ answer }}`"
WRONG = [
    ("`{{ reversed }}`", {"en": "`True` picks from `a`, the first value argument.",
                            "vi": "`True` chọn từ `a`, đối số giá trị đứng trước."}),
    ("`{{ a }}`", {"en": "Some entries of the mask are true, but only those positions take values from `a`.",
                    "vi": "Mask có vài ô `True`, nhưng chỉ những vị trí đó mới lấy từ `a`."}),
]
WHY = {
    "en": "The true entries are at positions {{ positions[0] }} and {{ positions[1] }}, counting from 1. Take those from `a` and the others from `b` to get `{{ answer }}`.",
    "vi": "Đếm từ 1, mask có `True` ở vị trí {{ positions[0] }} và {{ positions[1] }}. Lấy hai vị trí đó từ `a` và các vị trí còn lại từ `b`, được `{{ answer }}`.",
}
HINTS = [
    {"en": "`True` takes from which array?", "vi": "`True` thì lấy từ mảng nào?"},
]

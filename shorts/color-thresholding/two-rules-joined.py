"""How many pixels are left when two colour masks are joined with and, or with or."""
KIND = "number"
SECONDS = 20
SEED = "color-segmentation/two-rules-joined"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    dot = int(rng.choice([20, 30, 40, 50, 60, 80]))
    white, dull = [int(v) * 100 for v in rng.choice(range(1, 9), 2, replace=False)]
    either, both = dot + white + dull, bool(rng.integers(2))
    return {"dot": dot, "white": white, "dull": dull, "both": both, "op": "&" if both else "|",
            "answer": dot if both else either, "other": either if both else dot, "twice": either + dot}


def check(p):
    import numpy as np

    bright = np.repeat([True, True, False, False], [p["dot"], p["white"], p["dull"], 1000])
    red = np.repeat([True, False, True, False], [p["dot"], p["white"], p["dull"], 1000])
    assert np.count_nonzero(eval(f"bright {p['op']} red")) == p["answer"]
    assert p["twice"] == bright.sum() + red.sum()


ASK = {
    "en": "The mask `bright` holds a red dot ({{ dot }} pixels) and some white highlights ({{ white }} pixels). The mask `red` holds the same dot and some dark red patches ({{ dull }} pixels). How many pixels are in `bright {{ op }} red`?",
    "vi": "Mask `bright` gồm một chấm đỏ ({{ dot }} điểm ảnh) và vài đốm sáng trắng ({{ white }} điểm ảnh). Mask `red` gồm chính chấm đỏ đó và vài mảng đỏ sẫm ({{ dull }} điểm ảnh). `bright {{ op }} red` có bao nhiêu điểm ảnh?",
}
ANSWER = "answer"
SLIPS = [
    ("other", {"en": "{% if both %}That is `|`, which keeps what is in either mask. `&` asks for both.{% else %}That is `&`, which asks for both. `|` keeps what is in either mask.{% endif %}",
               "vi": "{% if both %}Đó là `|`, giữ những gì có trong ít nhất một mask. `&` đòi có trong cả hai.{% else %}Đó là `&`, đòi có trong cả hai. `|` giữ những gì có trong ít nhất một mask.{% endif %}"}),
    ("twice", {"en": "{% if both %}That adds up the two masks. `&` keeps only what they share.{% else %}That counts the dot twice. It is in both masks, but its pixels are the same.{% endif %}",
               "vi": "{% if both %}Đó là tổng số điểm ảnh của hai mask. `&` chỉ giữ phần chung.{% else %}Bạn đã đếm chấm đỏ hai lần. Nó có trong cả hai mask, nhưng vẫn là những điểm ảnh ấy.{% endif %}"}),
]
WHY = {
    "en": "{% if both %}Highlights are not red and the patches are not bright, so only the dot is in both masks. That is why the rule for the dot asks for both.{% else %}${{ dot }} + {{ white }} + {{ dull }} = {{ answer }}$: the dot once, and everything that each mask let in by mistake.{% endif %}",
    "vi": "{% if both %}Đốm trắng thì không đỏ, mảng đỏ sẫm thì không sáng, nên chỉ chấm đỏ có trong cả hai mask. Vì vậy quy tắc tìm chấm đỏ đòi cả hai điều kiện.{% else %}${{ dot }} + {{ white }} + {{ dull }} = {{ answer }}$: chấm đỏ tính một lần, cộng với mọi thứ mà từng mask để lọt vào.{% endif %}",
}
HINTS = [
    {"en": "Which pixels are in both masks?", "vi": "Những điểm ảnh nào có trong cả hai mask?"},
]

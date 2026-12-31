"""Count the scalars in the temporary array for RGB differences."""
KIND = "number"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    n, k = rng.choice([2, 3, 4, 5], 2, replace=False).tolist()
    one_channel = bool(rng.integers(2))
    take = "0" if one_channel else ":"
    expr = f"x[:, None, {take}] - c[None, :, {take}]"
    answer = n * k if one_channel else n * k * 3
    return {"n": n, "k": k, "one_channel": one_channel, "expr": expr, "answer": answer,
            "other": n * k * 3 if one_channel else n * k}


def check(p):
    import numpy as np

    scope = {"x": np.zeros((p["n"], 3)), "c": np.zeros((p["k"], 3))}
    values = eval(p["expr"], scope)
    shape = [p["n"], p["k"]]
    if not p["one_channel"]:
        shape.append(3)
    assert list(values.shape) == shape and values.size == p["answer"]
    other = "x[:, None, :] - c[None, :, :]" if p["one_channel"] else "x[:, None, 0] - c[None, :, 0]"
    assert eval(other, scope).size == p["other"] != values.size


ASK = {
    "en": "RGB pixels `x` have shape `({{ n }}, 3)` and RGB centres `c` have shape `({{ k }}, 3)`. How many numbers are in the temporary array from `{{ expr }}`?",
    "vi": "Mảng điểm ảnh RGB `x` có kích thước `({{ n }}, 3)`, còn mảng tâm màu `c` có kích thước `({{ k }}, 3)`. Mảng tạm từ `{{ expr }}` có bao nhiêu phần tử?",
}
ANSWER = "answer"
SLIPS = [
    ("other", {"en": "{% if one_channel %}The index 0 keeps a single scalar per pair.{% else %}This counts pairs only. Each pair contributes three channels.{% endif %}",
               "vi": "{% if one_channel %}Chỉ số 0 lấy một giá trị cho mỗi cặp.{% else %}Đó mới là số cặp. Mỗi cặp góp ba kênh màu.{% endif %}"}),
]
WHY = {
    "en": "The two length-one axes expand to give every pixel–centre pair. Each pair gives {{ 'one channel' if one_channel else 'three channels' }}, so the temporary holds {{ answer }} numbers.",
    "vi": "Hai trục dài 1 được mở rộng để có đủ các cặp điểm ảnh và tâm màu. Mỗi cặp cho {{ 'một kênh' if one_channel else 'ba kênh' }}, nên mảng tạm chứa {{ answer }} số.",
}
HINTS = [
    {"en": "The axes added and dropped by indexing.", "vi": "Các trục được thêm và bỏ khi lấy chỉ số."},
]

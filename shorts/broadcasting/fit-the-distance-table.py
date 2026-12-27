"""Choose what to change when the RGB differences do not fit in memory."""
KIND = "choice"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    n = int(rng.choice([10, 20, 25, 50]))
    k = int(rng.choice([100, 200, 250, 400]))
    table = n * k * 8 // 1000
    budget = 2 * table
    approaches = {"expand": table, "swap": 3 * table, "float32": 3 * table // 2}
    right, = [name for name, size in approaches.items() if size <= budget and name != "float32"]
    return {"n": n, "k": k, "table": table, "budget": budget, "tensor": 3 * table, "right": right}


def check(p):
    import numpy as np

    pixels = np.array([[1, 3, 5], [2, 4, 6]], dtype=np.float64)
    centres = np.array([[2, 1, 0], [3, 4, 5]], dtype=np.float64)
    direct = ((pixels[:, None] - centres) ** 2).sum(axis=2)
    expanded = (pixels ** 2).sum(1)[:, None] + (centres ** 2).sum(1) - 2 * (pixels @ centres.T)
    assert np.array_equal(expanded, direct)

    pairs = p["n"] * 1000 * p["k"]
    budget = p["budget"] * 1_000_000
    # N × K numbers of 8 bytes fit once the RGB axis is gone.
    assert p["right"] == "expand" and pairs * expanded.itemsize <= budget
    # N × K × 3 numbers of 8 bytes exceed the limit in either axis order.
    assert pairs * 3 * direct.itemsize > budget
    # Four bytes per number would fit, but the required eight-byte type rules it out.
    assert pairs * 3 * np.dtype(np.float32).itemsize <= budget
    assert np.dtype(np.float32) != direct.dtype


ASK = {
    "en": "Compare {{ n }},000 RGB pixels with {{ k }} centres in float64. The squared-distance table fits. The array of RGB differences exceeds the {{ budget }} MB limit. What should you change first?",
    "vi": "So {{ n }} nghìn điểm ảnh RGB với {{ k }} tâm bằng float64. Bảng khoảng cách bình phương vừa bộ nhớ, còn mảng hiệu theo ba kênh vượt giới hạn {{ budget }} MB. Nên đổi gì trước?",
}
RIGHT = {
    "en": "{% if right == 'expand' %}Expand the square to avoid the RGB array.{% endif %}",
    "vi": "{% if right == 'expand' %}Khai triển bình phương để khỏi tạo mảng hiệu RGB.{% endif %}",
}
WRONG = [
    ({"en": "Swap the pixel and centre axes.", "vi": "Đổi chỗ trục điểm ảnh và trục tâm."},
     {"en": "Swapping axes leaves the same three differences per pair.",
      "vi": "Đổi trục xong, mỗi cặp vẫn có ba hiệu."}),
    ({"en": "Compute the RGB differences in float32.", "vi": "Tính các hiệu RGB bằng float32."},
     {"en": "Four bytes per number would save space, but these differences must be float64.",
      "vi": "Bốn byte mỗi số sẽ bớt tốn chỗ, nhưng các hiệu phải tính bằng float64."}),
]
WHY = {
    "en": "Each pair uses three numbers before the sum ({{ tensor }} MB), then one ({{ table }} MB). Expanding the square lets you form the pair terms without the RGB axis.",
    "vi": "Mỗi cặp dùng ba số trước khi cộng ({{ tensor }} MB), sau đó còn một số ({{ table }} MB). Khai triển bình phương giúp tính các số hạng theo từng cặp mà không cần trục RGB.",
}
HINTS = [
    {"en": "Which axis does the table no longer have?", "vi": "Mảng hiệu có trục nào mà bảng khoảng cách không có?"},
    {"en": "A matrix product of pixels and centres: what shape?", "vi": "Nhân ma trận điểm ảnh với ma trận tâm thì ra kích thước nào?"},
]

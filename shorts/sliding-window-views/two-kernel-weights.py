"""Add the centre and one off-centre slice contribution."""
KIND = "number"
SECONDS = 20
SEED = "shifted-slices/two-kernel-weights"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"
ALSO = ["convolution-2d"]


def make(rng):
    row = rng.choice(range(1, 8), 3, replace=False).tolist()
    dx = int(rng.choice([-1, 1]))
    a, b = rng.choice([2, 3, 4], 2, replace=False).tolist()
    read = 1 + dx
    centre = a * row[1]
    return {"row": row, "dx": dx, "a": a, "b": b, "read": read, "centre": centre,
            "side_en": "left" if dx < 0 else "right", "side_vi": "bên trái" if dx < 0 else "bên phải",
            "answer": centre + b * row[read], "flipped": centre + b * row[1 - dx]}


def check(p):
    import numpy as np

    row = np.array(p["row"])
    kernel = np.zeros(3, dtype=int)
    kernel[1], kernel[p["read"]] = p["a"], p["b"]
    forward = np.correlate(row, kernel, mode="same")[1]
    assert forward == p["answer"]
    assert np.correlate(row, kernel[::-1], mode="same")[1] == p["flipped"]
    assert len({p["answer"], p["centre"], p["flipped"]}) == 3


ASK = {
    "en": "An image row is `{{ row }}`. The kernel's centre weighs {{ a }} and its immediate {{ side_en }} neighbour weighs {{ b }}. All other weights are zero. Without flipping the kernel, what output replaces the middle pixel?",
    "vi": "Một hàng ảnh là `{{ row }}`. Tâm của kernel có trọng số {{ a }}, ô ngay {{ side_vi }} có trọng số {{ b }}. Các trọng số khác bằng 0. Giữ nguyên chiều của kernel, kết quả ở điểm ảnh giữa là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("flipped", {"en": "That uses the neighbour on the other side, as if the kernel were flipped.", "vi": "Cách này lấy điểm ảnh ở phía kia, như thể đã lật kernel."}),
    ("centre", {"en": "That is the contribution from the centre alone. The neighbour has a nonzero weight too.", "vi": "Đó mới là phần đóng góp của ô giữa. Ô bên cạnh cũng có trọng số khác 0."}),
]
WHY = {
    "en": "The centre uses {{ row[1] }} and the {{ side_en }} neighbour uses {{ row[read] }}. The two slice contributions add to {{ a }} × {{ row[1] }} + {{ b }} × {{ row[read] }} = {{ answer }}.",
    "vi": "Ô giữa lấy {{ row[1] }}, ô {{ side_vi }} lấy {{ row[read] }}. Cộng đóng góp từ hai lát cắt được {{ a }} × {{ row[1] }} + {{ b }} × {{ row[read] }} = {{ answer }}.",
}
HINTS = [
    {"en": "Which pixel sits under each weight?", "vi": "Mỗi trọng số nằm trên điểm ảnh nào?"},
]

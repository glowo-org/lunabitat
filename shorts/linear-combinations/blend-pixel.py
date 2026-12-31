'Pick a weighted combination that cancels a shared brightness offset.'
KIND = 'number'
SECONDS = 20
SEED = 'linear-combination/blend-pixel'
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"
COUNT = 12


def make(rng):
    a, b = rng.choice([-1, 0.5, 1, 2], 2, replace=False).tolist()
    delta = int(rng.choice([2, 4, 6, 8]))
    return {"a": a, "b": b, "delta": delta, "answer": (a + b) * delta,
            "first_only": a * delta, "second_only": b * delta}


def check(p):
    from fractions import Fraction

    a, b = Fraction(p["a"]), Fraction(p["b"])
    A, B, d = 20, 40, p["delta"]
    blended = a * (A + d) + b * (B + d)
    assert blended - (a * A + b * B) == p["answer"]


ASK = {
    'en': 'An image blend is $({{ a | num }})A + ({{ b | num }})B$. At one pixel, add {{ delta }} to both source images. How much does the blend change at that pixel? Give the new value minus the old value, before clipping.',
    'vi': 'Trộn hai ảnh theo $({{ a | num }})A + ({{ b | num }})B$. Tại một điểm ảnh, cộng {{ delta }} vào cả hai ảnh đầu vào. Kết quả tại điểm đó thay đổi bao nhiêu? Lấy giá trị mới trừ giá trị cũ, trước khi cắt ngưỡng.',
}
ANSWER = "answer"
SLIPS = [
    ('first_only', {'en': 'That includes only the change from A.', 'vi': 'Bạn mới tính phần thay đổi do A.'}),
    ('second_only', {'en': 'That includes only the change from B.', 'vi': 'Bạn mới tính phần thay đổi do B.'}),
]
WHY = {
    'en': 'Each source adds its own weight times {{ delta }}. The net change is {{ answer | num }}.',
    'vi': 'Mỗi ảnh góp thêm {{ delta }} nhân với hệ số của nó. Tổng mức thay đổi là {{ answer | num }}.',
}

HINTS = [
    {'en': 'How much does each term change?', 'vi': 'Mỗi hạng tử thay đổi bao nhiêu?'},
]

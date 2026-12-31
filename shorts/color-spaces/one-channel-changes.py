'Choose the equal-size edit that creates the weakest luma contrast.'
KIND = 'number'
SECONDS = 15
SEED = 'luma/one-channel-changes'
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"
COUNT = 12


def make(rng):
    channel = int(rng.integers(3))
    step = int(rng.choice([10, 20, 30, 40]))
    weights = [299, 587, 114]
    differences = [(step * w + 500) // 1000 for w in weights]
    return {"channel": "RGB"[channel], "step": step, "weight": weights[channel] / 1000,
            "answer": differences[channel], "mean": 0,
            "swapped": differences[(channel + 1) % 3]}


def check(p):
    import numpy as np

    original = np.full(3, 100)
    updated = original.copy()
    updated["RGB".index(p["channel"])] += p["step"]
    luma = lambda rgb: int(np.floor(rgb @ [0.299, 0.587, 0.114] + 0.5))
    assert luma(updated) - luma(original) == p["answer"]


ASK = {
    'en': 'A pixel starts with RGB $(100,100,100)$. Increase only {{ channel }} by {{ step }}. By how much does its BT.601 gray value rise? Round the gray values to the nearest integer.',
    'vi': 'Điểm ảnh ban đầu có RGB $(100,100,100)$. Chỉ tăng kênh {{ channel }} thêm {{ step }}. Mức xám BT.601 tăng bao nhiêu? Làm tròn mức xám đến số nguyên gần nhất.',
}
ANSWER = "answer"
SLIPS = [
    ('mean', {'en': 'That omits the changed channel’s contribution.', 'vi': 'Cách đó bỏ qua phần đóng góp của kênh vừa đổi.'}),
    ('swapped', {'en': 'That uses another channel’s weight.', 'vi': 'Cách đó dùng trọng số của kênh khác.'}),
]
WHY = {
    'en': 'Only {{ channel }} changes. Its luma weight is {{ weight }}, so the increase after rounding is {{ answer }}.',
    'vi': 'Chỉ kênh {{ channel }} thay đổi. Trọng số luma của kênh đó là {{ weight }}, nên sau khi làm tròn, mức xám tăng {{ answer }}.',
}

HINTS = [
    {'en': 'Only one term in the weighted sum changes.', 'vi': 'Chỉ một hạng tử trong tổng có trọng số thay đổi.'},
]

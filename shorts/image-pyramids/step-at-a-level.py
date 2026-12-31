'Choose the finest pyramid grid that fits a displacement search.'
KIND = 'number'
SECONDS = 25
SEED = 'image-pyramid/step-at-a-level'
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"
COUNT = 12


def make(rng):
    level = int(rng.integers(1, 4))
    spacing = 2**level
    start = int(rng.integers(0, 5))
    end = start + int(rng.integers(1, 4))
    return {"level": level, "start": start, "end": end, "step": end - start,
            "spacing": spacing, "answer": (end - start) * spacing}


def check(p):
    chain = list(range((p["end"] + 1) * p["spacing"]))
    for _ in range(p["level"]):
        chain = chain[::2]
    assert chain[p["end"]] - chain[p["start"]] == p["answer"]


ASK = {
    'en': 'At level {{ level }} of a Gaussian pyramid, a feature moves from column {{ start }} to {{ end }}. How many original-image columns does that move cover?',
    'vi': 'Ở mức {{ level }} của kim tự tháp Gauss, một đặc trưng đi từ cột {{ start }} đến cột {{ end }}. Nó dịch bao nhiêu cột trên ảnh gốc?',
}
ANSWER = "answer"
SLIPS = [
    ('step', {'en': 'That distance is in the smaller image.', 'vi': 'Đó là độ dời trên ảnh nhỏ.'}),
]
WHY = {
    'en': 'A step of one column at level {{ level }} spans {{ spacing }} original columns. The move spans {{ step }} such steps, or {{ answer }} original columns.',
    'vi': 'Một bước sang cột kế bên ở mức {{ level }} ứng với {{ spacing }} cột gốc. Độ dời {{ step }} bước ứng với {{ answer }} cột gốc.',
}

HINTS = [
    {'en': 'How far apart are sampling centres?', 'vi': 'Hai tâm lấy mẫu liền nhau cách bao xa?'},
]

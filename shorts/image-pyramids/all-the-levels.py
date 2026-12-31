'Find the first Gaussian level within a finite pixel budget.'
KIND = 'number'
SECONDS = 25
SEED = 'image-pyramid/all-the-levels'
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"
COUNT = 12


def make(rng):
    height, width = rng.integers(5, 16, size=2).tolist()
    cap = int(rng.choice([6, 9, 12, 16, 20, 25, 30]))
    h, w = height, width
    levels = [h * w]
    while levels[-1] > cap:
        h, w = (h + 1) // 2, (w + 1) // 2
        levels.append(h * w)
    return {"height": height, "width": width, "cap": cap, "answer": len(levels) - 1,
            "levels": levels, "late": len(levels)}


def check(p):
    candidates = [len(range(0, p["height"], 2**level)) * len(range(0, p["width"], 2**level))
                  for level in range(5)]
    assert next(i for i, size in enumerate(candidates) if size <= p["cap"]) == p["answer"]


ASK = {
    'en': 'Level 0 of a Gaussian pyramid is {{ height }} × {{ width }}. Sampling starts at the top-left pixel. What is the first level with at most {{ cap }} pixels?',
    'vi': 'Mức 0 của kim tự tháp Gauss có kích thước {{ height }} × {{ width }}. Lưới lấy mẫu bắt đầu từ điểm ảnh góc trên trái. Mức đầu tiên có tối đa {{ cap }} điểm ảnh là mức nào?',
}
ANSWER = "answer"
SLIPS = [
    ('late', {'en': 'That goes one level too far.', 'vi': 'Bạn giảm thêm một mức nữa.'}),
]
WHY = {
    'en': 'Each axis rounds up when halved. From level 0 the pixel counts are {{ levels | join(", ") }}, first reaching the limit at level {{ answer }}.',
    'vi': 'Khi giảm nửa, làm tròn lên trên từng chiều. Từ mức 0, số điểm ảnh lần lượt là {{ levels | join(", ") }}. Mức {{ answer }} là mức đầu tiên đạt giới hạn.',
}

HINTS = [
    {'en': 'What happens to each odd dimension?', 'vi': 'Mỗi chiều có kích thước lẻ giảm thế nào?'},
]

'Distinguish equal-width ranges from fixed rounded integer widths.'
KIND = 'number'
SECONDS = 25
SEED = 'histogram/uneven-first-bin'
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"
COUNT = 10


def make(rng):
    bins = int(rng.choice([3, 5, 6, 7, 9]))
    index = int(rng.integers(0, min(bins, 3)))
    start = -(-(256 * index) // bins)
    end = -(-(256 * (index + 1)) // bins)
    return {"bins": bins, "index": index, "start": start, "end": end, "last": end - 1,
            "answer": end - start, "extra": end - start + 1}


def check(p):
    values = [v for v in range(256) if v * p["bins"] // 256 == p["index"]]
    assert values == list(range(p["start"], p["end"]))
    assert len(values) == p["answer"]


ASK = {
    'en': 'A row contains every 8-bit gray value once. Its histogram uses {{ bins }} equal-width bins from 0 through 255. What is the count in bin {{ index }} (zero-based)?',
    'vi': 'Một hàng chứa đủ 256 mức xám, mỗi mức một lần. Chia dải mức xám thành {{ bins }} khoảng bằng nhau, đánh số từ 0. Khoảng {{ index }} có bao nhiêu điểm ảnh?',
}
ANSWER = "answer"
SLIPS = [
    ('extra', {'en': 'That counts the first integer of the next bin.', 'vi': 'Bạn đã tính cả số nguyên đầu tiên của khoảng kế bên.'}),
]
WHY = {
    'en': 'Bin {{ index }} gets gray levels {{ start }} through {{ last }}, giving {{ answer }} pixels. Compute the two boundaries before rounding.',
    'vi': 'Khoảng {{ index }} nhận các mức từ {{ start }} đến {{ last }}, tổng cộng {{ answer }} điểm ảnh. Tính hai ranh giới trước khi làm tròn.',
}

HINTS = [
    {'en': 'What are the unrounded bin edges?', 'vi': 'Hai ranh giới trước khi làm tròn là bao nhiêu?'},
]

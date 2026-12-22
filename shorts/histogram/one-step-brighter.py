"""Move only the pixels at the last value of a bin into the next bin."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    target = int(rng.integers(1, 4))
    edge = 64 * target
    n = int(rng.integers(1, 4))
    pixels = [edge - 2, edge + 1] + [edge - 1] * n
    pixels = rng.permutation(pixels).tolist()
    return {"pixels": pixels, "target": target, "answer": 1 + n}


def check(p):
    import numpy as np

    pixels = np.array(p["pixels"], dtype=int) + 1
    counts, _ = np.histogram(pixels, [0, 64, 128, 192, 256])
    assert counts[p["target"]] == p["answer"]


ASK = {
    "en": "A channel has values [{{ pixels | join(', ') }}]. Add 1 to every value. With four equal bins for 0 to 255, how many pixels are now in bin {{ target }}? Bins start at 0.",
    "vi": "Một kênh có các giá trị [{{ pixels | join(', ') }}]. Cộng 1 vào mỗi giá trị. Chia dải 0 đến 255 thành bốn khoảng (bin) bằng nhau, đánh số từ 0. Khoảng {{ target }} có bao nhiêu điểm ảnh sau khi cộng?",
}
ANSWER = "answer"
WHY = {
    "en": "The pixels one step below the bin's start cross into the bin. The pixel already inside stays there.",
    "vi": "Các điểm ảnh cách đầu khoảng đúng một đơn vị sẽ chuyển vào khoảng này. Điểm ảnh vốn ở trong khoảng vẫn ở đó.",
}
HINTS = [
    {"en": "Each of the four bins holds 64 values. At which value does bin {{ target }} start?", "vi": "Mỗi khoảng trong bốn khoảng chứa 64 giá trị. Khoảng {{ target }} bắt đầu từ giá trị nào?"},
    {"en": "Bin {{ target }} starts at {{ 64 * target }}, and no pixel here gets past its end. Which values reach {{ 64 * target }} once 1 is added?", "vi": "Khoảng {{ target }} bắt đầu từ {{ 64 * target }}, và ở đây không điểm ảnh nào vượt qua cuối khoảng. Sau khi cộng 1, những giá trị nào đạt tới {{ 64 * target }}?"},
]

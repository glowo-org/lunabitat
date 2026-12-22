"""Move only the pixels at the last value of a bin into the next bin."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    target = int(rng.integers(1, 4))
    edge = 64 * target
    below, last, inside = [(1, 1, 1), (1, 1, 2), (1, 2, 1), (1, 2, 2), (1, 3, 1), (2, 1, 1), (2, 1, 2), (2, 2, 1)][int(rng.integers(8))]
    low = [edge - 2, *(edge - rng.integers(3, 9, below - 1)).tolist()]
    pixels = low + [edge - 1] * last + (edge + rng.integers(0, 10, inside)).tolist()
    pixels = rng.permutation(pixels).tolist()
    return {"pixels": pixels, "target": target, "answer": last + inside, "before": inside, "all": len(pixels)}


def check(p):
    import numpy as np

    pixels = np.array(p["pixels"], dtype=int) + 1
    counts, _ = np.histogram(pixels, [0, 64, 128, 192, 256])
    assert counts[p["target"]] == p["answer"]


ASK = {
    "en": "A channel has values [{{ pixels | join(', ') }}]. Add 1 to every value. With four equal bins for 0 to 255, how many pixels are now in bin {{ target }}? Bins are numbered from 0.",
    "vi": "Một kênh có các giá trị [{{ pixels | join(', ') }}]. Cộng 1 vào mỗi giá trị. Chia dải 0 đến 255 thành bốn khoảng (bin) bằng nhau, đánh số từ 0. Khoảng {{ target }} có bao nhiêu điểm ảnh sau khi cộng?",
}
ANSWER = "answer"
SLIPS = [
    ("before", {"en": "That leaves out the pixels of value {{ 64 * target - 1 }}. Adding 1 makes them {{ 64 * target }}, the first value of bin {{ target }}.", "vi": "Như vậy là bỏ sót các điểm ảnh có giá trị {{ 64 * target - 1 }}. Cộng 1 thì chúng thành {{ 64 * target }}, giá trị đầu tiên của khoảng {{ target }}."}),
    ("all", {"en": "Not every pixel gets there: {{ 64 * target - 2 }} plus 1 is still below {{ 64 * target }}.", "vi": "Không phải điểm ảnh nào cũng tới được đó: {{ 64 * target - 2 }} cộng 1 vẫn nhỏ hơn {{ 64 * target }}."}),
]
WHY = {
    "en": "Bin {{ target }} starts at {{ 64 * target }}. The pixels of value {{ 64 * target - 1 }} cross into it, and what was already inside stays there.",
    "vi": "Khoảng {{ target }} bắt đầu từ {{ 64 * target }}. Các điểm ảnh có giá trị {{ 64 * target - 1 }} chuyển vào khoảng này, còn điểm ảnh nào vốn đã ở trong đó thì vẫn ở đó.",
}
HINTS = [
    {"en": "Each of the four bins holds 64 values. At which value does bin {{ target }} start?", "vi": "Mỗi khoảng trong bốn khoảng chứa 64 giá trị. Khoảng {{ target }} bắt đầu từ giá trị nào?"},
    {"en": "Bin {{ target }} starts at {{ 64 * target }}, and no pixel here gets past its end. Which values reach {{ 64 * target }} once 1 is added?", "vi": "Khoảng {{ target }} bắt đầu từ {{ 64 * target }}, và ở đây không điểm ảnh nào vượt qua cuối khoảng. Sau khi cộng 1, những giá trị nào đạt tới {{ 64 * target }}?"},
]

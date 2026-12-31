"""Find the round trip that merges adjacent integer labels."""
KIND = "multi"
SECONDS = 27
SEED = "dtype-care/lost-label"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

COUNT = 8


def make(rng):
    k = int(rng.choice([4, 8, 12, 16, 20, 24]))
    pairs = [(k - 1, k), (k + 4, k + 5), (k + 1, k + 2), (k + 2, k + 3)]
    if rng.integers(2):
        pairs[3] = (-k - 1, -k)

    def rounded(offset):
        return offset if offset <= 0 else 2 * round(offset / 2)

    hits = [f"{a:+}, {b:+}" for a, b in pairs if rounded(a) == rounded(b)]
    misses = [f"{a:+}, {b:+}" for a, b in pairs if rounded(a) != rounded(b)]
    return {"hits": hits, "misses": misses}


def check(p):
    import numpy as np

    for key in ("hits", "misses"):
        for pair in p[key]:
            labels = 2 ** 24 + np.array(pair.split(", "), dtype=np.int32)
            converted = labels.astype(np.float32).astype(np.int32)
            assert (converted[0] == converted[1]) == (key == "hits")


ASK = {
    "en": r"A mask stores `int32` labels. It is cast to `float32` and back. Which pairs of labels merge? Each pair shows offsets from $2^{24}$. Tick all.",
    "vi": r"Mask chứa các nhãn kiểu `int32`. Mask được đổi sang `float32` rồi đổi lại. Những cặp nhãn nào nhập thành một? Mỗi cặp ghi hai độ lệch so với $2^{24}$. Chọn tất cả.",
}
def pair(key, index):
    return "{{ " + key + "[" + str(index) + "] }}"


RIGHT = [pair("hits", i) for i in range(2)]
WRONG = [
    (pair("misses", i), {"en": "These two labels round to different float32 values.",
                        "vi": "Hai nhãn này làm tròn thành hai giá trị float32 khác nhau."})
    for i in range(2)
]
WHY = {
    "en": "Here float32 can store every integer below the cutoff and only even integers above it. At a tie, it rounds to the even significand, so an odd label rounds to the neighbouring multiple of four.",
    "vi": "Ở đây float32 biểu diễn được mọi số nguyên dưới mốc, và chỉ các số chẵn phía trên mốc. Nếu nằm chính giữa, nó làm tròn về số có phần định trị chẵn, tức bội số của 4.",
}
HINTS = [
    {"en": "Spacing above and below the cutoff.", "vi": "Khoảng cách giữa các số biểu diễn được ở hai phía của mốc."},
    {"en": "Nearest even significand at a tie.", "vi": "Khi cách đều, chọn số có phần định trị chẵn."},
]

"""Choose code that saves a trace of fine stripes while dropping samples."""
KIND = "choice"
SECONDS = 22
SEED = "image-pyramid/one-level-in-code"
COMPOSER = "GPT-6.2 Sol"

COUNT = 8
CODE = [
    "blur(row)[::d]",
    "blur(row[::d])",
    "blur(row[1::d])",
]


def make(rng):
    d = int(rng.choice([2, 4]))
    lo = 2 * int(rng.integers(0, 8))
    hi = lo + 4
    stripe = [lo, hi] * (d // 2)
    values = [(lo + hi) // 2, stripe[0], stripe[1]]
    return {"d": d, "stripe": stripe, "lo": lo, "hi": hi,
            "code": CODE, "answer": values.index((lo + hi) // 2), "mean": values[0]}


def check(p):
    import numpy as np

    row = np.tile(p["stripe"], 20)
    k = np.array([1, 4, 6, 4, 1]) / 16

    def blur(values):
        return np.convolve(np.pad(values, 2, mode="reflect"), k, mode="valid")

    answer = [np.all(eval(code, {}, {"row": row, "blur": blur, "d": p["d"]})[2:-2] == p["mean"])
              for code in p["code"]]
    assert answer == [i == p["answer"] for i in range(len(p["code"]))]


ASK = {
    "en": "`row` repeats {{ stripe | join(', ') }}, …. Shrink by `d = {{ d }}` without turning the stripes into a solid band of either original colour. `blur` uses $(1,4,6,4,1)/16$. Which code gives a gray between the two? Ignore borders.",
    "vi": "Hàng `row` lặp lại {{ stripe | join(', ') }}, …. Cần thu nhỏ đi `d = {{ d }}` lần mà không biến các sọc thành một dải chỉ có một trong hai màu ban đầu. `blur` làm mờ với hệ số $(1,4,6,4,1)/16$. Đoạn mã nào cho mức xám ở giữa? Bỏ qua biên.",
}
RIGHT = "`{{ code[answer] }}`"
WRONG = [
    ("`{{ code[1] }}`", {"en": "The slice has only {{ lo }} values; the blur cannot recover the missing stripes.",
                          "vi": "Lát cắt chỉ còn giá trị {{ lo }}. Làm mờ sau đó không thể khôi phục các sọc đã mất."}),
    ("`{{ code[2] }}`", {"en": "Shifting the slice changes the sampled colour to {{ hi }}, but still loses the other one.",
                          "vi": "Dời điểm bắt đầu lát cắt đổi màu được lấy thành {{ hi }}, nhưng màu còn lại vẫn mất."}),
]
WHY = {
    "en": "The first blur must see both colours. It gives {{ mean }} before the slice, while a slice taken first already has only one colour.",
    "vi": "Phép làm mờ phải nhìn thấy cả hai màu. Làm mờ trước cho {{ mean }}, còn cắt lấy mẫu trước thì chỉ giữ một màu.",
}

HINTS = [
    {"en": "Which pixels does `blur` get to see?", "vi": "`blur` nhận được những điểm ảnh nào?"},
]

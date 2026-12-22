"""float-precision: a fixed number of digits, so gaps that grow with the numbers, and what cancels or stalls."""
import struct

from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Floating-point precision", "vi": "Độ chính xác của số thực (float32, float64)"}
ALSO = ["rounding error", "rounding", "float32", "float64", "cancellation", "numerical stability"]

TEXT = {
    "en": r"""A floating-point number keeps a **fixed number of digits**, counted from its first non-zero digit: about 7 in `float32` and about 16 in `float64`. Anything finer is rounded away.

So the gap between neighbouring numbers grows with their size. In `float32` it is about 0.0000001 near 1, 0.06 near a million, and 2 just above $2^{24} = 16\,777\,216$.

![Whole numbers near $2^{24}$, and what `float32` stores for them. Orange: it has to round.](figure:gaps)

**Two traps**, shown in `float32`:

- **Cancellation.** When two large numbers nearly cancel, their first digits disappear and few correct ones are left: `np.float32(1000000.1) - np.float32(1000000)` gives 0.125, not 0.1.
- **Long sums.** Once a sum is large, a small term no longer reaches the next number and changes nothing. Adding 1 repeatedly stops at $16\,777\,216$: try `np.cumsum(np.ones(20_000_000, np.float32))[-1]`. (`np.sum` adds in pairs, and is right here.)

In `float64` the first gives 0.09999999998, and the second is exact: every whole number up to $2^{53}$, about $9 \cdot 10^{15}$, is stored exactly.""",
    "vi": r"""Số thực dấu phẩy động (floating point) chỉ giữ **một số lượng chữ số cố định**, đếm từ chữ số khác 0 đầu tiên: khoảng 7 với `float32` và khoảng 16 với `float64`. Phần nhỏ hơn bị làm tròn mất.

Vì vậy, số càng lớn thì khoảng cách giữa hai số liền nhau càng rộng. Với `float32`, khoảng cách này vào cỡ 0.0000001 ở gần 1, 0.06 ở gần một triệu, và bằng 2 ngay sau $2^{24} = 16\,777\,216$.

![Các số nguyên gần $2^{24}$ và giá trị mà `float32` lưu cho chúng. Cam: phải làm tròn.](figure:gaps)

**Hai chỗ dễ sai**, minh hoạ bằng `float32`:

- **Trừ hai số gần bằng nhau (cancellation).** Khi hai số lớn gần như triệt tiêu nhau, các chữ số đầu mất đi và chỉ còn lại ít chữ số đúng: `np.float32(1000000.1) - np.float32(1000000)` cho 0.125, không phải 0.1.
- **Tổng dài.** Khi tổng đã lớn, cộng thêm một số nhỏ không đủ để sang số kế tiếp, nên tổng không đổi. Cộng 1 liên tục sẽ dừng ở $16\,777\,216$: thử `np.cumsum(np.ones(20_000_000, np.float32))[-1]`. (`np.sum` cộng theo từng cặp nên ở đây vẫn đúng.)

Với `float64`, phép tính đầu cho 0.09999999998, còn phép tính sau đúng tuyệt đối: mọi số nguyên đến $2^{53}$ (khoảng $9 \cdot 10^{15}$) đều được lưu chính xác.""",
}

WORDS = {
    "en": {"exact": "exact", "stored": "in float32"},
    "vi": {"exact": "chính xác", "stored": "trong float32"},
}

BASE, OFFSETS = 2 ** 24, range(-3, 7)


def figures(p, lang):
    """Whole numbers around 2^24 on the upper line, each joined to the float32 that stores it."""
    words, step, top, below = WORDS[lang], 32, 46, 106
    f = canvas(344, 150)
    x = lambda k: 28 + (k - OFFSETS[0]) * step
    name = lambda k: f"{k:+d}".replace("-", "−") if k else "$2^{24}$"
    for y in (top, below):
        f.segment((x(OFFSETS[0]) - 14, y), (x(OFFSETS[-1]) + 14, y), "light", width=1.6)
    f.note((14, top - 34), words["exact"], "gray", anchor="start")
    f.note((14, below + 34), words["stored"], "gray", anchor="start")
    for k in OFFSETS:
        kept = int(struct.unpack("f", struct.pack("f", BASE + k))[0]) - BASE
        ink = "blue" if kept == k else "orange"
        f.arrow((x(k), top), (x(kept), below - 6), ink, width=1.6)
        f.point((x(k), top), color=ink, r=3.6)
        f.note((x(k), top), name(k), ink, offset=(0, -15))
        if kept == k:
            f.point((x(k), below), color="blue", r=3.6)
            f.note((x(k), below), name(k), "blue", offset=(0, 16))
    return {"gaps": f}

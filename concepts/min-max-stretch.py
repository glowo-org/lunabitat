"""min-max-stretch: the smallest value to 0, the largest to 1, and what one extreme value does to it."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Min–max stretch", "vi": "Min–max stretch"}
ALSO = ["normalize", "normalise", "normalization", "normalisation", "min-max normalization", "rescale"]

TEXT = {
    "en": r"""A **min–max stretch** (or min–max normalisation) moves and scales a set of values so that the smallest becomes 0 and the largest becomes 1:

$$
y = \frac{x - \min}{\max - \min}
$$

It is a straight-line map, so the values keep their order, and their gaps keep their proportions. For example, 20, 60, 100 become 0, 0.5, 1.

On an image, this is the simplest kind of contrast stretching: a photo whose grey levels lie close together spreads over the whole range from black to white.

If all the values are equal, the formula divides by zero, so this case needs a rule of its own.

**The trap.** Only two values set the scale, so one extreme value is enough to spoil it. Add 420 to the list: now 420 becomes 1, and the others are squeezed between 0 and 0.2.

![Above: three values fill the whole range from 0 to 1. Below: the same three with one extreme value (red).](figure:squeeze)""",
    "vi": r"""**Min–max stretch** (còn gọi là chuẩn hoá min–max) dời và co giãn một dãy giá trị sao cho giá trị nhỏ nhất thành 0 và giá trị lớn nhất thành 1:

$$
y = \frac{x - \min}{\max - \min}
$$

Đồ thị của phép này là một đường thẳng, nên các giá trị giữ nguyên thứ tự, và khoảng cách giữa chúng giữ nguyên tỉ lệ. Ví dụ, 20, 60, 100 thành 0, 0.5, 1.

Trên ảnh, đây là cách kéo giãn độ tương phản (contrast stretching) đơn giản nhất: một bức ảnh có các mức xám nằm sát nhau được trải ra cả dải từ đen đến trắng.

Nếu mọi giá trị đều bằng nhau, công thức chia cho 0, nên trường hợp này cần một quy ước riêng.

**Chỗ dễ sai.** Chỉ hai giá trị quyết định cả thang đo, nên một giá trị quá lớn hoặc quá nhỏ là đủ làm hỏng kết quả. Thêm 420 vào dãy trên: giờ 420 thành 1, còn các giá trị kia bị dồn vào khoảng từ 0 đến 0.2.

![Trên: ba giá trị trải ra cả khoảng từ 0 đến 1. Dưới: vẫn ba giá trị đó, thêm một giá trị quá lớn (đỏ).](figure:squeeze)""",
}

VALUES, EXTREME = [20, 60, 100], 420
LEFT, WIDTH = 22, 310  # pixels: where 20 and 0 stand, and the length from there to 420 and to 1


def figures(p, lang):
    """Each value on the upper line, joined to where the stretch sends it on the lower line."""
    f = canvas(LEFT + WIDTH + 24, 262)
    at = lambda part: LEFT + part * WIDTH
    for top, values in ((26, VALUES), (164, VALUES + [EXTREME])):
        low, high = min(values), max(values)
        below = top + 60
        f.segment((at(0) - 12, top), (at(1) + 12, top), "light", width=1.6)
        f.segment((at(0), below), (at(1), below), "light", width=1.6)
        for v in values:
            y = (v - low) / (high - low)
            a, b = (at((v - 20) / 400), top), (at(y), below)
            ink = "red" if v == EXTREME else "blue"
            f.segment(a, b, ink, width=1.4)
            f.point(a, color=ink, r=4)
            f.point(b, color=ink, r=4)
            f.note(a, str(v), ink, offset=(0, -14))
            f.note(b, f"{y:g}", ink, offset=(0, 15))
    return {"squeeze": f}

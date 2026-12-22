"""percentile: the value with p percent of a sorted list below it, and how it is read between two values."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Percentile", "vi": "Phân vị"}
ALSO = ["quantile", "median"]

TEXT = {
    "en": r"""The **$p$-th percentile** of a list is the value that has about $p$ percent of the list below it. The 50th is the median, the 0th is the smallest value and the 100th is the largest.

To find it, sort the $N$ values and number their positions from 0 to $N - 1$. Take the value at position

$$
\frac{p}{100}\,(N - 1)
$$

When this falls between two positions, read the value on the straight line between the two neighbours (linear interpolation).

![The 90th percentile of 2, 4, 7, 8, 12 is at position $3.6$, so it is $8 + 0.6 \cdot (12 - 8) = 10.4$.](figure:between)

This is the default of `np.percentile`. Other rules exist, such as taking the nearest value. On a long list the results are usually almost the same.

A few extreme values hardly move a percentile, because only their place in the order counts, not their size. This holds only while they are few: once 10 percent of the values are extremely large, so is the 90th percentile.""",
    "vi": r"""**Phân vị (percentile) thứ $p$** của một dãy số là giá trị mà khoảng $p$ phần trăm của dãy nằm dưới nó. Phân vị thứ 50 là trung vị, thứ 0 là giá trị nhỏ nhất, thứ 100 là giá trị lớn nhất.

Để tìm nó, sắp xếp $N$ giá trị từ nhỏ đến lớn rồi đánh số vị trí từ 0 đến $N - 1$. Lấy giá trị ở vị trí

$$
\frac{p}{100}\,(N - 1)
$$

Khi vị trí này rơi vào giữa hai vị trí liền nhau, đọc giá trị trên đoạn thẳng nối hai giá trị ở đó (nội suy tuyến tính).

![Phân vị thứ 90 của 2, 4, 7, 8, 12 nằm ở vị trí $3.6$, nên nó bằng $8 + 0.6 \cdot (12 - 8) = 10.4$.](figure:between)

Đây là cách mặc định của `np.percentile`. Cũng có những quy tắc khác, như lấy giá trị gần nhất. Với dãy dài, kết quả thường gần như nhau.

Vài giá trị quá lớn hoặc quá nhỏ hầu như không làm phân vị thay đổi, vì chỉ thứ tự của chúng là quan trọng, không phải độ lớn. Điều này chỉ đúng khi chúng ít: nếu 10 phần trăm các giá trị là cực lớn thì phân vị thứ 90 cũng cực lớn.""",
}

WORDS = {
    "en": {"position": "position in sorted order", "value": "value"},
    "vi": {"position": "vị trí sau khi sắp xếp", "value": "giá trị"},
}

VALUES, P = [2, 4, 7, 8, 12], 90


def figures(p, lang):
    """The sorted values over their positions, and the percentile read on the line between two of them."""
    words, last = WORDS[lang], len(VALUES) - 1
    base, step, unit, axis = 186, 68, 12, 36
    f = canvas(axis + 16 + last * step + 30, 236)
    at = lambda k, v: (axis + 16 + k * step, base - v * unit)
    f.segment((axis, base), (at(last, 0)[0] + 20, base), "gray", width=1.2)
    f.segment((axis, base), (axis, base - 13 * unit), "gray", width=1.2)
    f.note((axis, base - 13 * unit), words["value"], "ink", offset=(0, -12))
    f.note(at(last / 2, 0), words["position"], "ink", offset=(0, 38))
    for k, v in enumerate(VALUES):
        f.segment(at(k, 0), (at(k, 0)[0], base + 4), "gray", width=1.2)
        f.note(at(k, 0), str(k), offset=(0, 14))
        if k < last:
            f.segment(at(k, v), at(k + 1, VALUES[k + 1]), "light", width=1.6)
        f.point(at(k, v), color="gray", r=4)
        f.note(at(k, v), str(v), "ink", offset=(8, 13), anchor="start")
    pos = P / 100 * last
    k = int(pos)
    value = VALUES[k] + (pos - k) * (VALUES[k + 1] - VALUES[k])
    spot = at(pos, value)
    f.segment(at(pos, 0), spot, "blue", width=1.4, dashed=True)
    f.segment(spot, (axis, spot[1]), "blue", width=1.4, dashed=True)
    f.point(spot, color="blue", r=4.2)
    f.note((axis, spot[1]), f"{value:g}", "blue", offset=(-6, 0), anchor="end")
    f.note(at(pos, 0), f"{pos:g}", "blue", offset=(0, 14))
    return {"between": f}

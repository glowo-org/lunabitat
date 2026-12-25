"""convolution-theorem: sliding a kernel over a whole image as one product per frequency, and the border that wraps round."""
from draw import canvas

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Convolution theorem", "vi": "Định lý tích chập (convolution theorem)"}
ALSO = ["fast convolution"]

TEXT = {
    "en": r"""The **convolution theorem** says that a convolution over a whole image becomes one multiplication per frequency after a [Fourier transform](concept:discrete-fourier-transform) $\mathcal{F}$, which writes the image as a sum of waves:

$$
\mathcal{F}(x * k) = \mathcal{F}(x) \cdot \mathcal{F}(k)
$$

1. Pad the image $x$ and the kernel $k$ with zeros to one size.
2. Transform both with the fast Fourier transform (FFT).
3. Multiply them and transform back.

For a [cross-correlation](concept:convolution-2d), take the complex conjugate of $\mathcal{F}(k)$. Each output then lands on the first pixel of its window; with a flipped kernel instead, on the last.

**Cost.** $O(N \log N)$ for $N$ pixels, against $O(NK)$ for sliding a kernel of $K$ cells: the FFT wins for large kernels.

**The trap.** The FFT treats the image as if it repeated, so a kernel that sticks out at one border reads from the opposite one. So pad an image side $n$ and a kernel side $m$ to $n + m - 1$.

![A kernel that adds a pixel and the next one, at the last pixel.](figure:wrap)""",
    "vi": r"""**Định lý tích chập (convolution theorem)** nói rằng tích chập (convolution) trên cả ảnh trở thành một phép nhân cho mỗi tần số, sau khi qua [biến đổi Fourier (Fourier transform)](concept:discrete-fourier-transform) $\mathcal{F}$, tức là viết ảnh thành tổng của các sóng:

$$
\mathcal{F}(x * k) = \mathcal{F}(x) \cdot \mathcal{F}(k)
$$

1. Thêm số 0 vào ảnh $x$ và kernel $k$ để chúng có cùng kích thước.
2. Biến đổi cả hai bằng thuật toán biến đổi Fourier nhanh (FFT).
3. Nhân chúng với nhau rồi biến đổi ngược lại.

Với [tương quan chéo (cross-correlation)](concept:convolution-2d), lấy liên hợp phức (complex conjugate) của $\mathcal{F}(k)$. Khi đó mỗi kết quả nằm ở điểm ảnh đầu tiên của cửa sổ; còn nếu lật kernel thay cho cách này thì nằm ở điểm ảnh cuối cùng.

**Chi phí.** $O(N \log N)$ với $N$ điểm ảnh, so với $O(NK)$ khi trượt một kernel có $K$ ô: FFT nhanh hơn khi kernel lớn.

**Chỗ dễ sai.** FFT coi như ảnh lặp lại mãi, nên kernel thò ra ở biên này sẽ đọc điểm ảnh ở biên đối diện. Vì vậy, với cạnh ảnh $n$ và cạnh kernel $m$, hãy thêm phần đệm (padding) cho đủ $n + m - 1$.

![Kernel cộng một điểm ảnh với điểm ảnh kế tiếp, xét tại điểm ảnh cuối cùng.](figure:wrap)""",
}

WORDS = {
    "en": {"bare": "no padding: the row repeats", "padded": "padded with zeros"},
    "vi": {"bare": "không có phần đệm: hàng điểm ảnh lặp lại", "padded": "có phần đệm gồm các số 0"},
}

ROW = [3, 1, 4, 2]


def figures(p, lang):
    """The last window of a row of pixels: over the row's own start, and over a zero."""
    words, cell, left, n = WORDS[lang], 30, 8, len(ROW)
    f = canvas(336, 146)
    for top, beyond, name, ink in ((26, ROW[:3], "bare", "red"), (106, [0, 0, 0], "padded", "green")):
        mid = top + cell / 2
        f.note((left, top - 13), words[name], "ink", anchor="start")
        f.matrix([ROW + beyond], at=(left, top), cell=cell, brackets=False, fills={(0, j): "blue" for j in range(n)},
                 dim=[(0, n + j) for j in range(1, 3)], outline=((0, n - 1), (0, n)))
        end = left + (n + 3) * cell
        f.arrow((end + 8, mid), (end + 34, mid), "gray", width=1.6)
        f.label((end + 42, mid), f"{ROW[-1]} + {beyond[0]} = {ROW[-1] + beyond[0]}", ink, anchor="start")
    return {"wrap": f}

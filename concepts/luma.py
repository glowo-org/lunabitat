"""luma: one gray value out of red, green and blue, green weighing most."""

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Luma (gray value)", "vi": "Luma (mức xám)"}
ALSO = ["grayscale", "greyscale", "grayscale conversion", "RGB to gray", "luminance", "BT.601"]

TEXT = {
    "en": r"""**Luma** is the gray value of a colour pixel, a weighted sum: the eye finds green brightest and blue darkest.

$$Y = 0.299\,R + 0.587\,G + 0.114\,B$$

Rounded: 0.3, 0.6, 0.1. Other standards differ a little.

- The weights sum to 1: a gray pixel keeps its value. One channel up by $d$ raises $Y$ by its weight times $d$.
- Different colours can share one $Y$. A plain mean even gives equally strong red and blue the same gray.

**The trap.** Weights follow colour, not position: in BGR order, red is `p[2]`.""",
    "vi": r"""**Luma** là mức xám của một điểm ảnh màu: tổng ba kênh, mỗi kênh nhân với một trọng số, vì mắt thấy xanh lá sáng nhất, xanh dương tối nhất.

$$Y = 0.299\,R + 0.587\,G + 0.114\,B$$

Làm tròn: 0.3, 0.6, 0.1. Chuẩn khác thì trọng số hơi khác.

- Tổng các trọng số bằng 1: điểm ảnh xám giữ nguyên giá trị. Một kênh tăng $d$ thì $Y$ tăng $d$ nhân với trọng số của kênh đó.
- Nhiều màu khác nhau có thể cùng một $Y$. Trung bình cộng thậm chí cho đỏ thuần và xanh dương thuần cùng độ mạnh ra cùng một mức xám.

**Chỗ dễ sai.** Trọng số đi theo màu, không theo vị trí: với thứ tự BGR, kênh đỏ là `p[2]`.""",
}

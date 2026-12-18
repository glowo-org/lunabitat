"""pixel-centres, in short: what See why opens."""

TEXT = {
    "en": r"""When you resize, line up the **centres**. Pixel $i$ covers $i$ to $i + 1$, so its centre is at $i + 0.5$:

$$x_{in} = (i + 0.5) \cdot \tfrac{n_{in}}{n_{out}} - 0.5$$

in coordinates where pixel 0 has its centre at 0. Reading at $i \cdot \tfrac{n_{in}}{n_{out}}$ lines up corners and shifts the whole image. **Align corners** is the other convention: first centre on first, last on last, with steps of $\tfrac{n_{in} - 1}{n_{out} - 1}$.""",
    "vi": r"""Khi đổi cỡ ảnh, hãy căn theo **tâm**. Điểm ảnh $i$ phủ từ $i$ đến $i + 1$, nên tâm của nó ở $i + 0.5$:

$$x_{in} = (i + 0.5) \cdot \tfrac{n_{in}}{n_{out}} - 0.5$$

trong hệ toạ độ mà điểm ảnh 0 có tâm tại 0. Đọc tại $i \cdot \tfrac{n_{in}}{n_{out}}$ là căn theo góc, và cả ảnh bị dịch đi. **Align corners** là quy ước khác: tâm đầu trùng tâm đầu, tâm cuối trùng tâm cuối, mỗi bước dài $\tfrac{n_{in} - 1}{n_{out} - 1}$.""",
}

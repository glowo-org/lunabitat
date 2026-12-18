"""nearest-interpolation, in short: what See why opens."""

TEXT = {
    "en": r"""Output pixel $i$ copies the input pixel its centre falls into:

$$\lfloor (i + 0.5) \cdot \tfrac{n_{in}}{n_{out}} \rfloor$$

It only copies, so no new value appears. That makes photos blocky, and it is what label masks need: the average of class 1 and class 3 would be class 2, which is not there.""",
    "vi": r"""Điểm ảnh ra số $i$ chép điểm ảnh vào mà tâm của nó rơi vào:

$$\lfloor (i + 0.5) \cdot \tfrac{n_{in}}{n_{out}} \rfloor$$

Nó chỉ chép, nên không có giá trị mới nào xuất hiện. Vì vậy ảnh chụp bị vỡ khối, nhưng mask nhãn lại cần đúng như thế: trung bình của lớp 1 và lớp 3 sẽ là lớp 2, một lớp không hề có ở đó.""",
}

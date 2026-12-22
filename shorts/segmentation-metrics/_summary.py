"""segmentation-metrics, in short: what See why opens."""

TITLE = {"en": "IoU of a segmentation", "vi": "IoU của bản đồ phân vùng"}
ALSO = ["mIoU", "mean IoU", "intersection over union"]

TEXT = {
    "en": r"""For each class, compare the predicted pixels with the true ones:

$$\mathrm{IoU} = \frac{\text{pixels in both}}{\text{pixels in at least one}}$$

From a confusion matrix: the diagonal entry, divided by row sum + column sum − that entry. A class in neither map gets 1. The mean over the classes is the mIoU.

Pixel accuracy counts the background too, so it can look high while a small class is missed completely.""",
    "vi": r"""Với mỗi lớp, so các điểm ảnh được đoán với các điểm ảnh thật:

$$\mathrm{IoU} = \frac{\text{số điểm ảnh có ở cả hai}}{\text{số điểm ảnh có ở ít nhất một bên}}$$

Từ ma trận nhầm lẫn: phần tử trên đường chéo, chia cho tổng hàng + tổng cột − chính nó. Lớp không có ở bản đồ nào được 1. Trung bình trên các lớp là mIoU.

Độ chính xác theo điểm ảnh tính cả nền, nên có thể rất cao trong khi một lớp nhỏ bị bỏ sót hoàn toàn.""",
}

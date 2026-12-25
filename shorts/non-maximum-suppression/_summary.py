"""nms, in short: what See why opens."""

TITLE = {"en": "Non-maximum suppression", "vi": "Non-maximum suppression (NMS)"}
ALSO = ["NMS", "non-max suppression", "duplicate detections"]

TEXT = {
    "en": r"""A detector gives many boxes for one object. Greedy NMS cleans up:

1. Sort the boxes by score, highest first.
2. Keep the first box that is left.
3. Remove every other box whose IoU with it is **above** the threshold. Go back to 2.

A removed box removes nothing. A higher threshold removes fewer boxes: more duplicates stay. A lower one can lose a real object that stands close to another.""",
    "vi": r"""Mô hình phát hiện cho ra nhiều hộp trên cùng một vật. NMS tham lam dọn lại:

1. Xếp các hộp theo điểm, cao nhất trước.
2. Giữ hộp đầu tiên trong số còn lại.
3. Bỏ mọi hộp khác có IoU với nó **vượt** ngưỡng. Quay lại bước 2.

Hộp đã bị bỏ thì không loại được hộp khác. Ngưỡng cao hơn thì bỏ ít hộp hơn: còn nhiều hộp trùng. Ngưỡng thấp hơn thì có thể mất một vật thật đứng sát vật khác.""",
}

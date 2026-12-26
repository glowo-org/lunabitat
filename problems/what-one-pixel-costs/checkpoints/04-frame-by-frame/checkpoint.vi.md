---
title: Từng khung hình một
label_parts: "Tại $t = {{ t }}$, IoU mất bao nhiêu điểm mỗi khung hình: vì tử số $I$ giảm, như thể $U$ đứng yên (ô trên), và vì mẫu số $U$ tăng, như thể $I$ đứng yên (ô dưới)"
---
Hãy quay lại lần trượt của checkpoint 2. Hộp (box) và vật (object) đều rộng {{ w }} điểm ảnh và cao {{ h }} điểm ảnh, và mỗi khung hình (frame) vật trượt {{ u }} điểm ảnh sang {{ show.sideways }} và {{ v }} điểm ảnh {{ show.updown }}.

![Lần trượt tại $t = {{ t }}$. Xanh lá: diện tích phần giao $I$. Đường viền tím bao quanh $U$, toàn bộ phần hợp của hai hình.](figure:both_areas)

Các bảng kết quả thường ghi IoU theo **điểm (point)**, từ 0 đến 100. Trang này cũng vậy:

$$
\text{IoU} = 100 \cdot \frac{I}{U}
$$

Khi vật trượt, IoU giảm vì hai lý do. Tử số $I$ giảm, và mẫu số $U$ tăng. Bạn không cần quy tắc mới nào để biết mỗi thứ làm mất bao nhiêu: $\frac{1}{U}$ là $U^{-1}$.

## Cần nộp

Tại $t = {{ t }}$, IoU mất bao nhiêu điểm mỗi khung hình vì $I$ giảm, như thể $U$ đứng yên (ô trên), và bao nhiêu vì $U$ tăng, như thể $I$ đứng yên (ô dưới). Cả hai đều là số dương.

<!-- hints -->
Khi vật trượt, $I + U$ bằng bao nhiêu?

<!-- hint -->
$U^{-1}$: có phải một công thức nằm trong một công thức khác?
<!-- /hints -->

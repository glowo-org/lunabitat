---
title: Cú đẩy tốt nhất
label_push: "Độ dốc là ${{ show.ga }}$ theo $a$ và ${{ show.gb }}$ theo $b$. Cú đẩy có độ dài ${{ show.L }}$ mà, tính theo độ dốc, làm điểm số {% if show.stop %}giảm{% else %}tăng{% endif %} nhiều nhất: $\Delta a$ ở ô trên, $\Delta b$ ở ô dưới"
---
{% if show.stop -%}
Bây giờ có người muốn đánh lừa mạng, để nó không còn nói "biển báo dừng" nữa. Điểm số (score) phải giảm.
{%- else -%}
Bây giờ có người muốn đánh lừa mạng, để nó nói "biển báo dừng". Điểm số (score) phải tăng.
{%- endif %} Cả hai điểm ảnh (pixel) đều được phép thay đổi: $a$ thay đổi $\Delta a$, và $b$ thay đổi $\Delta b$. Thay đổi dương làm điểm ảnh sáng hơn, thay đổi âm làm nó tối hơn. Hai thay đổi ghép lại thành một mũi tên, $(\Delta a, \Delta b)$. Ta gọi nó là một **cú đẩy (push)**.

Một cú đẩy lớn đến đâu? Hãy lấy độ dài của mũi tên:

$$
\sqrt{(\Delta a)^2 + (\Delta b)^2}
$$

Cú đẩy của bạn phải có độ dài ${{ show.L }}$. Bạn có thể dồn hết vào một điểm ảnh, hoặc thay đổi cả hai điểm ảnh, mỗi điểm ít hơn ${{ show.L }}$.

![Mọi cú đẩy có độ dài ${{ show.L }}$ đều bắt đầu ở ảnh của bạn, điểm màu đen, và kết thúc trên đường tròn này. Tại bốn điểm được đánh dấu, chỉ một điểm ảnh thay đổi.](figure:one_length)

Độ dốc (slope) vẫn là ${{ show.ga }}$ theo $a$ và ${{ show.gb }}$ theo $b$. Trong mọi cú đẩy này, cú nào làm điểm số {% if show.stop %}giảm{% else %}tăng{% endif %} nhiều nhất, tính theo độ dốc, tức là coi như các độ dốc giữ nguyên trong khi các mức xám thay đổi?

## Cần nộp

Cú đẩy đó: $\Delta a$ ở ô trên và $\Delta b$ ở ô dưới, mỗi số kèm dấu của nó. Bạn có thể gõ một phép tính thay cho kết quả của nó.

<!-- hints -->
Góc giữa cú đẩy của bạn và gradient?

<!-- hint -->
Góc này làm [tích vô hướng (dot product)](concept:dot-product) của chúng thay đổi thế nào?
<!-- /hints -->

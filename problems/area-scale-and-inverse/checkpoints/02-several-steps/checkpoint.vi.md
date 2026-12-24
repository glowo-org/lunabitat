---
title: Nhiều bước
label_det: "Định thức của $M = {{ chain.product }}$, ma trận của cả chuỗi xử lý"
label_area: "Diện tích của hình elip mà $M$ tạo ra từ một hình tròn bán kính ${{ chain.r }}$: diện tích như thước kẻ đo được, không có dấu"
---
Một chuỗi xử lý để tăng cường dữ liệu (augmentation pipeline) quay một bức ảnh, lật nó, phóng nó và làm nó nghiêng đi. Mỗi bước là một ma trận. Cả chuỗi có làm bức ảnh to ra không, và có lật nó không? Bạn trả lời được mà không cần nhân các ma trận.

Cho hai ánh xạ tác động lần lượt: trước là $B$, sau là $A$. $B$ nhân mọi diện tích có dấu với $\det B$. Rồi $A$ nhân kết quả đó với $\det A$. Gộp lại:

$$
\det(AB) = \det A \cdot \det B
$$

Với ba thừa số, hay năm thừa số, cũng vậy.

## Chuỗi xử lý của bạn

Bức ảnh nằm trên giấy kẻ ô, với $x$ hướng sang phải và $y$ hướng lên, và tâm của nó ở gốc toạ độ. Chuỗi xử lý có {{ chain.steps | length }} bước, tác động theo thứ tự này:

{% for s in words.steps -%}
{{ loop.index }}. {{ s }}
{% endfor %}

![Từng bước riêng lẻ, theo thứ tự tác động: chữ F trước bước đó (nét đứt) và sau bước đó (tím).](figure:pipeline)

Bước cuối đứng bên trái, nên ma trận của cả chuỗi là

$$
M = {{ chain.product }}
$$

Trước khi qua chuỗi xử lý, trong bức ảnh có một đốm tròn: một hình tròn bán kính ${{ chain.r }}$. Chuỗi xử lý biến nó thành một hình elip.

## Cần nộp

- $\det M$, kèm dấu của nó.
- Diện tích của hình elip. Nó không có dấu: đó là diện tích bạn đo được trên giấy. Nó là một bội của $\pi$.

<!-- hints -->
Từng bước một: nó làm gì với ô vuông đơn vị?

<!-- hint -->
Hình elip: có cần tìm các trục của nó không?
<!-- /hints -->

---
title: Nhiều bước
label_det: "Định thức của $M = {{ chain.product }}$, ma trận của cả chuỗi xử lý"
label_area: "Diện tích của hình elip mà $M$ tạo ra từ một hình tròn bán kính ${{ chain.r }}$: diện tích như thước kẻ đo được, không có dấu"
---
Một chuỗi tăng cường dữ liệu (augmentation pipeline) xoay một bức ảnh, lật nó, phóng to nó và làm nghiêng nó. Mỗi bước là một ma trận, và *Order of Composition* đã nhân chúng thành một ma trận duy nhất, với bước cuối đứng bên trái. Nhưng để biết chuỗi đó có làm bức ảnh to ra không, và có lật nó không, bạn không cần tích đó.

## Định thức của một tích

Cho hai ánh xạ tác động lần lượt: trước là $B$, sau là $A$. $B$ nhân mọi diện tích có dấu với $\det B$. Rồi $A$ nhân thứ nó nhận được với $\det A$. Gộp lại, chúng nhân diện tích với cả hai con số:

$$
\det(AB) = \det A \cdot \det B
$$

Điều này cũng đúng với ba thừa số, hay năm: nhân các định thức của các bước với nhau.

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

Ở đâu đó trong bức ảnh, trước chuỗi xử lý, có một đốm tròn: một hình tròn bán kính ${{ chain.r }}$. Chuỗi xử lý biến nó thành một hình elip.

## Nhiệm vụ

1. Tìm định thức của $M$.
2. Tìm diện tích của hình elip đó.

## Cần nộp

- $\det M$, kèm dấu của nó.
- Diện tích của hình elip. Nó không có dấu: đó là thứ bạn đo được trên giấy. Nó là một bội của $\pi$.

## Ghi chú

Ở đây bạn không bao giờ cần nhân hai ma trận với nhau, và phần lớn các ma trận bạn thậm chí không cần viết ra. Với mỗi bước, hãy hỏi nó làm gì với ô vuông đơn vị.

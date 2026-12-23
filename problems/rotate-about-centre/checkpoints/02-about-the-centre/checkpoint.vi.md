---
title: Quay quanh tâm
label_M: "Ma trận $M$, ba hàng và ba cột, quay bức ảnh quanh tâm $c = ({{ about.c | join(', ') }})$ của nó bằng phép quay $R = {{ about.R | tex }}$: điền từng phần tử như khi bạn viết ra giấy, kể cả hàng cuối"
---
Một ma trận quay làm bức ảnh quay quanh gốc toạ độ, tức góc trên bên trái của ảnh, và phần lớn bức ảnh rời khỏi khung. Khi tăng cường dữ liệu (augmentation), người ta muốn quay quanh **tâm** của ảnh. Việc đó cần ba bước:

1. Dịch bức ảnh sao cho tâm của nó tới gốc toạ độ.
2. Quay nó quanh gốc toạ độ bằng ma trận quay.
3. Dịch nó trở lại, sao cho tâm về đúng chỗ cũ.

![Ba bước trên một bức ảnh rộng 8 điểm ảnh và cao 6, với một phép quay $30^\circ$. Điểm màu xanh lục là tâm, $(4, 3)$.](figure:three_steps)

## Phép dịch viết thành ma trận

Phép dịch làm gốc toạ độ di chuyển, nên không ma trận hai hàng hai cột nào làm được việc đó. Trong [toạ độ thuần nhất (homogeneous coordinates)](concept:homogeneous-coordinates), nơi điểm $(x, y)$ là vectơ $(x, y, 1)$, một ma trận ba hàng ba cột thì làm được, với hàng cuối là $(0, 0, 1)$:

$$
T(v) = \begin{bmatrix} 1 & 0 & v_x \\ 0 & 1 & v_y \\ 0 & 0 & 1 \end{bmatrix} \qquad \qquad \begin{bmatrix} a & b & 0 \\ c & d & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

$T(v)$ là **phép tịnh tiến** (translation) theo vectơ $v$: nó đưa mọi điểm $q$ tới $q + v$. Ma trận thứ hai làm với $(x, y)$ đúng việc mà khối bốn phần tử của nó làm, và không dịch gì cả. Vậy bạn nối các bước của cả hai loại như ở checkpoint 1: bằng phép nhân.

## Bức ảnh của bạn

Bức ảnh của bạn dùng toạ độ điểm ảnh: $x$ hướng sang phải, $y$ hướng xuống, gốc toạ độ ở góc trên bên trái. Tâm của nó là điểm $c = ({{ about.c | join(", ") }})$. Phép quay là {% if about.kind == "quarter" %}một phần tư vòng{% elif about.kind == "half" %}nửa vòng{% else %}một góc khoảng ${{ about.deg }}^\circ${% endif %}, với ma trận

$$
R = {{ about.R | tex }}
$$

![Bên trái: bức ảnh của bạn và tâm $c$ của nó. Bên phải: các cột của $R$, nơi nó đưa $e_1$ và $e_2$ tới.](figure:your_image)

## Yêu cầu

Viết ma trận duy nhất $M$, ba hàng và ba cột, làm ba bước đó theo đúng thứ tự này, với $c$ và $R$ của bạn: $M$ nhân với $(x, y, 1)$ là nơi điểm ảnh tại $(x, y)$ đi tới, kèm số 1 ở dưới.

## Cần nộp

$M$, điền từng phần tử như khi bạn viết ra giấy, kể cả hàng cuối.

<!-- hints -->
Viết mỗi bước trong ba bước thành một ma trận ba hàng. Ma trận nào gặp điểm ảnh $(x, y, 1)$ trước tiên? Nó phải đứng ở đâu trong tích?

<!-- hint -->
Thử $M$ của bạn trước khi nộp. Phép quay quanh tâm giữ tâm ở nguyên chỗ. $M$ của bạn đưa $(c_x, c_y, 1)$ tới đâu?
<!-- /hints -->

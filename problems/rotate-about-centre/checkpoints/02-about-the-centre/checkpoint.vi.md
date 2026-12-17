---
title: Quay quanh tâm
label_M: "Ma trận $M$, ba hàng và ba cột, xoay bức ảnh quanh tâm $c = ({{ about.c | join(', ') }})$ của nó bằng phép quay $R = {{ about.R | tex }}$: điền từng phần tử như khi bạn viết ra giấy, kể cả hàng cuối"
---
Hãy xoay một bức ảnh bằng một ma trận quay và nhìn xem chuyện gì xảy ra. Một ma trận nhân với vectơ không thì ra vectơ không, nên gốc toạ độ không thể di chuyển. Trong một bức ảnh, gốc toạ độ là góc trên bên trái. Vậy bức ảnh xoay quanh góc đó, và phần lớn bức ảnh rời khỏi khung.

![Một bức ảnh rộng 8 điểm ảnh và cao 6, xoay $30^\circ$ chỉ bằng một ma trận quay (nét đứt: trước khi xoay).](figure:about_corner)

Một phép tăng cường dữ liệu (augmentation) muốn xoay quanh **tâm** của bức ảnh. Để làm vậy bạn cần một phép dịch, mà phép dịch không phải là ánh xạ tuyến tính, vì nó làm gốc toạ độ di chuyển. Không ma trận hai hàng hai cột nào làm được việc đó.

## Thêm một toạ độ

Cách sửa chính là cách mà *Normals, Areas and Lines Through Points* đã dùng cho điểm ảnh: viết điểm $(x, y)$ thành vectơ $(x, y, 1)$, gọi là **toạ độ thuần nhất** (homogeneous coordinates) của nó. Khi đó một ma trận ba hàng ba cột, có hàng cuối là $(0, 0, 1)$, làm một ánh xạ tuyến tính và một phép dịch cùng lúc:

$$
\begin{bmatrix} a & b & t_x \\ c & d & t_y \\ 0 & 0 & 1 \end{bmatrix} \begin{bmatrix} x \\ y \\ 1 \end{bmatrix} = \begin{bmatrix} a x + b y + t_x \\ c x + d y + t_y \\ 1 \end{bmatrix}
$$

Hãy nhìn từng phần. Khối bốn phần tử ở góc trên bên trái tác động lên $(x, y)$ như một ma trận vẫn làm. Cột cuối được cộng vào kết quả. Số 1 ở dưới cùng vẫn là 1, nên ma trận kế tiếp cùng loại nhận được điểm ở đúng dạng nó cần. Có hai trường hợp đặc biệt có tên riêng:

$$
T(v) = \begin{bmatrix} 1 & 0 & v_x \\ 0 & 1 & v_y \\ 0 & 0 & 1 \end{bmatrix} \qquad \qquad \begin{bmatrix} a & b & 0 \\ c & d & 0 \\ 0 & 0 & 1 \end{bmatrix}
$$

$T(v)$ là **phép tịnh tiến** (translation) theo vectơ $v$: nó đưa mọi điểm $q$ tới $q + v$. Ví dụ, $T(v)$ với $v = (2, -1)$ đưa $(5, 5)$ tới $(7, 4)$. Ma trận thứ hai là một ánh xạ tuyến tính của mặt phẳng viết với ba hàng và ba cột: nó không dịch gì cả.

Giờ phép dịch cũng là một ma trận, nên bạn nối các bước của cả hai loại như ở checkpoint 1: bằng phép nhân.

## Quay quanh tâm, trong ba bước

Đây là kế hoạch, trên bức ảnh nhỏ ở trên. Tâm của nó là $c = (4, 3)$.

1. Dịch bức ảnh sao cho tâm của nó tới gốc toạ độ.
2. Xoay nó quanh gốc toạ độ bằng ma trận quay.
3. Dịch nó trở lại, sao cho tâm về đúng chỗ cũ.

![Ba bước trên bức ảnh 8 x 6, với một phép quay $30^\circ$. Điểm màu xanh lục là tâm.](figure:three_steps)

## Bức ảnh của bạn

Bức ảnh của bạn dùng toạ độ điểm ảnh: $x$ hướng sang phải, $y$ hướng xuống, gốc toạ độ ở góc trên bên trái. Tâm của nó là điểm $c = ({{ about.c | join(", ") }})$. Phép quay là {% if about.kind == "quarter" %}một phần tư vòng{% elif about.kind == "half" %}nửa vòng{% else %}một phép quay khoảng ${{ about.deg }}^\circ${% endif %}, với ma trận

$$
R = {{ about.R | tex }}
$$

![Bên trái: bức ảnh của bạn và tâm $c$ của nó. Bên phải: các cột của $R$, nơi nó đưa $e_1$ và $e_2$ (mờ) tới.](figure:your_image)

Riêng $R$ thì xoay quanh gốc toạ độ. Bạn muốn ba bước ở trên, với $c$ và $R$ của bạn.

## Yêu cầu

Viết ma trận duy nhất $M$, ba hàng và ba cột, làm ba bước đó theo đúng thứ tự này: $M$ nhân với $(x, y, 1)$ là nơi điểm ảnh tại $(x, y)$ đi tới, kèm số 1 ở dưới.

## Cần nộp

$M$, điền từng phần tử như khi bạn viết ra giấy: biểu mẫu hiện ba hàng, mỗi hàng ba ô, và bạn gõ hàng cuối như các hàng khác.

---
title: Phần dọc theo một hướng
label_p: "Hình chiếu $p$ của $v = {{ v | tex }}$ lên $d = {{ d | tex }}$"
---
## Cái bóng trên một đường thẳng

Hướng $d$ vẽ ra một đường thẳng đi qua gốc toạ độ: tất cả các bội $c\,d$. Cho ánh sáng chiếu vuông góc xuống đường thẳng đó, và vectơ $v$ đổ một cái bóng lên nó. Cái bóng đó là **hình chiếu** (projection) $p$ của $v$ lên $d$. Phần còn lại của $v$ là $r$, vuông góc với đường thẳng, nên [tích vô hướng (dot product)](concept:dot-product) của nó với $d$ bằng 0:

$$
v = p + r, \qquad p = c\,d \ \text{ với một số } c \text{ nào đó}, \qquad r \cdot d = 0
$$

![Một ví dụ: $v = (3, 4)$ và $d = (2, 0)$. Bóng của $v$ là $p = (3, 0)$ (tím), và phần còn lại là $r = (0, 4)$ (xanh lá).](figure:split_idea)

## Các vectơ của bạn

$$
v = {{ v | tex }} \qquad d = {{ d | tex }}
$$

![$v$ (cam) và $d$ (xanh dương) của bạn, và đường thẳng qua gốc toạ độ dọc theo $d$.{% if dim == 3 %} Các đường nét đứt nối mỗi điểm với sàn, tức mặt phẳng $z = 0$.{% endif %}](figure:your_vectors)

## Cần nộp

Hình chiếu $p$ của $v$ lên $d$. Gõ trên một dòng; nếu đáp số có nhiều thành phần, hãy cách chúng bằng dấu cách, toạ độ thứ nhất đứng trước.

<!-- hints -->
Chỉ còn thiếu số $c$, và chính góc vuông xác định nó. Bạn có viết được điều kiện ấy sao cho $c$ là ẩn duy nhất không?

<!-- hint -->
Viết $r$ thành $v - c\,d$, thay vào $r \cdot d = 0$ rồi giải ra $c$. Vectơ $d$ của bạn không có độ dài 1, và cũng không cần như vậy: bạn không phải tính góc hay căn bậc hai nào.
<!-- /hints -->

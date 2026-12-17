---
title: Phần dọc theo một hướng
label_p: "Hình chiếu $p$ của $v = {{ v | tex }}$ lên $d = {{ d | tex }}$"
---
## Cái bóng trên một đường thẳng

Hãy nhìn hình. Hướng $d$ vẽ ra một đường thẳng đi qua gốc toạ độ: tất cả các bội $c\,d$. Bây giờ cho ánh sáng chiếu xuống đường thẳng đó theo góc vuông. Vectơ $v$ đổ một cái bóng lên đường thẳng. Cái bóng đó là **hình chiếu** (projection) của $v$ lên $d$, và ta gọi nó là $p$.

![Một ví dụ: $v = (3, 4)$ và $d = (2, 0)$. Bóng của $v$ là $p = (3, 0)$ (tím). Phần còn lại, $r = (0, 4)$ (xanh lá), vuông góc với đường thẳng.](figure:split_idea)

Vậy bạn có thể tới đầu mút của $v$ bằng hai bước. Đầu tiên đi dọc đường thẳng tới đầu mút của $p$. Sau đó đi thẳng ra khỏi đường thẳng, theo góc vuông: bước đó là $r$.

$$
v = p + r, \qquad p = c\,d \ \text{ với một số } c \text{ nào đó}, \qquad r \cdot d = 0
$$

Chỉ có đúng một cặp $p$, $r$ như vậy. Đầu mút của $p$ cũng là điểm của đường thẳng gần đầu mút của $v$ nhất.

Trong ví dụ, đường thẳng là trục $x$, nên dễ thấy cái bóng. Đường thẳng của bạn thì nghiêng.

## Các vectơ của bạn

$$
v = {{ v | tex }} \qquad d = {{ d | tex }}
$$

![$v$ (cam) và $d$ (xanh dương) của bạn, và đường thẳng qua gốc toạ độ dọc theo $d$.{% if dim == 3 %} Các đường nét đứt nối mỗi điểm với sàn, tức mặt phẳng $z = 0$, thẳng phía trên hoặc phía dưới nó.{% endif %}](figure:your_vectors)

## Cần nộp

Hình chiếu $p$ của $v$ lên $d$. Gõ trên một dòng; nếu đáp số có nhiều thành phần, hãy cách chúng bằng dấu cách, toạ độ thứ nhất đứng trước.

## Ghi chú

- $d$ của bạn không có độ dài 1, và không chỗ nào ở đây đòi hỏi điều đó.
- Bạn có thể tự kiểm tra trước khi nộp: lấy $v$ trừ đi $p$, phần còn lại phải vuông góc với $d$.

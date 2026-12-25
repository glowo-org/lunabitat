---
title: Ba máy ảnh
label_Ap: "Giả nghịch đảo $A^+$ của $A = {{ A | tex }}$, ma trận sao cho $A^+ b$ là điểm bình phương tối thiểu với mọi $b$: hai hàng, mỗi hàng ba phần tử"
label_X: "Điểm $A^+ b$ với $b = {{ b | tex }}$: $x$ ở ô trên, $y$ ở ô dưới"
---
Trong cảnh nhìn từ trên xuống, ba máy ảnh nhìn vào điểm của bạn. Mỗi hàng của $A$ là một máy ảnh, và $b$ chứa ba số đọc (reading):

$$
A = {{ A | tex }} \qquad b = {{ b | tex }}
$$

![Ba máy ảnh của bạn: máy ảnh 1 xanh dương, máy ảnh 2 cam, máy ảnh 3 xanh mòng két. Mỗi đường thẳng chứa những điểm mà máy ảnh của nó sẽ cho đúng số đọc đã có. Hình máy ảnh nhỏ ở một đầu cho biết nó đứng ở phía nào.](figure:three_cameras)

Có ba phương trình cho hai ẩn, và số đọc nào cũng có một chút nhiễu (noise): ba đường thẳng không cùng đi qua một điểm. Vì vậy không điểm nào cho ra các số đọc này. Bạn lấy điểm cho ra các số gần với chúng nhất, điểm bình phương tối thiểu (least squares). Nó là nghiệm của hệ phương trình chuẩn (normal equations):

$$
A^\top A\,X = A^\top b
$$

Các máy ảnh của bạn nhìn theo ba hướng khác nhau, nên hệ này có đúng một nghiệm với mọi $b$. Có một ma trận cho ra nghiệm đó, cùng một ma trận cho mọi $b$: **giả nghịch đảo (pseudo-inverse)** của $A$, viết là $A^+$ và đọc là "A cộng". Với một ma trận có các cột độc lập, như ma trận của bạn, đó là ma trận sao cho $A^+ b$ là điểm bình phương tối thiểu, dù $b$ là gì.

## Cần nộp

- $A^+$: hai hàng, mỗi hàng ba phần tử. Hầu hết các phần tử là phân số: gõ phân số như `5/11`.
- Điểm $A^+ b$: $x$ ở ô trên, $y$ ở ô dưới.

<!-- hints -->
Khi $X$ đứng một mình, cái gì đứng trước $b$?

<!-- hint -->
Cái gì hoàn tác ma trận đứng trước $X$?
<!-- /hints -->

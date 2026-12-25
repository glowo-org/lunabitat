---
title: Phép biến dạng kéo giãn nhiều nhất và ít nhất bao nhiêu
label_G: "$G = A^\top A$ với $A = {{ A | tex }}$, từng phần tử như khi viết trên giấy"
label_sigmas: "Các trị kỳ dị của $A = {{ A | tex }}$: hệ số kéo giãn lớn nhất $\sigma_1$ ở ô trên, hệ số kéo giãn nhỏ nhất $\sigma_2$ ở ô dưới"
---
Đây là phép biến dạng (warp) giữa hai lần nhìn mảnh ảnh của bạn:

$$
A = {{ A | tex }}
$$

Lấy một bước có độ dài 1 trong ảnh thứ nhất: một vectơ đơn vị $x$. Trong ảnh thứ hai, nó là bước $Ax$. Độ dài mới $\lVert Ax \rVert$ cho biết phép biến dạng **kéo giãn (stretch)** hướng của $x$ bao nhiêu lần.

![Đường tròn đơn vị chứa mọi bước có độ dài 1; hai mũi tên ngắn là $e_1 = (1, 0)$ và $e_2 = (0, 1)$. Các cột của $A$ là nơi hai bước này rơi xuống: $Ae_1$ (xanh dương) và $Ae_2$ (cam).](figure:your_columns)

Hai hệ số kéo giãn đã có sẵn trong ma trận. Các cột của $A$ là $Ae_1$ và $Ae_2$, nên phép biến dạng của bạn kéo giãn $e_1$ với hệ số ${{ w_col1 }}$ và $e_2$ với hệ số ${{ w_col2 }}$. Có một hướng khác bị kéo giãn nhiều hơn cả hai, và một hướng khác nữa bị kéo giãn ít hơn cả hai.

Hệ số kéo giãn lớn nhất và nhỏ nhất có tên riêng. Chúng là các **trị kỳ dị (singular value)** của $A$, viết là $\sigma_1 \ge \sigma_2$:

$$
\sigma_1 = \text{giá trị lớn nhất của } \lVert Ax \rVert, \qquad \sigma_2 = \text{giá trị nhỏ nhất của } \lVert Ax \rVert, \qquad \text{với mọi } x \text{ có } \lVert x \rVert = 1
$$

Độ dài có căn bậc hai bên trong, nên hãy làm việc với bình phương của nó: $\lVert Ax \rVert^2 = (Ax) \cdot (Ax)$.

## Nhiệm vụ

1. Tính $G = A^\top A$, tức chuyển vị (transpose) của $A$ nhân với $A$.
2. Tìm hai trị kỳ dị của $A$.

## Cần nộp

- $G$: hai hàng, mỗi hàng hai ô, từng phần tử như khi viết trên giấy.
- Các trị kỳ dị: $\sigma_1$, hệ số kéo giãn lớn nhất, ở ô trên và $\sigma_2$ ở ô dưới. Với ma trận $A$ của bạn, cả hai đều là số nguyên.

<!-- hints -->
Bạn có thấy $G$ nằm trong $(Ax) \cdot (Ax)$ không?

<!-- hint -->
Sai số nào trong *Bowl, Trough or Saddle* trông giống thế này?
<!-- /hints -->

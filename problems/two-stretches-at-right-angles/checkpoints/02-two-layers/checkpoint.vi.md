---
title: Hai lớp
label_L1: "$L_1 = \lambda_1\, q_1 q_1^\top$, lớp của trị riêng lớn hơn của $M = {{ M | tex }}$, từng phần tử"
label_L2: "$L_2 = \lambda_2\, q_2 q_2^\top$, lớp của trị riêng nhỏ hơn của $M$, từng phần tử"
---
Bạn đã biết $M$ làm gì dọc theo hai hướng. Nó kéo giãn $q_1$ với hệ số $\lambda_1$, và $q_2$ với hệ số $\lambda_2$:

$$
\lambda_1 = {{ lam1 }}: \quad q_1 = {{ q1_tex }} \qquad\qquad \lambda_2 = {{ lam2 }}: \quad q_2 = {{ q2_tex }}
$$

![$q_1$ (xanh dương) và $q_2$ (cam) của bạn: hai vectơ đơn vị vuông góc với nhau. Đường tròn nét đứt có bán kính 1.](figure:your_directions)

Riêng một hướng đóng góp bao nhiêu vào $M$? Muốn thấy điều đó, hãy dựng một ma trận từ chính hướng ấy. Công cụ là một cột nhân với một hàng, theo đúng thứ tự này.

**Tích ngoài (outer product).** Một hàng nhân một cột, $q^\top q$, là một con số: tích vô hướng (dot product) $q \cdot q$. Một cột nhân một hàng, $q\,q^\top$, là một ma trận. Phần tử của nó ở hàng $i$, cột $j$ là $q_i\,q_j$:

$$
q = \begin{bmatrix} 3/5 \\ 4/5 \end{bmatrix}: \qquad q\,q^\top = \begin{bmatrix} 3/5 \\ 4/5 \end{bmatrix} \begin{bmatrix} 3/5 & 4/5 \end{bmatrix} = \begin{bmatrix} 9/25 & 12/25 \\ 12/25 & 16/25 \end{bmatrix}
$$

Một **lớp (layer)** của $M$ là tích ngoài của một vectơ riêng (eigenvector) đơn vị với chính nó, nhân với trị riêng (eigenvalue) của nó. $M$ có hai lớp:

$$
L_1 = \lambda_1\, q_1 q_1^\top \qquad\qquad L_2 = \lambda_2\, q_2 q_2^\top
$$

## Cần nộp

$L_1$ và $L_2$, mỗi ma trận hai hàng, mỗi hàng hai ô. Trong chúng không còn căn bậc hai nào: mọi phần tử đều là số nguyên hoặc phân số, và phân số gõ như `7/3`.

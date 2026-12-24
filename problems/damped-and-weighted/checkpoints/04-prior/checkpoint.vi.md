---
title: Tiên nghiệm từ khung hình trước
label_flow: "Luồng của cửa sổ trên cạnh của bạn, hãm với $\lambda = {{ k4.lam }}$ về phía tiên nghiệm $f_0 = {{ k4.prior_pair }}$: $u$ ở ô trên, $v$ ở ô dưới"
---
Trong phép hãm (damping), các điểm ảnh giả nói $u = 0$ và $v = 0$. Đó là một phán đoán có từ trước khi nhìn vào bất kỳ điểm ảnh nào: "cửa sổ không di chuyển". Một phán đoán như vậy gọi là **tiên nghiệm (prior)**.

Bộ theo dõi (tracker) có một tiên nghiệm tốt hơn. Nó vừa theo dõi chính điểm này ở khung hình trước, và các vật hiếm khi đổi chuyển động từ khung hình này sang khung hình kế tiếp. Vậy hãy để các điểm ảnh giả nói "cửa sổ di chuyển như lần trước".

## Một $b$ khác cho các điểm ảnh giả

Gọi luồng (flow) của khung hình trước là $f_0 = (u_0, v_0)$. Bây giờ hai điểm ảnh giả nói $u = u_0$ và $v = v_0$, vẫn với trọng số (weight) $\lambda$. Gradient của chúng không đổi, nên ma trận vẫn được cộng $\lambda$ vào đường chéo như trước. Chỉ có $b$ của chúng thay đổi. Theo quy tắc của checkpoint 1, mỗi hàng cộng vào vế phải tích của trọng số, $b$ và gradient của nó:

$$
(A^\top A + \lambda I)\,f = A^\top b + \lambda\,f_0
$$

Nghiệm của hệ này làm cho $\sum_i e_i^2 + \lambda\,\lVert f - f_0 \rVert^2$ nhỏ nhất có thể: bây giờ cái giá phải trả là cho khoảng cách tới tiên nghiệm.

Lấy lại ví dụ nhỏ của checkpoint 2, với $\lambda = 2$ và tiên nghiệm $f_0 = (5, -1)$. Vế phải trở thành $(14, 14) + 2 \cdot (5, -1) = (24, 12)$:

$$
\begin{bmatrix} 7 & 5 \\ 5 & 7 \end{bmatrix} f = \begin{bmatrix} 24 \\ 12 \end{bmatrix} \qquad f = \begin{bmatrix} \tfrac{9}{2} \\[0.35em] -\tfrac{3}{2} \end{bmatrix}
$$

## Trở lại cửa sổ trên cạnh

Cửa sổ trên cạnh (edge) của bạn ở checkpoint 2, cửa sổ mà dữ liệu không quyết định được, có

$$
A^\top A = {{ k4.N | tex }} \qquad A^\top b = {{ k4.r | tex }}
$$

Ở khung hình trước, điểm này đã di chuyển $f_0 = {{ k4.prior_pair }}$.

![Cửa sổ trên cạnh của bạn trong mặt phẳng luồng: ba đường thẳng song song của các điểm ảnh, và tiên nghiệm $f_0$, tức luồng của khung hình trước, vẽ thành một điểm.](figure:edge_prior)

## Cần nộp

Luồng của cửa sổ trên cạnh của bạn, hãm về phía tiên nghiệm $f_0 = {{ k4.prior_pair }}$ với $\lambda = {{ k4.lam }}$: $u$ ở ô trên, $v$ ở ô dưới. $\lambda$ này không phải là $\lambda$ của checkpoint 2.

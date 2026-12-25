## Một lớp có thể mang dấu trừ

Chỉ cần nhân, và mỗi vectơ riêng (eigenvector) cho thấy trị riêng (eigenvalue) của nó:

$$
K a = {{ four.Ka | tex }} = {{ four.la }}\,a \qquad\qquad K b = {{ four.Kb | tex }} = {{ four.lb }}\,b
$$

Một ma trận đối xứng (symmetric matrix) là tổng các lớp (layer) $\lambda\,q q^\top$ của nó, với $q$ là vectơ riêng có độ dài 1, như trong *Two Stretches at Right Angles*. Kernel của bạn có hai lớp, vì trị riêng thứ ba của nó bằng 0.

![Kernel của bạn là tổng của hai lớp. Ô sáng là dương, ô tối hơn là âm, và ô có màu ở khoảng giữa là 0.](figure:kernel_layers)

Đây cũng là các lớp trong phân tích trị kỳ dị (singular value decomposition) của nó. Trị kỳ dị (singular value) không bao giờ âm, nên một trị riêng âm phải chuyển dấu của nó sang một trong hai vectơ: $\lambda\,q q^\top = \lvert \lambda \rvert\,(-q)\,q^\top$, với $u = -q$ và $v = q$.

**Với ma trận đối xứng, $\sigma = \lvert \lambda \rvert$**, như *Turn, Stretch, Turn* đã nói. Lớp mạnh hơn là lớp có trị riêng với độ lớn lớn hơn. Với kernel của bạn, đó là ${{ four.lam1 }}$, ứng với vectơ riêng ${{ four.strong }}$. Chia cho ${{ four.strong }} \cdot {{ four.strong }} = {{ four.n1 }}$, một lần cho cả hai bản của ${{ four.strong }}$, để mỗi bản có độ dài 1:

$$
K_1 = \frac{ {{ four.lam1 }} }{ {{ four.n1 }} }\; {{ four.strong }}\,{{ four.strong }}^\top = {{ four.K1 | tex }}, \qquad \lVert K - K_1 \rVert_F = \lvert {{ four.lam2 }} \rvert = {{ four.size2 }}
$$

## Lỗi hay gặp

Lỗi hay gặp là giữ lớp của ${{ four.lam2 }}$, vì ${{ four.lam2 }}$ là số lớn hơn. Lớp đó lại là lớp yếu hơn: kernel ấy cách $K$ một khoảng ${{ four.size1 }}$, chứ không phải ${{ four.size2 }}$.

Một lỗi khác là viết $\lvert \lambda \rvert\,q q^\top$: dấu trừ bị mất, và mọi phần tử đều sai dấu.

## Hai lượt cho chín trọng số

$K_1$ là một số nhân với ${{ four.strong }}\,{{ four.strong }}^\top$. Vậy hãy lọc mọi hàng với ${{ four.strong }}^\top$, lọc mọi cột với ${{ four.strong }}$, rồi nhân với ${{ four.factor }}$.

Cũng cách cắt này dẫn tới một kernel có thể bạn đã biết:

![Kernel làm mờ hình dấu cộng là tổng của hai lớp. Ở đây cũng vậy, ô có màu ở khoảng giữa là 0.](figure:plus_blur)

Kernel làm mờ (blur) hình dấu cộng có các trị riêng $6$ và $-3$. Lớp thứ nhất của nó là cột $(1, 2, 1)$ nhân hàng $(1, 2, 1)$: kernel nhị thức (binomial kernel), mà `cv2.GaussianBlur` dùng, sau khi chia cho 16, cho cỡ 3×3 với sigma bằng 0.

## Luyện gì tiếp theo

Các lớp không chỉ giúp một bảng số nhỏ đi. Đổi mỗi $\sigma$ khác 0 thành $1/\sigma$ và đổi chỗ $u_i$ với $v_i$, thì các lớp đảo ngược được ma trận tới mức có thể đảo ngược. *The Nearest Thing to an Inverse* nói về điều đó.

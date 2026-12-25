---
title: Gần như cùng một hướng
label_X: "Điểm $A^+ b$ với các số đọc nhận được, $b = {{ k4.b | tex }}$: $x$ ở ô trên, $y$ ở ô dưới"
label_Xcut: "Đáp án đã cắt $V\,\Sigma^+_{\text{cut}}\,U^\top b$, với 0 ở chỗ của $\frac{1}{\sigma_2}$: $x$ ở ô trên, $y$ ở ô dưới"
---
Trong cảnh nhìn từ trên xuống, hai máy ảnh nhìn vào điểm của bạn. Chúng đứng gần nhau: hai đường ngắm (line of sight) của chúng chỉ lệch nhau ${{ k4.angle }}°$. Đây là ma trận của chúng, đã được phân tích sẵn bằng SVD:

$$
A = {{ k4.A | tex }} = U\,\Sigma\,V^\top
$$

$$
U = \tfrac15 {{ U5 | tex }} \qquad \Sigma = \begin{bmatrix} 5 & 0 \\ 0 & \tfrac{1}{10} \end{bmatrix} \qquad V = \tfrac15 {{ V5 | tex }}
$$

Lần này bạn biết trước sự thật. Điểm nằm ở $X_0 = ({{ k4.X0 | join(',\\ ') }})$, và các máy ảnh chính xác sẽ có số đọc (reading) $b_0 = A X_0 = ({{ k4.b0 | join(',\\ ') }})$.

![Hai máy ảnh của bạn, với các đường thẳng của số đọc chính xác $b_0$ (máy ảnh 1 xanh dương, máy ảnh 2 cam). Chúng cắt nhau tại $X_0$, theo một góc rất hẹp.](figure:close_cameras)

Nhưng máy ảnh 1 đọc {{ k4.way[0] }} ${{ k4.off[0] }}$ và máy ảnh 2 đọc {{ k4.way[1] }} ${{ k4.off[1] }}$. Các số đọc nhận được là

$$
b = {{ k4.b | tex }}
$$

Giả nghịch đảo (pseudo-inverse) cho một đáp án, $A^+ b$, như ở bước trước. Còn một cách trả lời thứ hai. $\sigma_2$ rất nhỏ so với $\sigma_1$, nên bạn có thể quyết định không tin nó, và **cắt (cut)** nó đi: coi nó là 0, và viết 0 vào chỗ của $\frac{1}{\sigma_2}$. Gọi kết quả là $\Sigma^+_{\text{cut}}$.

## Cần nộp

Cả hai đáp án đều tính cho các số đọc nhận được, $b$, không phải cho $b_0$.

- Điểm $A^+ b$: $x$ ở ô trên, $y$ ở ô dưới.
- Đáp án đã cắt, $V\,\Sigma^+_{\text{cut}}\,U^\top b$, theo cùng thứ tự.

Mỗi số là số nguyên hoặc có một chữ số sau dấu chấm.

<!-- hints -->
$U^\top$ biến $b$ thành gì?
<!-- /hints -->

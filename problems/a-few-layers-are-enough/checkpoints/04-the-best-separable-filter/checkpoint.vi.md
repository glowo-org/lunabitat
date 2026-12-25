---
title: Bộ lọc tách được tốt nhất
label_K1: "$K_1$: kernel một lớp gần $K = {{ kernel.K | tex }}$ nhất theo chuẩn Frobenius, từng phần tử một"
label_err: "$\lVert K - K_1 \rVert_F$: khoảng cách từ $K$ tới $K_1$, một số"
---
Một [bộ lọc (filter)](concept:cross-correlation) có kernel là một lớp (layer), $K = c\,r^\top$, được gọi là **tách được (separable)**. Nó chạy thành hai lượt (pass): lọc mọi hàng của ảnh với $r^\top$, rồi lọc mọi cột của kết quả với $c$. Với kernel 3×3, mỗi điểm ảnh chỉ tốn 6 phép nhân thay vì 9. Với kernel 15×15 của một phép làm mờ (blur), như trong *Separable Gaussian Blur*, con số đó là 30 thay vì 225.

Kernel của bạn không phải là một lớp:

$$
K = {{ kernel.K | tex }}
$$

![Kernel của bạn. Ô sáng là trọng số dương, ô tối hơn là trọng số âm, và ô có màu ở khoảng giữa là 0.](figure:your_kernel)

Vì vậy không có hai lượt nào như thế làm được đúng việc của nó. Nhưng một kernel tách được có thể thay thế cho nó: kernel một lớp gần $K$ nhất.

$K$ là ma trận đối xứng (symmetric), nên các vectơ riêng (eigenvector) của nó vuông góc với nhau. Hai trong số đó được cho sẵn, với các phần tử nguyên và độ dài khác 1:

$$
a = {{ kernel.a | tex }} \qquad b = {{ kernel.b | tex }}
$$

Trị riêng (eigenvalue) thứ ba của $K$ là 0.

## Cần nộp

- $K_1$: kernel một lớp gần $K$ nhất theo chuẩn Frobenius (Frobenius norm). Ba hàng, mỗi hàng ba phần tử, mỗi phần tử là một số nguyên hoặc một phân số.
- $\lVert K - K_1 \rVert_F$: khoảng cách từ kernel của bạn tới $K_1$, tức căn bậc hai của tổng bình phương chín hiệu.

<!-- hints -->
$a$ và $b$ cho những lớp nào của $K$?

<!-- hint -->
Bỏ đi một lớp thì còn cách $K$ bao xa?
<!-- /hints -->

---
title: Lớp tốt nhất
label_A1: "$A_1 = \sigma_1\,u_1 v_1^\top$, lớp thứ nhất của $A = {{ photo.A | tex }}$, từng phần tử một"
label_err2: "$\lVert A - A_1 \rVert_F^2$: tổng bình phương của sáu hiệu giữa các điểm ảnh của $A$ và của $A_1$"
label_kept: "$\lVert A_1 \rVert_F^2 \,/\, \lVert A \rVert_F^2$: tỉ lệ của mảnh ảnh mà lớp thứ nhất giữ lại, một phân số như 2/5"
---
Mảnh ảnh (patch) cắt từ một bức ảnh thật không phải là một lớp (layer): các hàng của nó không phải là bội của cùng một hàng. Bạn vẫn có thể chỉ giữ một lớp thay cho nó, nếu chọn đúng lớp gần mảnh ảnh nhất.

**Các lớp của một ma trận bất kỳ.** *Turn, Stretch, Turn* viết một ma trận thành $A = U \Sigma V^\top$. Khi nhân ra, tích này là một tổng các lớp, mỗi trị kỳ dị (singular value) một lớp, số lớn nhất đứng đầu. Ma trận có hai hàng thì có hai lớp:

$$
A = \sigma_1\,u_1 v_1^\top + \sigma_2\,u_2 v_2^\top, \qquad \sigma_1 \ge \sigma_2 \ge 0
$$

Ở đây $u_i$ là cột $i$ của $U$ và $v_i$ là cột $i$ của $V$, cả hai đều có độ dài 1. **Lớp thứ nhất** là $A_1 = \sigma_1\,u_1 v_1^\top$.

**Hai mảnh ảnh cách nhau bao xa.** Lấy hiệu của chúng theo từng điểm ảnh, bình phương mỗi hiệu, cộng các bình phương lại rồi lấy căn bậc hai. Đây là độ dài của hiệu, như trong *The Transpose Leads Back*. Nó được viết là $\lVert A - B \rVert_F$, gọi là **chuẩn Frobenius (Frobenius norm)** của $A - B$. Tương tự, $\lVert A \rVert_F$ là căn bậc hai của tổng bình phương các điểm ảnh của một mảnh ảnh.

Trong tất cả các lớp có thể có, $A_1$ là lớp gần $A$ nhất theo chuẩn này. Trang sau checkpoint này cho thấy vì sao.

## Mảnh ảnh của bạn

$$
A = {{ photo.A | tex }}
$$

![Mảnh ảnh của bạn: hai hàng, mỗi hàng ba điểm ảnh.](figure:photo_patch)

Với mảnh ảnh của bạn, $\sigma_1^2$ và $\sigma_2^2$ là số nguyên.

## Cần nộp

- $A_1$: hai hàng, mỗi hàng ba phần tử. Trong đó không còn căn bậc hai nào: mỗi phần tử là một số nguyên hoặc một phân số.
- $\lVert A - A_1 \rVert_F^2$: bình phương khoảng cách từ mảnh ảnh của bạn tới lớp thứ nhất của nó. Vì đã bình phương nên không phải lấy căn.
- $\lVert A_1 \rVert_F^2 \,/\, \lVert A \rVert_F^2$: tỉ lệ của mảnh ảnh mà lớp thứ nhất giữ lại, một số từ 0 đến 1.

<!-- hints -->
$A$ và $A^\top$ nhân được theo hai thứ tự.

<!-- hint -->
Mỗi cột của $A_1$ là một cái bóng. Trên đường thẳng nào?
<!-- /hints -->

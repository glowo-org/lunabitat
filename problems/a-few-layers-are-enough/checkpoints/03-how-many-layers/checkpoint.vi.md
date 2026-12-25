---
title: Bao nhiêu lớp
label_pixel: "Điểm ảnh ở hàng {{ stack.at[0] }}, cột {{ stack.at[1] }} của $A_2 = \sigma_1\,u_1 v_1^\top + \sigma_2\,u_2 v_2^\top$, hình gồm hai lớp"
label_errs: "Các khoảng cách $\lVert A - A_1 \rVert_F$, $\lVert A - A_2 \rVert_F$ và $\lVert A - A_3 \rVert_F$, từ trên xuống dưới: số chính xác, căn bậc hai gõ như sqrt(29)"
---
Một mảnh ảnh (patch) có bốn hàng và bốn cột thì có bốn lớp (layer). Giữ cả bốn thì bạn có đúng mảnh ảnh. Chỉ giữ vài lớp đầu thì bạn có một hình gần giống nó. Gần đến mức nào?

**Mảnh ảnh được lưu thành các lớp.** Mảnh ảnh của bạn được lưu dưới dạng phân tích trị kỳ dị (singular value decomposition) của nó: bốn trị kỳ dị (singular value), cùng các vectơ đơn vị $u_i$ và $v_i$ là các cột của $U$ và của $V$.

$$
\sigma_1 = {{ stack.sigma[0] }}, \quad \sigma_2 = {{ stack.sigma[1] }}, \quad \sigma_3 = {{ stack.sigma[2] }}, \quad \sigma_4 = {{ stack.sigma[3] }}
$$

$$
U = \frac12 {{ stack.U | tex }} \qquad V = \frac12 {{ stack.V | tex }}
$$

Lớp $i$ là $\sigma_i\,u_i v_i^\top$, và bốn lớp cộng lại thành mảnh ảnh:

![Mảnh ảnh $A$ của bạn: tổng của bốn lớp.](figure:stored_patch)

**Ít lớp hơn.** $A_k$ chỉ là tổng của $k$ lớp đầu tiên:

$$
A_k = \sigma_1\,u_1 v_1^\top + \dots + \sigma_k\,u_k v_k^\top
$$

Vậy $A_4$ chính là mảnh ảnh. Khoảng cách giữa hai mảnh ảnh là chuẩn Frobenius (Frobenius norm) của hiệu của chúng, như ở bước trước: căn bậc hai của tổng bình phương hiệu các điểm ảnh.

## Cần nộp

- Điểm ảnh ở hàng {{ stack.at[0] }}, cột {{ stack.at[1] }} của $A_2$, hình gồm hai lớp. Nếu nó không phải là số nguyên, hãy gõ dạng số thập phân hoặc phân số: một nửa là `0.5` hoặc `1/2`.
- Ba khoảng cách $\lVert A - A_1 \rVert_F$, $\lVert A - A_2 \rVert_F$ và $\lVert A - A_3 \rVert_F$, từ trên xuống dưới. Mỗi khoảng cách là số chính xác: một số nguyên, hoặc một căn bậc hai gõ như `sqrt(29)` hay `3*sqrt(7)`.

<!-- hints -->
Trong $A - A_k$ còn lại những lớp nào?

<!-- hint -->
Góc giữa hai lớp, coi mỗi lớp là một vectơ 16 điểm ảnh?
<!-- /hints -->

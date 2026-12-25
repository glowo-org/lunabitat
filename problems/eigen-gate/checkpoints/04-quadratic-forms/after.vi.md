## Mặt cong dọc theo các trục của riêng nó

Nhân ra, dạng toàn phương (quadratic form) là $d^\top N\, d = a\,u^2 + 2b\,uv + c\,v^2$, với $b$ ở cả hai góc của $N$. Phép dịch (shift) $(1, 0)$ chỉ để lại $a = {{ E10 }}$, và $(0, 1)$ chỉ để lại $c = {{ E01 }}$. Tại $(1, 1)$ thì có đủ cả ba số hạng, nên $2b = {{ sh.left_sum }} = {{ sh.twice_b }}$:

$$
N = {{ sh.N | tex }}
$$

Các trị riêng (eigenvalue) của nó đến từ $\det(N - \lambda I) = {{ sh.poly_n }} = {{ sh.factored_n }}$: đó là $\lambda_1 = {{ sh.n1 }}$ và $\lambda_2 = {{ sh.n2 }}$.

Bây giờ hãy đo phép dịch dọc theo các vectơ riêng (eigenvector) đơn vị của $N$, ở đây cũng gọi là $q_1$ và $q_2$: $d = s\,q_1 + t\,q_2$. Khi đó số hạng chéo (cross term) biến mất:

$$
E(d) = \lambda_1 s^2 + \lambda_2 t^2 = {{ sh.form_st }}
$$

**Sai số nhỏ nhất.** Phép dịch có độ dài 1 thì có $s^2 + t^2 = 1$, nên sai số của nó là ${{ sh.n1 }}$ và ${{ sh.n2 }}$ trộn với nhau. Nó nhỏ nhất khi $s = 0$: khi đó $E = \lambda_2 = {{ sh.n2 }}$, với phép dịch dọc theo $q_2$.

**Hình elip.** Nếu chỉ đi dọc theo $q_2$, sai số lên tới ${{ k }}$ tại $t = \sqrt{ {{ k }} / {{ sh.n2 }} } = {{ sh.long }}$. Nếu chỉ đi dọc theo $q_1$, nó lên tới đó tại $s = \sqrt{ {{ k }} / {{ sh.n1 }} } = {{ sh.short }}$. Đó là hai bán trục (half-axis){% if sh.long_decimal %}; trong biểu mẫu, `{{ sh.long_typed }}` là bán trục dài, khoảng {{ sh.long_decimal }}{% elif sh.short_decimal %}; trong biểu mẫu, `{{ sh.short_typed }}` là bán trục ngắn, khoảng {{ sh.short_decimal }}{% endif %}.

![Hình elip $E(d) = {{ k }}$ (xanh lá). Bán trục dài (cam) nằm dọc theo $q_2$, bán trục ngắn (xanh dương) dọc theo $q_1$.](figure:error_ellipse)

Giả sử chỉ riêng nhiễu (noise) đã có thể làm sai số lớn tới ${{ k }}$. Khi đó, bộ theo dõi (tracker) không phân biệt được phép dịch nào bên trong hình elip này với không dịch gì cả. Nó biết vị trí của mảnh ảnh (patch) kém chính xác nhất dọc theo trục dài, nơi sai số tăng chậm.

Lỗi hay gặp ở đây là lấy $\sqrt{\lambda_1} = {{ sh.root1 }}$ và $\sqrt{\lambda_2} = {{ sh.root2 }}$ làm hai bán trục. Thử lại xem: một bước dài ${{ sh.root1 }}$ dọc theo $q_1$ gây ra sai số $\lambda_1 \cdot \lambda_1 = {{ sh.cost }}$, không phải ${{ k }}$. Trị riêng lớn nghĩa là sườn dốc của mặt cong, nên nó ứng với bán trục ngắn, $\sqrt{k / \lambda_1}$.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Bowl, Trough or Saddle*.

## Tiếp theo

Thêm một câu hỏi nữa về tensor cấu trúc (structure tensor) $M$ của checkpoint 3.

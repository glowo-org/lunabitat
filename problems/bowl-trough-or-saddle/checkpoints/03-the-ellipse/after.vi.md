## Trị riêng nhỏ cho trục dài

Dọc theo các trục của riêng nó, dạng toàn phương (quadratic form) của bạn là ${{ sh.form_st }}$, và đường mức (level curve) là

$$
{{ sh.form_st }} = {{ k }}
$$

Nếu chỉ đi dọc theo $q_2$, tức $s = 0$, bạn gặp đường này tại $t = \sqrt{ {{ k }} / {{ lam2 }} } = {{ long }}$. Nếu chỉ đi dọc theo $q_1$, bạn gặp nó tại $s = \sqrt{ {{ k }} / {{ lam1 }} } = {{ short }}$. Khoảng cách từ gốc toạ độ tới mọi điểm khác của đường nằm giữa hai số này, vì một bước dài $r$ gây ra sai số ít nhất là $\lambda_2 r^2$ và nhiều nhất là $\lambda_1 r^2$. Vậy các bán trục (half-axis) nằm dọc theo các vectơ riêng (eigenvector):

$$
\text{bán trục dọc theo } q_i = \sqrt{\frac{k}{\lambda_i}}
$$

Bán trục dài ứng với trị riêng (eigenvalue) **nhỏ**. Dọc theo $q_2$ mặt cong đi lên chậm, nên bạn đi được xa trước khi sai số lên tới $k$. Điểm xa nhất cách gốc ${{ long }}$ bước dọc theo $q_2$:

$$
d = \pm\,{{ long }}\,q_2 = \pm\,{{ sh.far }}
$$

![Hình elip $E(d) = {{ k }}$ (xanh lá) vẽ trên các gradient của cửa sổ của bạn (mũi tên xám; các gradient bằng nhau nằm chồng lên nhau). Bán trục dài (cam) nằm dọc theo $q_2$, bán trục ngắn (xanh dương) dọc theo $q_1$; $d$ là điểm xa nhất.](figure:uncertainty)

## Lỗi hay gặp: đặt trục dài vào trị riêng lớn

Ta dễ đặt bán trục dài dọc theo $q_1$, vì $\lambda_1$ là số lớn hơn. Thử lại xem: ${{ long }}$ bước dọc theo $q_1$ cho sai số ${{ lam1 }} \cdot {{ long }}^2 = {{ lam1 * long * long }}$, vượt xa ${{ k }}$. Trị riêng lớn nghĩa là sườn dốc, và trên sườn dốc, chỉ đi một đoạn ngắn là sai số đã lên tới $k$.

## Bộ theo dõi thấy gì

Hãy nhìn các mũi tên xám. Dọc theo trục dài, độ sáng thay đổi ít nhất: nếu cửa sổ của bạn chứa một cạnh (edge), cạnh đó chạy theo hướng này. Và đó cũng là hướng mà kết quả khớp có thể lệch nhiều nhất: tới ${{ long }}$ điểm ảnh dọc theo trục dài, và chỉ ${{ short }}$ theo hướng vuông góc với nó. Hai độ dài này gấp nhau $\sqrt{\lambda_1 / \lambda_2} = {{ sh.ratio_tex }}$ lần, dù $k$ là bao nhiêu.

Quy tắc này dành cho đường $d^\top M\, d = k$, nơi trị riêng lớn nghĩa là sườn dốc. Gặp một hình elip khác, trước hết hãy hỏi ma trận của nó đo cái gì.

## Tiếp theo

Sai số khớp (matching error) không bao giờ âm, nên nó không bao giờ tạo ra yên ngựa. Những mặt cong khác trong thị giác máy tính thì có xuống dưới 0.

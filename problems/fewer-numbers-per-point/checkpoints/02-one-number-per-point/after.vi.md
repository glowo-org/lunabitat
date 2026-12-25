## Một con số giữ được gì

$$
z = X q_1 = \frac{1}{ {{ two.root }} } {{ two.along | tex }}
$$

Các số đo (score) có trung bình bằng 0, và trung bình của bình phương các số đo là $\lambda_1$, phương sai (variance) dọc theo $q_1$:

$$
\frac{1}{ {{ cloud.n }} } \cdot \frac{ {{ two.squares }} }{ {{ cloud.len2 }} } = \frac{ {{ two.square_sum }} }{ {{ two.count }} } = {{ cloud.lam1 }}
$$

Điểm ảnh {{ cloud.k }} có số đo $z_{{ cloud.k }} = {{ two.zk }}$, và nó được dựng lại thành

$$
\hat p_{{ cloud.k }} = \mu + z_{{ cloud.k }}\, q_1 = {{ cloud.mean | tex }} {{ two.plus_factor }} {{ cloud.t | tex }} = {{ two.back }}
$$

![Mỗi điểm ảnh và điểm ảnh dựng lại của nó (rỗng) trên đường thẳng dọc theo $q_1$. Đoạn thẳng nối hai điểm là sai số.](figure:shadows)

## Phần mất đi là trị riêng bị bỏ

Điểm ảnh dựng lại là chân đường vuông góc hạ từ điểm ảnh xuống đường thẳng. Vì vậy sai số vuông góc với $q_1$: nó nằm dọc theo $q_2$, và dài bằng độ lớn của số đo của điểm ảnh dọc theo $q_2$. Với điểm ảnh {{ cloud.k }}, độ dài đó là ${{ two.off_k }}$, và bình phương sai số là ${{ two.err2_k }}$.

Trung bình của bình phương các số đo dọc theo $q_2$ là phương sai của đám điểm dọc theo $q_2$:

$$
\text{sai số bình phương trung bình} = \lambda_2 = {{ cloud.lam2 }}
$$

Theo định lý Pythagoras, bình phương khoảng cách từ một điểm ảnh tới trung bình bằng bình phương số đo của nó cộng với bình phương sai số của nó. Hãy lấy trung bình trên các điểm ảnh: tổng phương sai (total variance) ${{ one.total }}$ gồm ${{ cloud.lam1 }}$ mà các số đo giữ lại, cộng với ${{ cloud.lam2 }}$ bị mất. Không đường thẳng nào khác qua đám điểm làm mất ít hơn, vì không hướng nào giữ được nhiều hơn $q_1$.

## Cũng chính là một lớp

Hãy đặt các điểm ảnh dựng lại, nhìn từ trung bình, vào một bảng. Các hàng của nó là $z_i\, q_1^\top$, nên bảng đó là cột số đo nhân với hàng $q_1^\top$. Đó là một **lớp (layer)**, như trong *A Few Layers Are Enough*, và là lớp đơn tốt nhất của $X$. PCA là [phân tích trị kỳ dị (singular value decomposition)](concept:svd) của bảng đã trung tâm hoá (centred): các hướng chính (principal direction) là các $v_i$ của nó, và $\lambda_i = \sigma_i^2 / N$. Với bảng của bạn, $\sigma_1^2 = {{ cloud.n }} \cdot {{ cloud.lam1 }} = {{ two.sigma2 }}$.

## Lỗi hay gặp

Trong code, lỗi hay gặp là quên cộng trung bình khi dựng lại. Khi đó điểm ảnh {{ cloud.k }} trở thành $z_{{ cloud.k }}\, q_1 = ({{ two.no_mean }})$. Đó là điểm ảnh dựng lại nhìn từ trung bình: cả đám điểm đã dời về điểm xám ở $(0, 0)$.

## Tiếp theo

Cách này cũng dùng được với cả ba con số của một điểm ảnh.

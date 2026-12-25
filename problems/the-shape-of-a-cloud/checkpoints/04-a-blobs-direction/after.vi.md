## Vẫn hai bước đó, trên các điểm ảnh

Trung bình của {{ bn }} điểm ảnh của bạn là ${{ sh.bmean }}$: **trọng tâm (centroid)** của đốm (blob). Trừ nó khỏi mọi điểm ảnh, rồi nhân:

$$
X^\top X = {{ sh.bS | tex }}
$$

## Không cần chia

Ma trận hiệp phương sai (covariance matrix) là ma trận này chia cho ${{ bn }}$. Nhưng chia một ma trận cho một số thì không làm xoay vectơ riêng (eigenvector) nào của nó, còn mọi trị riêng (eigenvalue) đều được chia cho cùng số đó, nên tỉ số của chúng giữ nguyên. Trục dài và tỉ số đọc được từ bất kỳ bội nào của $C$.{% if sh.bk != 1 %} Hãy lấy ${{ sh.bk }}\,X^\top X$, vì nó không có phân số:{% else %} Hãy lấy chính $X^\top X$:{% endif %}

$$
{{ sh.bT | tex }}: \quad {{ sh.bpoly }} = {{ sh.bfactored }}
$$

Vectơ riêng ứng với ${{ sh.bl1 }}$ là trục dài, và hai trị riêng cho tỉ số:

$$
\text{trục dài } {{ bdir | tex }} \qquad \frac{\lambda_1}{\lambda_2} = \frac{ {{ sh.bl1 }} }{ {{ sh.bl2 }} }{{ sh.bratio_more }}
$$

![Đốm của bạn cùng trọng tâm (xanh lá), trục dài (xanh dương) và hình elip của các điểm ảnh của nó. Hình elip được vẽ từ $C$, nên ở đó thì phải chia.](figure:blob_axes)

## Công thức tính góc

Ba con số của $X^\top X$ là ba trong các **momen trung tâm (central moment)** của đốm (chúng là các tổng, không phải trung bình $\mu$): $\mu_{20}$ và $\mu_{02}$ trên đường chéo, và $\mu_{11}$ ở bên cạnh. *Blob Centroid and Orientation* tính góc của trục dài từ chúng:

$$
\theta = \tfrac12 \operatorname{atan2}(2\mu_{11},\ \mu_{20} - \mu_{02})
$$

Đây là góc của vectơ riêng. Dọc theo hướng $(\cos\theta, \sin\theta)$, dạng toàn phương (quadratic form) của $X^\top X$ là

$$
\tfrac12(\mu_{20} + \mu_{02}) + \tfrac12\big[(\mu_{20} - \mu_{02})\cos 2\theta + 2\mu_{11}\sin 2\theta\big]
$$

Phần trong ngoặc vuông là tích vô hướng (dot product) của $(\mu_{20} - \mu_{02},\ 2\mu_{11})$ với vectơ đơn vị ở góc $2\theta$. Nó lớn nhất khi cả hai chỉ cùng một hướng, và `atan2` cho góc đó. Với đốm của bạn, ${{ sh.atan }} = {{ sh.theta }}°$, là góc của $({{ bdir | join(', ') }})$.

## Hàng đứng trước

`np.nonzero(mask)` trả về hàng trước: $y$, rồi $x$. Ai coi chúng là $x$ rồi $y$ thì lật đốm qua đường chéo, và nhận được trục dài $({{ sh.bswap | join(', ') }})$.

## Luyện gì tiếp theo

Giờ bạn tóm tắt được một đám điểm bằng trung bình và ma trận hiệp phương sai của nó, và đọc được từ ma trận đó đám điểm trải rộng bao nhiêu theo mọi hướng, và nằm theo hướng nào. Hướng có phương sai (variance) lớn nhất có tên riêng: [hướng chính (principal direction)](concept:principal-direction) của đám điểm. *Fewer Numbers per Point* dùng nó để mỗi điểm chỉ cần giữ ít con số hơn.

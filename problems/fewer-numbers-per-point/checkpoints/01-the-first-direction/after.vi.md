## Vectơ riêng của trị riêng lớn nhất

$$
\mu = {{ cloud.mean | tex }} \qquad X = {{ cloud.X | tex }} \qquad C = \frac{1}{ {{ cloud.n }} } X^\top X = {{ cloud.C | tex }}
$$

*The Shape of a Cloud* đã tìm ra hướng mà dọc theo đó phương sai (variance) của một đám điểm là lớn nhất: đó là vectơ riêng (eigenvector) đơn vị của $C$ ứng với trị riêng (eigenvalue) lớn nhất, và phương sai ở đó chính là trị riêng ấy. Ma trận $C$ của bạn có

$$
\det(C - \lambda I) = \lambda^2 - {{ one.tr }}\lambda + {{ one.det }} = (\lambda - {{ cloud.lam1 }})(\lambda - {{ cloud.lam2 }})
$$

nên các trị riêng và các vectơ riêng đơn vị của nó là

$$
\lambda_1 = {{ cloud.lam1 }}, \ q_1 = {{ one.q1 }} \qquad\qquad \lambda_2 = {{ cloud.lam2 }}, \ q_2 = {{ one.q2 }}
$$

![Các điểm ảnh của bạn, trung bình $\mu$ của chúng và hai vectơ riêng. Mỗi mũi tên dài bằng một độ lệch chuẩn của đám điểm.](figure:principal_axes)

Vectơ riêng còn lại, $q_2$, là **hướng chính thứ hai (second principal direction)**. Nó vuông góc với $q_1$, và dọc theo nó phương sai nhỏ nhất.

## Tỉ lệ

Tổng phương sai (total variance) là tổng các phần tử trên đường chéo của $C$: ${{ cloud.C[0][0] }} + {{ cloud.C[1][1] }} = {{ one.total }}$. Hai trị riêng cộng lại cũng được đúng số đó, ${{ cloud.lam1 }} + {{ cloud.lam2 }} = {{ one.total }}$. Lúc nào cũng vậy: tổng các phần tử trên đường chéo của một ma trận, gọi là **vết (trace)** của nó, bằng tổng các trị riêng của nó, như trong *Directions That Stay*. Vậy tổng phương sai không phụ thuộc vào các trục dùng để đo nó, và

$$
\text{tỉ lệ của } q_1 = \frac{\lambda_1}{\lambda_1 + \lambda_2} = \frac{ {{ cloud.lam1 }} }{ {{ one.total }} }{% if one.share_reduced %} = {{ one.share }}{% endif %} \approx {{ one.percent }}\%
$$

Riêng trục ${{ one.axis }}$ chiếm ${{ one.axis_var }}$ trong ${{ one.total }}$, khoảng ${{ one.axis_percent }}\%$. Không hướng nào chiếm nhiều hơn $q_1$.

## Lỗi hay gặp: bảng chưa trung tâm hoá

Nếu bỏ qua bước trung tâm hoá, ma trận là

$$
\frac{1}{ {{ cloud.n }} } P^\top P = {{ one.R | tex }}
$$

Vectơ riêng đơn vị thứ nhất của nó là khoảng ${{ one.raw }}$, còn của bạn là $q_1 \approx {{ one.q1_dec }}$. Vectơ sai đó trông như chiếm ${{ one.raw_percent }}\%$.

![Mũi tên nét đứt là vectơ riêng thứ nhất của bảng chưa trung tâm hoá. Nó bắt đầu từ điểm xám và chỉ về phía đám điểm của bạn. Đường thẳng đi qua các điểm ảnh của bạn chạy dọc theo $q_1$.](figure:towards_the_mean)

Khi không trung tâm hoá, mọi điểm ảnh đều được đo từ điểm xám ở $(0, 0)$, và nhìn từ đó, điều nổi bật nhất ở đám điểm của bạn là nó nằm xa đến đâu. Mũi tên nét đứt cho biết vật có màu gì. Nó không cho biết màu đó thay đổi thế nào từ điểm ảnh này sang điểm ảnh khác.

## Tiếp theo

Các điểm ảnh của bạn khác nhau nhiều nhất dọc theo $q_1$. Vậy hãy giữ lại một con số cho mỗi điểm ảnh: nó nằm xa bao nhiêu dọc theo $q_1$.

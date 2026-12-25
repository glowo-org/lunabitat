## Các vectơ riêng của $C$ là các trục của đám điểm

Phương sai (variance) dọc theo $d$ là dạng toàn phương (quadratic form) $d^\top C\, d$. *Bowl, Trough or Saddle* đã tìm ra một dạng như vậy lớn nhất và nhỏ nhất ở đâu trong các vectơ có độ dài 1: dọc theo các vectơ riêng (eigenvector) đơn vị của ma trận, và ở đó nó bằng các trị riêng (eigenvalue). Ma trận $C$ của bạn có $\det(C - \lambda I) = {{ sh.poly }} = {{ sh.factored }}$:

$$
\lambda_1 = {{ lam1 }}, \ q_1 = {{ sh.q1 }} \qquad\qquad \lambda_2 = {{ lam2 }}, \ q_2 = {{ sh.q2 }}
$$

Vậy đám điểm của bạn trải rộng nhất dọc theo $q_1$, với phương sai ${{ lam1 }}$, và hẹp nhất dọc theo $q_2$, vuông góc với $q_1$, với phương sai ${{ lam2 }}$. Hai bán trục (half-axis) là hai độ lệch chuẩn (standard deviation):

$$
\sqrt{\lambda_1} = {{ sh.half1 }}{% if sh.half1_dec %} \approx {{ sh.half1_dec }}{% endif %} \qquad \sqrt{\lambda_2} = {{ sh.half2 }}{% if sh.half2_dec %} \approx {{ sh.half2_dec }}{% endif %} \quad \text{điểm ảnh}
$$

![Hình elip của đám điểm của bạn (xanh lá) quanh trung bình. Bán trục dài (xanh dương) nằm dọc theo $q_1$ và bán trục ngắn (cam) dọc theo $q_2$. Hình elip đánh dấu một độ lệch chuẩn, không phải rìa của đám điểm: phần lớn các điểm đặc trưng của bạn, hoặc tất cả, nằm ngoài nó.](figure:cloud_ellipse)

## Trục dài, trị riêng lớn

Trong *Bowl, Trough or Saddle*, trục dài của hình elip $d^\top M\, d = k$ ứng với trị riêng **nhỏ**. Ở đây, nó ứng với trị riêng **lớn**. Hai ma trận đo hai thứ khác nhau. Ở đó $M$ đo sai số: trị riêng lớn nghĩa là sườn dốc, và chỉ đi một đoạn ngắn là sai số đã lên tới $k$. Ở đây $C$ đo độ trải rộng: trị riêng lớn nghĩa là đám điểm trải rộng.

Quy tắc cũ, $\sqrt{1/\lambda}$, sẽ cho hai bán trục ${{ sh.inv2 }}$ và ${{ sh.inv1 }}$ điểm ảnh: một hình elip bé xíu trong một đám điểm rộng ${{ sh.span }}$ điểm ảnh. Đó là quy tắc cho ma trận đứng trong phương trình của hình elip, mà ở đây ma trận đó không phải là $C$ mà là nghịch đảo (inverse) của nó. $C^{-1}$ có cùng các vectơ riêng, với các trị riêng $1/\lambda_1$ và $1/\lambda_2$. Một điểm $p$ của ảnh nằm trên hình elip khi

$$
(p - \mu)^\top C^{-1} (p - \mu) = 1
$$

và trục dài của hình elip ứng với trị riêng nhỏ của $C^{-1}$, tức $1/\lambda_1$.

## Tiếp theo

Một bộ theo dõi (tracker) vẽ một hình elip như vậy quanh vị trí mà nó dự đoán mục tiêu sẽ tới ở khung hình kế tiếp. Đám điểm của nó gồm những vị trí mà mục tiêu có thể ở đó. Một đám điểm cũng có thể gồm các điểm ảnh, và đó là đám điểm tiếp theo.

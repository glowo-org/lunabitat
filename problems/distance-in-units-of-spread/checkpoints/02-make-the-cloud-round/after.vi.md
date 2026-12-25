## Chia dọc theo từng trục

Các trục của đám điểm là các vectơ riêng (eigenvector) của $C$. Dọc theo vectơ riêng ứng với $\lambda$, độ lệch chuẩn (standard deviation) là $\sqrt{\lambda}$, như trong *The Shape of a Cloud*. Để nó thành 1, hãy chia mọi bước dọc theo trục đó cho $\sqrt{\lambda}$. Vậy $W$ có cùng các vectơ riêng với $C$, và có trị riêng (eigenvalue) $1/\sqrt{\lambda}$ ở chỗ $C$ có $\lambda$.

Ma trận $C$ của bạn có $\det(C - \lambda I) = {{ sh.poly }} = {{ sh.factored }}$:

$$
\lambda_1 = {{ sh.lam1 }}, \ q_1 = {{ sh.q1 }} \qquad\qquad \lambda_2 = {{ sh.lam2 }}, \ q_2 = {{ sh.q2 }}
$$

Đám điểm của bạn có độ lệch chuẩn ${{ s1 }}$ dọc theo $q_1$ và ${{ s2 }}$ dọc theo $q_2$. $C$ là tổng của hai lớp (layer), $\lambda_1 q_1 q_1^\top + \lambda_2 q_2 q_2^\top$, như trong *Two Stretches at Right Angles*. $W$ được dựng theo cùng cách đó, với các trị riêng mới:

$$
W = {{ sh.W_eigen }} = {{ sh.layers }} = {{ sh.W }}
$$

Lớp thứ nhất chia phần của một bước nằm dọc theo $q_1$ cho ${{ s1 }}$. Lớp thứ hai {% if s2 == 1 %}giữ nguyên phần dọc theo $q_2$: độ lệch chuẩn ở đó vốn đã bằng 1{% else %}chia phần dọc theo $q_2$ cho ${{ s2 }}${% endif %}. Không có gì bị xoay: các trục của đám điểm giữ nguyên hướng.

$$
z_a = W(a - \mu) = {{ sh.z_a }} \qquad z_b = W(b - \mu) = {{ sh.z_b }}
$$

![Trái: ảnh, với hình elip của đám điểm của bạn và chính hình elip đó phóng to gấp đôi. Phải: mọi vị trí được dời tới $z = W(p - \mu)$. Đám điểm giờ đã tròn, và hai hình elip trở thành hai đường tròn bán kính 1 và 2. Đường nét đứt là ngưỡng ở cả hai hình.](figure:whitened)

## Giờ thước thường đếm được sigma

$$
\lVert z_a \rVert^2 = {{ sh.len_a }} = {{ sh.m2_a }} \qquad \lVert z_b \rVert^2 = {{ sh.len_b }} = {{ sh.m2_b }}
$$

Đây là hai đáp án của bạn ở checkpoint 1. Lý do chỉ cần một dòng. $W$ đối xứng (symmetric), và $W W$ có các trị riêng $1 / \lambda$ trên các vectơ riêng của $C$, nên nó chính là $C^{-1}$:

$$
\lVert z \rVert^2 = z^\top z = (p - \mu)^\top W^\top W (p - \mu) = (p - \mu)^\top C^{-1} (p - \mu)
$$

Vậy khoảng cách Mahalanobis (Mahalanobis distance) là khoảng cách thường, đo sau khi đám điểm đã được làm cho tròn.

## Lỗi hay gặp

$C^{-1}$ trông như ma trận chia cho độ trải rộng. Nhưng nó chia cho $\lambda$, tức phương sai (variance), mà phương sai là bình phương của độ trải rộng: nó chia hai lần. Đám điểm được dời bằng $C^{-1}$ thì không tròn. Đám điểm của bạn, dọc theo $q_1$ dài gấp ${{ sh.ratio }}$ lần dọc theo $q_2$, sẽ đổi thành dài hơn theo $q_2$, cũng đúng chừng ấy lần. Căn bậc hai trong $C^{-1/2}$ chỉ chia cho độ trải rộng một lần, và đám điểm trở nên tròn.

## Tiếp theo

$W$ không phải là ma trận duy nhất làm cho đám điểm của bạn tròn. Xoay một đám điểm tròn thì nó vẫn tròn.

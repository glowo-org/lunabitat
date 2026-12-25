## Làm cho cụm tròn, rồi đo

Từ checkpoint 2, cụm của bạn có độ lệch chuẩn (standard deviation) $\sqrt{\lambda_1} = {{ sh.s1 }}$ dọc theo $q_1$ và $\sqrt{\lambda_2} = {{ sh.s2 }}$ dọc theo $q_2$. Để làm cho cụm tròn, $W$ chia một bước dọc theo $q_1$ cho ${{ sh.s1 }}$, và một bước dọc theo $q_2$ cho ${{ sh.s2 }}$:

$$
W = \frac{1}{ {{ sh.s1 }} }\, q_1 q_1^\top + \frac{1}{ {{ sh.s2 }} }\, q_2 q_2^\top = {{ sh.w1 }} {{ sh.T1 }} + {{ sh.w2 }} {{ sh.T2 }} = {{ sh.W }}
$$

Sau khi làm trắng (whitening), hình elip của cụm là đường tròn bán kính 1, và hình elip có hai bán trục (half-axis) dài gấp $k$ lần là đường tròn bán kính $k$. Vậy khoảng cách Mahalanobis (Mahalanobis distance) của $p$ là độ dài thường của $z = W(p - \mu)$:

$$
z_g = W {{ sh.g.off }} = {{ sh.g.z }} \qquad d_M(g)^2 = \lVert z_g \rVert^2 = {{ sh.g.m2 }}
$$

$$
z_h = W {{ sh.h.off }} = {{ sh.h.z }} \qquad d_M(h)^2 = \lVert z_h \rVert^2 = {{ sh.h.m2 }}
$$

![Trái: cụm của bạn cùng hình elip của nó, và chính hình elip đó lớn dần tới khi $d_M^2 = {{ sh.limit }}$ (nét đứt). Phải: cùng hình đó sau khi làm trắng, khi hình elip là đường tròn bán kính 1.](figure:in_sigmas)

Trong mặt phẳng sắc độ (chroma), $g$ gần trung bình hơn $h$: ${{ sh.g.plain }}$ đơn vị so với ${{ sh.h.plain }}$. Đo theo cụm thì ngược lại. Bước từ $\mu$ tới $g$ đi theo chiều ngang của cụm nhiều hơn là dọc theo cụm, và theo chiều ngang thì màu của vật thay đổi ít hơn: $g$ cách cụm ${{ sh.g.sigmas }}$ độ lệch chuẩn. Bước tới $h$ đi dọc theo cụm nhiều hơn, nơi màu thay đổi nhiều hơn: $h$ chỉ cách cụm ${{ sh.h.sigmas }}$ độ lệch chuẩn.

Một quy tắc thường dùng coi một điểm ảnh là của vật khi $d_M^2 < {{ sh.limit }}$. Nếu các màu của vật có dạng hình chuông của phân bố Gauss (Gaussian), và $\mu$ cùng $C$ được tính từ nhiều mẫu (sample), thì cứ 100 điểm ảnh của vật có 95 điểm đạt. Năm hay sáu mẫu chỉ cho $\mu$ và $C$ ước chừng, và khi đó số điểm ảnh đạt ít hơn. $h$ của bạn đạt, với ${{ sh.h.m2_dec }}$, còn $g$ của bạn thì không, với ${{ sh.g.m2_dec }}$.

Lỗi hay gặp ở đây là dừng lại ở $C^{-1}$ và gõ nó vào chỗ của $W$. Nó chia một bước cho phương sai (variance), chứ không phải cho độ lệch chuẩn: cho ${{ sh.l1 }}$ dọc theo $q_1$ và cho ${{ sh.l2 }}$ dọc theo $q_2$. Khi đó các mẫu có độ lệch chuẩn $\tfrac{1}{ {{ sh.s1 }} }$ dọc theo $q_1$ và $\tfrac{1}{ {{ sh.s2 }} }$ dọc theo $q_2$, nên cụm không tròn: nó rộng ở chiều mà trước đó nó hẹp. Nhưng $C^{-1} = W\,W$ thì cho được khoảng cách mà không cần $W$: $d_M(p)^2 = (p - \mu)^\top C^{-1} (p - \mu)$.

Nếu checkpoint này khó hơn mức đáng lẽ, bài luyện tập dành cho nó là *Distance in Units of Spread*.

## Khối cuối cùng

Khi bài kiểm tra này được chấp nhận, bạn đã hoàn thành khối *Covariance and principal components*. Đây là khối cuối cùng trong tám khối của lộ trình đại số tuyến tính.

Giờ bạn có thể gói một đám điểm vào một trung bình và một ma trận hiệp phương sai (covariance matrix), tìm các hướng mà dọc theo đó nó trải rộng nhiều nhất và ít nhất, và đo khoảng cách bằng chính đám điểm. Hai bài thị giác máy tính dùng đến hai điều đầu. *Robust Line Fitting* trước hết tìm những điểm nằm gần một đường thẳng, rồi đặt đường thẳng đi qua trung bình của chúng, dọc theo hướng chính thứ nhất (first principal direction) của chúng. *Blob Centroid and Orientation* tìm trục dài của một hình từ ba tổng lấy trên các điểm ảnh của nó: đó là các phần tử của ma trận hiệp phương sai của chúng, trước khi chia cho $N$.

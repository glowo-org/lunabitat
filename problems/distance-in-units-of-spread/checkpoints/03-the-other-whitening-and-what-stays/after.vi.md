## Cách làm trắng khác, vẫn khoảng cách đó

Đặt $q_1$ và $q_2$ vào các cột của một ma trận $Q$. Khi đó $Q^\top$ lấy ra hai toạ độ của một bước, và ma trận đường chéo $\Lambda^{-1/2}$, với $1/\sqrt{\lambda_1}$ và $1/\sqrt{\lambda_2}$, chia chúng. Với ${{ which }} - \mu = ({{ sh.off }})$ của bạn:

$$
u = \Lambda^{-1/2} Q^\top ({{ which }} - \mu) = {{ sh.u_steps }} = {{ sh.u }}
$$

$$
\lVert u \rVert^2 = {{ sh.u_len }} = {{ sh.m2 }}
$$

Đó lại chính là bình phương khoảng cách của ${{ which }}$, như ở checkpoint 1 và 2. Điều này là tất yếu. Cách làm trắng (whitening) thứ nhất của bạn là $W = Q \Lambda^{-1/2} Q^\top$, nên $Q^\top W = \Lambda^{-1/2} Q^\top$: cách thứ hai là cách thứ nhất, rồi xoay bằng $Q^\top$. Phép quay không làm đổi độ dài nào.

![Trái: làm trắng kiểu ZCA. Các trục của đám điểm (mũi tên xanh lá) giữ nguyên hướng như trong ảnh. Phải: làm trắng kiểu PCA. Vẫn các trục đó, giờ nằm dọc theo các trục của hình. Cả hai đám điểm đều tròn, và mỗi phát hiện cách tâm một khoảng như nhau ở hai hình.](figure:two_whitenings)

Xoay đám điểm tròn một góc bất kỳ, bạn có thêm một cách làm trắng. Có nhiều cách làm trắng, và chỉ một khoảng cách.

## Ảnh khác, vẫn khoảng cách đó

Phép zoom nhân mọi bước tính từ trung bình với ${{ sh.k }}$. Phương sai (variance) là trung bình của bình phương các bước, nên nó nhận hệ số này hai lần:

$$
\mu' = {{ sh.k }}\,\mu = {{ sh.mu2 }} \qquad C' = {{ sh.k2 }}\,C = {{ sh.C2 }} \qquad C'^{-1} = {{ sh.inv2_factor }}\,C^{-1}
$$

$$
g - \mu' = {{ sh.off_g }} \qquad d_M(g)^2 = {{ sh.sum_g }} = {{ sh.m2_g }}
$$

Có một cách ngắn hơn: đưa $g$ về ảnh cũ. Gọi $k = {{ sh.k }}$ là hệ số của phép zoom. Khi đó $g$ đến từ $g_0 = g / k = ({{ sh.back }})$ trong ảnh cũ, cách $\mu$ một bước $d = ({{ sh.off_back }})$. Với $C$ cũ, bước này cho cùng con số đó, vì $k$ triệt tiêu:

$$
(k\,d)^\top (k^2 C)^{-1} (k\,d) = d^\top C^{-1} d
$$

![Đám điểm và phát hiện mới trước khi zoom (trái) và sau khi zoom (phải), với hình elip được phóng to tới khi đi qua phát hiện đó. Hai hình giống hệt nhau; chỉ các con số dọc theo cạnh là khác.](figure:same_picture)

Tính theo điểm ảnh, phát hiện (detection) mới cách vị trí dự đoán ${{ sh.px_before }}$ trước khi zoom, và ${{ sh.px_after }}$ sau khi zoom. Tính theo sigma thì cả hai lần đều là ${{ sh.sig_g }}$. Vậy ngưỡng (gate) $d_M^2 < {{ sh.gate }}$ không cần thay đổi khi máy ảnh zoom: với ${{ sh.m2_g_dec }}$, $g$ {{ sh.g_passes }} ở cả hai ảnh.

## Vì sao cả hai là một quy tắc

Mọi ánh xạ $p' = Sp$ với một ma trận khả nghịch (invertible) $S$ biến ma trận hiệp phương sai (covariance matrix) thành $S C S^\top$, và $S$ triệt tiêu theo cùng cách đó. Phép zoom là $S = kI$. Làm trắng là chọn một $S$ sao cho $S C S^\top = I$, và ở đó khoảng cách này là khoảng cách thường.

## Lỗi hay gặp

Lỗi hay gặp là chỉ nhân $C$ với ${{ sh.k }}$ một lần, hoặc giữ $C$ cũ cho ảnh mới. Với $g$ của bạn, hai cách đó cho ${{ sh.slip_once }}$ và ${{ sh.slip_old }}$ thay vì ${{ sh.m2_g_dec }}$.

## Luyện gì tiếp theo

Giờ bạn đo được khoảng cách theo đơn vị của một đám điểm, bằng hai cách, và bạn biết rằng nó không phụ thuộc vào bức hình mà bạn đo trên đó. Đây là bài luyện tính tay cuối cùng của khối này. Bài nên luyện tiếp là *Eigen-Patches*: nó tìm các trục của một đám điểm mà mỗi điểm là cả một mảnh ảnh (patch), bằng code.

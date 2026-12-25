## Mỗi trục một tích vô hướng

Ba trục có độ dài 1 và vuông góc với nhau. Vì vậy, tích vô hướng (dot product) của $x - \mu = c_1 q_1 + c_2 q_2 + c_3 q_3$ với $q_1$ chỉ để lại $c_1$, và mỗi toạ độ là một số đo (score), như ở checkpoint 2:

$$
c_i = q_i \cdot (x - \mu)
$$

Đặt ba trục thành các cột của một ma trận $Q$ thì đây là $c = Q^\top (x - \mu)$: chỉ cần chuyển vị (transpose), không phải tính nghịch đảo (inverse) nào, vì $Q^\top Q = I$. Với điểm ảnh của bạn:

$$
x - \mu = {{ three.v | tex }} \qquad c = \frac{1}{ {{ colour.den }} } {{ three.dots | tex }} = {{ three.c | tex }}
$$

## Bước đi

Phương sai (variance) của đám điểm dọc theo $q_1$ là $\lambda_1 = {{ colour.lams[0] }}$, nên độ lệch chuẩn (standard deviation) ở đó là $\sqrt{ {{ colour.lams[0] }} } = {{ three.sd }}$. Bước đi của bạn là ${{ three.alpha }} \cdot {{ three.sd }} = {{ three.signed }}$ lần $q_1$:

$$
x + {{ three.alpha_paren }} \cdot {{ three.sd }}\; q_1 = {{ colour.x | tex }} + {{ three.step | tex }} = {{ three.moved | tex }}
$$

Theo các trục của bức ảnh, chỉ có toạ độ thứ nhất thay đổi, từ ${{ three.c[0] }}$ thành ${{ three.c_new }}$.

![Điểm ảnh của bạn, bước đi, và điểm ảnh sau bước đi. Ô vuông bên cạnh các thanh cho thấy màu.](figure:step_along_first)

## Bức ảnh đã chọn gì

Hãy nhìn $q_1$: cả ba phần tử của nó đều dương. Một bước dọc theo nó làm đỏ, xanh lá và xanh dương cùng tăng, hoặc cùng giảm, nên điểm ảnh sáng lên hoặc tối đi. Màu của điểm ảnh cũng có thể ngả đi, vì ba phần tử đó không bằng nhau. Trục này chiếm ${{ colour.lams[0] }}$ trong tổng phương sai (total variance) ${{ three.total }}$, khoảng ${{ three.percent }}\%$.

Hai trục còn lại vuông góc với nó, nên trục nào cũng có phần tử dương và phần tử âm: một bước dọc theo chúng làm kênh này tăng và kênh kia giảm. Chúng chủ yếu làm thay đổi màu.

Trong *Same Map, Other Axes*, các trục như vậy được cho sẵn: một trục cho độ sáng và hai trục cho màu. Ở đây, chúng đến từ chính các điểm ảnh của bức ảnh.

AlexNet, mạng nơ-ron thắng cuộc thi ImageNet năm 2012, được huấn luyện với những bước như thế này. Với mỗi bức ảnh huấn luyện, người ta lấy ngẫu nhiên ba số nhỏ, rồi dời mọi điểm ảnh của bức ảnh dọc theo ba hướng chính (principal direction) của các màu trong tập huấn luyện. Bài báo về AlexNet nhân mỗi số ngẫu nhiên với chính $\lambda_i$, chứ không phải với $\sqrt{\lambda_i}$. Vậy ở đó, con số ấy không đếm số độ lệch chuẩn.

## Lỗi hay gặp

Ở đây $\alpha$ đếm số độ lệch chuẩn, còn $\lambda_1$ là phương sai, tức bình phương của độ lệch chuẩn. Một bước bằng ${{ three.alpha }} \cdot \lambda_1$ lần $q_1$ sẽ dài gấp ${{ three.sd }}$ lần bước đúng. Nó sẽ dời điểm ảnh của bạn đi $({{ three.far | join(', ') }})$, tới $({{ three.far_pixel | join(', ') }})$, một màu mà không màn hình nào hiện được.

## Tiếp theo

Cho đến giờ, mỗi điểm là một màu. Một điểm cũng có thể là một vị trí.

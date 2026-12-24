## Dấu của các trị riêng

$$
H_A: \ {{ sh.A.poly }} = 0, \quad \lambda = {{ sh.A.l1 }}, \ {{ sh.A.l2 }} \qquad\qquad H_B: \ {{ sh.B.poly }} = 0, \quad \lambda = {{ sh.B.l1 }}, \ {{ sh.B.l2 }}
$$

Dọc theo các trục của riêng nó, dạng toàn phương (quadratic form) nào cũng là $\lambda_1 s^2 + \lambda_2 t^2$, như ở checkpoint 2. Vậy dấu của hai trị riêng (eigenvalue) quyết định hình dạng:

- **cả hai dương**: nó đi lên theo mọi hướng, cái bát;
- **cả hai âm**: nó đi xuống theo mọi hướng, cái bát úp;
- **một dương, một âm**: nó đi lên dọc theo vectơ riêng (eigenvector) này và đi xuống dọc theo vectơ riêng kia, yên ngựa;
- **một bằng 0, một dương**: nó nằm ngang dọc theo vectơ riêng của số 0, cái máng.

$H_{{ sh.blob_name }}$ của bạn là {{ sh.blob.kind }}: {% if mode == "dark" %}đáp ứng (response) thấp nhất tại điểm đặc trưng (keypoint), tức một đốm (blob) tối{% else %}đáp ứng (response) cao nhất tại điểm đặc trưng (keypoint), tức một đốm (blob) sáng{% endif %}. $H_{{ saddle }}$ của bạn là yên ngựa, nên điểm đó không phải là đốm.

![Các đường mức (level curve) của $d^\top H\, d$ quanh mỗi điểm đặc trưng: nét liền ở nơi dạng toàn phương dương, nét đứt ở nơi nó âm. Các mũi tên là các vectơ riêng đơn vị, mỗi mũi tên kèm trị riêng của nó.](figure:two_keypoints)

## Đường chéo không cho thấy điều đó

Cả hai phần tử trên đường chéo của $H_{{ saddle }}$ đều dương: ${{ sh.saddle.H[0][0] }}$ và ${{ sh.saddle.H[1][1] }}$. Chúng chỉ nói rằng mặt cong đi lên dọc theo $x$ và dọc theo $y$, không hơn. Ở giữa hai trục, nó đi xuống: trị riêng ${{ sh.saddle.l2 }}$ có hướng của riêng nó. Định thức (determinant) thấy được điều này mà không cần giải gì cả: nó là tích của các trị riêng, nên định thức âm, ở đây là ${{ sh.saddle.det }}$, luôn có nghĩa là yên ngựa.

## Gần với cái máng đến đâu

Với đốm của bạn, $\operatorname{tr} H = {{ sh.blob.tr }}$ và $\det H = {{ sh.blob.det }}$:

$$
\frac{(\operatorname{tr} H)^2}{\det H} = {{ sh.edge_sum }} = {{ sh.edge }}
$$

Hãy chia trị riêng có độ lớn lớn hơn cho trị riêng còn lại, và gọi tỉ số đó là $r$; ở đây $r = {{ sh.r }}$. Vậy hai trị riêng là $r\mu$ và $\mu$. Vết (trace) là tổng của chúng, $(r + 1)\,\mu$, còn định thức là tích của chúng, $r\mu^2$. Trong phân số, $\mu^2$ bị triệt tiêu, và còn lại $(r + 1)^2 / r$. Nó bằng 4 với cái bát tròn đều, $r = 1$, và tăng không giới hạn khi cái bát bị kéo dài thành cái máng.

Một điểm đặc trưng nằm trên cạnh (edge) thì gần như là cái máng: bộ phát hiện (detector) không xác định được vị trí của nó dọc theo cạnh, giống như bộ theo dõi (tracker) không làm được dọc theo trục dài ở checkpoint 3. Trước hết SIFT bỏ mọi điểm đặc trưng có định thức âm: yên ngựa. Sau đó nó bỏ một điểm đặc trưng khi con số này lớn hơn $(10 + 1)^2 / 10 = 12.1$, tức là khi $r$ lớn hơn 10. Con số của bạn {% if kept %}nhỏ hơn mức đó, nên điểm được giữ lại{% else %}lớn hơn mức đó, nên điểm bị bỏ{% endif %}.

## Luyện gì tiếp theo

Giờ bạn đọc được một ma trận đối xứng (symmetric matrix) như một mặt cong: các trị riêng cho biết hình dạng và độ dốc, các vectơ riêng cho biết hướng. *One Patch, Followed* là **bài kiểm tra cuối khối** (gate) của khối này: nó kiểm tra lại trị riêng, vectơ riêng và dạng toàn phương một lần nữa, không kèm giải thích.

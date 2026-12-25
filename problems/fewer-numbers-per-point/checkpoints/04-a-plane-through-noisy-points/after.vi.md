## Bỏ hướng nói lên ít nhất

Một mặt phẳng giữ lại hai con số của mỗi điểm, là vị trí của điểm đó trong mặt phẳng, và bỏ con số thứ ba: điểm cách mặt phẳng bao xa. Đó là checkpoint 2, thêm một hướng nữa. Mặt phẳng tốt nhất giữ lại hai hướng chính (principal direction) có phương sai (variance) lớn hơn, và phần nó làm mất là phương sai dọc theo hướng thứ ba. Vậy pháp tuyến của nó là vectơ riêng (eigenvector) của $C$ ứng với trị riêng (eigenvalue) **nhỏ nhất**. *Lines That Almost Meet* cũng lấy pháp tuyến của đường thẳng theo cách này.

Mặt phẳng tốt nhất cũng đi qua trung bình. Giữ nguyên $n$, trung bình bình phương khoảng cách từ sáu số $n \cdot p$ tới $d$ nhỏ nhất khi $d$ là trung bình của chúng, và trung bình đó là $n \cdot \mu$.

Vectơ riêng thứ ba vuông góc với $u$ và với $w$. [Tích có hướng (cross product)](concept:cross-product) cho một vectơ như vậy, như trong *Two Stretches at Right Angles*:

$$
u \times w = {{ four.cross | tex }} = {{ four.common_signed }} {{ four.normal | tex }}
$$

Nhân với sáu lần $C$ để tìm trị riêng của nó:

$$
{{ plane.S | tex }} {{ four.normal | tex }} = {{ four.Sn | tex }} = {{ four.six }} {{ four.normal | tex }}, \qquad \lambda_3 = \frac{ {{ four.six }} }{6} = {{ four.lam3 }}
$$

Pháp tuyến đơn vị (unit normal) có phần tử cuối dương là $n = {{ four.unit }}$. Mặt phẳng đi qua trung bình $\mu = ({{ four.mean | join(', ') }})$, nên

$$
d = n \cdot \mu = \tfrac{1}{ {{ plane.den }} }\,({{ four.terms }}) = {{ four.d }}
$$

Trung bình bình phương khoảng cách là phương sai đã bị bỏ, $\lambda_3$:

$$
\text{căn bậc hai của trung bình đó} = \sqrt{\lambda_3} = {{ four.rms }} \approx {{ four.rms_dec }} \text{ cm}
$$

![Mặt phẳng khớp nhất (xanh lá) qua trung bình $\mu$, với pháp tuyến đơn vị $n$ được vẽ dài gấp ba. Mỗi đoạn tím là khoảng cách từ một điểm tới mặt phẳng. Chỗ nào bạn không thấy đoạn tím thì điểm cách mặt phẳng chưa tới nửa xentimét. Điểm rỗng nằm phía sau mặt phẳng, ở phía ngược với hướng $n$ chỉ.](figure:fitted_plane)

Hãy kiểm tra trên các điểm. Khoảng cách từ một điểm $p$ tới mặt phẳng, có kèm dấu, là số đo (score) của nó dọc theo pháp tuyến, $n \cdot (p - \mu)$. Với sáu điểm của bạn, các số đo là ${{ four.dist }}$, và trung bình của bình phương các số đo là ${{ four.lam3 }}$.

Các chương trình làm việc với camera độ sâu (depth camera) tìm pháp tuyến tại mỗi điểm của một bề mặt theo cách này: từ ma trận hiệp phương sai (covariance matrix) của các điểm quanh nó.

## Lỗi hay gặp

`np.linalg.eigh` xếp các trị riêng từ nhỏ đến lớn. Vậy pháp tuyến của mặt phẳng là cột **đầu tiên** mà hàm này trả về, còn hướng chính thứ nhất là cột **cuối cùng**. Ai lấy hướng chính thứ nhất làm pháp tuyến thì được một mặt phẳng cắt vuông góc qua tấm bảng, với ${{ four.big }}$ nằm dọc theo pháp tuyến của nó. Các điểm của bạn cách mặt phẳng đó khoảng ${{ four.big_rms }}$ cm, chứ không phải ${{ four.rms_dec }}$.

## Luyện gì tiếp theo

Giờ bạn xoay được các trục của một đám điểm về những hướng mà nó trải rộng, giữ lại vài hướng đầu, và nói được các hướng còn lại chiếm bao nhiêu phương sai: đó là các trị riêng của chúng.

Vẫn còn thiếu một điều. Một bước dài 1 dọc theo $q_1$ và một bước dài 1 dọc theo hướng cuối cùng được tính như nhau, dù đám điểm trải rộng dọc theo hướng này và hẹp dọc theo hướng kia. *Distance in Units of Spread* chia mỗi số đo cho độ lệch chuẩn (standard deviation) của trục tương ứng. Hãy luyện bài đó tiếp theo.

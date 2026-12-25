---
title: Hình elip
label_half: "Hai bán trục của hình elip $E(d) = {{ k }}$, với $E(d) = d^\top M\, d$ và $M = {{ M | tex }}$: bán trục dài ở ô trên, bán trục ngắn ở ô dưới"
label_far: "Một điểm của hình elip đó xa gốc toạ độ nhất, viết thành phép dịch $d$: $u$ ở ô trên, $v$ ở ô dưới"
---
Máy ảnh nào cũng có nhiễu (noise). Giả sử chỉ riêng nhiễu đã có thể làm sai số khớp (matching error) lớn tới $k$. Khi đó, với bộ theo dõi (tracker), mọi phép dịch $d$ có $E(d) \le k$ trông như không dịch gì cả, và nó có thể nhận bất kỳ phép dịch nào trong số đó là vị trí đúng.

Các phép dịch này lấp đầy một vùng quanh gốc toạ độ. Biên của vùng là **đường mức (level curve)** $E(d) = k$, nơi mặt cong có độ cao $k$. Với cái bát, đường này là một hình elip có tâm ở gốc toạ độ. **Bán trục (half-axis) dài** của nó là khoảng cách từ tâm tới điểm xa nhất của hình elip, và **bán trục ngắn** là khoảng cách tới điểm gần nhất.

## Các số của bạn

Từ checkpoint 2, bạn đã biết $M$ dọc theo các trục của riêng nó:

$$
M = {{ M | tex }} \qquad \lambda_1 = {{ lam1 }}, \ q_1 = {{ sh.q1 }} \qquad \lambda_2 = {{ lam2 }}, \ q_2 = {{ sh.q2 }}
$$

Mức nhiễu là $k = {{ k }}$.

Và đây là cửa sổ đã cho ra ma trận của bạn: {{ sh.windows }} điểm ảnh, mỗi điểm ảnh có gradient độ sáng $(I_x, I_y)$ của nó. Tensor cấu trúc (structure tensor) của cửa sổ chính là $M$ của bạn. Bạn không cần đến nó để tìm đáp án; trang sau sẽ vẽ hình elip lên trên nó.

![Cửa sổ của bạn. Mỗi điểm ảnh được tô sáng dần theo hướng độ sáng tăng, và mũi tên là gradient của nó; $I_y$ tính theo chiều đi xuống.](figure:your_window)

## Nhiệm vụ

1. Tìm hai bán trục của hình elip $E(d) = {{ k }}$.
2. Tìm phép dịch lớn nhất mà trông vẫn như không dịch: một điểm của hình elip xa gốc toạ độ nhất.

## Cần nộp

- Hai bán trục: bán trục dài ở ô trên, bán trục ngắn ở ô dưới.
- Điểm xa nhất: $u$ ở ô trên và $v$ ở ô dưới. Hình elip có hai điểm như vậy, đối diện nhau, và điểm nào cũng được chấp nhận.

Căn bậc hai thì cứ gõ nguyên dạng: $\tfrac{3}{\sqrt{34}}$ là `3/sqrt(34)`.

<!-- hints -->
$E$ tăng chậm nhất theo hướng nào?

<!-- hint -->
Phép dịch dài gấp $r$ lần thì $E$ thay đổi ra sao?
<!-- /hints -->

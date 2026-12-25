---
title: Máy ảnh ép phẳng không gian
label_sigmas: "Các trị kỳ dị của $P = {{ P | tex }}$: $\sigma_1$ ở ô trên, $\sigma_2$ ở ô dưới. Gõ căn bậc hai như `sqrt(41)`"
label_look: "Một vectơ của không gian mà $P$ đưa tới $(0, 0)$, khác vectơ không: ba phần tử từ trên xuống dưới, độ dài nào cũng được"
label_u1: "Hướng, trong ảnh, của bán trục dài của hình elip mà mặt cầu đơn vị được vẽ thành: hai phần tử, độ dài nào cũng được"
---
*Where the Basis Lands* đã vẽ không gian lên giấy bằng một ma trận có hai hàng và ba cột. Một máy ảnh nhìn một vật nhỏ từ xa cũng vẽ vật đó theo cách này: điểm $X$ của không gian được vẽ tại điểm $PX$ của ảnh.

$$
P = {{ P | tex }}
$$

![Trái: không gian, với $e_1$, $e_2$, $e_3$ và mặt cầu gồm mọi bước có độ dài 1. Phải: ảnh, với ba mũi tên mà $P$ vẽ ra từ chúng. Đó là các cột của $P$.](figure:camera_axes)

Một bước $X$ có độ dài 1 trong không gian được vẽ thành mũi tên $PX$ của ảnh. Tất cả các bước này hợp thành mặt cầu đơn vị, và $P$ vẽ nó thành một hình elip đặc. Hai bán trục (half-axis) của hình elip có độ dài $\sigma_1 \ge \sigma_2$, là các **trị kỳ dị (singular value)** của $P$. Vậy $\sigma_1$ là độ dài lớn nhất mà một bước có độ dài 1 có thể được vẽ thành.

Ở đây có một điều mới. Máy ảnh ép phẳng không gian: cả đường thẳng trong không gian mà nó nhìn theo rơi vào đúng một điểm $(0, 0)$. Vì vậy độ dài nhỏ nhất bây giờ là 0, và $\sigma_2$ không phải là số đó: nó là bán trục ngắn của hình elip.

## Nhiệm vụ

1. Tìm các trị kỳ dị $\sigma_1$ và $\sigma_2$ của $P$.
2. Tìm một vectơ nằm dọc theo đường thẳng mà $P$ đưa tới điểm $(0, 0)$.
3. Tìm hướng, trong ảnh, của bán trục dài của hình elip: hướng của nét vẽ dài nhất.

## Cần nộp

- $\sigma_1$ ở ô trên và $\sigma_2$ ở ô dưới. Trị kỳ dị có thể là một căn bậc hai: gõ nó như `sqrt(41)`.
- Vectơ của không gian: ba phần tử từ trên xuống dưới. Độ dài nào và dấu nào cũng được chấp nhận, trừ vectơ không.
- Hướng trong ảnh: hai phần tử, $x$ ở ô trên. Độ dài nào và dấu nào cũng được chấp nhận.

<!-- hints -->
$P$ và $P^\top$ nhân được theo hai thứ tự.

<!-- hint -->
Trước đây, tích nào trong hai tích có các $u$ làm vectơ riêng?
<!-- /hints -->

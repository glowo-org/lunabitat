---
title: Một mặt phẳng qua các điểm có nhiễu
label_normal: "Một pháp tuyến của mặt phẳng khớp nhất qua sáu điểm của bạn: bất kỳ vectơ nào dọc theo nó, $x$ ở ô trên cùng và $z$ ở ô dưới cùng"
label_d: "Số $d$ của mặt phẳng đó, viết là $n \cdot p = d$ với pháp tuyến đơn vị $n$ có phần tử cuối dương. Gõ phân số như `23/4`"
label_rms: "Căn bậc hai của trung bình bình phương khoảng cách từ sáu điểm của bạn tới mặt phẳng đó, tính bằng xentimét. Gõ căn bậc hai như `sqrt(5/7)`"
---
Các điểm của một đám điểm không nhất thiết là màu. Một robot nhìn vào một tấm bảng phẳng bằng camera độ sâu (depth camera), loại camera đo xem các điểm của một bề mặt nằm ở đâu trong không gian. Đây là sáu điểm của tấm bảng, mỗi hàng một điểm, tính bằng xentimét. Trục $z$ hướng lên trên.

$$
P = {{ plane.P | tex }}
$$

![Sáu điểm của bạn trong không gian. Mỗi điểm được nối với sàn, tức mặt phẳng $z = 0$, bằng một đường nét đứt.](figure:board_points)

Tấm bảng thì phẳng, nhưng lần đo nào cũng lệch đi một chút, nên không mặt phẳng nào chứa cả sáu điểm. Robot cần **mặt phẳng khớp nhất (plane of best fit)**: mặt phẳng có trung bình bình phương khoảng cách tới các điểm nhỏ nhất. Khoảng cách từ một điểm tới mặt phẳng được đo vuông góc với mặt phẳng, giống như *Lines That Almost Meet* đã đo tới một đường thẳng. *The Line Nobody Is On* cũng khớp một mặt phẳng, nhưng chỉ đo dọc theo một trục.

Mặt phẳng được viết là $n \cdot p = d$. Ở đây $n$ là **pháp tuyến đơn vị (unit normal)** của nó, một vectơ có độ dài 1 vuông góc với mặt phẳng, và $d$ là một số. Mặt phẳng gồm những điểm $p$ của không gian có $n \cdot p$ đúng bằng $d$.

## Đám điểm của bạn

Ma trận hiệp phương sai (covariance matrix) của sáu điểm của bạn là

$$
C = \frac{1}{6} {{ plane.S | tex }}
$$

Nó có ba vectơ riêng (eigenvector) vuông góc với nhau từng đôi một. Hai trong số đó là

$$
u = {{ plane.u | tex }} \qquad w = {{ plane.w | tex }}
$$

và mỗi vectơ trong hai vectơ này có trị riêng (eigenvalue) lớn hơn trị riêng của vectơ thứ ba.

## Nhiệm vụ

1. Tìm một pháp tuyến của mặt phẳng khớp nhất qua sáu điểm của bạn.
2. Tìm số $d$ của mặt phẳng đó.
3. Tìm căn bậc hai của trung bình bình phương khoảng cách (root mean square distance) từ sáu điểm của bạn tới nó: bình phương sáu khoảng cách, lấy trung bình của chúng, rồi lấy căn bậc hai.

## Cần nộp

- Pháp tuyến: vectơ nào nằm dọc theo nó cũng được, độ dài nào và dấu nào cũng được chấp nhận. $x$ ở ô trên cùng.
- $d$: một số, ứng với pháp tuyến đơn vị có phần tử cuối dương. Gõ phân số như `23/4`.
- Căn bậc hai của trung bình bình phương khoảng cách, tính bằng xentimét: một số. Gõ căn bậc hai như `sqrt(5/7)`.

<!-- hints -->
Các điểm của một tấm bảng phẳng trải rộng ít nhất theo hướng nào?

<!-- hint -->
Với $d$: tâm của đám điểm nằm ở đâu?

<!-- hint -->
Kèm dấu, sáu khoảng cách là các số đo. $C$ có cho ra phương sai của chúng không?
<!-- /hints -->

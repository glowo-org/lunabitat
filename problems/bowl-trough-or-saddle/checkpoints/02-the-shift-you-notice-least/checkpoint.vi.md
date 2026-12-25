---
title: Phép dịch khó nhận ra nhất
label_Emin: "Sai số nhỏ nhất $E(d) = d^\top M\, d$ trong mọi phép dịch $d$ có độ dài 1, với $M = {{ M | tex }}$"
label_Emax: "Sai số lớn nhất $E(d)$ trong mọi phép dịch $d$ có độ dài 1"
label_dmin: "Một phép dịch $d$ có độ dài 1 với sai số nhỏ nhất: $u$ ở ô trên, $v$ ở ô dưới"
---
Hãy dịch cửa sổ đi đúng một điểm ảnh, theo hướng nào tuỳ bạn. Mỗi hướng có sai số riêng. Hướng có sai số nhỏ nhất là phía yếu của cửa sổ: phép dịch theo hướng đó khó nhận ra nhất, và đó là hướng mà bộ theo dõi (tracker) dễ mất dấu nhất.

Một phép dịch có độ dài 1 là một **phép dịch đơn vị (unit shift)**: $u^2 + v^2 = 1$. Dạng toàn phương (quadratic form) của bạn là dạng ở checkpoint 1:

$$
M = {{ M | tex }} \qquad E(d) = {{ sh.form }}
$$

![Mỗi điểm trên đường tròn nét đứt là một phép dịch đơn vị. Bạn biết sai số tại hai điểm trong số đó, hai điểm đã được đo.](figure:unit_shifts)

Số hạng chéo (cross term) khiến bạn không thấy được sai số nhỏ ở chỗ nào trên đường tròn. Nhưng số hạng chéo là do hai trục $u$ và $v$ mà có, không phải do mặt cong: đo theo những trục khác, cũng mặt cong đó có một công thức khác. $M$ có sẵn hai trục của riêng nó, là hai vectơ riêng (eigenvector) đơn vị $q_1$ và $q_2$, vuông góc với nhau. Mọi phép dịch đều là một bước dọc theo trục này cộng một bước dọc theo trục kia:

$$
d = s\,q_1 + t\,q_2
$$

## Nhiệm vụ

Trong mọi phép dịch đơn vị $d$, hãy tìm

1. sai số $E(d)$ nhỏ nhất,
2. sai số $E(d)$ lớn nhất,
3. một phép dịch đơn vị có sai số nhỏ nhất.

## Cần nộp

- Sai số nhỏ nhất và sai số lớn nhất: mỗi sai số một số.
- Phép dịch: $u$ ở ô trên và $v$ ở ô dưới. Nó phải có độ dài 1. Phép dịch ngược lại có cùng sai số, và cũng được chấp nhận.

Căn bậc hai thì cứ gõ nguyên dạng: $\tfrac{3}{\sqrt{34}}$ là `3/sqrt(34)`.

<!-- hints -->
Viết $E$ theo $s$ và $t$ thì được gì?

<!-- hint -->
Độ dài 1 đòi hỏi gì ở $s$ và $t$?
<!-- /hints -->

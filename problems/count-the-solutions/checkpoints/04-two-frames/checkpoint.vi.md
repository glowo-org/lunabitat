---
title: Hai khung hình
label_gap: "Với khung hình không mặt phẳng nào khớp: độ lệch thứ ba của nó trừ đi độ lệch thứ ba mà một mặt phẳng cần có, khi biết hai độ lệch đầu"
label_direction: "Một cơ sở của không gian null của $S = {{ S | tex }}$: mỗi vectơ trên một hàng riêng, ba thành phần"
label_plane: "Với khung hình có mặt phẳng khớp: mặt phẳng còn cho điểm ảnh $({{ Q | join(', ') }})$ độ lệch ${{ dq }}$, với $u$ ở ô trên, $v$ ở ô giữa, $h$ ở ô dưới"
---
Camera vẫn nhìn vào ba điểm ảnh đó, $p_1 = ({{ pix[0] | join(', ') }})$, $p_2 = ({{ pix[1] | join(', ') }})$ và $p_3 = ({{ pix[2] | join(', ') }})$, nên ma trận vẫn là

$$
S = {{ S | tex }}
$$

và phép khử của nó đã có trên giấy của bạn: các hệ số nhân là ${{ show.l21 }}$, ${{ show.l31 }}$ và ${{ show.l32 }}$.

Trong hai khung hình sau đó, bộ so khớp cho đủ cả ba độ lệch:

$$
\text{khung hình A:} \quad b_A = {{ da | tex }} \qquad\qquad \text{khung hình B:} \quad b_B = {{ db | tex }}
$$

Ở một trong hai khung hình, ba điểm ảnh nhìn vào cùng một bề mặt phẳng, và $Sq = b$ có nghiệm. Ở khung hình kia, chúng nhìn vắt qua một cạnh, chẳng hạn mép một cái bàn, và không mặt phẳng $d = u\,x + v\,y + h$ nào khớp với ba mẫu. Trang này không cho biết đó là khung hình nào.

## Từ một nghiệm tới các nghiệm khác

Giả sử $q_0$ là một nghiệm, $S q_0 = b$, và $n$ nằm trong không gian null của $S$. Khi đó

$$
S\,(q_0 + n) = S q_0 + S n = b + 0 = b
$$

nên $q_0 + n$ cũng là một nghiệm, và có nhiều mặt phẳng đi qua ba mẫu. Ở khung hình có mặt phẳng khớp, bộ so khớp cho thêm một mẫu: điểm ảnh $Q = ({{ Q | join(', ') }})$ có độ lệch ${{ dq }}$. Trong các mặt phẳng đó, chỉ có một mặt phẳng đi qua cả mẫu này.

![Bốn điểm ảnh trong ảnh, $y$ hướng xuống: $p_1$, $p_2$, $p_3$ và $Q$.](figure:four_samples)

## Nhiệm vụ

1. Với khung hình không mặt phẳng nào khớp, hãy cho biết nó lệch bao nhiêu. Hai độ lệch đầu của nó xác định độ lệch thứ ba lẽ ra phải bằng bao nhiêu, giống như chúng đã xác định $k$ ở checkpoint 3. **Khoảng hở (gap)** là độ lệch thứ ba đo được trừ đi giá trị đó.
2. Tìm một cơ sở của không gian null của $S$.
3. Với khung hình có mặt phẳng khớp, tìm mặt phẳng đi qua cả bốn mẫu.

## Cần nộp

- Khoảng hở của câu hỏi thứ nhất. Nó có dấu.
- Cơ sở của câu hỏi thứ hai: mỗi vectơ trên một hàng riêng, ba thành phần cách nhau bằng dấu cách. Mọi cơ sở đúng đều được chấp nhận.
- Mặt phẳng của câu hỏi thứ ba: $u$ ở ô trên, $v$ ở ô giữa, $h$ ở ô dưới.

<!-- hints -->
Các hệ số nhân cũ, áp lên $b_A$ và $b_B$?

<!-- hint -->
Ở hàng cuối, $0$ bằng bao nhiêu?

<!-- hint -->
Với $Q$: từ một mặt phẳng khớp, đi bao xa theo $n$?
<!-- /hints -->

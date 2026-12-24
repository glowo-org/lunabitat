---
title: Ba độ lệch
label_k: "Độ lệch $k$ để $Sq = b$ có nghiệm, với $S = {{ S | tex }}$ và $b = {{ [dis[0], dis[1], 'k'] | tex }}$"
label_plane: "Với $k$ đó, nghiệm có $h$ bằng ${{ h0 }}$: $u$ ở ô trên, $v$ ở ô giữa, $h$ ở ô dưới"
---
Một camera stereo có hai ống kính đặt cạnh nhau. Một điểm của cảnh hiện ra trong ảnh phải lệch sang trái một chút so với trong ảnh trái. Khoảng lệch đó, tính bằng điểm ảnh, là **độ lệch (disparity)** của điểm ảnh.

Trên một bề mặt phẳng, như mặt bàn, bức tường hay mặt đường, độ lệch $d$ của điểm ảnh $(x, y)$ là

$$
d = u\,x + v\,y + h
$$

Vậy vectơ $q = (u, v, h)$ là mặt phẳng theo cách camera nhìn thấy nó, và $h$ là độ lệch tại điểm ảnh $(0, 0)$. Ở checkpoint 2, mọi bội của $\pi$ đều là cùng một mặt phẳng. Ở đây, $q$ khác đi thì mặt phẳng cũng khác đi.

## Ba mẫu, ba phương trình

Camera nhìn vào ba điểm ảnh trên cùng một bề mặt:

- điểm ảnh $({{ pix[0] | join(', ') }})$, có độ lệch ${{ dis[0] }}$;
- điểm ảnh $({{ pix[1] | join(', ') }})$, có độ lệch ${{ dis[1] }}$;
- điểm ảnh $({{ pix[2] | join(', ') }})$, nơi bộ so khớp không tìm được gì. Gọi độ lệch còn thiếu là $k$.

![Ba điểm ảnh của bạn trong ảnh, $y$ hướng xuống, mỗi điểm kèm độ lệch của nó.](figure:three_samples)

Mỗi mẫu là một phương trình cho $u$, $v$ và $h$. Gộp lại, ta có

$$
S q = b \qquad S = {{ S | tex }} \qquad q = \begin{bmatrix} u \\ v \\ h \end{bmatrix} \qquad b = {{ [dis[0], dis[1], 'k'] | tex }}
$$

Điều mới so với checkpoint 2 là vế phải (right-hand side): nó không bằng 0. Một phép biến đổi hàng tác động lên cả phương trình, nên $b$ đi qua mọi phép biến đổi cùng với $S$, và $k$ đi theo dưới dạng một chữ.

## Nhiệm vụ

1. Tìm giá trị của $k$ để hệ có nghiệm.
2. Với $k$ đó, tìm nghiệm có $h$ bằng ${{ h0 }}$: mặt phẳng đi qua ba mẫu và có độ lệch ${{ h0 }}$ tại điểm ảnh $(0, 0)$.

## Cần nộp

- $k$.
- Mặt phẳng của câu hỏi thứ hai: $u$ ở ô trên, $v$ ở ô giữa, $h$ ở ô dưới. Hãy gõ cả $h$, dù nó đã được cho.

<!-- hints -->
Khử xong thì hàng 3 còn lại gì?

<!-- hint -->
Vế trái bằng 0: còn vế phải thì sao?
<!-- /hints -->

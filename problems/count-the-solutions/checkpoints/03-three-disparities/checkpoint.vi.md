---
title: Ba độ lệch
label_k: "Độ lệch $k$ để $Sq = b$ có nghiệm, với $S = {{ S | tex }}$ và $b = {{ [dis[0], dis[1], 'k'] | tex }}$"
label_plane: "Với $k$ đó, nghiệm có $h$ bằng ${{ h0 }}$: $u$ ở ô trên, $v$ ở ô giữa, $h$ ở ô dưới"
---
## Độ lệch là một hàm của điểm ảnh

Một camera stereo có hai ống kính đặt cạnh nhau. Một điểm của cảnh hiện ra lệch sang trái một chút trong ảnh phải so với ảnh trái. Khoảng lệch đó, tính bằng điểm ảnh, là **độ lệch (disparity)** của điểm ảnh. Vật ở gần lệch nhiều, còn vật ở xa hầu như không lệch. Bài *Depth from Two Cameras* đo khoảng lệch này cho từng điểm ảnh và tính ra độ sâu từ đó.

Checkpoint 2 viết một mặt phẳng trong không gian bằng bốn số với một tỉ lệ tự do. Với một camera stereo, một mặt phẳng trông đơn giản hơn. Trên một bề mặt phẳng, như mặt bàn, bức tường hay mặt đường, độ lệch $d$ của điểm ảnh $(x, y)$ là

$$
d = u\,x + v\,y + h
$$

Điều này đúng chính xác với độ lệch, nhưng không đúng với độ sâu; đó là một lý do khiến code stereo làm việc với độ lệch. Ba con số có ý nghĩa đơn giản:

- $u$ là lượng độ lệch tăng thêm khi đi từ một điểm ảnh sang điểm ảnh kế bên phải;
- $v$ là lượng nó tăng thêm khi đi từ một điểm ảnh xuống điểm ảnh kế bên dưới;
- $h$ là độ lệch tại điểm ảnh $(0, 0)$.

Vectơ $q = (u, v, h)$ là mặt phẳng theo cách camera nhìn thấy nó, và lần này không có tỉ lệ nào để chọn. Ví dụ, $q = (1, 2, 3)$ cho điểm ảnh $(4, 5)$ độ lệch $4 + 10 + 3 = 17$.

## Ba mẫu, ba phương trình

Mỗi mẫu, tức một điểm ảnh cùng độ lệch của nó, là một phương trình cho $u$, $v$ và $h$. Camera nhìn vào ba điểm ảnh trên cùng một bề mặt:

- điểm ảnh $({{ pix[0] | join(', ') }})$, có độ lệch ${{ dis[0] }}$;
- điểm ảnh $({{ pix[1] | join(', ') }})$, có độ lệch ${{ dis[1] }}$;
- điểm ảnh $({{ pix[2] | join(', ') }})$, nơi bộ so khớp không tìm được gì. Gọi độ lệch còn thiếu là $k$.

![Ba điểm ảnh của bạn trong ảnh, $y$ hướng xuống, mỗi điểm kèm độ lệch của nó.](figure:three_samples)

Viết thành phương trình ma trận, ba phương trình đó là

$$
S q = b \qquad S = {{ S | tex }} \qquad q = \begin{bmatrix} u \\ v \\ h \end{bmatrix} \qquad b = {{ [dis[0], dis[1], 'k'] | tex }}
$$

Hàng $i$ của $S$ là $(x_i, y_i, 1)$, giống như trong ma trận của bài *Three Matches, One Affine Map*. Điều mới so với checkpoint 2 là vế phải (right-hand side): nó không bằng 0.

## Vế phải trong phép khử

Một phép biến đổi hàng tác động lên cả phương trình. Vì vậy vế phải đi qua mọi phép biến đổi cùng với hàng của nó, như trong bài *Three Matches, One Affine Map*. Đây là một hệ nhỏ với các số khác, để thấy điều gì có thể xảy ra:

$$
\begin{aligned} x + 2y &= 3 \\ 2x + 4y &= k \end{aligned}
$$

Lấy phương trình thứ hai trừ đi 2 lần phương trình thứ nhất:

$$
\begin{aligned} x + 2y &= 3 \\ 0 &= k - 6 \end{aligned}
$$

Vế trái của phương trình thứ hai đã biến mất, nhưng vế phải thì không. Phương trình $0 = k - 6$ sai với mọi $x$ và $y$, trừ khi $k = 6$. Vậy hệ có nghiệm khi $k = 6$, và không có nghiệm với $k$ nào khác.

Với $k = 6$, phương trình thứ hai thành $0 = 0$, và bạn có thể bỏ nó đi. Phần còn lại, $x + 2y = 3$, có một biến tự do là $y$, và mỗi giá trị của $y$ cho một nghiệm: $y = 1$ cho $x = 1$, và $y = 0$ cho $x = 3$.

## Nhiệm vụ

Thực hiện phép khử trên $Sq = b$, và giữ $k$ như một chữ.

1. Tìm giá trị của $k$ để hệ có nghiệm.
2. Với $k$ đó, tìm nghiệm có $h$ bằng ${{ h0 }}$: mặt phẳng đi qua ba mẫu và có độ lệch ${{ h0 }}$ tại điểm ảnh $(0, 0)$.

## Cần nộp

- $k$.
- Mặt phẳng của câu hỏi thứ hai: $u$ ở ô trên, $v$ ở ô giữa, $h$ ở ô dưới. Hãy gõ cả $h$, dù nó đã được cho.

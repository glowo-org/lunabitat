---
title: Sang độ sáng và sắc độ
label_T: "Ma trận $T$ biến các số RGB $x$ của một điểm ảnh thành toạ độ $c = Tx$ của nó trong cơ sở $p_1 = ({{ colour.P[0][0] }}, {{ colour.P[1][0] }}, {{ colour.P[2][0] }})$, $p_2 = ({{ colour.show.p2 | join(', ') }})$, $p_3 = ({{ colour.show.p3 | join(', ') }})$: từng phần tử như bạn viết trên giấy, phân số gõ như 1/2"
label_c: "Toạ độ $c$ của điểm ảnh $x = ({{ colour.x | join(', ') }})$ trong cơ sở đó: $c_1$ ở ô trên, $c_2$ ở ô giữa, $c_3$ ở ô dưới"
---
## Độ sáng và màu, tách riêng

Một tệp JPEG không lưu đỏ, xanh lục và xanh lam. Video cũng vậy. Chúng lưu một con số cho độ sáng của một điểm ảnh, gọi là **độ sáng (luma)**, và hai con số cho màu của nó, gọi là **sắc độ (chroma)**. OpenCV chuyển một bức ảnh sang không gian như vậy bằng `cv2.cvtColor`.

Có hai lý do. Mắt bạn thấy độ sáng sắc nét hơn màu rất nhiều, nên một codec có thể lưu hai số sắc độ thô hơn mà bạn không nhận ra. Và nhiều phép xử lý chỉ đổi một trong hai thứ: làm nét (sharpening) tác động lên độ sáng, còn đổi độ bão hoà (saturation) tác động lên màu.

Một không gian độ sáng và sắc độ là một **cơ sở (basis)** của không gian màu. Đây là một không gian có thật, tên là YCoCg. Ba vectơ cơ sở của nó, viết theo RGB (đỏ ở trên, xanh lục ở giữa, xanh lam ở dưới), là

$$
p_1 = \begin{bmatrix} 1 \\ 1 \\ 1 \end{bmatrix} \qquad p_2 = \begin{bmatrix} 1 \\ 0 \\ -1 \end{bmatrix} \qquad p_3 = \begin{bmatrix} -1 \\ 1 \\ -1 \end{bmatrix}
$$

![Ba trục của YCoCg. Mỗi dải bắt đầu từ một màu xám ở giữa, và thêm nhiều hơn hoặc ít hơn một vectơ cơ sở. Dọc theo $p_1$ chỉ có độ sáng thay đổi. Dọc theo $p_2$ và $p_3$ màu thay đổi.](figure:example_axes)

Hãy nhìn dải thứ nhất. $p_1$ cộng cùng một lượng vào cả ba kênh, nên nó là trục xám. Hai vectơ kia lấy bớt ở một số kênh đúng lượng mà chúng thêm vào các kênh khác: $p_2$ đi từ xanh lam sang cam, và $p_3$ đi từ đỏ tía (magenta) sang xanh lục.

Mọi điểm ảnh $x$ là một tổ hợp của ba vectơ đó:

$$
x = c_1\,p_1 + c_2\,p_2 + c_3\,p_3
$$

Các số $c_1$, $c_2$, $c_3$ là toạ độ của điểm ảnh trong cơ sở này, như trong *A Grid of Your Own*. $c_1$ là độ sáng của nó, còn $c_2$ và $c_3$ là hai toạ độ sắc độ của nó.

## Mỗi chiều một ma trận

Viết các vectơ cơ sở thành các cột của một ma trận $P$. Khi đó tổ hợp ở trên là một ma trận nhân với một vectơ:

$$
x = P c \qquad P = \begin{bmatrix} 1 & 1 & -1 \\ 1 & 0 & 1 \\ 1 & -1 & -1 \end{bmatrix}
$$

Vậy $P$ nhận toạ độ và cho ra các số RGB. Một codec cần chiều ngược lại trước: các số RGB đi vào, và toạ độ đi ra. Đó là việc của ma trận nghịch đảo:

$$
c = P^{-1} x
$$

Để tìm $P^{-1}$, hãy giải $Pc = x$ một lần cho mọi điểm ảnh: giữ các chữ $r$, $g$, $b$ ở vế phải và khử, như trong *Three Matches, One Affine Map*. Với YCoCg, ba phương trình là

$$
c_1 + c_2 - c_3 = r \qquad c_1 + c_3 = g \qquad c_1 - c_2 - c_3 = b
$$

Cộng phương trình thứ nhất với phương trình thứ ba: $2c_1 - 2c_3 = r + b$. Phương trình thứ hai cho $c_3 = g - c_1$. Ghép lại, chúng cho $c_1$, rồi đến phần còn lại:

$$
c_1 = \tfrac14 r + \tfrac12 g + \tfrac14 b \qquad c_2 = \tfrac12 r - \tfrac12 b \qquad c_3 = -\tfrac14 r + \tfrac12 g - \tfrac14 b
$$

Bạn sẽ gặp những công thức này trong phần mô tả của một không gian màu. Các số đứng trước $r$, $g$ và $b$ là các hàng của ma trận nghịch đảo:

$$
P^{-1} = \begin{bmatrix} \tfrac14 & \tfrac12 & \tfrac14 \\[0.35em] \tfrac12 & 0 & -\tfrac12 \\[0.35em] -\tfrac14 & \tfrac12 & -\tfrac14 \end{bmatrix}
$$

Ví dụ, điểm ảnh $x = (7, 6, 1)$ có toạ độ $c = (5, 3, 1)$. Bạn có thể kiểm tra theo chiều dễ: $5\,p_1 + 3\,p_2 + p_3 = (5 + 3 - 1,\ 5 + 1,\ 5 - 3 - 1) = (7, 6, 1)$.

## Không gian màu của bạn

Cơ sở của bạn có cùng trục xám và hai hướng sắc độ khác:

$$
P = {{ colour.P | tex }}
$$

![Ba trục của không gian màu của bạn, vẽ giống như của YCoCg: các cột $p_1$, $p_2$ và $p_3$ của $P$ của bạn.](figure:your_axes)

Các phần tử của nó là số nguyên, nên nó thô hơn không gian màu của một codec thật. Bạn làm việc với nó theo đúng cùng một cách.

## Nhiệm vụ

![Điểm ảnh của bạn. Ô vuông cho thấy màu của nó ở độ sáng tối đa, và các thanh là ba con số của nó.](figure:your_pixel)

1. Viết ma trận $T$ biến các số RGB thành toạ độ trong không gian màu của bạn: $c = Tx$ với mọi điểm ảnh $x$.
2. Tìm toạ độ $c$ của điểm ảnh $x = ({{ colour.x | join(", ") }})$.

## Cần nộp

- $T$, từng phần tử như bạn viết trên giấy: biểu mẫu có ba hàng, mỗi hàng ba ô. Gõ phân số như `1/2`.
- $c$: độ sáng $c_1$ ở ô trên, rồi $c_2$ và $c_3$.

Cả hai phải chính xác.

## Ghi chú

Bạn có thể kiểm tra một hàng của $T$ mà không cần các hàng khác. Hàng thứ nhất tính $c_1$. Vậy nó phải cho 1 với điểm ảnh $p_1$, có toạ độ $(1, 0, 0)$, và cho 0 với các điểm ảnh $p_2$ và $p_3$.

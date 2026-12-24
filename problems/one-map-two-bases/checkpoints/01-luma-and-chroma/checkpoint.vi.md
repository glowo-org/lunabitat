---
title: Sang độ sáng và sắc độ
label_T: "Ma trận $T$ biến các số RGB $x$ của một điểm ảnh thành toạ độ $c = Tx$ của nó trong cơ sở $p_1 = ({{ colour.P[0][0] }}, {{ colour.P[1][0] }}, {{ colour.P[2][0] }})$, $p_2 = ({{ colour.show.p2 | join(', ') }})$, $p_3 = ({{ colour.show.p3 | join(', ') }})$: từng phần tử như bạn viết trên giấy, phân số gõ như 1/2"
label_c: "Toạ độ $c$ của điểm ảnh $x = ({{ colour.x | join(', ') }})$ trong cơ sở đó: $c_1$ ở ô trên, $c_2$ ở ô giữa, $c_3$ ở ô dưới"
---
Một tệp JPEG không lưu đỏ, xanh lục và xanh lam. Nó lưu một con số cho độ sáng của điểm ảnh, gọi là **độ sáng (luma)**, và hai con số cho màu, gọi là **sắc độ (chroma)**. Mắt bạn nhìn độ sáng tinh hơn nhìn màu rất nhiều, nên hai số sắc độ có thể được lưu thô hơn mà bạn không nhận ra.

Một không gian màu như vậy là một **cơ sở (basis)**. Ba vectơ cơ sở của nó được viết theo RGB, với đỏ ở trên, xanh lục ở giữa và xanh lam ở dưới.

## Không gian màu của bạn

Các vectơ cơ sở $p_1$, $p_2$, $p_3$ là các cột của

$$
P = {{ colour.P | tex }}
$$

![Mỗi dải bắt đầu từ một màu xám ở giữa, rồi thêm vào ít hơn hoặc nhiều hơn một vectơ cơ sở. Dọc theo $p_1$ chỉ có độ sáng thay đổi. Dọc theo $p_2$ và $p_3$ thì màu thay đổi.](figure:your_axes)

Mọi điểm ảnh $x$ đều là một tổ hợp của ba vectơ này:

$$
x = c_1\,p_1 + c_2\,p_2 + c_3\,p_3 = P c
$$

Các số $c_1$, $c_2$, $c_3$ là toạ độ của điểm ảnh trong cơ sở này: $c_1$ là độ sáng, còn $c_2$ và $c_3$ là hai toạ độ sắc độ. Khi lưu một điểm ảnh, bạn có $x$ và cần tìm $c$.

## Nhiệm vụ

1. Viết ma trận $T$ biến các số RGB thành toạ độ trong không gian màu của bạn: $c = Tx$ với mọi điểm ảnh $x$.
2. Tìm toạ độ $c$ của điểm ảnh $x = ({{ colour.x | join(", ") }})$.

## Cần nộp

- $T$, từng phần tử như bạn viết trên giấy: ba hàng, mỗi hàng ba ô. Gõ phân số như `1/2`.
- $c$: độ sáng $c_1$ ở ô trên, rồi đến $c_2$ và $c_3$.

Cả hai phải chính xác.

## Ghi chú

Hãy giải $Pc = x$ bằng [phép khử (elimination)](concept:elimination), như trong *Three Matches, One Affine Map*, với các chữ $r$, $g$, $b$ ở vế phải: các số đứng trước chúng chính là các hàng của $T$. Bạn có thể thử riêng từng hàng. Hàng thứ nhất tính $c_1$, nên nó phải cho 1 với điểm ảnh $p_1$, và cho 0 với các điểm ảnh $p_2$ và $p_3$.

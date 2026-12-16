---
title: Từ không gian xuống giấy
label_P: "Ma trận $P$ của hình vẽ đặt $e_1$ ở $({{ p1 | join(', ') }})$, $e_2$ ở $({{ p2 | join(', ') }})$ và $e_3$ ở $({{ p3 | join(', ') }})$: mỗi hàng một dòng, các phần tử cách nhau bằng dấu cách"
label_c: "Điểm trên giấy nơi đỉnh $({{ corner | join(', ') }})$ được vẽ: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới"
---
Để vẽ một chiếc hộp lên giấy kẻ ô vuông, bạn cần một ánh xạ từ không gian xuống tờ giấy. Một điểm trong không gian có ba toạ độ, còn một điểm trên giấy có hai. Ánh xạ đơn giản nhất kiểu này là cái bạn dùng mỗi lần phác hình một khối lập phương: chọn xem một bước dọc theo mỗi trục trong ba trục sẽ nằm ở đâu trên giấy. Sau đó, vị trí của mọi điểm khác đã được xác định. Ánh xạ này là tuyến tính.

Không gian có ba vectơ cơ sở, mỗi vectơ là một bước dọc theo một trục:

$$
e_1 = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix} \qquad e_2 = \begin{bmatrix} 0 \\ 1 \\ 0 \end{bmatrix} \qquad e_3 = \begin{bmatrix} 0 \\ 0 \\ 1 \end{bmatrix}
$$

Mọi điểm trong không gian đều là một đường đi dọc theo chúng: $(x, y, z) = x\,e_1 + y\,e_2 + z\,e_3$.

## Hình vẽ của bạn

Gốc toạ độ của không gian được vẽ ở gốc toạ độ của tờ giấy, và

- $e_1$ được vẽ ở điểm $({{ p1 | join(", ") }})$ trên giấy;
- $e_2$ được vẽ ở $({{ p2 | join(", ") }})$;
- $e_3$ được vẽ ở $({{ p3 | join(", ") }})$.

![Trái: chiếc hộp của nhiệm vụ trong không gian, với ba vectơ cơ sở ở gốc toạ độ. Phải: tờ giấy, với ba mũi tên mà hình vẽ của bạn tạo ra từ chúng.](figure:box_and_paper)

Hình vẽ này là tuyến tính: một tổ hợp của các điểm trong không gian được vẽ ở đúng tổ hợp đó của các điểm tương ứng trên giấy.

## Nhiệm vụ

1. Viết ma trận $P$ của hình vẽ: ma trận mà $PX$ là điểm trên giấy nơi $X$ được vẽ, với mọi điểm $X$ trong không gian. Bạn phải tự tìm ra nó có bao nhiêu hàng và bao nhiêu cột.
2. Một chiếc hộp có một đỉnh ở gốc toạ độ, và các cạnh của nó nằm dọc theo ba trục. Đỉnh đối diện ở $({{ corner | join(", ") }})$. Đỉnh đối diện đó được vẽ ở đâu trên giấy?

## Cần nộp

- $P$, gõ như khi bạn viết trên giấy: mỗi hàng một dòng, các phần tử cách nhau bằng dấu cách. Biểu mẫu không cho biết nó cần bao nhiêu hàng và bao nhiêu cột.
- Điểm trên giấy: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới.

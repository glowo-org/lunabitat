---
title: Dựng ma trận
label_B: "Ma trận $B$ của ánh xạ tuyến tính đưa $(1, 0)$ tới $({{ b1 | join(', ') }})$ và $(1, 1)$ tới $({{ corner_far | join(', ') }})$, từng phần tử như khi bạn viết trên giấy"
label_q: "Điểm mà $Q = ({{ Q | join(', ') }})$ rơi vào: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới"
---
Hãy tưởng tượng một tờ giấy kẻ ô vuông làm bằng cao su. Ghim nó lại ở gốc toạ độ. Giờ kéo giãn nó, xoay nó, làm nghiêng nó hoặc lật nó lại. Bạn làm gì cũng được, miễn là các đường kẻ vẫn thẳng, song song và cách đều nhau. Mỗi điểm của tờ giấy chuyển tới một chỗ mới. Một ánh xạ của mặt phẳng hoạt động như vậy được gọi là **tuyến tính (linear)**.

Có một thứ mà ánh xạ như thế không bao giờ phá được, đó là một đường đi: một bước dọc theo $u$ và hai bước dọc theo $v$ vẫn là một bước dọc theo $u$ đã di chuyển và hai bước dọc theo $v$ đã di chuyển.

![Tờ giấy trước và sau một ánh xạ tuyến tính. $u$ rơi vào $u'$ và $v$ rơi vào $v'$, nên $u + 2v$ phải rơi vào $u' + 2v'$.](figure:rubber_sheet)

Viết bằng ký hiệu: ánh xạ tuyến tính giữ nguyên các tổ hợp tuyến tính. Nếu $u$ rơi vào $u'$ và $v$ rơi vào $v'$, thì $a\,u + b\,v$ rơi vào $a\,u' + b\,v'$.

Nhân với một ma trận là một ánh xạ kiểu này; trang trước đã cho thấy điều đó. Ở checkpoint này bạn đi theo chiều ngược lại, từ ánh xạ ra ma trận của nó.

Cách này hiệu quả vì mọi điểm đều là một đường đi dọc theo hai vectơ cơ sở: $(x, y) = x\,e_1 + y\,e_2$. Nên nếu bạn biết một ánh xạ tuyến tính đưa $e_1$ và $e_2$ tới đâu, bạn biết nó đưa mọi điểm tới đâu. Những cặp điểm khác cũng dùng được, miễn là chúng không cùng nằm trên một đường thẳng qua gốc toạ độ: bạn có thể dựng lại $e_1$ và $e_2$ từ chúng.

## Ánh xạ của bạn

- Điểm $(1, 0)$, đầu mút của $e_1$, rơi vào $({{ b1 | join(", ") }})$.
- Điểm $(1, 1)$ rơi vào $({{ corner_far | join(", ") }})$.

![Trái: tờ giấy trước ánh xạ, với ô vuông đơn vị, điểm $(1, 1)$ và điểm $Q$ của bạn. Phải: hai điểm rơi mà bạn đã biết.](figure:your_map)

## Nhiệm vụ

1. Viết ma trận $B$ của ánh xạ này: ma trận mà $Bx$ là điểm rơi của $x$, với mọi điểm $x$.
2. Điểm $Q = ({{ Q | join(", ") }})$ rơi vào đâu?

## Cần nộp

- $B$, từng phần tử như khi bạn viết trên giấy: biểu mẫu có hai hàng, mỗi hàng hai ô.
- Điểm rơi của $Q$: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới.

---
title: Dựng ma trận
label_B: "Ma trận $B$ của ánh xạ tuyến tính đưa $(1, 0)$ tới $({{ b1 | join(', ') }})$ và $(1, 1)$ tới $({{ corner_far | join(', ') }})$, từng phần tử như khi bạn viết trên giấy"
label_q: "Điểm mà $Q = ({{ Q | join(', ') }})$ rơi tới: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới"
---
Hãy tưởng tượng một tờ giấy kẻ ô vuông làm bằng cao su, được ghim lại ở gốc toạ độ. Bạn kéo giãn nó, xoay nó, làm nghiêng nó hay lật nó lại đều được, miễn là các đường kẻ vẫn thẳng, song song và cách đều nhau. Một ánh xạ của mặt phẳng hoạt động như vậy được gọi là **ánh xạ tuyến tính (linear map)**.

Ánh xạ tuyến tính giữ nguyên các tổ hợp tuyến tính. Nếu $u$ rơi tới $u'$ và $v$ rơi tới $v'$, thì $a\,u + b\,v$ rơi tới $a\,u' + b\,v'$: vẫn đường đi cũ, trên các mũi tên mới.

![Tờ giấy trước và sau một ánh xạ tuyến tính. $u$ rơi tới $u'$ và $v$ rơi tới $v'$, nên $u + 2v$ phải rơi tới $u' + 2v'$.](figure:rubber_sheet)

Phép nhân với một ma trận là một ánh xạ kiểu này. Ở đây bạn đi theo chiều ngược lại, từ ánh xạ ra ma trận của nó.

## Ánh xạ của bạn

- Điểm $(1, 0)$, đầu mũi tên $e_1$, rơi tới $({{ b1 | join(", ") }})$.
- Điểm $(1, 1)$ rơi tới $({{ corner_far | join(", ") }})$.

![Trái: tờ giấy trước ánh xạ, với ô vuông đơn vị, điểm $(1, 1)$ và điểm $Q$ của bạn. Phải: hai điểm rơi mà bạn đã biết.](figure:your_map)

## Nhiệm vụ

1. Viết ma trận $B$ của ánh xạ này: ma trận mà $Bx$ là điểm rơi của $x$, với mọi điểm $x$.
2. Điểm $Q = ({{ Q | join(", ") }})$ rơi tới đâu?

## Cần nộp

- $B$, từng phần tử như khi bạn viết trên giấy: biểu mẫu có hai hàng, mỗi hàng hai ô.
- Điểm rơi của $Q$: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới.

<!-- hints -->
Các cột của $B$ cho bạn biết điều gì?

<!-- hint -->
Từ $(1, 0)$ và $(1, 1)$, làm sao đi tới được $(0, 1)$?
<!-- /hints -->

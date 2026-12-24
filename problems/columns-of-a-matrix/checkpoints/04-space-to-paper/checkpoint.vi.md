---
title: Từ không gian xuống giấy
label_P: "Ma trận $P$ của hình vẽ đặt $e_1$ ở $({{ p1 | join(', ') }})$, $e_2$ ở $({{ p2 | join(', ') }})$ và $e_3$ ở $({{ p3 | join(', ') }})$: mỗi hàng một dòng, các phần tử cách nhau bằng dấu cách"
label_c: "Điểm trên giấy nơi đỉnh $({{ corner | join(', ') }})$ được vẽ: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới"
---
Để vẽ một chiếc hộp lên giấy kẻ ô vuông, bạn cần một ánh xạ từ không gian xuống tờ giấy. Bạn vẫn dùng một ánh xạ như thế mỗi lần phác hình một khối lập phương: bạn chọn xem một bước dọc theo mỗi trục trong ba trục nằm ở đâu trên giấy, và từ đó vị trí của mọi điểm khác cũng được xác định. Ánh xạ này là tuyến tính: một tổ hợp của các điểm trong không gian được vẽ ở đúng tổ hợp đó của các điểm tương ứng trên giấy.

Ba bước đó là các vectơ cơ sở của không gian: $e_1 = (1, 0, 0)$, $e_2 = (0, 1, 0)$ và $e_3 = (0, 0, 1)$.

## Hình vẽ của bạn

Gốc toạ độ của không gian được vẽ ở gốc toạ độ của tờ giấy, và

- $e_1$ được vẽ ở điểm $({{ p1 | join(", ") }})$ trên giấy;
- $e_2$ được vẽ ở $({{ p2 | join(", ") }})$;
- $e_3$ được vẽ ở $({{ p3 | join(", ") }})$.

![Trái: chiếc hộp của nhiệm vụ trong không gian, với ba vectơ cơ sở ở gốc toạ độ. Phải: tờ giấy, với ba mũi tên mà chúng trở thành trong hình vẽ của bạn.](figure:box_and_paper)

## Nhiệm vụ

1. Viết ma trận $P$ của hình vẽ: ma trận mà $PX$ là điểm trên giấy nơi $X$ được vẽ, với mọi điểm $X$ trong không gian. Nó có bao nhiêu hàng và bao nhiêu cột là điều bạn phải tự tìm ra.
2. Một chiếc hộp có một đỉnh ở gốc toạ độ, và các cạnh của nó nằm dọc theo ba trục. Đỉnh đối diện ở $({{ corner | join(", ") }})$. Đỉnh đối diện đó được vẽ ở đâu trên giấy?

## Cần nộp

- $P$, gõ như khi bạn viết trên giấy: mỗi hàng một dòng, các phần tử cách nhau bằng dấu cách. Biểu mẫu không cho biết nó cần bao nhiêu hàng và bao nhiêu cột.
- Điểm trên giấy: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới.

<!-- hints -->
$P e_1$ là cột nào của $P$?

<!-- hint -->
Một cột của $P$ chứa mấy con số?
<!-- /hints -->

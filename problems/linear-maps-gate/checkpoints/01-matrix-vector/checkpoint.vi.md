---
title: "Nhân ma trận với vectơ: bước thứ nhất"
label_A: "Ma trận $A$ của ánh xạ tuyến tính đưa $({{ u1 | join(', ') }})$ tới $({{ w1 | join(', ') }})$ và $({{ u2 | join(', ') }})$ tới $({{ w2 | join(', ') }})$, điền từng phần tử như khi bạn viết trên giấy"
label_q: "Điểm mà ánh xạ đó đưa góc $Q = ({{ corner | join(', ') }})$ tới: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới"
---
Bước thứ nhất của quy trình là một ánh xạ tuyến tính của mặt phẳng, có ma trận $A$: nó đưa điểm $x$, viết thành cột, tới $Ax$.

Đề không cho $A$, chỉ cho biết nó đưa hai điểm tới đâu:

- điểm $({{ u1 | join(', ') }})$ đi tới $({{ w1 | join(', ') }})$;
- điểm $({{ u2 | join(', ') }})$ đi tới $({{ w2 | join(', ') }})$.

![Màn hình của bạn, $y$ hướng xuống. Trái: hai điểm. Phải: nơi bước $A$ đưa chúng tới, mỗi điểm giữ nguyên màu của nó.](figure:given_points)

## Cần nộp

- Ma trận $A$, điền từng phần tử như khi bạn viết trên giấy.
- Điểm mà $A$ đưa góc $Q = ({{ corner | join(', ') }})$ của mảnh ảnh tới: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới.

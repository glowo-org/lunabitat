---
title: "Nhân ma trận với vectơ: bước thứ nhất"
label_A: "Ma trận $A$ của ánh xạ tuyến tính đưa $({{ u1 | join(', ') }})$ tới $({{ w1 | join(', ') }})$ và $({{ u2 | join(', ') }})$ tới $({{ w2 | join(', ') }})$, điền từng phần tử như khi bạn viết trên giấy"
label_q: "Điểm mà ánh xạ đó đưa góc $Q = ({{ corner | join(', ') }})$ tới: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới"
---
Một quy trình tăng cường dữ liệu (augmentation pipeline) làm biến dạng từng mảnh ảnh huấn luyện trước khi mạng nơ-ron nhìn thấy nó. Quy trình này có hai bước, và mỗi bước là một ánh xạ tuyến tính của mặt phẳng. Gốc toạ độ nằm ở tâm mảnh ảnh, và $y$ hướng xuống, như trên màn hình. Bốn góc của mảnh ảnh là

$$
({{ table[0] | join(', ') }}) \qquad ({{ table[1] | join(', ') }}) \qquad ({{ table[2] | join(', ') }}) \qquad ({{ table[3] | join(', ') }})
$$

Một điểm là một cột, và ma trận của một ánh xạ đứng bên trái điểm mà nó di chuyển: bước có ma trận $A$ đưa điểm $x$ tới $Ax$.

## Bước thứ nhất

Bạn không được cho ma trận của bước thứ nhất, $A$. Bạn chỉ biết nó đưa hai điểm tới đâu:

- điểm $({{ u1 | join(', ') }})$ đi tới $({{ w1 | join(', ') }})$;
- điểm $({{ u2 | join(', ') }})$ đi tới $({{ w2 | join(', ') }})$.

![Bên trái: hai điểm. Bên phải: nơi bước $A$ đưa chúng tới, mỗi điểm giữ màu của nó.](figure:given_points)

## Cần nộp

- Ma trận $A$ của bước này, từng phần tử như khi bạn viết trên giấy: biểu mẫu có hai hàng, mỗi hàng hai ô.
- Điểm mà $A$ đưa góc $Q = ({{ corner | join(', ') }})$ của mảnh ảnh tới: toạ độ $x$ ở ô trên, toạ độ $y$ ở ô dưới.

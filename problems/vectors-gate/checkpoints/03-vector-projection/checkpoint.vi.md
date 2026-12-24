---
title: "Hình chiếu: một đường cao"
label_foot: "Chân $F$ của đường vuông góc hạ từ ${{ height_from }}$ xuống đường thẳng qua ${{ side[0] }}$ và ${{ side[1] }}$, với $A = ({{ A | join(', ') }})$, $B = ({{ B | join(', ') }})$ và $C = ({{ C | join(', ') }})$: các toạ độ $x$, $y$, $z$ từ trên xuống dưới"
label_height: "Độ dài đường cao hạ từ ${{ height_from }}$: khoảng cách từ ${{ height_from }}$ tới $F$"
---
Vẫn tam giác đó:

$$
A = ({{ A | join(', ') }}) \qquad B = ({{ B | join(', ') }}) \qquad C = ({{ C | join(', ') }})
$$

**Đường cao** (height) hạ từ ${{ height_from }}$ là đoạn thẳng đi từ ${{ height_from }}$ tới đường thẳng qua ${{ side[0] }}$ và ${{ side[1] }}$, và vuông góc với đường thẳng đó. Điểm $F$, nơi nó gặp đường thẳng, là **chân** (foot) của đường cao. $F$ không nhất thiết nằm giữa ${{ side[0] }}$ và ${{ side[1] }}$.

![Đỉnh ${{ height_from }}$ (cam) và đường thẳng qua ${{ side[0] }}$ và ${{ side[1] }}$ (xanh dương, nét đứt ở phần ngoài tam giác).](figure:height_givens)

## Cần nộp

- Chân $F$: các toạ độ $x$, $y$ và $z$ của nó, từ trên xuống dưới.
- Độ dài đường cao.

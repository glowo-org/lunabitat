---
title: "Tích có hướng: một pháp tuyến và một diện tích"
label_n: "Vectơ pháp tuyến đơn vị $n$ của tam giác với $A = ({{ A | join(', ') }})$, $B = ({{ B | join(', ') }})$ và $C = ({{ C | join(', ') }})$, chỉ về phía có camera đặt tại $E = ({{ E | join(', ') }})$: các thành phần $x$, $y$, $z$ từ trên xuống dưới"
label_area: "Diện tích tam giác $ABC$"
---
Vẫn tam giác đó, và một camera đặt tại điểm $E$:

$$
A = ({{ A | join(', ') }}) \qquad B = ({{ B | join(', ') }}) \qquad C = ({{ C | join(', ') }}) \qquad E = ({{ E | join(', ') }})
$$

![Tam giác của bạn và camera $E$ (xanh mòng két).](figure:normal_givens)

Có hai mũi tên dài 1 vuông góc với mặt phẳng chứa tam giác, mỗi mũi tên ở một phía của nó. Camera không nằm trong mặt phẳng đó, nên đúng một trong hai mũi tên chỉ về phía có camera. Mũi tên đó là **vectơ pháp tuyến** (normal) $n$ của checkpoint này.

## Cần nộp

- $n$: dài 1, vuông góc với mặt phẳng chứa tam giác, chỉ về phía của mặt phẳng có camera. Các thành phần $x$, $y$ và $z$ của nó đi từ trên xuống dưới.
- Diện tích tam giác.

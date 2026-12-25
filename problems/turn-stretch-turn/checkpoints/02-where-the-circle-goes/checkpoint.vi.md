---
title: Đường tròn đi về đâu
label_v1: "$v_1$: một vectơ đơn vị mà $A = {{ A | tex }}$ kéo giãn nhiều nhất, phần tử $x$ ở ô trên. Gõ căn bậc hai như `3/sqrt(17)`"
label_v2: "$v_2$: một vectơ đơn vị mà $A$ kéo giãn ít nhất"
label_a1: "$A v_1$: bán trục dài của hình elip"
label_a2: "$A v_2$: bán trục ngắn của hình elip"
---
Vẫn là phép biến dạng (warp) đó của bạn, kèm những gì bạn đã tìm được:

$$
A = {{ A | tex }} \qquad G = A^\top A = {{ w_G | tex }} \qquad \sigma_1 = {{ w_s1 }}, \quad \sigma_2 = {{ w_s2 }}
$$

Ở đâu đó trên đường tròn đơn vị có một bước mà $A$ kéo giãn ${{ w_s1 }}$ lần, mức nhiều nhất có thể. Ở một chỗ khác có một bước mà nó kéo giãn ${{ w_s2 }}$ lần, mức ít nhất.

![Trái: mười hai bước có độ dài 1, trong đó có $e_1$ (xanh dương) và $e_2$ (cam). Phải: nơi $A$ đưa mỗi bước tới. Hai phần không vẽ cùng tỉ lệ.](figure:unit_steps)

Cả đường tròn đơn vị trở thành hình elip ở bên phải. Hình elip có hai **bán trục (half-axis)**: mũi tên từ tâm tới một điểm xa tâm nhất, và mũi tên từ tâm tới một điểm gần tâm nhất. Vậy bán trục dài là nơi bước bị kéo giãn nhiều nhất rơi xuống, còn bán trục ngắn là nơi bước bị kéo giãn ít nhất rơi xuống.

## Nhiệm vụ

1. Tìm một vectơ đơn vị $v_1$ mà $A$ kéo giãn nhiều nhất, và một vectơ đơn vị $v_2$ mà $A$ kéo giãn ít nhất.
2. Tính hai bán trục của hình elip, $A v_1$ và $A v_2$.

## Cần nộp

Bốn vectơ, mỗi vectơ có phần tử $x$ ở ô trên và phần tử $y$ ở ô dưới:

- $v_1$ và $v_2$, cả hai đều có độ dài 1;
- $A v_1$ và $A v_2$, tính ra dài bao nhiêu thì để nguyên bấy nhiêu.

Mỗi vectơ trong bốn vectơ có thể chỉ theo chiều nào cũng được: hai đầu của một đường kính bị kéo giãn như nhau, nên dấu nào cũng được chấp nhận, xét riêng cho từng vectơ. Phần tử có căn bậc hai thì cứ gõ nguyên dạng, chẳng hạn `3/sqrt(17)` hoặc `-5/sqrt(17)`.

<!-- hints -->
*Bowl, Trough or Saddle*: phép dịch đơn vị nào cho sai số lớn nhất, nhỏ nhất?
<!-- /hints -->

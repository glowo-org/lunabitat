---
title: Hình elip của đám điểm
label_lams: "Phương sai lớn nhất và nhỏ nhất của đám điểm của bạn dọc theo một hướng, với $C = {{ C | tex }}$: số lớn nhất ở ô trên"
label_axis: "Một hướng mà dọc theo đó phương sai của đám điểm của bạn lớn nhất: bất kỳ vectơ nào dọc theo hướng đó, $x$ ở ô trên"
label_half: "Hai bán trục của hình elip của đám điểm của bạn, tính bằng điểm ảnh: bán trục dài ở ô trên"
---
Hãy xoay hướng $d$ quanh trung bình: phương sai (variance) $d^\top C\, d$ tăng rồi giảm. Ở một hướng nó lớn nhất, và ở một hướng nó nhỏ nhất. Hai hướng này, cùng mức trải rộng dọc theo mỗi hướng, là hình dạng của đám điểm.

Người ta vẽ hình dạng đó thành một hình elip quanh trung bình, gọi là **hình elip của đám điểm**. **Bán trục (half-axis)** của một hình elip chạy từ tâm tới điểm xa nhất của nó (bán trục dài) hoặc tới điểm gần nhất (bán trục ngắn).

Bán trục dài nằm dọc theo hướng có phương sai lớn nhất, bán trục ngắn dọc theo hướng có phương sai nhỏ nhất, và độ dài của mỗi bán trục bằng độ lệch chuẩn dọc theo hướng của nó.

**Độ lệch chuẩn (standard deviation)** là căn bậc hai của phương sai. Nó tính bằng điểm ảnh, giống như các điểm; còn phương sai tính bằng điểm ảnh bình phương.

## Đám điểm của bạn

$$
\mu = {{ mean | tex }} \qquad C = {{ C | tex }}
$$

Ở checkpoint 2, bạn đã đo hai hướng. Dọc theo $d_1$ phương sai là ${{ sh.var1 }}$, và dọc theo $d_2$ là ${{ sh.var2 }}$. Cả hai đều không phải là phương sai lớn nhất hay nhỏ nhất của đám điểm của bạn.

![Các điểm đặc trưng của bạn cùng hai hướng ở checkpoint 2. Mỗi thanh vươn ra một độ lệch chuẩn tính từ trung bình $\mu$ (xanh lá), về cả hai phía.](figure:two_bars)

## Nhiệm vụ

1. Tìm phương sai lớn nhất và nhỏ nhất của đám điểm của bạn, xét mọi hướng $d$.
2. Tìm một hướng mà dọc theo đó phương sai lớn nhất.
3. Tìm hai bán trục của hình elip của đám điểm của bạn.

## Cần nộp

- Hai phương sai: số lớn nhất ở ô trên, số nhỏ nhất ở ô dưới.
- Hướng: vectơ nào nằm dọc theo hướng đó cũng được, độ dài nào và dấu nào cũng được chấp nhận. $x$ ở ô trên và $y$ ở ô dưới.
- Hai bán trục: bán trục dài ở ô trên, bán trục ngắn ở ô dưới. Gõ căn bậc hai như `sqrt(23)`.

<!-- hints -->
Những hướng nào mà $C$ chỉ kéo giãn?
<!-- /hints -->

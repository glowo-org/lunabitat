---
title: Tâm lệch bao xa
label_rate: "Tại $t = {{ time }}$, khoảng cách giữa hai tâm tăng bao nhiêu điểm ảnh mỗi khung hình"
label_x1: "Quãng trượt $x$, tính bằng điểm ảnh, mà tại đó khoảng cách tăng ${{ show.share }}$ điểm ảnh cho mỗi điểm ảnh trượt thêm"
---
Lần này hộp (box) được vẽ không chuẩn: tâm của nó {{ show.off }} tâm của vật (object) {{ y }} điểm ảnh. Rồi vật trượt thẳng sang {{ show.sideways }}, mỗi khung hình (frame) {{ speed }} điểm ảnh. Sau $t$ khung hình, nó đã đi được $x = {{ speed }}\,t$ điểm ảnh.

![Hai tâm tại $t = {{ time }}$, và đường đi của tâm vật từ khung hình 0.](figure:two_centres)

Theo định lý Pythagoras, khoảng cách giữa hai tâm là

$$
d = \sqrt{x^2 + {{ y }}^2}
$$

Ở đây, một công thức nằm trong một công thức khác. Trường hợp này cũng có quy tắc. Khi $d$ phụ thuộc vào $q$, và $q$ phụ thuộc vào $x$, **các độ dốc (slope) nhân với nhau**. Giả sử $q$ tăng 5 khi $x$ tăng 1, và $d$ tăng 4 khi $q$ tăng 1. Khi đó $d$ tăng $4 \cdot 5 = 20$ khi $x$ tăng 1.

Bạn cần thêm hai điều nữa: căn bậc hai là một luỹ thừa, $\sqrt{q} = q^{1/2}$, và độ dốc của một tổng là tổng của các độ dốc.

## Cần nộp

- Tại $t = {{ time }}$: khoảng cách tăng bao nhiêu điểm ảnh mỗi khung hình.
- Quãng trượt $x$ mà tại đó khoảng cách tăng ${{ show.share }}$ điểm ảnh cho mỗi điểm ảnh trượt thêm.

<!-- hints -->
Trong công thức $d$ này, phần nào là $q$?

<!-- hint -->
Mỗi khung hình: bản thân $x$ tăng nhanh đến đâu?
<!-- /hints -->

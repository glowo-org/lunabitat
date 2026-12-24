---
title: Đòn bẩy
label_lev: "Đòn bẩy của từng điểm trong bốn điểm của bạn, tức đường chéo của $P$, với các hoành độ $x = ({{ line.xs | join(', ') }})$: điểm 1 ở ô trên cùng, điểm 4 ở ô dưới cùng"
label_move: "Mỗi hàng khớp trong bốn hàng khớp dịch đi bao nhiêu khi hàng của điểm {{ k4.far_no }} dịch đi ${{ k4.slip }}$: điểm 1 ở ô trên cùng, dương nếu dịch xuống phía dưới ảnh, âm nếu dịch lên"
---
Một bộ dò cạnh (edge detector) đã đánh dấu bốn điểm ảnh trên một vạch kẻ làn đường thẳng, và bạn khớp đường thẳng $y = m\,x + q$ với chúng, như trong *The Line Nobody Is On*. Hàng $i$ của $A$ là $(x_i, 1)$, còn $b$ chứa bốn giá trị đo được $y_i$, tức các hàng của ảnh nơi tìm thấy cạnh.

![Bốn điểm cạnh của bạn trong ảnh, $y$ hướng xuống, đánh số từ trái sang phải. Điểm {{ k4.far_no }} nằm xa ba điểm còn lại.](figure:far_given)

Tại hoành độ của mỗi điểm, đường thẳng khớp đi qua một hàng nào đó của ảnh. Bốn **hàng khớp (fitted rows)** này là $p = P\,b$, với $P$ của checkpoint 2, $A\,(A^\top A)^{-1} A^\top$, tính cho ma trận $A$ này. Giờ $P$ có bốn hàng và bốn cột, mỗi điểm một hàng và một cột, và nó chỉ được tạo từ các $x_i$.

Một điểm quyết định hàng khớp của chính nó đến mức nào? Cho hàng đo được của điểm $i$ dịch đi một điểm ảnh: hàng khớp tại điểm đó dịch đi $P_{ii}$, con số trên đường chéo của $P$. Con số này gọi là **đòn bẩy (leverage)** của điểm $i$.

## Nhiệm vụ

Các điểm của bạn là {{ k4.points }}.

1. Tìm đòn bẩy của từng điểm.
2. Giả sử bộ dò tìm thấy điểm {{ k4.far_no }} ở hàng ${{ k4.yf_new }}$ thay vì ${{ k4.yf }}$, tức là {{ k4.slip_words }}. Mỗi hàng khớp trong bốn hàng khớp dịch đi bao nhiêu?

## Cần nộp

- Bốn đòn bẩy, điểm 1 ở ô trên cùng.
- Bốn độ dịch, theo cùng thứ tự và có dấu: dương khi hàng khớp dịch xuống phía dưới ảnh, theo chiều $y$ tăng, và âm khi nó dịch lên.

<!-- hints -->
Checkpoint 3: các cột vuông góc với nhau, cho cùng một mặt phẳng?

<!-- hint -->
Gram–Schmidt: bắt đầu từ cột nào thì độ dài dễ tính?

<!-- hint -->
Với các độ dịch: độ thay đổi của $b$, viết thành vectơ?
<!-- /hints -->

## Ghi chú

Một cách kiểm tra trước khi gửi: bốn đòn bẩy cộng lại đúng bằng 2.

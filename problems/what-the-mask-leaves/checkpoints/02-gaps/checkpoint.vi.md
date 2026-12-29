---
title: Khoảng trống
label_gaps: "Mỗi đoạn văn có {{ words }} từ. Mỗi từ bị che với xác suất {{ show.c }}, độc lập với các từ khác: số khoảng trống trong một đoạn văn (các từ bị che đứng liền nhau là một khoảng trống, và một từ bị che đứng riêng cũng là một khoảng trống), tính trung bình trên rất nhiều đoạn văn"
---
Các từ bị che đứng liền nhau tạo thành một **khoảng trống (gap)**:

![Vẫn ví dụ trước, có 6 từ bị che trong 3 khoảng trống.](figure:numbered_gaps)

Một từ bị che đứng riêng cũng là một khoảng trống. Khoảng trống cũng có thể nằm ở đầu hoặc ở cuối đoạn văn. Và nếu tất cả các từ đều bị che, cả đoạn văn là một khoảng trống.

Nếu cùng một số từ bị che nằm trong ít khoảng trống hơn, thì các khoảng trống dài hơn, và đoạn văn thường khó điền hơn.

Chương trình của bạn vẫn như trước. Mỗi đoạn văn có {{ words }} từ, và mỗi từ bị che với xác suất {{ show.c }}, độc lập (independent) với các từ khác.

## Cần nộp

Số khoảng trống trong một đoạn văn, tính trung bình trên rất nhiều đoạn văn.

Đừng làm tròn thành số nguyên.

<!-- hints -->
Nếu mỗi khoảng trống chỉ đếm một từ, bạn đếm từ nào?

<!-- hint -->
Khi nào từ thứ 6 được đếm? Còn từ đầu tiên của đoạn văn? Còn từ cuối cùng?
<!-- /hints -->

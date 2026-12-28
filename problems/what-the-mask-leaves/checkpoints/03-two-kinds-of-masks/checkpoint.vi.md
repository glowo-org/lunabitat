---
title: Hai loại mặt nạ
label_all_texts: "Mỗi đoạn văn có {{ words }} từ. Tỉ lệ đoạn văn nhận mặt nạ nhẹ là {{ show.w }} (mỗi từ bị che với xác suất {{ show.light }}), các đoạn văn còn lại nhận mặt nạ nặng (xác suất {{ show.heavy }}). Trong một đoạn văn, mỗi từ bị che độc lập với các từ khác: số khoảng trống trong một đoạn văn (các từ bị che đứng liền nhau là một khoảng trống, và một từ bị che đứng riêng cũng là một khoảng trống), tính trung bình trên tất cả các đoạn văn"
---
Khi một mô hình như vậy trả lời một câu hỏi, nó bắt đầu với một câu trả lời mà mọi từ đều bị che, rồi điền dần từng bước. Vì vậy nó phải luyện tập cả trên những đoạn văn có nhiều từ bị che lẫn trên những đoạn văn có ít từ bị che.

Muốn thế, bây giờ chương trình rút một xác suất cho mỗi đoạn văn, trước khi che từ nào của đoạn văn đó. Một chương trình thật có thể rút bất kỳ số nào từ 0 đến 1. Để đơn giản, chương trình của bạn chỉ biết hai loại mặt nạ (mask), **mặt nạ nhẹ (light)** và **mặt nạ nặng (heavy)**:

![Mỗi loại một đoạn văn, làm ví dụ. Xanh dương: từ bị che.](figure:two_kinds)

- Trong tất cả các đoạn văn, tỉ lệ nhận mặt nạ nhẹ là {{ show.w }}. Ở các đoạn văn này, mỗi từ bị che với xác suất {{ show.light }}{% if chance < 50 %}, như trước{% endif %}.
- Các đoạn văn còn lại, với tỉ lệ {{ show.v }}, nhận mặt nạ nặng. Ở các đoạn văn này, mỗi từ bị che với xác suất {{ show.heavy }}{% if chance > 50 %}, như trước{% endif %}.

Mỗi đoạn văn vẫn có {{ words }} từ. Khi một đoạn văn đã có xác suất của nó, mỗi từ bị che độc lập (independent) với các từ khác. Các khoảng trống được đếm như trước.

## Cần nộp

Số khoảng trống trong một đoạn văn, tính trung bình trên rất nhiều đoạn văn thuộc cả hai loại.

Đừng làm tròn thành số nguyên.

<!-- hints -->
Trong 1000 đoạn văn, bao nhiêu khoảng trống nằm ở các đoạn có mặt nạ nhẹ?
<!-- /hints -->

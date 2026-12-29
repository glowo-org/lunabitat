---
title: Không có manh mối
label_no_clue: "Mỗi đoạn văn có {{ words }} từ. Mỗi từ bị che với xác suất {{ show.c }}, độc lập với các từ khác: số từ bị che không có manh mối trong một đoạn văn (màu xanh lá trong ví dụ: không nhìn thấy từ nào ngay bên cạnh), tính trung bình trên rất nhiều đoạn văn"
---
Hãy đọc `a cup ____ tea` (một tách trà). Bạn biết ngay từ bị che là gì, vì các từ bên cạnh cho bạn biết. Vì vậy, một từ còn nhìn thấy, đứng ngay trước hoặc ngay sau một từ bị che, ta gọi là một **manh mối (clue)** cho từ bị che đó.

Những từ khó là những từ bị che mà không có manh mối:

![Một ví dụ có 9 từ, chỉ còn nhìn thấy "dog" (con chó), "ran" (đã chạy) và "ball" (quả bóng). Xanh lá: 2 từ bị che không có manh mối. 4 từ bị che còn lại (xanh dương) thì có.](figure:no_clue)

Từ đầu tiên và từ cuối cùng của một đoạn văn chỉ có một từ bên cạnh.

## Chương trình của bạn

Mỗi đoạn văn của chương trình có {{ words }} từ. Với mỗi từ, chương trình rút một số ngẫu nhiên mới, và chỉ riêng số này quyết định từ đó có bị che hay không. Mỗi từ bị che với xác suất {{ show.c }}. Vậy việc che từ này độc lập (independent) với việc che các từ khác.

## Cần nộp

Số từ bị che không có manh mối trong một đoạn văn, tính trung bình trên rất nhiều đoạn văn.

Đừng làm tròn thành số nguyên.

<!-- hints -->
Tỉ lệ đoạn văn có từ thứ 6 màu xanh lá là bao nhiêu?

<!-- hint -->
Trong 1000 đoạn văn, bao nhiêu từ đầu tiên có màu xanh lá? Còn từ thứ hai?
<!-- /hints -->

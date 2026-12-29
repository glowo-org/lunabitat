---
title: Giữ nguyên điểm số
label_makeup: "Độ dốc là ${{ show.ga }}$ theo $a$ và ${{ show.gb }}$ theo $b$, và $a$ tăng thêm ${{ show.da }}$. $b$ phải thay đổi bao nhiêu, kèm dấu, để tính theo độ dốc thì điểm số giữ nguyên"
---
Trong ảnh của bạn, điểm số (score) có độ dốc (slope) ${{ show.ga }}$ theo $a$ và độ dốc ${{ show.gb }}$ theo $b$.

Bây giờ điểm ảnh (pixel) thứ nhất sáng lên một chút: $a$ tăng thêm ${{ show.da }}$. Riêng điều đó sẽ làm điểm số thay đổi. Nhưng điểm ảnh thứ hai cũng được phép thay đổi, và nó có thể đưa điểm số về lại chỗ cũ.

![Mỗi điểm là một cặp mức xám, với $a$ sang phải và $b$ lên trên. Điểm màu đen là ảnh của bạn. $a$ đã thay đổi (xanh dương), và $b$ có thể tăng hoặc giảm.](figure:one_has_moved)

Từ đây trở đi, bạn tính xem một thay đổi làm gì **theo độ dốc**: bạn coi như cả hai độ dốc giữ nguyên đúng như trong ảnh của bạn, dù các mức xám thay đổi thế nào. Với những thay đổi nhỏ, điều này gần đúng, và bạn không cần đến công thức dài nữa.

## Cần nộp

$b$ phải thay đổi bao nhiêu để, tính theo độ dốc, điểm số giữ nguyên. Hãy gõ thay đổi, không phải mức xám mới. Nó là số dương nếu điểm ảnh thứ hai sáng lên, và số âm nếu điểm ảnh đó tối đi.

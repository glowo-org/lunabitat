---
title: "Cực tiểu và cực đại: giá trị tốt nhất của trọng số"
label_valley: "Giá trị $w$ của thung lũng"
label_hump: "Giá trị $w$ của ngọn đồi"
label_Lbest: "Mất mát thấp nhất, xét mọi $w$ trong khoảng hẹp, từ ${{ narrow[0] }}$ đến ${{ narrow[1] }}$ (ô trên), và xét mọi $w$ trong khoảng rộng, từ ${{ wide[0] }}$ đến ${{ wide[1] }}$ (ô dưới)"
---
Bây giờ hãy lấy mất mát (loss) trên tất cả các mẫu (example) cùng lúc. Có người đã đo nó tại nhiều giá trị của $w$, và đã vẽ một đường cong trơn đi qua các điểm đo:

$$
L(w) = {{ four.L }}
$$

Khi $w$ tăng, đường cong này đổi chiều hai lần. Ở **thung lũng**, nó thôi giảm và bắt đầu tăng. Ở **ngọn đồi**, nó thôi tăng và bắt đầu giảm.

Nhưng $w$ không thể nhận mọi giá trị. Để tiết kiệm bộ nhớ, người ta thường lưu các trọng số (weight) bằng một định dạng số nhỏ, và một định dạng như vậy chỉ chứa được các giá trị trong một khoảng nhất định. Với $w$ của bạn, có hai khoảng để chọn: khoảng hẹp đi từ ${{ narrow[0] }}$ đến ${{ narrow[1] }}$, khoảng rộng đi từ ${{ wide[0] }}$ đến ${{ wide[1] }}$, tính cả hai đầu.

![Hai khoảng. Đường màu cam là chỗ trọng số của bạn đang đứng.](figure:two_ranges)

Khoảng rộng đáng giá bao nhiêu?

## Cần nộp

- Giá trị $w$ của thung lũng, và giá trị $w$ của ngọn đồi.
- Mất mát thấp nhất, xét mọi $w$ trong khoảng hẹp (ô trên), và xét mọi $w$ trong khoảng rộng (ô dưới). Gõ mất mát, không gõ trọng số.

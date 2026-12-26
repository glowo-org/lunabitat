---
title: Chờ hay lấy
label_t: "Thời điểm $t$, tính bằng giây, mà tác nhân nên lấy hũ"
label_V: "Giá trị của hũ tại thời điểm này, $V(t)$"
label_c0: "Hũ kia, cũng có {{ r }} đồng xu rơi vào mỗi giây: số đồng xu ít nhất phải có lúc đầu để tác nhân nên lấy nó ngay"
---
Trong học tăng cường (reinforcement learning), một chương trình dựa vào các phần thưởng (reward) để học xem nên làm gì. Nó gọi là **tác nhân (agent)**. Tác nhân cũng phải biết khi nào nên thôi chờ.

Trong một trò chơi, tác nhân đứng trước một cái hũ có {{ c }} đồng xu. Đồng xu rơi vào hũ liên tục, {{ r }} đồng mỗi giây. Tác nhân được lấy hũ một lần, vào lúc nào cũng được, và sau đó trò chơi kết thúc.

Nó có thể chờ mãi. Nhưng với một tác nhân, phần thưởng đến càng muộn thì thường càng ít giá trị. Điều này gọi là **chiết khấu (discounting)**. Ở đây, một đồng xu lấy được sau $t$ giây chỉ có giá trị bằng $e^{-t/{{ n }}}$ lần một đồng xu lúc đầu. Vậy giá trị của hũ là

$$
V(t) = ({{ c }} + {{ r }}\,t)\,e^{-t/{{ n }}}
$$

![Trái: số đồng xu trong hũ. Phải: giá trị của một đồng xu.](figure:pot_and_coin)

## Một hũ khác

Có một hũ khác, cũng có {{ r }} đồng xu rơi vào mỗi giây, và đồng xu cũng mất giá theo cách đó. Nhưng lúc đầu hũ này có nhiều đồng xu hơn. Nhiều đến mức chờ chỉ làm giá trị của nó giảm: tác nhân nên lấy nó ngay.

## Cần nộp

- Thời điểm $t$ mà tại đó hũ thứ nhất có giá trị lớn nhất.
- Giá trị của nó khi đó.
- Số đồng xu ít nhất mà hũ kia phải có lúc đầu để tác nhân nên lấy nó ngay.

<!-- hints -->
$V$ là một tích: ở chỗ cao nhất, nó dốc bao nhiêu?

<!-- hint -->
Với hũ kia: thêm xu lúc đầu thì thời điểm tốt nhất thay đổi thế nào?
<!-- /hints -->

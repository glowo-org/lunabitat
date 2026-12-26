---
title: Thời điểm tốt nhất của một lượt huấn luyện
label_shorter: "Mất mát thấp nhất trên tập kiểm định của lượt ngắn, từ $t = 0$ đến $t = {{ T1 }}$"
label_longer: "Mất mát thấp nhất trên tập kiểm định của lượt dài, từ $t = 0$ đến $t = {{ T2 }}$"
---
Trong một lượt huấn luyện, chương trình lưu một bản sao của mạng sau mỗi epoch. Khi lượt huấn luyện kết thúc, bạn giữ bản sao có mất mát trên tập kiểm định (validation loss) thấp nhất, và bỏ các bản khác. Vậy điều quan trọng là mất mát thấp nhất của cả lượt.

Lấy lại mất mát (loss) của checkpoint 1:

$$
L(t) = {{ show.loss }}
$$

Epoch nào cũng tốn thời gian và tiền bạc. Vì vậy có hai kế hoạch cho lượt huấn luyện này:

- lượt ngắn kết thúc sau {{ T1 }} epoch;
- lượt dài đi tiếp, và kết thúc sau {{ T2 }} epoch.

![Hai kế hoạch. Cho đến epoch {{ T1 }}, chúng là cùng một lượt huấn luyện.](figure:two_plans)

Mạng mà bạn nhận được từ mỗi kế hoạch tốt đến đâu?

## Cần nộp

- Mất mát thấp nhất trên tập kiểm định của lượt ngắn.
- Mất mát thấp nhất trên tập kiểm định của lượt dài.

Gõ mất mát, không gõ epoch. Đừng làm tròn: cả hai mất mát đều là số thập phân ngắn.

<!-- hints -->
Hình dung mỗi lượt huấn luyện là một đoạn của đường cong.
<!-- /hints -->

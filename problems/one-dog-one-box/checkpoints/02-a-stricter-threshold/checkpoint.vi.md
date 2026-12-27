---
title: Ngưỡng khắt khe hơn
label_alarms: "Ngưỡng 3/4. Từ trên xuống, mỗi hộp nhận con chó có IoU cao nhất trong những con chưa được nhận, nếu IoU đó ít nhất là 3/4. Đánh dấu dòng của mọi hộp **báo nhầm**."
---
Có khi một hộp chỉ khớp sơ sơ thì chẳng dùng được vào việc gì. Hãy nghĩ đến một chương trình cắt từng con chó ra khỏi ảnh: hộp mà lệch thì nó cắt mất đầu hoặc đuôi. Với một chương trình như thế, bạn muốn biết mô hình tìm thấy bao nhiêu con chó bằng một hộp thật khớp.

Vì vậy ngưỡng (threshold) được nâng từ 1/2 lên 3/4. Bức ảnh, bảy hộp và mọi IoU vẫn như trước:

![Bức ảnh của bạn. Nét đứt: các hộp vẽ tay quanh từng con chó. Xanh dương: các hộp của mô hình, đánh số từ điểm số cao nhất trở xuống.](figure:your_photo)

$$
\begin{array}{c|c|ccc} \text{hộp} & \text{điểm số} & \text{A} & \text{B} & \text{C} \\ \hline {{ lines }} \end{array}
$$

Quy tắc vẫn vậy, chỉ thay 1/2 bằng 3/4: trong những con chó chưa được nhận, mỗi hộp nhận con có IoU cao nhất, nếu IoU này ít nhất là 3/4. Một con chó là chưa được nhận nếu chưa hộp nào đứng trước nhận nó. Hộp nhận được một con chó là một phát hiện đúng, còn hộp không nhận con chó nào là một lần báo nhầm.

## Cần nộp

Đánh dấu dòng của mọi hộp báo nhầm ở ngưỡng 3/4.

Các dấu lại được chấm chung một lần: bạn đạt nếu đánh dấu mọi hộp báo nhầm và không đánh dấu phát hiện đúng nào. Không IoU nào gần 3/4 đến mức việc làm tròn ảnh hưởng đến kết quả.

<!-- hints -->
Lên ngưỡng 3/4, những con chó nào trở lại thành chưa được nhận?
<!-- /hints -->

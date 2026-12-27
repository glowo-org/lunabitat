---
title: Bảy hộp cho ba con chó
label_alarms: "Ngưỡng 1/2. Từ trên xuống, mỗi hộp nhận con chó có IoU cao nhất trong những con chưa được nhận, nếu IoU đó ít nhất là 1/2. Đánh dấu dòng của mọi hộp **báo nhầm**."
---
Bức ảnh này có ba con chó A, B và C. Mô hình đã vẽ bảy hộp:

![Bức ảnh của bạn. Nét đứt: các hộp vẽ tay quanh từng con chó. Xanh dương: các hộp của mô hình, đánh số từ điểm số cao nhất trở xuống.](figure:your_photo)

Đây là danh sách của mô hình, điểm số (score) cao nhất đứng trước. Các cột A, B và C ghi IoU của mỗi hộp với hộp vẽ tay quanh con chó đó:

$$
\begin{array}{c|c|ccc} \text{hộp} & \text{điểm số} & \text{A} & \text{B} & \text{C} \\ \hline {{ lines }} \end{array}
$$

## Khi nào một hộp được tính

Các hộp lần lượt nhận chó, từ hộp 1 xuống đến hộp 7. Khi đến lượt một hộp:

- Nó chỉ xét những con chó **chưa được nhận**, tức là chưa hộp nào đứng trước nhận, và chọn con có IoU cao nhất.
- Nếu IoU này ít nhất bằng **ngưỡng (threshold)**, ở đây là 1/2, thì hộp **nhận** con chó đó. Từ lúc ấy, con chó thuộc về hộp này.

Hộp nhận được một con chó là một **phát hiện đúng**. Hộp không nhận con chó nào là một lần **báo nhầm**.

## Cần nộp

Danh sách này có sẵn trên trang nộp bài. Ở đó, hãy đánh dấu dòng của mọi hộp báo nhầm, và để nguyên các phát hiện đúng.

Các dấu được chấm chung một lần: bạn đạt nếu đánh dấu mọi hộp báo nhầm và không đánh dấu phát hiện đúng nào. Các IoU được làm tròn đến hai chữ số thập phân, nhưng không số nào gần 1/2 đến mức việc làm tròn ảnh hưởng đến kết quả.

<!-- hints -->
Chó nào đã được nhận thì gạch cột của nó đi?

<!-- hint -->
IoU cao nhất của một hộp đã bị gạch. Trên dòng đó còn lại gì?
<!-- /hints -->

Bộ phân loại trả lời một câu hỏi về cả bức ảnh. **Phân vùng ngữ nghĩa (semantic segmentation)** hỏi câu đó với từng điểm ảnh: điểm ảnh này là một phần của cái gì? Câu trả lời là một **mặt nạ (mask)**: mỗi điểm ảnh một số thứ tự lớp. Nhờ nó mà xe biết mặt đường kết thúc ở đâu, và bác sĩ phẫu thuật biết khối u kết thúc ở đâu.

Mỗi cảnh ở đây là một ảnh xám 64×64 có vài hình: **hình tròn**, **hình vuông** và **ngôi sao**. Chúng nằm trên một nền loang lổ, sáng không đều, có nhiễu cảm biến. Kích thước, tỉ lệ và hướng thay đổi, và các hình thường chạm nhau. Bên trong, hình tròn hay hình vuông đều chỉ là một mảng xám phẳng: chỉ đường viền mới phân biệt được chúng.

![Một cảnh, hai cửa sổ nhỏ lấy từ cảnh đó, và mặt nạ của nó. Hai cửa sổ trông giống hệt nhau: một nằm trong hình tròn, một nằm trong hình vuông.](figure:scene_and_mask)

Để nói một điểm ảnh thuộc về *cái gì*, mạng phải nhìn ra xa quanh nó. Để vẽ được mặt nạ, mạng phải biết mỗi hình kết thúc *ở đâu*. Mục tiêu của bài này là hiểu vì sao việc thứ nhất làm việc thứ hai khó đi, và làm thế nào để một mạng làm được cả hai.

Bạn huấn luyện các mạng bằng PyTorch trên GPU của máy chấm, trong một khoảng thời gian giới hạn, và phải đạt một ngưỡng về [IoU trung bình (mean IoU)](concept:segmentation-metrics) của các lớp, trên những cảnh mạng chưa từng thấy.

Một phần của bài là một câu trả lời viết ngắn, do một mô hình AI chấm theo bảng tiêu chí (rubric) mà bạn được xem trước khi nộp.

---
id: D-020
kind: decision
title: Trang đề có hình vẽ theo từng biến thể, widget tương tác, và giọng văn dễ đọc hơn
summary: Bạn thấy các bài đại số tuyến tính toàn chữ và LaTeX, phải tự hình dung, và câu chữ khô; đề xuất hình vẽ sinh theo số của từng biến thể, vài widget kéo thả dùng chung, và hướng dẫn giọng văn cho agent soạn đề.
level: owner
status: accepted
area: problems
links: [D-018, F-011, M-007]
updated: 2026-12-22
---
**Problem**: Bạn làm thử các bài đại số tuyến tính (2026-12-14): không có hình, phải tự mô phỏng trong đầu; câu chữ formal ở cả những chỗ không cần. Bài CV có ảnh mẫu, nhưng phần đề cũng ít hình.

**Story**: "không biết bài toán trông thế nào"; "hiểu được vì sao người ta thiết kế như vậy".

**Options**:
- A. **Hình vẽ SVG sinh từ số của từng biến thể** (vector, lưới bị biến đổi, tam giác, góc), đặt trong đề và trang sau, không bao giờ vẽ ra đáp án; thêm vài **widget kéo thả dùng chung** (theo D-018 A), chủ yếu ở trang sau; kèm **hướng dẫn giọng văn**: hình và trực giác trước, công thức sau, nói chuyện như gia sư, giữ thuật ngữ đúng. Làm thử một bài, rồi sửa 14 bài còn lại, bài CV sửa dần khi đụng tới.
- B. Chỉ hình tĩnh và giọng văn, không widget: rẻ hơn, kém trực quan hơn.
- C. Video kiểu manim cho từng khái niệm: đẹp nhưng không theo số của biến thể, render lâu, tốn nhiều.

**Recommendation**: A. Hình theo biến thể khớp đúng số bạn đang làm; widget dùng lại được ở mọi bài; chi phí chính là một lượt Fable cho mỗi bài cần sửa.

**Owner chọn**: A (2026-12-17, trong chat), sau khi dùng thử ba bài kiểu mới: sửa cả 13 bài đại số tuyến tính còn lại, Opus sửa, Opus soát, rồi dịch tiếng Việt (D-021).

**Thêm** (bạn chọn 2026-12-19): các bài CV cũng sửa hết theo từng đợt, không đợi đến khi đụng tới: bài tầng 1–2 chưa giải trước, rồi tầng 3, rồi bài đã giải. Dùng đúng lời giao của PR 42.

**Đổi bởi D-022** (2026-12-22): bài CV không giảng lại kiến thức nền trong đề, và chỉ có một hai hình cho trọng tâm.

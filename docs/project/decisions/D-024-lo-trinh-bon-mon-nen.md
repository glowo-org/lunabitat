---
id: D-024
kind: decision
title: Lộ trình tín hiệu, giải tích, xác suất, ML, và thứ tự soạn
summary: Bản nháp 24 khối, 92 kỹ năng cho bốn môn nền; mười kỹ năng CV chuyển sang đó; soạn thành năm đợt, đề xuất bắt đầu bằng tín hiệu.
level: owner
status: proposed
area: problems
links: [D-016, D-019, F-010, W-026, W-027]
updated: 2026-12-25
---
**Đang bàn lại** (2026-12-25): bạn thêm hai đích, học tăng cường cho mô hình lớn và mô hình sinh, và bỏ tầng của CV (W-027). Bản dưới đây viết khi chỉ có CV là đích.

**Problem**: Đại số tuyến tính đã đủ tám khối. Bốn môn nền còn lại chưa có bản đồ. Lộ trình CV còn lẫn kỹ năng của môn khác, như Fourier, huấn luyện mạng, k-means.

**Story**: "đến lúc đọc paper thì hiểu được vì sao người ta thiết kế như vậy"; môn nào có mặt cũng vì CV cần đến nó.

**Bản nháp** (xem ở trang Lộ trình): tín hiệu 5 khối, giải tích 5, xác suất 7, ML 7. Mười kỹ năng CV chuyển sang, giữ tên nên tiến độ không mất: `fft`, `convolution-theorem`, `frequency-filtering`; `linear-classifier`, `backprop`, `training-loop`, `generalization`, `normalization-layers`, `kmeans`, `confusion-matrix`. Bỏ: Laplace, mẹo tích phân, các kiểm định ít dùng, cây quyết định.

**Options** (cùng bản đồ, khác thứ tự; mỗi đợt duyệt ý tưởng riêng):
- A. **Tín hiệu trước**: tín hiệu (4 khối) → giải tích (4) → xác suất (5) → ML (5) → phần còn lại (6). Nối ngay vào bộ lọc bạn vừa học, chỉ cần đại số.
- B. **Đường tới học sâu trước**: giải tích → xác suất → ML → tín hiệu → phần còn lại. Tới mạng nơ-ron sớm hơn, tín hiệu phải đợi.
- C. **Chỉ 18 khối đầu**, theo thứ tự A; sáu khối cuối (nhiễu, tích phân, so sánh hai mô hình, lọc Kalman, gom nhóm, attention) để sau này tính.

**Recommendation**: A. Đúng thứ tự ở D-019, và đợt đầu không phải chờ môn nào khác.

---
id: F-013
kind: feature
title: Trang thống kê tiến độ
summary: Một trang cho thấy bạn đã luyện đều đến đâu, tiến bộ ở đâu và còn yếu chỗ nào, tính từ lịch sử làm bài có sẵn.
level: owner
status: shipped
version: v3
area: web
links: [F-010, F-005, F-012, M-009]
updated: 2026-12-19
---
**Story**: "thấy rõ mình tiến bộ". Tính từ lịch sử làm bài, không cần nhập gì thêm.

**Trang Statistics** (bạn chọn 2026-12-19, qua năm bản mẫu):
- Today: sáu ngày trước là một chuỗi nối vào dòng thời gian của hôm nay (điện thoại chỉ có chuỗi ngày);
- 12 tháng gần nhất, bài tập hoặc Shorts;
- số bài theo rating; pie chart kết quả nộp;
- số kỹ năng theo thời gian, và chúng còn giữ được bao lâu;
- Shorts 7 ngày qua; tuần này so với cùng lúc tuần trước: hơn thì xanh, kém thì vàng.

**Cách đếm**:
- Tuần bắt đầu Chủ Nhật, ngày bắt đầu 4 giờ sáng.
- Faded: quá hạn ôn trong tuần này; quên khi ôn thì không tính.
- Reviewed in time: lẽ ra phai trong tuần này mà đã ôn trước.
- Đúng do đoán thì không tính là đúng. Mỗi câu tính tối đa 3 phút.
- Learnt in all: trên tổng số kỹ năng kho đã có bài.

Tính ở `web/src/lib/stats/`, trang ở `web/src/routes/stats/`.

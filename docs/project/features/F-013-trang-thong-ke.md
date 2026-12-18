---
id: F-013
kind: feature
title: Trang thống kê tiến độ
summary: Một trang cho thấy bạn đã luyện đều đến đâu, tiến bộ ở đâu và còn yếu chỗ nào, tính từ lịch sử làm bài có sẵn.
level: owner
status: accepted
version: v3
area: web
links: [F-010, F-005]
updated: 2026-12-18
---
Bạn muốn có trang này (2026-12-18).

**Story**: "thấy rõ mình tiến bộ".

**Cách làm**: tính từ lượt làm đã lưu từ v0, không cần nhập gì thêm. Chỉ số nào có mặt và giao diện ra sao: Claude làm vài mẫu để bạn chọn trước, như trang lộ trình. Phần trí nhớ giữ nguyên ý bạn ở F-005: không hiện phần trăm.

**Trang gồm** (bạn chọn 2026-12-19, qua bốn bản mẫu), từ trên xuống:
- Today: bài đã giải, Shorts và thời gian, kỹ năng đã ôn, chuỗi ngày (không có tỉ lệ đúng trong ngày);
- heatmap 12 tháng, đổi được giữa bài tập và Shorts; tuần bắt đầu vào Chủ Nhật;
- histogram số bài giải được theo rating; pie chart kết quả nộp bài;
- số kỹ năng theo thời gian, kèm số chưa phai; kỹ năng còn giữ được bao lâu;
- Shorts trong 7 ngày gần nhất;
- tuần này so với cùng thời điểm tuần trước: Shorts (số câu, thời gian, tỉ lệ đúng), Skills (bị phai, kịp ôn trước khi phai, đã học trên tổng số kỹ năng kho có bài). Hơn tuần trước thì xanh, kém hơn thì vàng.

**Tiếp theo**: bảng Today là dòng thời gian trong ngày (bạn chọn 2026-12-19), kèm streak từng ngày; bạn chọn một trong ba cách ghép streak, rồi dựng thật.

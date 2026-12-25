---
id: D-028
kind: decision
title: v2 và v3 tên gì, gồm những gì, sau khi đổi trục
summary: v2 mang tên "Tầng 3–4" và v3 ghi các môn nền chỉ vì CV, cả hai không còn đúng; khép v2 với những gì đã có, và v3 ôm bản đồ ba đích.
level: owner
status: accepted
links: [D-025, D-026, D-027, F-004, v2, v3]
updated: 2026-12-26
---
**Problem**: Hai phiên bản đang mở cùng lúc, và tên cả hai đều lỗi thời. Phần v2 đã có: bài nhiều bước, chấm bằng GPU và bằng AI, bảy bài huấn luyện mô hình nhỏ. Phần chưa có: bài data thật bằng ảnh bạn chụp (F-004, bạn đã duyệt) và bài về mô hình nhỏ, chạy nhanh. v3 đã có đại số tuyến tính, Shorts, trí nhớ và trang thống kê.

**Story**: "biết mình đang ở chặng nào trên bản đồ".

**Options**:
- A. **Khép v2, mở rộng v3.** v2 đổi tên thành "Bài nhiều bước và huấn luyện mô hình nhỏ", bạn phát hành như hiện có. Hai phần chưa có không bị bỏ: bài huấn luyện mới soạn theo khối của bản đồ mới; F-004 hoãn, bàn lại khi có khối cần ảnh thật. v3 đổi tên thành "Luyện hằng ngày trên bản đồ ba đích", thêm: bản đồ mới, trang lộ trình theo chặng, bỏ tầng, chuyển kho bài sang. v3 xong khi những khối mới đầu tiên có bài.
- B. **Khép cả hai, mở v4 "Ba đích"** cho mọi việc mới, kể cả F-004. Ranh giới rõ nhất, nhưng v3 đóng lại khi ôn tập, lộ trình, biến thể và Shorts còn làm dở.
- C. **Chỉ đổi tên**, giữ cả hai cùng mở; F-004 vẫn chờ trong v2. Ít việc nhất, nhưng v2 không có điểm kết thúc.

**Recommendation**: A. Chỉ còn một phiên bản mở, với một điểm kết thúc nhìn thấy được.

**Owner chọn**: A (2026-12-26).

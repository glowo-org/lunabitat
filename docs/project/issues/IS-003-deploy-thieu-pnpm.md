---
id: IS-003
kind: issue
title: Trang chính chưa cập nhật được vì máy Pi không tìm thấy pnpm
summary: Sau khi merge PR 52 (2026-12-22), bước deploy trên Pi dừng ở `pnpm: command not found`; web đang chạy vẫn là bản cũ, PR 54 cũng gặp lỗi này cho tới khi đường dẫn của runner được sửa.
level: owner
status: open
severity: high
asks: Trên Pi, ghi lại đường dẫn cho runner rồi khởi động lại nó (DEPLOY.md, bước 4 và 5), sau đó chạy lại job deploy
area: web
updated: 2026-12-22
---
**Đã biết**: `deploy/update.sh` và CI không đổi từ lần deploy thành công 2026-12-19. `git pull` và `uv sync` chạy được, tới `pnpm install` thì không thấy lệnh. Runner lấy PATH từ `~/actions-runner/.path`, trong đó thư mục của node là đường dẫn thật tới một phiên bản cụ thể: node được nâng cấp thì đường dẫn đó hỏng. Bạn đã ghi lại `.path` và khởi động lại runner (2026-12-22, 23:23; node nay là 26.13.1 của fnm).

**Cùng nguyên nhân**: `lunabitat.service` cũng ghi cứng đường dẫn node lúc cài. Nếu bản node cũ đã bị xoá thì web không khởi động lại được sau deploy: chạy lại `deploy/install-service.sh`. **Nên làm**: ghi vào DEPLOY.md rằng mỗi lần nâng cấp node thì làm lại hai bước này.

**Hậu quả**: chưa build, chưa chạy migration 012, chưa khởi động lại dịch vụ. Nhưng mã đã được pull, mà web đọc đề thẳng từ thư mục đó, nên trang chính có thể đang hiện đề mới với nút khái niệm bấm không được.

**Sửa xong**: xem job deploy xanh, mở trang chính thấy sidebar bên trái, rồi F-014 chuyển sang `shipped`.

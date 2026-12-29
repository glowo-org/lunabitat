<!-- wayfold 7 -->
# Lunabitat

Lunabitat là kho bài luyện AI kiểu Codeforces, dẫn từng chặng từ các môn nền tới ba đích: thị giác máy tính, học tăng cường cho mô hình lớn, và mô hình sinh (D-025). Claude research và soạn đề theo chủ đề, độ khó, hoặc tương tự bài cũ. Mỗi bài có bộ chấm tự động: AC, WA, TLE, RTE, hoặc metric vượt ngưỡng. Bài cần data thật thì sẽ nhờ bạn tự chụp quanh mình (F-004, chưa làm).

- **Người dùng**: 1 người (owner).
- **Đang ở**: v0 (2026-11-15) và v1 đã phát hành, chạy tại https://lunabitat.glowo.io.vn; v2 (2026-12-26) cũng đã phát hành; đang làm v3, luyện hằng ngày trên bản đồ ba đích (D-028). Kho có 123 bài: 36 bài đại số tuyến tính, 31 bài CV, 20 bài Bits & Bobs, 14 bài xác suất, 8 bài giải tích, 6 bài học sâu, 4 bài tín hiệu, 4 bài học máy, cùng 293 câu ngắn (Shorts) cho 42 kỹ năng; mô hình ngôn ngữ, RL và mô hình sinh chưa có bài.
- **Đang làm**: sáu bài đầu của các cách trả lời mới (D-031, W-029) đã soạn xong, chờ bạn làm thử; 12 ý tưởng còn lại chờ sau đó. Hai khối tiếp theo, hạ gradient và biến ngẫu nhiên: bạn chọn mười bài, bốn bài đầu đã soạn xong, chờ bạn làm thử rồi mới soạn sáu bài còn lại (2026-12-28). 10 bài của hai khối đạo hàm và xác suất đã lên trang chính, chờ bạn duyệt; thứ tự chung ở W-026.
- **Mảng (`area`)**: `problems` (bản đồ kỹ năng, kho đề, sinh đề), `judge` (bộ chấm), `web` (chạy trên Pi5), `compute` (các máy chấm).

## Trước khi làm, mở file này

Không làm theo trí nhớ, nhất là sau compaction: mở file ở đây trước. Bảng có máy kiểm (`python3 problems/briefs/tools/brief.py map`, chạy cả trong CI): file hướng dẫn, lời giao hay công cụ mới mà chưa ghi vào thì báo lỗi. Claude Code dùng `.claude/settings.json`, Codex dùng `.codex/hooks.json` sau khi bạn tin cậy các hook. Kiểm bảng tra đầu phiên và sau compaction, kiểm lời giao trước khi giao agent. Nếu hook chưa chạy, kiểm thủ công theo `problems/briefs/README.md`.

| Việc | Mở trước, theo thứ tự |
|---|---|
| Đầu phiên và sau compaction | `AGENTS.md` (Codex) hoặc `CLAUDE.md` (Claude Code), `REPO.md`, W-026 mục Now |
| Bất cứ việc gì giao cho agent (ý tưởng, soạn, soát, dịch, gợi ý, khái niệm, Shorts) | `problems/briefs/README.md`: chọn dòng của việc đó; lời giao chỉ tạo bằng `brief.py fill`, rồi báo owner những dòng khác bản duyệt |
| Lời giao cho GPT | `problems/briefs/README.md`, rồi bản mới nhất trong `data/drafts/shorts/`; gửi owner bằng file |
| Thêm hay sửa bài | `problems/AUTHORING.md`; docstring của `judge/judge.py` |
| Bản đồ kỹ năng, khối, chặng | `problems/SYLLABUS.md`, `problems/syllabus/` |
| Shorts | `shorts/README.md`, W-017 |
| Khái niệm | `concepts/README.md` |
| Bộ chấm, web, cách trả lời mới | `README.md`, `REPO.md`; việc dở dang ở W-029 |
| Deploy, sao lưu, máy chấm | `DEPLOY.md` |
| Trí nhớ kỹ năng, lộ trình, việc v3 chưa xây | `docs/project/reference/R-001-v3-sketch.md` |
| Đang làm gì, việc gì tiếp theo | W-026; mỗi đợt có `agents.txt` trong thư mục của nó ở `data/drafts/` |

## Cách làm việc với owner

- Từ 2026-12-29, các quy tắc làm việc của Claude cũng áp dụng cho Codex. Giữ nguyên lời giao đã duyệt. Chọn mô hình và mức suy luận cho agent Codex theo bảng **Codex agent assignments** trong `problems/briefs/README.md` (bạn chọn 2026-12-30). Nếu thiếu mô hình thì chờ bạn chọn. Không thay tên mô hình trong cấu hình chấm bài.

- Trả lời owner bằng **tiếng Việt**, xưng "mình", gọi owner là "bạn". Code, commit, mục tầng design/tech viết tiếng Anh; mục tầng owner viết tiếng Việt.
- Secret: thêm chỗ trống vào `.env` rồi nhờ owner điền. Không hỏi secret trong chat, không in file chứa secret.
- Những gì ở tầng owner do owner quyết. Claude đề xuất bằng mục `proposed`, theo mẫu vấn đề, phương án, khuyến nghị.
- Không viết tài liệu bàn giao riêng. Việc dở dang ghi vào `work/`.
- Bước cần root/sudo, hoặc đẩy lên dịch vụ bên ngoài (GitHub…): chuẩn bị sẵn rồi hỏi owner.
- PR: không bật Auto-fix và không đề nghị bật; CI đỏ thì bạn tự báo (bạn nhắc 2026-12-11).
- Trong Claude Code, Claude (Opus 5.6) chủ yếu làm việc trực tiếp với bạn để xây Lunabitat (bạn nhắc 2026-12-08). Mở rộng kho đề (M-007): một subagent Opus 5.6 (xhigh) đề xuất ý tưởng, Claude xem lại rồi báo bạn, bạn chọn thì mới soạn. Opus 5.6 (xhigh) soạn (cả hai việc trước đó của Fable 5.2, bạn đổi 2026-12-26), một Opus 5.6 khác soát, rồi một agent Opus 5.6 nữa sửa theo soát và dịch tiếng Việt; Sonnet 5.6 viết gợi ý. Effort của từng việc ghi ở `problems/briefs/README.md`.
- Khi chuyển lời giao thủ công sang ChatGPT, bạn có ChatGPT Plus, tự tạo nhánh trên repo GitHub được; Claude soạn sẵn lời giao để bạn chuyển (bạn nói 2026-12-18). GPT-6.3 Astra: ý tưởng, góp ý và việc trọng điểm, như vai lên ý tưởng và soạn đề ở đây. GPT-6.2 Sol: việc soạn nhiều; câu hỏi ngắn thì từ 2026-12-24 do Opus 5.6 viết (W-017).
- **Phiên trao đổi với bạn** (bạn nhắc 2026-12-18): Claude tập trung lập kế hoạch, ý tưởng, chiến lược, xây phần lõi và trao đổi với bạn. Việc lặp đi lặp lại (soạn câu hỏi, gợi ý, tóm tắt "See why", hình bấm thử, dịch…) thì giao subagent: một agent làm, một agent khác soát; Claude không làm tay.
- Bài cần thêm mã nguồn thì Claude xây và thử xong phần đó trước, rồi mới giao agent soạn; đổi gì trong mã nguồn thì báo bạn (bạn nhắc 2026-12-26).
- **Bài tốt không bắt người đã thạo kỹ năng mất nhiều thời gian** (bạn nhắc 2026-12-26): thời gian phải nằm ở chỗ suy nghĩ, không ở gõ, tính tay, chờ máy hay làm đi làm lại. Chọn format để bớt những phần đó. Áp dụng cho cả bài lẫn Shorts.
- Lời giao để bạn chuyển cho GPT thì gửi thành file, không dán trong tin nhắn; Shorts thì để ở `data/drafts/shorts/`, đặt tên và viết tiếp theo lời giao gần nhất ở đó (bạn nhắc 2026-12-26).
- Mỗi agent một việc (bạn nhắc 2026-12-18); với Shorts, ai làm gì ở `shorts/README.md`.
- **Nhất quán trước hết** (bạn nhắc 2026-12-19): kết quả bạn đã duyệt là chuẩn cho đợt sau.
  - Trước mỗi việc làm hàng loạt, tìm đợt tương tự đã được duyệt và dùng lại nguyên văn lời giao cùng quy trình của nó (`problems/briefs/`); chỉ thay tên bài, nhánh, đường dẫn. Báo bạn sẽ dùng lời giao nào trước khi chạy.
  - Thấy cần đổi thì đề xuất kèm lý do và chờ bạn đồng ý; làm thử một đợt nhỏ cho bạn duyệt rồi mới áp dụng rộng.
  - Lời giao mới được duyệt thì lưu vào `problems/briefs/` ngay, không để ở thư mục tạm.
- **Kho khái niệm, lệnh tìm và mọi trao đổi với agent đều bằng tiếng Anh** (bạn nhắc 2026-12-22); tiếng Việt chỉ là phần người học đọc.
- Bạn chọn hay đổi ý gì thì Claude ghi vào tài liệu trước khi làm: phiên có thể tự compaction giữa chừng (2026-12-22).
- **Khi bạn nói "mình chạy compaction nhé"** (bạn nhắc 2026-12-28): Claude tự ghi hết ra tài liệu rồi báo đã sẵn sàng hay chưa, bạn không phải liệt kê. Ghi vào mục **Now** ở đầu W-026, chi tiết của đợt nào thì vào `agents.txt` của đợt đó:
  - vừa xong gì, đang làm gì, bước tiếp theo là gì và làm bằng lời giao nào;
  - câu đang hỏi bạn mà chưa có trả lời, ghi nguyên văn, và những gì bạn vừa chọn, nhắc hay sửa trong phiên;
  - agent nào đang chạy, mã của nó, nhận kết quả rồi thì làm gì;
  - nhánh đang đứng, những gì chưa commit, chưa đẩy, chưa merge; việc nhỏ đã thấy mà chưa làm.
  Sau đó chạy kiểm tra tài liệu và commit.
- **Khi bạn nói "phiên vừa được compaction"**: Claude chạy `--start`, đọc mục **Now** của W-026 và `agents.txt` được nhắc ở đó, báo ngắn đang ở đâu, hỏi lại câu còn chờ, rồi làm tiếp.
- Bạn chủ yếu dùng máy tính, ít khi dùng điện thoại (bạn nhắc 2026-12-19): trên điện thoại trang chỉ cần đọc và bấm được, bớt phần không cần thiết, không tốn công làm đẹp.
- Ít agent chạy cùng lúc (bạn nhắc 2026-11-27): nhiều agent dễ mất kiểm soát, khó fallback, nhanh cạn usage, và Fable đắt. Mặc định tối đa 3 agent cùng lúc; cần nhiều hơn thì hỏi trước. Agent soát chạy lần lượt, không bao giờ 2 agent soát cùng lúc (dễ conflict).

## Thư mục này

Mỗi mục là một file nhỏ: `ideas/`, `features/`, `mechanisms/` (cơ chế phía sau), `decisions/`, `issues/` (vấn đề Claude phát hiện), `versions/`, `work/` (việc đang làm), `reference/` (tài liệu dài, tầng tech), `archive/` (mục đã xong, không còn được đọc).

- **Tầng**: `owner` là phần bạn đọc và duyệt; `design` là giao diện; `tech` là implement.
- **Chờ bạn duyệt**: các mục `status: proposed`; trả lời bằng một chữ cái là đủ.
- **Đổi một quyết định đã duyệt**: Claude xem những gì bị ảnh hưởng và lên kế hoạch; nếu một mục khác bạn đã duyệt bị đổi nghĩa, Claude hỏi trước.
- **Xoá**: Claude chỉ xoá việc đã xong và archive mục đã kết thúc; còn lại đều hỏi; chỉ bạn xoá hẳn.
- **Muốn nhắn Claude** (duyệt, ý tưởng, nhận xét): một dòng bắt đầu bằng `- ` trong `INBOX.md`.

Quy tắc đầy đủ: skill `wayfold`.

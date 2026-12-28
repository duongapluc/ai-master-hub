# Bàn giao cho Codex trên Windows · Lavaheart P1 / 03 QA R2

Ngày 2026-12-28. Chủ dự án yêu cầu một lệnh cho Codex trên máy tính để mở R2, chạy đúng hai client, đo FPS và P95, phân tích lỗi, kết thúc phiên và lưu kết quả vào Master Hub. Giữ nguyên giới hạn hai client và không Publish.

## Đã chuẩn bị

- [Quy trình Windows](../prototypes/lavaheart-p1/playtest-03/qa-two-client-r2/windows/) và [công cụ xuất CSV](../prototypes/lavaheart-p1/playtest-03/qa-two-client-r2/windows/read_metrics.py) dùng với [bản R2 ở 91e6987](https://github.com/duongapluc/ai-master-hub/commit/91e698740a17ccbf4d0127c4fea1b485d22e7bf5). Tệp place và hai script Diagnostics giữ nguyên.
- Đã đối chiếu SHA-256 của place. Năm kiểm thử Python đạt. Đã thử đọc 8 tình huống mô phỏng theo 2 cách cấp log, có và không có các dòng chi tiết của client. Bao gồm lượt bình thường, đảo vai, bốn lỗi cũ, lộ gợi ý sớm và thiếu client. Cả 16 lần cho kết quả đúng kỳ vọng, kể cả từ chối báo cáo thiếu dấu nhận diện. Đã chạy lại 35/35 ca mô phỏng QA đạt kỳ vọng.
- Kết quả trên chỉ kiểm tra cách xử lý log và luồng mô phỏng. Không có số đo hiệu năng từ Studio trong lần bàn giao này.

## Cần làm trên máy Windows

Đọc [bàn giao R2](2026-12-28-lavaheart-03-qa-r2.md), thực hiện quy trình Windows khi chủ dự án yêu cầu. Cần bằng chứng hai client độc lập, 12 khoảng đo nếu chạy đủ, lỗi đầu tiên nếu dừng và xác nhận Edit sau khi kết thúc. Chưa xác minh âm thực tế, rig R15 tùy chỉnh và chất lượng chuyển động. Không có quyết định phê duyệt bản đồ mới.

# Bàn giao Lavaheart P1 / 03 QA R2 · 2026-12-28 · Chờ Windows

**BLOCKED trước khi mở Studio.** Yêu cầu của chủ dự án gồm tìm kết quả trên Master Hub, kiểm thử một lượt hai client, đo FPS và P95, kiểm tra lỗi, dừng, xác nhận Edit và lưu bằng chứng. [Báo cáo](../prototypes/lavaheart-p1/playtest-03/qa-two-client-r2/evidence/2026-12-28-232940-windows/REPORT.md) và [nhật ký](../prototypes/lavaheart-p1/playtest-03/qa-two-client-r2/evidence/2026-12-28-232940-windows/preflight.log) ghi lại tình trạng thực tế.

- Tại 003cd44 chỉ có quy trình và kết quả ngoại tuyến. Phiên Linux không thể gọi list_roblox_studios trên máy Windows. Không khởi chạy client nào. Chưa xác minh Studio, Edit, số đo, hình ảnh hoặc âm phát ra.
- Đã tải và đối chiếu SHA-256 của R2 từ 91e6987. Bốn đầu vào lỗi cũ được phát hiện ngoại tuyến. Đã tái hiện trường hợp badLane báo đạt khi server từ chối do sai vị trí. Không thay đổi mã game hoặc QA, không Publish. Chưa có quyết định sửa hoặc duyệt mới.
- Codex trên Windows cần tìm phiên đang hoạt động hoặc log R2 mới nhất trước. Nếu đã có lượt thử, thu bằng chứng và đồng bộ lượt đó. Nếu chưa, chạy đúng một phiên hai client theo [quy trình](../prototypes/lavaheart-p1/playtest-03/qa-two-client-r2/windows/). Quan sát nguyên nhân từ chối chọn làn trên người có lượt. Thu cả server và C1/C2, xuất dữ liệu đủ cơ sở, kết thúc và kiểm tra Edit.
- Giữ báo cáo BLOCKED riêng. Lưu báo cáo có số liệu vào thư mục mới theo thời điểm bắt đầu trên Windows. Không dùng số mô phỏng thay cho phép đo.

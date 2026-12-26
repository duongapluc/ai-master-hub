# Trạng thái chung

Cập nhật: 2026-12-26

| Hạng mục | Trạng thái | Bằng chứng |
| --- | --- | --- |
| Repository riêng tư | Đã kiểm chứng | GitHub API: `duongapluc/ai-master-hub`, private, nhánh main |
| Connector tài khoản B | Đã kiểm chứng đọc | README.md và SYNC_TEST.md đã đọc được; metadata repo cho biết có quyền push |
| Connector tài khoản A | Chưa kiểm chứng độc lập | Cần thử đọc dữ liệu mới và ghi bàn giao từ tài khoản A |
| Codex CLI Windows | Người dùng báo cáo hoàn tất | Trình cài đặt báo 0.180.0; người dùng xác nhận lệnh đã chạy |
| GitHub MCP trên Codex | Người dùng báo cáo hoàn tất | Cần thử truy cập file thực tế trong Codex |
| Bộ nhớ chung | Đã kiểm chứng khởi tạo | 11 file nền tảng đã được tạo và đọc lại trên main |
| Chỉ dẫn 2 Project | Người dùng xác nhận | Đã tạo MASTER PROJECT và thêm instructions cả hai tài khoản; chưa xác minh trực tiếp |
| Nhập dữ liệu cũ | Đã nhập bản tổng hợp Roblox | Hai PDF 375 trang phần văn bản, thiết kế/kỹ thuật/milestones/handoff trong projects/roblox; còn thiếu bản gốc/source |
| Kiểm tra bàn giao hai chiều | Chưa hoàn tất | Xem NEXT_TASKS.md |

## Dự án
- [Roblox](projects/roblox/README.md): Co-op Puzzle Party / The Four Switches. Trạng thái lịch sử M4.2 PARTIALLY VERIFIED, HEAD main d179499; 2-client Playtest bị chặn Sign in. User chỉ cần 2 client vì hạn chế máy. Đọc [handoff](projects/roblox/handoffs/2026-12-26-m4-2.md) trước khi tiếp tục.

## Chặn/khó khăn
- Chưa có dữ liệu máy/game repo trực tiếp, GDD/TDD và AGENTS.md nguyên văn; trạng thái M4.2 là báo cáo lịch sử, cần preflight lại.
- Token dùng cho Codex có hạn và biến môi trường có thể chỉ tồn tại trong phiên PowerShell hiện tại.

# Trạng thái chung

Cập nhật: 2026-12-26

| Hạng mục | Trạng thái | Bằng chứng |
| --- | --- | --- |
| Repository riêng tư | Đã kiểm chứng | GitHub API: `duongapluc/ai-master-hub`, private, nhánh main |
| Connector tài khoản B | Đã kiểm chứng đọc | README.md và SYNC_TEST.md đã đọc được; metadata repo cho biết có quyền push |
| Connector tài khoản A | Có bằng chứng đọc/ghi | SYNC_ACCOUNT_A.md và commit b1e2f117; tài khoản B đọc và đối chiếu thành công; danh tính A không xác minh độc lập |
| Codex CLI Windows | Người dùng báo cáo hoàn tất | Trình cài đặt báo 0.180.0; người dùng xác nhận lệnh đã chạy |
| GitHub MCP trên Codex | Người dùng báo cáo hoàn tất | Cần thử truy cập file thực tế trong Codex |
| Bộ nhớ chung | Đã kiểm chứng khởi tạo | 11 file nền tảng đã được tạo và đọc lại trên main |
| Chỉ dẫn 2 Project | Người dùng xác nhận | Đã tạo MASTER PROJECT và thêm instructions cả hai tài khoản; chưa xác minh trực tiếp |
| Nhập dữ liệu cũ | Đã nhập bản tổng hợp Roblox | Hai PDF 375 trang phần văn bản, thiết kế/kỹ thuật/milestones/handoff trong projects/roblox; còn thiếu bản gốc/source |
| Kiểm tra bàn giao hai chiều | Đã kiểm chứng luồng A ghi → B đọc | SYNC_ACCOUNT_A.md, commit b1e2f117c8336406b39b69f33c01752ad206586c; A đọc được dữ liệu do B ghi trước đó |
| AGENTS.md Roblox | Bản gốc đã đối chiếu; có bổ sung được duyệt | [Bản gốc](https://github.com/duongapluc/ai-master-hub/blob/c2bea15778b4dd91694b1e051e9d0a59f068a318/projects/roblox/AGENTS.md), 31.742 byte, 235 dòng, trùng nguồn user tải lên; file hiện hành giữ toàn bộ nội dung cũ và thêm chính sách skill |
| Superpowers và Caveman | Đã kiểm tra phiên ChatGPT hiện tại; không tìm thấy | Trước đó có báo cáo 15 skill Superpowers và user báo cài Caveman trên Windows; phiên ChatGPT ngày 2026-12-26 không tìm thấy hai skill trong danh sách/đường dẫn đã kiểm tra. Fallback safeguards tương đương; Windows và tài khoản khác chưa xác minh |

## Dự án
- [Roblox](projects/roblox/README.md): Co-op Puzzle Party / The Four Switches. Trạng thái lịch sử M4.2 PARTIALLY VERIFIED, HEAD main d179499; 2-client Playtest bị chặn Sign in. User chỉ cần 2 client vì hạn chế máy. Đọc [handoff mới nhất](projects/roblox/handoffs/2026-12-26-m4-2-chatgpt-resume.md) trước khi tiếp tục; [handoff gameplay gốc](projects/roblox/handoffs/2026-12-26-m4-2.md) giữ nguyên.

## Đồng bộ phiên ChatGPT ngày 2026-12-26
- Đã kiểm chứng đọc Hub, tài liệu Roblox và quy tắc hiện hành qua connector. Workspace Linux riêng không có game repo, Rojo/Luau hoặc Studio MCP được phát hiện. Không có quyền quan sát máy Windows; không có test gameplay mới, không sửa source hay Git game.
- M4.2 giữ PARTIALLY VERIFIED theo lịch sử (12/12 Luau Edit; real 2-client BLOCKED lịch sử; 4-client DEFERRED; Solo Play lượt M4.2 NOT RUN). Gate 2-client, coverage mô phỏng 3–4 player, HUD/clue/session thực tế còn mở. M4.3 chưa bắt đầu.

## Chặn/khó khăn
- Chưa có dữ liệu máy/game repo trực tiếp, GDD/TDD nguyên văn; trạng thái M4.2 là báo cáo lịch sử, cần preflight lại.
- Token dùng cho Codex có hạn và biến môi trường có thể chỉ tồn tại trong phiên PowerShell hiện tại.

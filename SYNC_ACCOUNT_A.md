# Account A — kiểm tra đồng bộ

Ngày: 2026-12-26 (Việt Nam)

Đọc thành công qua GitHub Connector trên main: AGENTS.md, PROJECT_STATUS.md, MASTER_CONTEXT.md, NEXT_TASKS.md, DECISIONS.md và projects/roblox/{README.md,GAME_DESIGN.md,MILESTONES.md,ENGINEERING.md,handoffs/2026-12-26-m4-2.md}. Không liệt kê được thư mục trực tiếp; đã đọc toàn bộ tài liệu được README dự án dẫn chiếu.

- M4.2 Client Synchronization: PARTIALLY VERIFIED, chưa commit; M4.3 chưa bắt đầu.
- HEAD game repo theo bàn giao: d179499 (main, M4.1); chưa kiểm tra máy game trực tiếp.
- Rojo build, diff --check và 12/12 Edit logic PASS theo báo cáo lịch sử. M4.1 SM20/SM21 NOT RUN. M4.2 2-client Playtest BLOCKED bởi Sign in; 4-client NOT RUN/waived; Solo Play lượt cuối NOT RUN. Chưa xác minh mạng thật, clue riêng, snapshot ngoài nhóm, HUD/revision và nhận xét HUD cũ tối đa 5 giây.
- User yêu cầu đúng 2 client, không chạy 4; không thay đổi giới hạn thiết kế gameplay.
- Tiếp theo: preflight source/AGENTS/GDD-TDD, git status/log/diff, giữ 4 file dở; user đăng nhập Studio trực tiếp, xác minh Place/Rojo/MCP; khi được phép chạy Server & Clients 2 client, kiểm tra host/Create/Join/Ready/Start, teleport, SessionId/snapshot, clue, A ARM/B activate, HUD/revision, reset/expiry/solved, outsider nếu khả thi; rà soát HUD 5 giây, chỉ sửa nếu được phép; ghi bằng chứng, cleanup về Edit, không stage/commit game, không Save/Publish. Chờ user nghiệm thu M4.2 trước M4.3.
- Không sửa mã nguồn. Chỉ tạo tài liệu đồng bộ này. Cần tài khoản B đọc lại file để xác nhận luồng hai chiều; danh tính tài khoản ChatGPT không được connector xác minh độc lập.

Nguồn chính: projects/roblox/handoffs/2026-12-26-m4-2.md (blob 5ef5c657ded4a5c932e590f9fd397dc7ca8acb91), PROJECT_STATUS.md, DECISIONS.md, NEXT_TASKS.md và MILESTONES.md.

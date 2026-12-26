# Lịch sử thay đổi

## 2026-12-26
- Tạo GitHub repository riêng tư `duongapluc/ai-master-hub`.
- Kiểm tra connector ChatGPT hiện tại đọc README.md và SYNC_TEST.md.
- Người dùng xác nhận đã cài Codex CLI và kết nối GitHub MCP; kiểm tra truy cập thực tế còn chờ.
- Khởi tạo các tài liệu quy tắc, bối cảnh, trạng thái, quyết định, việc tiếp theo, hướng dẫn kỹ thuật và mẫu bàn giao.

- Người dùng xác nhận đã tạo MASTER PROJECT và thêm chỉ dẫn trên cả hai tài khoản.
- Đọc hai PDF lịch sử Roblox (66 + 309 trang, phần văn bản); nhập bản tổng hợp thiết kế, milestones, kỹ thuật và bàn giao M4.2 vào projects/roblox. Nguồn gốc theo trang được giữ trong các file. Không sao chép dữ liệu xác thực/source, chưa có GDD/TDD hoặc AGENTS nguyên văn.
- Ghi nhận M4.2 PARTIALLY VERIFIED, HEAD game d179499 theo báo cáo lịch sử; người dùng chỉ yêu cầu 2 client do hạn chế máy. Chưa xác minh máy hoặc tiếp tục gameplay.

- Bổ sung quy tắc bắt buộc tối ưu RAM, tái sử dụng tab, đóng tài nguyên sau từng bước, bảo vệ dữ liệu chưa lưu và dọn phiên Roblox Playtest (chỉ 2 client theo user). Cập nhật AGENTS.md, DECISIONS.md và projects/roblox/ENGINEERING.md. Chưa sửa AGENTS.md cục bộ trên Windows hoặc quan sát RAM thực tế.

- Xác minh file SYNC_ACCOUNT_A.md do A tạo (commit b1e2f117c8336406b39b69f33c01752ad206586c) từ B; không xác minh danh tính A độc lập.
- Lưu nguyên văn AGENTS.md do user tải lên tại projects/roblox/AGENTS.md (31.742 byte, 235 dòng, SHA-256 781e7f8b3fa0bb669f8a5b2b2e926cba7809aa60cfba2cddc16808336c563993); đọc lại trùng nội dung. Bổ sung dẫn chiếu ở hub và cập nhật index/trạng thái. Không sửa mã nguồn game hoặc file cục bộ.

- User duyệt tích hợp Superpowers và Caveman vào quy tắc dùng chung và AGENTS Roblox. Bổ sung quy tắc chọn skill, giao tiếp ngắn an toàn, tương thích RAM/2-client và fallback khi thiếu skill; giữ nguyên toàn bộ nội dung AGENTS Roblox cũ (bản gốc tại [commit trước tích hợp](https://github.com/duongapluc/ai-master-hub/blob/c2bea15778b4dd91694b1e051e9d0a59f068a318/projects/roblox/AGENTS.md)). Cập nhật quyết định, trạng thái, việc tiếp theo, bối cảnh và chỉ dẫn kỹ thuật; không sửa game source, cấu hình máy, hooks, hay milestone.

- Phiên ChatGPT khôi phục bối cảnh M4.2: đọc thành công Hub/AGENTS và tài liệu Roblox, kiểm tra skill/công cụ; không tìm thấy Superpowers/Caveman hay Roblox Studio MCP trong phiên hiện tại, workspace riêng không chứa source game. Dùng safeguards tương đương; chưa kiểm chứng Windows, chưa chạy gameplay test hay sửa game. Giữ M4.2 PARTIALLY VERIFIED theo lịch sử, real 2-client còn gate BLOCKED, M4.3 chưa bắt đầu. Theo yêu cầu user, đồng bộ trạng thái, next tasks, quyết định/phạm vi và [handoff mới](projects/roblox/handoffs/2026-12-26-m4-2-chatgpt-resume.md); bảo toàn AGENTS.md và handoff gốc.

- Phiên Codex Windows M4.2: đã đối chiếu source trong Studio và chạy Server & Clients với đúng 2 client. Cả hai kết nối, gameplay bị chặn do RAM 94,1%. Tái hiện spawn về gốc và lời nhắc ARM_ALREADY_ACTIVE qua replay; thử phương án spawn đạt ở Solo. Luau deterministic 9/9 giữ theo lượt Codex trước. Studio về Edit, repo game giữ `main d179499`. Thêm [bàn giao Codex Windows](projects/roblox/handoffs/2026-12-26-m4-2-codex-windows.md) và cập nhật trạng thái, quyết định, việc tiếp theo.

- User chuyển hướng RobloxGame sang PHASE SHIFT sau phản hồi về gameplay. Lưu [baseline gameplay v1](projects/roblox/PHASE_SHIFT_GAMEPLAY_V1.md): 6 map chính, 3 khu vực hợp nhất, 27 thử thách dự kiến, Phase/Anchor, giao thoa tự động, Phase Fracture 30–60s, Rift Secrets, nguyên tắc phản biện và art nguyên bản. Ghi bằng chứng thủ công M4.2 mức partial, không tính ca chưa chạy; chốt bước tiếp theo là thảo luận ngoại hình. Không sửa repo game/AGENTS/handoff cũ.

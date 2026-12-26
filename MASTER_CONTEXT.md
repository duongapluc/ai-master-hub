# Bối cảnh tổng thể

Cập nhật: 2026-12-26

## Mục tiêu
- Dùng một kho GitHub riêng tư làm bộ nhớ chung giữa hai tài khoản ChatGPT và Codex.
- Khi đổi tài khoản, AI đọc phiên bản mới nhất và tiếp tục đúng kế hoạch, quyết định và bước dang dở.
- Dữ liệu có lịch sử phiên bản, dễ xác minh và khôi phục.

## Cấu trúc
- Kho bộ nhớ: `duongapluc/ai-master-hub`, nhánh mặc định `main`.
- Tài khoản AI A: tài khoản ChatGPT cũ.
- Tài khoản AI B: tài khoản ChatGPT hiện tại.
- Codex: công cụ làm việc với mã nguồn, có thể sử dụng GitHub MCP.
- Dự án khởi đầu: RobloxGame, Co-op Puzzle Party / The Four Switches, với Roblox Studio, Codex, Rojo và MCP. Xem `projects/roblox/README.md` và bản bàn giao M4.2 mới nhất.

## Điều đã biết và giới hạn
- GitHub connector của tài khoản hiện tại đã đọc được repo riêng tư và file thử nghiệm.
- Người dùng báo cáo đã kết nối GitHub MCP trên Codex.
- Luồng A ghi SYNC_ACCOUNT_A.md và B đọc/đối chiếu commit `b1e2f117c8336406b39b69f33c01752ad206586c` đã được kiểm chứng bằng GitHub; danh tính ChatGPT A không được connector xác minh độc lập. Còn cần xác minh MCP chạy thật trên máy Windows nếu chưa có bằng chứng.
- Người dùng xác nhận đã tạo MASTER PROJECT và thêm chỉ dẫn ở cả hai tài khoản; chưa kiểm tra độc lập Project Instructions.
- Đã nhập bản tổng hợp lịch sử Roblox từ hai PDF (375 trang phần văn bản); không phải toàn bộ lịch sử gốc, chưa có source hoặc GDD/TDD nguyên văn. Bản AGENTS.md người dùng cung cấp đã được lưu nguyên vẹn tại [commit trước tích hợp](https://github.com/duongapluc/ai-master-hub/blob/c2bea15778b4dd91694b1e051e9d0a59f068a318/projects/roblox/AGENTS.md) và kiểm tra trùng khớp. [Bản hiện hành](projects/roblox/AGENTS.md) giữ nội dung cũ và bổ sung quy tắc Superpowers/Caveman. Không suy đoán dữ liệu thiếu.
- GitHub không tự sao chép Memory cá nhân, lịch sử chat hay credit. Chỉ dữ liệu đã được lưu hoặc tham chiếu có quyền truy cập mới được dùng chung.

- User đã chọn dùng Superpowers và Caveman khi làm Roblox; xem [AGENTS.md](AGENTS.md) để biết cách dùng theo phạm vi, RAM và quyền hạn. Hai tài khoản chia sẻ quy tắc qua hub nhưng phải xác minh skill khả dụng riêng; chưa xác minh độc lập trên Windows/tài khoản còn lại.
- Phiên ChatGPT ngày 2026-12-26 đọc lại Hub thành công, không tìm thấy Superpowers/Caveman hoặc kết nối Studio MCP trong môi trường phiên này; không suy ra Windows hoặc tài khoản khác thiếu skill. M4.2 chưa có kiểm thử gameplay mới; tiếp tục bằng Codex Windows và preflight theo [handoff hiện hành](projects/roblox/handoffs/2026-12-26-m4-2-chatgpt-resume.md).

- Định hướng Roblox hiện hành: [PHASE SHIFT gameplay v1](projects/roblox/PHASE_SHIFT_GAMEPLAY_V1.md) được user yêu cầu ghi nhớ ngày 2026-12-26; thiết kế 2–4 người, 6 map chính, 3 sự kiện giao thoa, 27 thử thách dự kiến. Đang chốt ngoại hình; Four Switches tạm dừng M4.2 PARTIALLY VERIFIED và được giữ nguyên làm nền tảng lịch sử.

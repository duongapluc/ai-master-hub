# Việc cần làm tiếp

## Ưu tiên hiện hành — PHASE SHIFT
- [x] Ghi nhớ [baseline gameplay PHASE SHIFT](projects/roblox/PHASE_SHIFT_GAMEPLAY_V1.md) theo yêu cầu user.
- [ ] Đề xuất các concept avatar/trang bị thiết kế mới, nhận ý kiến user, chốt art direction. Không coi concept đề xuất là đã duyệt.
- [ ] Sau khi user chốt thiết kế, lập GDD/TDD và thiết kế chi tiết thử thách đầu tiên Lavaheart; xác định tiêu chí độ thú vị trước code. Chỉ triển khai sau khi được phép.
- [ ] Prototype hai người (script/greybox) → playtest → vertical slice Lavaheart → nghiên cứu Emberroot 4-player simulation → mở rộng có căn cứ. Không tự chạy 4 client thật hoặc yêu cầu kiểm tra RAM khả dụng khi user chưa yêu cầu lại.
- [ ] Four Switches giữ nguyên M4.2 PARTIALLY VERIFIED, tạm dừng; bảo toàn source và các gate còn mở. Không mở M4.3 tự động.

## Checklist lịch sử trước khi chuyển hướng (không phải thứ tự việc hiện tại)

- [x] Người dùng xác nhận đã tạo MASTER PROJECT và thêm instructions ở hai tài khoản.
- [x] Nhập cấu trúc bối cảnh Roblox từ hai PDF cũ; tạo thiết kế, kỹ thuật, milestones và handoff.
- [x] Kiểm chứng tài khoản A đọc handoff M4.2 và ghi SYNC_ACCOUNT_A.md; B đọc và xác minh commit b1e2f117.
- [x] Lưu nguyên văn AGENTS.md Roblox người dùng cung cấp, dẫn chiếu từ hub và đối chiếu file.
- [x] User duyệt bổ sung chính sách Superpowers và Caveman vào AGENTS.md chung/Roblox, giữ bản gốc qua lịch sử Git.
- [x] Phiên ChatGPT ngày 2026-12-26 đọc Hub và handoff M4.2, kiểm tra skill/công cụ: Superpowers/Caveman không tìm thấy trong phiên này; dùng safeguards tương đương. Chưa truy cập được máy game. Xem [handoff mới nhất](projects/roblox/handoffs/2026-12-26-m4-2-chatgpt-resume.md).
- [x] Kiểm chứng Codex Windows đọc Hub và handoff M4.2 qua GitHub connector, đối chiếu AGENTS.md local. Không ghi đè hoặc hợp nhất tự động.
- [ ] Xác minh riêng ở hai tài khoản và phiên Codex đang dùng: đọc chính sách mới, liệt kê skill Superpowers khả dụng, kiểm tra `$caveman` cơ bản. Nếu thiếu, báo rõ và áp dụng safeguards tương đương; không tự cài hoặc chỉnh settings/AGENTS khi chưa được phép. Không trì hoãn công việc an toàn chỉ vì skill tùy chọn thiếu.
- [x] Preflight Windows: Git, Rojo 7.8.1, Studio MCP ở Edit và ba module khớp source. Caveman cơ bản khả dụng, không thấy Superpowers. Xem [bàn giao Codex Windows](projects/roblox/handoffs/2026-12-26-m4-2-codex-windows.md).
- [x] Luau deterministic 9/9 từ lượt Codex trước, đã ghi riêng bằng chứng 3–4 player và Solo. Real 4-client DEFERRED.
- [ ] Khi máy đủ RAM, chạy lại Server & Clients với đúng 2 client trên build đã có Baseplate CFrame. Xác minh Host/Join/Ready/Start, SessionId, snapshot/revision, clue riêng, HUD, ARM/Activate, reset và completion. Lượt mới nhất đã kết nối nhưng dừng ở 94,1% RAM.
- [x] Đã tái hiện spawn về gốc trên Solo và thông báo ARM_ALREADY_ACTIVE còn trên HUD qua snapshot mẫu. Phương án đặt vị trí sau khi vào Workspace đạt ca thử Solo.
- [ ] Chốt phạm vi sửa tối thiểu cho spawn và thông báo ARM. Sau khi duyệt, chạy hồi quy Solo, replay HUD và xác minh Co-op thực tế.
- [ ] Sau khi user duyệt nghiệm thu M4.2 mới mở M4.3.
- [ ] Nhập thêm tài liệu dự án khác nếu người dùng cung cấp và cho phép; không nhập bí mật.

Ưu tiên hiện tại là chốt hai sửa lỗi được đề xuất và giải phóng đủ RAM để kiểm thử gameplay hai client. Xem [bàn giao Codex Windows](projects/roblox/handoffs/2026-12-26-m4-2-codex-windows.md). Giữ M4.2 PARTIALLY VERIFIED đến khi đủ bằng chứng.

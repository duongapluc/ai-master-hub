# Các quyết định

## 2026-12-26 — Chọn kiến trúc chung
- Người dùng chọn GitHub + MCP để chia sẻ bối cảnh giữa hai tài khoản ChatGPT.
- Kho trung tâm: `duongapluc/ai-master-hub`, chế độ Private.
- Cùng truy cập một repo thay vì tạo hai repo.
- Dùng GitHub connector cho ChatGPT và GitHub MCP cho Codex.

## 2026-12-26 — Phạm vi token
- Người dùng đã cấu hình fine-grained token cho đúng kho hub, Contents: Read and write, Metadata: Read-only.
- Thời hạn hiển thị trong cấu hình: 90 ngày.
- Không lưu giá trị token vào repo.

## Quy ước nền tảng (được đề xuất khi khởi tạo; có thể điều chỉnh)
- Bối cảnh ngắn gọn ở hub, nội dung chi tiết theo thư mục dự án; không nhập dữ liệu chưa xác minh.
- Lưu thay đổi quan trọng kèm nguồn và trạng thái kiểm chứng.
- Dùng lịch sử commit thay vì ghi đè hoặc xóa lịch sử bàn giao.

## 2026-12-26 — MASTER PROJECT và gate Roblox
- User xác nhận tạo MASTER PROJECT và thêm chỉ dẫn ở cả hai tài khoản ChatGPT.
- Trong Kết nối MCP Roblox (2).pdf, tr. 309, user yêu cầu chỉ 2 client vì máy không chịu được 4. Giữ thiết kế Co-op linh hoạt, không tự hạ giới hạn gameplay; miễn test 4 client thực tế, ghi NOT RUN/waived, không tuyên bố PASS.
- M4.2 vẫn cần gate 2 client thật; M4.3 chưa bắt đầu. Nguồn: báo cáo tr. 307–309.

## 2026-12-26 — Tối ưu RAM và đóng tài nguyên theo bước
- User yêu cầu mọi agent tối ưu RAM, tránh mở quá nhiều tab làm tràn bộ nhớ.
- Tab/ứng dụng/tài nguyên do agent mở phải đóng ngay khi không cần cho bước liền kề; chỉ giữ nếu bước kế tiếp sử dụng. Tài nguyên cần ở bước xa thì mở lại lúc cần.
- Bảo vệ dữ liệu chưa lưu và phiên của người dùng; không ép đóng hoặc can thiệp hệ thống. Ngưỡng 80%/90% và mặc định 2–3 tab là đề xuất triển khai, không phải số người dùng ấn định; ưu tiên dung lượng RAM thực tế và giới hạn kiểm thử 2 client.

## 2026-12-26 — Bảo toàn AGENTS.md cục bộ
- Người dùng chỉ ra thiếu các quy tắc AGENTS.md trước đây và cung cấp file gốc. Lưu nguyên văn tại `projects/roblox/AGENTS.md`; hub AGENTS cấp chung dẫn chiếu rõ điều kiện đọc; không thay file cục bộ hoặc ghép một bản quá lớn.
- Chính sách §4.2 trong bản gốc: 1–4 player gameplay; real Studio tối đa 2 client; Luau deterministic simulation 3–4 player khi áp dụng; real 4-client DEFERRED. Không đánh dấu 4-client PASS; không bỏ gate real 2-client bị chặn. §4.1: Classic first; Adventure Mode deferred; nhắc chọn art style ở M7.
- Không suy ra M4.2 đã xong từ bản instructions; đọc source, preflight và test thực tế khi được phép.

## 2026-12-26 — Dùng Superpowers và Caveman trong RobloxGame
- User duyệt cập nhật chung AGENTS.md để cả hai tài khoản cùng sử dụng Superpowers và Caveman khi làm game. Superpowers hỗ trợ quy trình chất lượng theo phạm vi; Caveman chỉ dùng chế độ giao tiếp ngắn cơ bản, giữ đầy đủ bằng chứng, không nén tài liệu dự án. Không dùng proxy/auto-routing hay cài đặt tự động.
- Quy tắc chi tiết tại [AGENTS.md](AGENTS.md), chỉ dẫn ngắn tại [AGENTS.md Roblox](projects/roblox/AGENTS.md). Không thay thế hợp đồng cũ, không nới giới hạn agent/RAM/2-client, không thay đổi source, mốc nghiệm thu hoặc quyền Git/Studio.
- Superpowers: phiên ChatGPT hiện tại đã báo kết nối và liệt kê 15 skill; Caveman: user báo đã làm xong bước cài skill cơ bản trên Windows, chưa kiểm tra runtime độc lập. Cần kiểm tra khả dụng trên phiên Codex và tài khoản còn lại; file hướng dẫn chung không đồng bộ cài đặt. Bản AGENTS nguyên văn vẫn tại [commit trước tích hợp](https://github.com/duongapluc/ai-master-hub/blob/c2bea15778b4dd91694b1e051e9d0a59f068a318/projects/roblox/AGENTS.md).

## 2026-12-26 — Đồng bộ phiên khôi phục M4.2
- User yêu cầu đọc Hub, tiếp tục dự án hiện hành và đồng bộ tiến độ, quyết định, kết quả kiểm thử, công việc tiếp theo theo AGENTS.md. Phạm vi ghi là tài liệu Hub liên quan; không phải quyền sửa/commit/push repo game hoặc Save/Publish Studio.
- Giữ nguyên toàn bộ quyết định gameplay và gate trước đó; không có quyết định gameplay mới. Kết quả quan sát skill phiên ChatGPT này được ghi riêng trong [handoff](projects/roblox/handoffs/2026-12-26-m4-2-chatgpt-resume.md), không thay thế báo cáo cài đặt ở phiên/tài khoản khác.

## 2026-12-26 — M4.2 trên Codex Windows
- User đã duyệt đổi thuộc tính Baseplate trong `default.project.json` từ `Position` sang `CFrame`, giữ cao độ Y=-10. Phiên này user yêu cầu bảo toàn thay đổi.
- Giữ đúng 2 client thật, test 4 client DEFERRED. Dừng được phiên ở mức 94,1% RAM, gate Co-op vẫn mở. Các đề xuất sửa spawn và HUD chờ chốt phạm vi. Xem [bàn giao Codex Windows](projects/roblox/handoffs/2026-12-26-m4-2-codex-windows.md).

## 2026-12-26 — PHASE SHIFT: đổi định hướng gameplay
- User không hài lòng vòng lặp Four Switches, đồng ý hướng PHASE SHIFT và sau khi thảo luận yêu cầu ghi nhớ gameplay trước khi chốt ngoại hình. Xem [baseline thiết kế](projects/roblox/PHASE_SHIFT_GAMEPLAY_V1.md). Four Switches giữ nền kỹ thuật, M4.2 PARTIALLY VERIFIED tạm dừng, không xóa nguồn hoặc tự triển khai mới.
- 6 map chính/18 thử thách, 3 khu vực hợp nhất/9 thử thách (27 mục tiêu thiết kế). Hai người phối hợp Phase/Anchor; World Convergence tự động bất ngờ, không opt-in lobby; mỗi map có chuyển cảnh riêng. Phase Fracture 30–60 giây không vĩnh viễn (avatar lỗi năng lượng hoạt hình); Rift Secrets thưởng vì khám phá. Không cược/mua lượt quay. Chi tiết cân bằng cần playtest.
- User yêu cầu phản biện trực tiếp trước triển khai, sáng tạo art/map/avatar nguyên bản, tránh sao chép mẫu online. Art direction chưa chốt. Prototype trước khi mở rộng, giữ đúng 2 client thật; 4-client thực deferred. User yêu cầu không nhắc/kiểm tra RAM khả dụng cho đến khi yêu cầu lại trong workflow thủ công; vẫn dọn tài nguyên an toàn. Không sửa AGENTS tự động.

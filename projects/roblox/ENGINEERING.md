# RobloxGame — Kiến trúc, môi trường và workflow AI

Import 2026-12-26. Nguồn: Kết nối MCP Roblox.pdf (tr. 5–66) và Kết nối MCP Roblox (2).pdf (tr. 3–23, 70–76, 127–130, 159–161, 221–225, 248–251, 282–294, 299–308). Không thay thế source và AGENTS.md thực tế trong repo game.

## Môi trường lịch sử đã báo cáo
- Windows 11/PowerShell, workspace `D:\Project PP\RobloxGame`.
- Git 2.56.1.windows.2 (báo cáo kiểm tra ban đầu), nhánh main; Rojo 7.8.1, cổng localhost 34873 (cổng 34872 từng gặp vấn đề).
- Roblox Studio + Roblox Studio MCP + Codex Desktop; MCP trước đây đọc Studio và cây đối tượng, thực thi Luau.
- Có lần kiểm tra Rojo không nằm trong PATH hoặc không thấy listener; lần kiểm tra riêng trước đây xác nhận 127.0.0.1:34873 LISTEN. Cuối bản ghi M4.2, build Rojo thành công nhưng trạng thái phiên live phải kiểm tra lại, không giả định đang chạy.
- Place lịch sử Place1; cuối báo cáo Studio chính ở Edit. Xác minh đúng Place trước thao tác.
- Hub GitHub riêng khác repo RobloxGame. Chưa xác minh repo RobloxGame có GitHub remote hay chưa.

## Kiến trúc
- Rojo mapping: src/server -> ServerScriptService.Server; src/client -> StarterPlayer.StarterPlayerScripts.Client; src/shared -> ReplicatedStorage.Shared. Hai init scripts làm entry point. Không sửa default.project.json khi không được phép.
- Server/Client/Shared, module theo feature, init/start minh bạch, tránh autoload toàn bộ, chưa cần framework/DI riêng.
- Server: `src/server/Puzzles/FourSwitches/FourSwitchDefinition.luau`, `FourSwitchPuzzle.luau` (core); `FourSwitchRoom.luau` (geometry Build/Destroy, không tạo trùng); `PuzzleGenerator.luau`, `PuzzleValidator.luau` (seed, template, 24 permutations, uniqueness, clue necessity).
- `src/server/Services/PuzzleRoomService.luau` điều phối prompts, remotes, timers, tweens, connections và puzzle. Start/Stop idempotent, rollback partial resources, old callbacks không chạm session mới.
- `src/server/Services/PuzzleSessionService.luau` quản lý host/party, Ready, SessionId, tạo puzzle; adapter phòng `StartSession(puzzle, ids)` và `RefreshMembers(ids)`.
- `src/client/Controllers/PuzzleController.luau`: nhóm, HUD, input, snapshot, reconnect remotes; `src/server/init.server.luau`: tạo phòng và bootstraps services.
- Greybox: 64×48×20 studs, origin CFrame.new(100,1,0) (M2), Workspace.PuzzleRooms.FourSwitches: Architecture, ExitDoor, ArmConsole, Switches, ClueStations, SpawnPoints, WaitingArea, RoomLighting. Thứ tự vật lý từng báo cáo STAR, LEAF, MOON, WAVE không phải nghiệm puzzle hiện tại.

## Workflow đã được người dùng thiết lập
- Codex Orchestrator đọc AGENTS.md và baseline, phân phạm vi, yêu cầu Architect/Game Designer tư vấn khi cần, Developer là người ghi có phạm vi, QA/Reviewer chỉ đọc hoặc kiểm thử an toàn, Orchestrator đối chiếu bằng chứng thực tế, Git/diff.
- Không sửa file ngoài scope; không stage/commit/push/save/publish khi chưa được cho phép. Không tự tạo Place hay đổi Rojo config; kiểm tra đúng Studio, clean up đối tượng/phiên thử và trở lại Edit. Kiểm tra smoke, Luau Edit, Play Solo, Play nhiều client là các mức bằng chứng riêng.
- Bản AGENTS.md nâng cấp Adaptive AI Orchestration ngày 2026-12-26 được báo cáo 28.442 byte, chỉ sửa AGENTS.md và giữ ba thay đổi gameplay M4.2. Không thấy AGENTS.override.md tại thời điểm kiểm tra. Sau đó người dùng cung cấp bản cập nhật nguyên văn 31.742 byte, lưu ở [bản AGENTS.md gốc](https://github.com/duongapluc/ai-master-hub/blob/c2bea15778b4dd91694b1e051e9d0a59f068a318/projects/roblox/AGENTS.md) và đã đọc lại xác nhận trùng khớp. Đây là nguồn trực tiếp cho chính sách, ưu tiên đối chiếu bản cục bộ thực tế nếu nó đã được sửa mới hơn.
- Định tuyến ưu tiên được ghi trong bản cũ: Sol (gpt-6.2-sol, medium) điều phối/dev, Astra (gpt-6.3-astra, high) tư vấn rủi ro, Luna (gpt-6-luna, high) thu thập bằng chứng, Terra (gpt-6.1-terra, low/medium) rà soát hình ảnh. Chỉ là lựa chọn ưu tiên trong môi trường đã báo cáo; xác minh catalog thật và quyền trước khi áp dụng, không tự đổi model/phân quyền.
- Mặc định dự án tối đa 2 specialist ngoài agent chính, theo báo cáo AGENTS mới. Tác vụ đơn giản không cần subagents. Sau 2 lần thử có cơ sở còn lỗi, chuyển chẩn đoán. Không bịa model/effort thực thi; nếu không có metadata -> UNCONFIRMED.
- ROUTE01–ROUTE10: 01,02,03,04,06,07,09,10 đạt trong phạm vi quy tắc/demo; 05 NOT RUN (thiếu ảnh/Place); 08 BLOCKED (Place is not open); Không kết luận benchmark chi phí/tốc độ/mô hình.
- Fresh Codex thread được báo cáo đã có bản AGENTS mới trong ngữ cảnh, chưa độc lập xác minh cơ chế auto-load.

## Preflight trước tiếp tục
1. Mở đúng workspace game, đọc AGENTS.md, GDD/TDD và file liên quan; kiểm tra git status, log, diff và staging, đừng ghi đè thay đổi dở.
2. Kiểm tra Rojo 7.8.1, build/sync, listener 34873 nếu dùng live, đúng Place và trạng thái MCP.
3. Mở đúng Place, xác nhận user cho phép chạy Studio Test; chỉ 2 client theo yêu cầu mới nhất.
4. Tách các kết quả kiểm thử: simulated Luau/Edit vs Solo Play thật vs multiplayer Play thật; báo NOT RUN/BLOCKED nếu không thể.

## Quy tắc tài nguyên do người dùng yêu cầu (2026-12-26)
Tuân thủ mục tối ưu RAM và vòng đời tài nguyên tại [AGENTS.md](../../AGENTS.md). Mở đúng tài nguyên khi cần, giữ lại nếu bước liền kề cần dùng, nếu không thì đóng an toàn ngay; không giữ nhiều tab hoặc ứng dụng nặng. Test multiplayer chỉ 2 client; Stop test và dọn client/server thử nghiệm khi xong, Studio chính về Edit. Không đóng phiên user có sẵn, dữ liệu chưa lưu, terminal/Rojo/MCP đang cần cho tác vụ tiếp theo; báo nếu không đủ RAM. Bản AGENTS.md người dùng tải lên đã có §1.5 RAM/Next-Step, không cần chèn lặp. Với bản cục bộ sau này, kiểm tra khác biệt để đồng bộ theo phạm vi được duyệt, không giả định cập nhật tự động.

## Bản hợp đồng engineering do người dùng cung cấp
- [Bản AGENTS.md gốc](https://github.com/duongapluc/ai-master-hub/blob/c2bea15778b4dd91694b1e051e9d0a59f068a318/projects/roblox/AGENTS.md) là bản sao nguyên văn, SHA-256 `781e7f8b3fa0bb669f8a5b2b2e926cba7809aa60cfba2cddc16808336c563993`. [AGENTS.md hiện hành](AGENTS.md) bảo toàn nội dung gốc và có phần bổ sung đã được user duyệt.
- §1.1–1.5 routing, specialist roles, budget và resource lifecycle; §2 Rojo/Git/MCP; §3 12 engineering skills; §4 gameplay, roadmap và verification; §5 ROUTE01–ROUTE10; §6 reference.
- §4.2: hỗ trợ thiết kế 1–4 người, real Studio test tối đa 2 clients; require deterministic Luau simulation cho 3–4 player logic áp dụng (ghi riêng), real 4-client DEFERRED. Gate 2-client thật còn mở nếu bị chặn. §4.1: Classic trước, Adventure Mode hoãn; M7 nhắc lựa chọn final art style. Đây là chính sách trong file user cung cấp, không phải kết quả kiểm thử mới.

## Tích hợp skill cho hai tài khoản (2026-12-26)
- Đọc [quy tắc chung](../../AGENTS.md) và AGENTS.md Roblox trước tác vụ; xác minh Superpowers/Caveman thực sự khả dụng từng phiên. Superpowers cho planning/TDD/debug/review/verification theo độ rủi ro; Caveman cơ bản chỉ tiết chế diễn đạt, không lược bỏ test, log gốc hoặc nén tài liệu. Không tự kích hoạt proxy/routing, cài lại, chỉnh hook hoặc thêm worktree/agent vượt giới hạn. Giữ các gate kiểm thử và phê duyệt cũ; thiếu skill thì báo, dùng quy trình tương đương.
- Cài đặt plugin/skill và nạp chỉ dẫn cục bộ là hai vấn đề riêng; bản cập nhật trên hub không tự sửa Windows hoặc cài vào tài khoản còn lại. Đối chiếu local và chỉ hợp nhất phần cần thiết khi có quyền.

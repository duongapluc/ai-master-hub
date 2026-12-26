# Bàn giao — M4.2 Client Synchronization trên Codex Windows

- Ngày (giờ Việt Nam): 2026-12-26.
- Dự án: RobloxGame — Co-op Puzzle Party / The Four Switches.
- Mục tiêu: kiểm tra M4.2 trên đúng 2 client Studio, điều tra HUD và spawn, rồi đồng bộ bằng chứng. M4.2 **PARTIALLY VERIFIED**. Gate gameplay 2 client **BLOCKED** do RAM. M4.3 chưa bắt đầu.
- Nguồn trước phiên: [handoff gameplay](2026-12-26-m4-2.md) và [handoff ChatGPT](2026-12-26-m4-2-chatgpt-resume.md). Hub base commit [05576889](https://github.com/duongapluc/ai-master-hub/commit/05576889f8f9db9addadd57628235cd8e59ed11b).

## Trạng thái source và công cụ

- Repo game `main` tại `d179499` trước và sau phiên. Các sửa đổi đã có từ trước nằm trong `AGENTS.md`, `default.project.json` và ba module gameplay `src/client/Controllers/PuzzleController.luau`, `src/server/Services/PuzzleRoomService.luau`, `src/server/Services/PuzzleSessionService.luau`. `Howtowork.txt` vẫn untracked. Không stage/commit/push repo game.
- Đã đọc AGENTS cục bộ và AGENTS Hub. Không ghi đè. Caveman cơ bản có trong phiên Windows, dùng cho trao đổi. Không tìm thấy Superpowers trong catalog và đường dẫn đã kiểm tra, nên dùng chẩn đoán theo bằng chứng, ca hồi quy và review độc lập.
- Roblox Studio MCP kết nối bản preflight cục bộ, PlaceId 0, ở Edit. Ba module trong Studio khớp source cục bộ sau chuẩn hóa CRLF. Rojo 7.8.1 khả dụng. Không quan sát thấy listener 34873 lúc bắt đầu. Kết quả khớp source là đối chiếu bản test, không phải chứng minh live sync.
- `default.project.json` đã có thay đổi được user duyệt từ `Position` sang `CFrame` cho Baseplate, cùng tọa độ (0, -10, 0). Bản build mới đã được kiểm tra ở phiên trước: tâm Y=-10, mặt trên Y=0. Phiên này đặt cùng CFrame tạm trên bản preflight cũ để kiểm thử và khôi phục bản preflight khi xong. Không Save/Publish.
- `git diff --check` đạt. Git blob working tree theo thứ tự config, controller, room service, session service: `8994ffbc`, `8f64418c`, `3492302a`, `db38cd8c`.

## Bằng chứng kiểm thử

| Phạm vi | Kết quả | Quan sát |
|---|---|---|
| Server & Clients, 2 client thật | Kết nối PASS, gameplay BLOCKED | Server hiện cả Player1 và Player2. RAM từ 63,0% với 5,80 GiB trống lên 94,1% với 0,89 GiB trống. Dừng cả phiên qua Test → End Session trước Host/Join/Ready/Start. |
| Host/Join/Ready/Start, SessionId, snapshot/revision, HUD, clue riêng, ARM/Activate, reset và completion với 2 client thật | BLOCKED | Chưa thực hiện các thao tác gameplay trong phiên 2 client vì RAM. |
| 3 và 4 người, Luau deterministic | 9/9 PASS từ phiên Codex trước | 4 ca cho 3 player, 4 ca cho 4 player, 1 ca ARM Solo. Chạy trong Server DataModel với một client kết nối và UserId giả lập. Bao phủ vòng đời, thành viên, manh mối riêng, thứ tự snapshot, ARM/reset/completion. Không cộng với 12/12 Edit lịch sử. |
| Solo Play | PASS cho phạm vi đã chạy | Create → Ready → Start → Active sau khi đưa nhân vật lên bệ chờ. Dùng E tại ARM hai lần rồi bấm công tắc: trình tự nhận công tắc và HUD yêu cầu ARM lại. Phiên trước đã quan sát một clue hiển thị. |
| HUD khi nhận snapshot mới, một client và đồng đội giả lập | ARM_GRANTED PASS; ARM_ALREADY_ACTIVE FAIL | Hai cặp snapshot 10000→10001 và 10002→10003. Lượt ARM bị tiêu thụ và HUD đổi thành “Arm console to activate a switch”. Nhánh ARM_GRANTED xóa lời nhắc. Nhánh ARM_ALREADY_ACTIVE vẫn hiển thị “Console is already armed.” sau khi trạng thái đã đổi. Đây là replay do server thử nghiệm gửi riêng đến một client, không phải Co-op thật. |
| Spawn mặc định, Solo runtime | FAIL đã tái hiện | Baseplate đúng Y=-10. Lúc đầu nhân vật ở gần (0, 3, 0), bệ chờ (100, 0.5, 36). Khi respawn, ở CharacterAppearanceLoaded model chưa vào Workspace nhưng root đã được đặt tại (97, 4.05, 34). Ở Heartbeat đầu sau khi vào Workspace, root bị đưa về (0, 103.01, 0). |
| Thử phương án spawn, Solo runtime | PASS cho ca thử tạm | Thực hiện đặt vị trí ở Heartbeat khi model đã vào Workspace, kiểm tra character hiện tại cùng Humanoid/root còn hợp lệ. Root ổn định tại (97, 4.00, 34) trong vùng chờ. Phương án chưa đưa vào source. |
| 4 client thật | DEFERRED | Giới hạn phần cứng. |
| Cleanup | PASS | Dừng tất cả cửa sổ con, dừng Solo, chỉ còn preflight ở Edit. Khôi phục CFrame tạm. RAM cuối 65,1% với 5,47 GiB trống. |

## Rà soát và đề xuất

- Một reviewer độc lập chỉ đọc, yêu cầu GPT-6.3 Astra/high và spawn được chấp nhận. Agent không xác nhận độc lập model/effort thực chạy. Không dùng Studio hay chỉnh tệp. Review tĩnh không thấy lẫn clue hoặc sai thứ tự snapshot trong luồng hợp lệ, nhưng gate mạng thật vẫn mở.
- HUD: `PuzzleController.luau:342–345,459–494` chỉ buộc thông báo ARM_GRANTED hết hiệu lực theo chủ lượt/hạn. Đề xuất buộc thêm các thông báo từ chối ARM phụ thuộc vào trạng thái tương ứng: xóa khi lượt hoặc điều kiện phát sinh thông báo đổi, giữ phản hồi không liên quan. Hồi quy cần xác nhận ARM_GRANTED, ARM_ALREADY_ACTIVE, DIFFERENT_PLAYER_REQUIRED, ARM_REQUIRED và ARM_EXPIRED. Các trường hợp ngoài ARM_ALREADY_ACTIVE là phát hiện tĩnh, chưa xác minh riêng trên HUD thật.
- Spawn: `PuzzleSessionService.luau:207–214,232–243,326–334` gọi di chuyển sau khi có root, trước khi engine hoàn tất đặt vị trí. Đề xuất chờ model vào Workspace và qua bước spawn đầu, sau đó xác nhận character/thành viên/phiên hiện tại rồi di chuyển một lần. Xác minh lại lần vào đầu, hai client vào gần nhau, respawn khi Waiting và khi Active.
- Không chỉnh ba module gameplay trong phiên. Hai phương án trên là đề xuất, chưa nghiệm thu. Tiếp tục từ kiểm thử Solo và replay sau khi có phạm vi sửa được duyệt, rồi chạy đúng 2 client khi đủ RAM. Giữ Classic, thời lượng ARM/reset và cổng M4.2. Không chuyển sang M4.3.

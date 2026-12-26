# Co-op Puzzle Party — Game Design Summary

Import 2026-12-26; nguồn: Kết nối MCP Roblox (2).pdf (309 trang), đặc biệt tr. 24–76, 97–106, 157–165, 194–260, 290–309. Đây là bản tổng hợp lịch sử, không thay thế GDD/TDD gốc hoặc xác minh mã nguồn hiện tại.

## Định hướng người dùng đã chọn
- Co-op Puzzle Party: giải đố logic/vật lý vui nhộn, hợp tác thay vì cạnh tranh.
- Bối cảnh Mixed; chế độ/số người linh hoạt; hướng Cooperative Puzzle Room.
- Persistent lobby + separate puzzle rooms; lưu tiến trình là mục tiêu. Chưa đồng nghĩa với hệ thống lobby hoặc persistence đã triển khai.
- Puzzle đầu tiên: The Four Switches. Tài liệu gốc được báo cáo nằm tại `docs/The-Four-Switches-GDD-TDD-v1.0.md` trong RobloxGame. Bản nguyên văn chưa được nhập vào hub.
- Solo và Co-op: thiết kế gốc 2–4 người cho Co-op; người dùng sau cùng chốt **chỉ kiểm thử 2 client** vì máy không chịu được 4 (tr. 309). Điều này thay đổi gate kiểm thử, không tự động thay đổi quy mô gameplay thiết kế.

## Puzzle loop và luật
- Phòng có bốn symbol MOON, STAR, WAVE, LEAF; 4 clue station C1–C4, Arm Console, công tắc và cửa thoát hai panel.
- Người chơi đọc manh mối, ARM, kích hoạt từng công tắc tạo sequence.
- Solo: Arm 25 giây, cùng người có thể kích hoạt. Co-op: Arm 8 giây, người kích hoạt phải khác người Arm. Activate hợp lệ tiêu thụ đúng một Arm. Không gia hạn Arm đang hoạt động; sai người hoặc công tắc trùng không tiêu thụ Arm còn hiệu lực.
- Một sequence đủ bốn symbol mới đánh giá kết quả. Đúng -> Solved, mở cửa một lần; sai -> Resetting 1,5 giây rồi Active và xóa sequence. Arm hết hạn giữ sequence. Không phát hoàn thành trùng.
- Clue riêng: FourSwitchPuzzle sở hữu ClueAssignments và DiscoveredClues. Phân công theo thứ tự thành viên A–D, độc lập với vai Arm/Activate. Chỉ thành viên được phân mới khám phá clue tương ứng.
- Thay đổi thành viên Active/Resetting: hủy Arm, xóa sequence, hủy ResetAt, phân phối lại, chỉ giữ clue còn hợp lệ, giữ AttemptCount; Co-op dưới 2, Solo rỗng -> Aborted. Cùng tập thành viên khác thứ tự: không reset hoặc đổi vị trí đã phân; thời gian vẫn cập nhật. Solved giữ kết quả.
- M3.5A tăng độ khó; M3.5B sinh puzzle theo seed + nghiệm trước, đảm bảo nghiệm duy nhất và loại lặp nghiệm liên tiếp. M3.5C xáo trộn clue/constraint đồng bộ, giữ ID C1–C4, xác thực template.
- Không dùng nghiệm cố định cũ trong hướng dẫn test gameplay hiện tại: cần đọc clue của session thật. Hai template × 24 nghiệm × 24 thứ tự clue = 1.152 tổ hợp được báo cáo kiểm tra hợp lệ; chưa chứng minh độ khó cảm nhận rộng rãi.

## Các quy tắc thiết kế phía server
- Server là nguồn trạng thái authoritative; client chỉ nhận dữ liệu hiển thị cần thiết của mình. Không gửi nguyên trạng thái chứa clue riêng xuống client.
- Tách state mỗi puzzle, sao chép dữ liệu đầu vào và deep-copy GetState; kiểm tra membership, mode, IDs, số hữu hạn, time không giảm.
- now == ExpiresAt là hết Arm, now == ResetAt kết thúc reset; Solved/Aborted là terminal.
- M4.1 thêm party: host, Ready, Create/Join/Leave/SetMode/SetReady/Start/Snapshot; server quyết định người gửi và chuyển trạng thái. Mỗi server hiện được mô tả có một nhóm/phiên hoạt động, chưa phải toàn bộ kiến trúc lobby đa phòng.
- M4.2 đồng bộ snapshot/phân phối clue riêng phải được xác thực thực tế; xem handoff hiện tại.

## Phạm vi chưa hoàn thành
- Gate multiplayer 2 client thật; gameplay phối hợp M4.3, Disconnect/Respawn M4.4 và nghiệm thu multiplayer M4.5 (điều chỉnh gate 2 client).
- M5 UI/UX, M6 integrated testing, M7 art direction, M8 lobby & progression.
- Kiểm thử cảm ứng/thiết bị khác, cảm nhận độ khó với người chơi thật, lưu tiến trình và khả năng mở rộng.

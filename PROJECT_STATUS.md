# Trạng thái chung
Cập nhật: 2026-12-26.
## PHASE SHIFT
- **DESIGN / PRE-PROTOTYPE.** Baseline gameplay đã được chủ dự án yêu cầu ghi nhớ; Hybrid C+A+B được chủ dự án duyệt. Chủ dự án yêu cầu màu trang phục đa dạng, tạo avatar miễn phí lần đầu và đề xuất trả phí chỉnh sửa về sau, cùng phản ứng môi trường nhỏ không ảnh hưởng gameplay.
- Chi tiết tại [gameplay](projects/roblox/PHASE_SHIFT_GAMEPLAY_V1.md), [nhân vật](projects/roblox/PHASE_SHIFT_CHARACTER_DESIGN.md), [lộ trình](projects/roblox/MILESTONES.md). Palette, chi tiết reaction và thiết kế editor vẫn đề xuất; giá Robux chưa chốt, không triển khai mua hàng. User đã chốt đổi miễn phí đồ/phụ kiện sở hữu/mở khóa, ECR 0,5–0,7 giây. Bổ sung [Rift Companions](projects/roblox/PHASE_SHIFT_COMPANIONS.md) (pet/mở trứng, chưa triển khai; cơ chế cosmetic đề xuất không paid random hoặc lợi thế).
- Chưa triển khai hoặc kiểm thử PHASE SHIFT. Không tính test cũ vào tiến độ mới. Không sửa source, Git game, Studio, AGENTS.md local, hoặc máy Windows trong phiên dọn tài liệu này.
- Hub đã ghi nhận yêu cầu xóa kế hoạch game trước khỏi main; lịch sử Git giữ nguyên. Các quy tắc kỹ thuật hữu ích giữ lại. Next: user góp ý chi tiết palette/ECR, art map/lobby, rồi GDD/TDD và prototype nhỏ sau duyệt.
## Hub và workflow
- Hub GitHub private main, phiên hiện tại đọc qua GitHub connector. Luồng đồng bộ giữa hai tài khoản có bằng chứng từ các phiên trước; không suy đoán danh tính hay khả dụng Windows.
- Đã kiểm tra catalog skill phiên hiện tại: không có Superpowers/Caveman; áp dụng planning/verification tương đương, không tự cài. Không dùng specialist hoặc Studio cho tác vụ tài liệu này.
- Giữ đúng 2 client thật; mô phỏng 3/4, real 4-client DEFERRED. Không yêu cầu đo RAM cho đến user yêu cầu.

- User đang phản biện concept bản đồ. Đã yêu cầu cập nhật Tide Vault khu vực 2 thành Voice Current (phao do người còn lại điều chỉnh qua tín hiệu giọng nói). Thiết kế kỹ thuật/an toàn và phương án không mic là đề xuất, chưa triển khai, chưa kiểm thử.

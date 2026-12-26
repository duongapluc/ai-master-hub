# Các quyết định hiện hành
## Hub
- Kho GitHub private `duongapluc/ai-master-hub`, main, làm bộ nhớ chung ChatGPT/Codex; quyền theo kết nối thực tế, không lưu bí mật. User xác nhận MASTER PROJECT ở hai tài khoản.
- Chủ dự án yêu cầu dọn toàn bộ kế hoạch/tài liệu Roblox cũ không phục vụ PHASE SHIFT ra khỏi main, không xóa lịch sử Git hoặc mã nguồn game. Các quy tắc kỹ thuật còn hiệu lực được bảo toàn.
## PHASE SHIFT — 2026-12-26
- Co-op hai người, giao thoa bất ngờ thành bốn người (không đăng ký trước), 6 map chính và 3 map hợp nhất, 27 thử thách dự kiến. Phase Fracture 30–60s, Rift Secrets, thiết kế nguyên bản, không sao chép. Xem [gameplay](projects/roblox/PHASE_SHIFT_GAMEPLAY_V1.md).
- Hybrid C+A+B được user duyệt: phong cách adventurer C, công nghệ/năng lượng A, tinh thể đặc biệt B. Phân biệt bảng màu rõ hơn, không giới hạn role theo giới tính. Avatar tạo miễn phí lần đầu trước trận, về sau định hướng chỉnh sửa cơ bản bằng Robux, chưa chốt giá; không triển khai thanh toán. User muốn phản ứng nhân vật riêng từng map, thở nóng/giật mình/phủi tay nhẹ ở lava, không ảnh hưởng gameplay. Chi tiết còn đề xuất tại [character design](projects/roblox/PHASE_SHIFT_CHARACTER_DESIGN.md).
- Phản biện sớm khi thiết kế không thú vị/không khả thi, test prototype trước sản xuất hàng loạt. Không tự triển khai mới khi chưa được duyệt.
## Workflow và chất lượng
- Superpowers nếu khả dụng cho design, planning, TDD, debugging/review; Caveman cơ bản chỉ giao tiếp ngắn; không nén tài liệu, không cài tự động; xác minh từng phiên, dùng fallback và báo nếu thiếu.
- 2 client thật tối đa và đúng 2 khi multiplayer; mô phỏng deterministic 3–4 người cho logic tương ứng, 4-client thực DEFERRED. Chỉ quan sát thực tế mới PASS.
- User yêu cầu tạm ngưng kiểm tra RAM khả dụng đến khi yêu cầu lại. Vẫn tối ưu tài nguyên, đóng tài nguyên không dùng ở bước liền kề an toàn, tránh mở nhiều tab hoặc tiến trình; không đụng dữ liệu/ứng dụng user chưa lưu.
- Không ghi đè AGENTS.md cục bộ. Không phê duyệt ngầm xóa source, đổi config, commit/push game, Save/Publish, mua Robux, hoặc production DataStore. Giá và chi tiết thanh toán chốt riêng.

## Bổ sung đã duyệt — 2026-12-26
- User đồng ý người chơi đổi miễn phí trang phục/phụ kiện đã mở khóa qua từng màn và không bị mất điều khiển trong các reaction nhỏ. Chốt duration ECR 0,5–0,7 giây; chi tiết map còn góp ý.
- User bổ sung pet/mở trứng, các loài vật thường/huyền thoại, trang phục/phụ kiện cao cấp. [Thiết kế Rift Companions](projects/roblox/PHASE_SHIFT_COMPANIONS.md) phân biệt yêu cầu user với đề xuất: pet cosmetic, phần thưởng gameplay miễn phí, nếu có sản phẩm Robux thì chọn chính xác từ trước, không paid random. Giá, mẫu pet và chính sách chi tiết chưa chốt, chưa triển khai.

- Bổ sung yêu cầu Tide Vault khu vực 2: phao nâng theo tín hiệu giọng nói để đưa người thứ hai tới bậc/hang và kích hoạt mở lối; thay thử thách thủy lực cũ, không tăng số map. Đề xuất Voice Current: âm lượng thoải mái có trần, không cần hét, điều khiển không mic tương đương, không thu/lưu giọng nói, xem [gameplay §8](projects/roblox/PHASE_SHIFT_GAMEPLAY_V1.md). Chi tiết cần user phản hồi, chưa triển khai.

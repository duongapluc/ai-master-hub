# PHASE SHIFT — Rift Companions (thú cưng)
Ngày 2026-12-26. Thiết kế bổ sung, chưa triển khai. Chủ dự án yêu cầu thêm pet, mở trứng, nhiều loài vật thường và huyền thoại; muốn pet, trang phục, phụ kiện cao cấp là hệ thống cosmetic bổ sung. Chủ dự án đồng ý đổi miễn phí trang phục/phụ kiện đã mở khóa qua từng màn; ECR 0,5–0,7 giây.

## Quyết định và nguyên tắc
- Có hệ thống pet với trải nghiệm nở trứng và thu thập, mục tiêu phụ cho hành trình. Ví dụ user nêu: rồng, gà, vịt, lợn, bò, chim, phượng hoàng, rồng phương Bắc và phương Đông.
- Đề xuất phân hệ: thông thường, nguyên tố, huyền thoại, giao thoa. Tier là độ đặc biệt về chủ đề/ngoại hình và cách mở khóa, không phải sức mạnh, xác suất mua hoặc cam kết kinh tế. Danh sách và tên dưới đây chưa chốt.
- Trứng khám phá là phần thưởng gameplay miễn phí theo bí mật/thành tích, hoặc chọn loài trong nhóm đã mở khóa; ưu tiên xác định trước/được xem trước. Cảnh nở là hiệu ứng hình ảnh, không đặt cược, không chi tiêu đổi lấy ngẫu nhiên. Đề xuất nếu có pet cao cấp bằng Robux, người chơi chọn chính xác sản phẩm được xem trước; không bán cơ hội ngẫu nhiên, không mua lượt quay, không đổi lấy lợi thế. Giá/chính sách và triển khai chưa duyệt. Chỉ cosmetic: skin, phụ kiện, animation, không trả tiền để thắng.
- Không bắt mua pet để giải thử thách. Không pet có lợi thế về tìm hint, di chuyển, tài nguyên hoặc né hình phạt. Đồ đã sở hữu/mở khóa được đổi miễn phí. Không yêu cầu sử dụng Robux, không triển khai giao dịch, DataStore sản xuất hay chi tiền trong giai đoạn thiết kế.

## Skyforge — Tổ Rồng (Dragon's Nest)

Chủ dự án duyệt ngày 2026-12-26 việc mở khóa miễn phí một trứng rồng đồng hành đặc biệt qua thành tích khám phá Tổ Rồng trên nhánh phụ của Skyforge. Rồng đồng hành chỉ có tác dụng trang trí. Mọi người chơi có cánh lượn đều có thể tận dụng gió từ rồng bay qua map, kể cả khi chưa có trứng. Điều kiện khám phá chi tiết và ngoại hình rồng con còn mở. Xem [gameplay §2.2](PHASE_SHIFT_GAMEPLAY_V1.md).

## Verdant Paradox — Mini Lumina

Chủ dự án duyệt [Mini Lumina](PHASE_SHIFT_VERDANT_PARADOX_DESIGN_V1.md) ngày 2026-12-26. Người chơi mở khóa hươu ánh sáng nhỏ qua một thành tích bí mật tại Lumina's Sanctuary. Điều kiện cụ thể còn mở. Mini Lumina là pet trang trí. Lumina của thung lũng vẫn có mặt và đánh thức hoa cho mọi đội, kể cả khi cả hai chưa sưu tầm pet.

## Rift Engine — Mini Void Wisp

Đã duyệt ngày 2026-12-26. Khám phá The Void Nursery để nhận Mini Void Wisp qua thành tích bí mật. Pet chỉ trang trí, không gây choáng và không giúp né thực thể hoang dã. Prism Wisp vẫn là đề xuất riêng.

## Pet cực hiếm và cửa hàng — đang thảo luận

Chủ dự án muốn tỷ lệ 0,1% cho pet cực hiếm, 99,9% còn lại đều nhận pet khác và có hướng thương mại hóa. Chưa xác định tỷ lệ tính cho một loài hay cả nhóm, nguồn trứng hoặc giá. Giữ riêng trứng thành tích của Skyforge, Mini Lumina và Mini Void Wisp.

Đề xuất tách trứng sưu tầm miễn phí kiếm từ chơi game khỏi cửa hàng bán trực tiếp ngoại hình, hoạt ảnh và phụ kiện có thể xem trước. Mỗi trứng đều nở ra một pet. Nếu mỗi lượt độc lập với xác suất cố định 0,1%, cơ hội nhận ít nhất một lần sau 100 trứng khoảng 9,52%, sau 1.000 trứng khoảng 63,23%.

Chưa duyệt bán lượt ngẫu nhiên. Nếu xem xét trả phí trực tiếp hoặc qua tiền có thể mua bằng Robux, phải kiểm tra lại [hướng dẫn của Roblox](https://create.roblox.com/docs/vi-vn/production/monetization/paid-random-items), công bố từng kết quả và xác suất thực trước mua, kiểm tra PolicyService và chặn tương tác trả phí ngẫu nhiên khi ArePaidRandomItemsRestricted là true. Chưa có giao dịch hay triển khai thanh toán.

## Bộ sưu tập đề xuất
| Nhóm | Ví dụ pet |
| --- | --- |
| Thông thường | Gà, vịt, lợn, bò, chim, thỏ, cáo |
| Lavaheart | Ember Drake — rồng con dung nham |
| Tide Vault | Ripple Duck — vịt nước, hiệu ứng bọt nước |
| Echo Ruins | Mirror Owl — cú phản chiếu |
| Skyforge | Gale Finch — chim gió |
| Verdant Paradox | Moss Calf — bò con rêu; Sprout Fox — cáo mầm cây |
| Rift Engine | Prism Wisp — sinh vật tinh thể hình học |
| Huyền thoại | Phượng hoàng, rồng phương Đông dài/uốn lượn và rồng phương Bắc cánh rộng với chủ đề băng |
| Fusion | Emberroot Drake (rễ và tro sáng), Drowned Echo Fish (nước/ảo ảnh), Fractured Horizon Bird (trọng lực) |
Thiết kế nguyên bản, không lấy asset/mesh/nhân vật của trò chơi khác; nguồn art phải có quyền. Có thể sử dụng tên mới sau góp ý.

## Hành vi và tương tác đề xuất
- Mỗi pet có idle/run/fly, phản ứng đặc trưng khi owner vượt checkpoint, một emote riêng; ví dụ vịt lắc nước, gà giật mình vỗ cánh, rồng nhỏ cuộn người bên owner khi nghỉ, phượng hoàng rải hạt ánh sáng dịu. Có thể đặt tên, tương tác vuốt ve/emote và đổi phụ kiện ngoài trận. Không bắt người chơi cho ăn, đòi quay lại hoặc mất pet khi nghỉ game.
- Trong trận, pet không va chạm player/hazard, không kích hoạt công tắc/giải đố, không che HUD/đường đi; không đổi hitbox/speed, không làm lộ thông tin bí mật của role. Có tùy chọn ẩn pet/giảm VFX, một pet active mỗi người cho bản đầu. Pet theo người và xuất hiện lại an toàn khi teleport/checkpoint, không ảnh hưởng session, không bị mất vì hazard.
- Thể hiện cảm xúc độc lập với ECR: reaction nhỏ nhân vật 0,5–0,7 giây; pet có animation ngắn riêng theo môi trường, không làm gián đoạn điều khiển hoặc nhiệm vụ. Giao thoa có thể có pet tương tác ánh sáng với pet đồng đội (chỉ trang trí, opt-in emote khi phù hợp).
- Prototype sau khi vòng gameplay chính đủ vui (không trì hoãn P1): một pet đồng hành + một phần thưởng mở khóa xác định + trang bị/tháo miễn phí. Test lifecycle 2 client thật, dọn animation/VFX và không ảnh hưởng gameplay; mô phỏng 3/4 người nếu liên quan. Mở rộng bộ sưu tập sau khi kiểm chứng. Không tạo cả kho pet hoặc thanh toán ở prototype đầu.

# Việc cần làm tiếp — PHASE SHIFT
- [x] Lưu [chuyển động 02 và âm thanh tách riêng](projects/roblox/reviews/2026-12-28-motion-02/) cùng kết quả kiểm tra.
- [x] Phê duyệt toàn bộ bộ 02 tại [6d8347e2](https://github.com/duongapluc/ai-master-hub/tree/6d8347e2adaeb583cf8375a347e60c2083509449/projects/roblox/reviews/2026-12-28-motion-02/) cho thử nghiệm, gồm cả rét run và nhiễm điện.
- [ ] Kiểm tra bảng HTML trên trình duyệt Windows.
- [x] Lưu bản gốc và [bản thử P1 phân vai 50/50](projects/roblox/prototypes/lavaheart-p1/). Đã kiểm tra bằng mô phỏng.
- [x] Lưu [bộ duyệt nhân vật 01 và kết quả kiểm tra](projects/roblox/reviews/2026-12-28-phase-anchor/).
- [x] Chủ dự án đã duyệt tất cả hạng mục của [bộ 01 tại 62b56f53](https://github.com/duongapluc/ai-master-hub/tree/62b56f53ca9ede813d2b65b7ace63763a7199f02/projects/roblox/reviews/2026-12-28-phase-anchor) và cho phép thử trong Roblox Studio ngày 2026-12-28.
- [ ] Kiểm thử riêng bản P1 phân vai hiện có bằng đúng 2 client Studio, giữ nguyên tài sản của P1. Kiểm tra vai bổ sung, không tự chọn, giữ vai khi rơi và bốc thăm khi cả hai chơi lại. Ghi phản hồi trước khi tích hợp vào RobloxGame.
- [ ] Chuẩn bị rig R15 và chuyển động của hai nhân vật trên bản thử riêng cho Lavaheart P1. Dựng lại VFX và gắn âm thanh theo bản duyệt. Đối chiếu cả hai màn hình với video mẫu, kiểm tra nhận diện vai, va chạm, quyền điều khiển và đồng bộ. Ghi kết quả vào Hub theo [bàn giao](projects/roblox/handoffs/2026-12-28-phase-anchor-approved.md).
- [x] Ghi nhớ baseline gameplay mới.
- [x] User duyệt Hybrid C+A+B cho character art direction.
- [x] Lưu hai ảnh gốc của Phase và Anchor V1.0 tại Rift Station. Duyệt hướng tạo hình Astral Scout và Ember Nomad.
- [x] Lưu [ba màn hình tùy chỉnh ban đầu](projects/roblox/PHASE_SHIFT_CHARACTER_DESIGN.md) với Astral Scout và Ember Nomad miễn phí, hai phụ kiện tùy chọn và thiết bị theo vai.
- [ ] Hoàn thiện bước xác nhận, quay lại sửa và xử lý lưu thất bại để không mất lượt miễn phí. Rà soát khả năng đọc, xoay nhân vật và thao tác trên PC/mobile khi có bản dựng.
- [ ] Tiếp tục đánh giá Wild Wanderer ngoài tủ đồ khởi đầu và phản ứng môi trường. Giữ ECR 0,5–0,7 giây, không mất điều khiển.
- [ ] Thiết kế art direction cho lobby/map, đường giải, asset nguyên bản; chốt GDD/TDD và tiêu chí trải nghiệm trước code.
- [ ] Audit chỉ đọc source có thể dùng lại; xin phạm vi triển khai rõ. Prototype 2-player một thử thách Lavaheart + 2 ECR nhỏ (nóng/phủi), test vui/phối hợp/điều khiển.
- [ ] Vertical slice Lavaheart 3 thử thách, buff/debuff tối thiểu; sau review prototype giao thoa, test 2 client thật và deterministic 3/4. Mở rộng sau kiểm chứng.
- [x] User yêu cầu hệ thống pet, mở trứng, cosmetic cao cấp; ghi baseline đề xuất trong [Rift Companions](projects/roblox/PHASE_SHIFT_COMPANIONS.md).
- [ ] User góp ý pet, cơ chế mở khóa và phản ứng riêng; prototype pet sau gameplay cốt lõi, không triển khai mua hàng ngẫu nhiên hoặc lợi thế.
- [ ] Thiết kế lưu profile avatar và mua cosmetic ở giai đoạn phù hợp; chốt giá và scope riêng, không pay-to-win/paid random. Không triển khai hoặc chi tiêu thật khi chưa duyệt.
- Không kiểm tra RAM khả dụng cho tới khi user yêu cầu lại; vẫn dọn tài nguyên. Không chạy 4 client thật, không tự commit source/Save/Publish, không ghi đè AGENTS local.

- [ ] Chốt Voice Current (Tide Vault khu vực 2): phối hợp giọng nói/phao và điều khiển không mic tương đương; xem gameplay §8, xác minh quyền và khả thi mic qua prototype phù hợp. Chưa thay đổi ưu tiên prototype Lavaheart.

- [x] Ghi yêu cầu bổ sung bản sắc sinh vật/sự kiện cho cả 6 map và quyết định mục tiêu World Convergence 35% tổng lượt map chơi trong ngày vào gameplay §2.1, §3 và DECISIONS.
- [x] Chủ dự án tạm duyệt phương án B — Semi-open cho 6 map chính; lưu ở gameplay §2.0 và DECISIONS.
- [ ] Hoàn thiện sáu map theo cấu trúc bán mở, riêng bản sắc từng map; thiết kế bố cục 3 thử thách, đường chính/nhánh phụ, bí mật, cơ chế Phase/Anchor, sinh vật và sự kiện, biến thể môi trường, checkpoint, nhịp chơi; tránh lặp Obby đơn giản.
- [ ] Chốt thông số/giới hạn các sự kiện sinh vật (đặc biệt gió Skyforge và choáng Rift Engine chưa xác định); Echo Ruins khoảng 5 giây, test công bằng và không chồng khóa. Phân biệt ECR 0,5–0,7 giây và Phase Fracture 30–60 giây; đề xuất tín hiệu cục bộ và hồi phục trước khi prototype.
- [ ] Thiết kế quy tắc điều phối World Convergence cho mục tiêu 35%: phạm vi đếm và mẫu số lượt map, cách tính hai nhóm, ranh giới ngày, điều kiện đủ nhóm, tính bất ngờ và xử lý thiếu nhóm. Không tự mặc định xác suất độc lập 35% mỗi trận. Chưa thay đổi ưu tiên prototype Lavaheart.

- [x] Lưu bản đề xuất thiết kế chi tiết Lavaheart Cavern và phản hồi chủ dự án đã hiểu, muốn chuyển map tiếp theo; [draft V1.0](projects/roblox/PHASE_SHIFT_LAVAHEART_DESIGN_V1.md). Không phải xác nhận tất cả thông số đã chốt.
- [x] Đã thảo luận bố cục Tide Vault, Echo Ruins và Skyforge. Đã ghi ba bổ sung Skyforge được duyệt ở gameplay §2.2 và Rift Companions.
- [x] Duyệt và lưu toàn bộ [Verdant Paradox V1.0](projects/roblox/PHASE_SHIFT_VERDANT_PARADOX_DESIGN_V1.md), bao gồm cảnh nhận ra hai dấu ấn sau một nghìn năm.
- [x] Ghi sáu ý tưởng Rift Engine, các biến thể Cốt truyện, luật mở năm kết và hai kịch bản mẫu đã duyệt trong [tài liệu Cốt truyện](projects/roblox/PHASE_SHIFT_STORY_V1.md).
- [ ] Tiếp tục đối chiếu D1/D2 khi thẩm định [Lavaheart P1](projects/roblox/PHASE_SHIFT_LAVAHEART_P1_BRIEF.md), nhận diện hai vai, lựa chọn đường đi, điều kiện qua CP1 và tiêu chí thử hai người. Chốt GDD/TDD và phạm vi trước khi triển khai.
- [ ] Viết tiếp kịch bản kết 3–5 và các cảnh thay thế theo lựa chọn thực tế. Làm rõ lưu quyết định khi đổi đội, chơi lại từ mốc đặt lõi và chế độ chọn map ngoài Cốt truyện.
- [ ] Làm rõ tỷ lệ 0,1% tính theo một loài hoặc nhóm pet, nguồn trứng và danh mục trang trí bán trực tiếp. Tách khỏi pet thành tích.
- [ ] Khi làm chi tiết kỹ thuật Verdant Paradox, chốt điều kiện thành tích mở khóa Mini Lumina và kiểm tra hai dấu ấn xuyên suốt hành trình, kể cả sau checkpoint hoặc giao thoa.
- [ ] Khi tinh chỉnh Skyforge, thử độ nghiêng của bè và tác động của gió lên tầm lượn. Chốt cách khám phá Tổ Rồng và trao trứng miễn phí, bảo đảm pet không tạo lợi thế.

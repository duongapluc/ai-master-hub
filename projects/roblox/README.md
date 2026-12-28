# RobloxGame — PHASE SHIFT

[QA R2 cho hai client](prototypes/lavaheart-p1/playtest-03/qa-two-client-r2/) là bản kiểm thử mới nhất. Dùng R2 cho phiên Studio kế tiếp. [Kết quả và bàn giao](handoffs/2026-12-28-lavaheart-03-qa-r2.md).

[Bản QA hai client](prototypes/lavaheart-p1/playtest-03/qa-two-client/) dành cho Studio. Chưa có kết quả chạy thật. [Bằng chứng ngoại tuyến](handoffs/2026-12-28-lavaheart-03-qa-two-client.md).

[Lavaheart P1 / 03](prototypes/lavaheart-p1/playtest-03/) · [Bàn giao](handoffs/2026-12-28-lavaheart-playtest-03.md). Bản thử mới nhất của map đầu tiên, chờ duyệt. Bộ Motion 03 đã duyệt được lưu riêng.

[Motion 03](reviews/2026-12-28-motion-03/) đã duyệt. [Bàn giao](handoffs/2026-12-28-motion-03.md). Tám đoạn lăn sát đất thay các động tác lộn trên không trong mẫu nhân vật.

[Bản thử map 1 P1 / 02](prototypes/lavaheart-p1/playtest-02/) · [Bàn giao kiểm thử](handoffs/2026-12-28-lavaheart-playtest-02.md). Cần thử với đúng hai client Studio.

[Chuyển động và âm thanh 02](reviews/2026-12-28-motion-02/) đã được duyệt cho thử nghiệm. [Bàn giao 02](handoffs/2026-12-28-motion-02.md).

Cập nhật 2026-12-28. [Bộ duyệt Phase và Anchor 01](reviews/2026-12-28-phase-anchor/) **đã được duyệt toàn bộ để thử trong Roblox Studio**. [Bàn giao sau phê duyệt](handoffs/2026-12-28-phase-anchor-approved.md). [Đồng bộ Hub sau mỗi thay đổi](../../AGENTS.md#đồng-bộ-sau-mỗi-thay-đổi).

[Bản thử độc lập Lavaheart P1](prototypes/lavaheart-p1/) có phân vai 50/50, chưa tích hợp vào dự án Windows hoặc thử trong Studio.
## Tài liệu cần đọc
1. [AGENTS.md](AGENTS.md) — quy tắc kỹ thuật, công cụ, phạm vi và kiểm thử.
2. [PHASE_SHIFT_GAMEPLAY_V1.md](PHASE_SHIFT_GAMEPLAY_V1.md) — baseline gameplay (6 map, 3 giao thoa, 27 thử thách dự kiến).
3. [PHASE_SHIFT_CHARACTER_DESIGN.md](PHASE_SHIFT_CHARACTER_DESIGN.md) — thiết kế Phase và Anchor V1.0 đã duyệt, ảnh [góc trước](assets/characters/phase-anchor-v1-front.png) và [góc sau](assets/characters/phase-anchor-v1-back.png), tùy biến và phản ứng môi trường.
4. [PHASE_SHIFT_COMPANIONS.md](PHASE_SHIFT_COMPANIONS.md) — thú cưng, mở trứng, bộ sưu tập và tương tác đề xuất.
5. [MILESTONES.md](MILESTONES.md) — lộ trình mới và gate; không phải tiến độ đã đạt.
6. [ENGINEERING.md](ENGINEERING.md) — môi trường và nguyên tắc kỹ thuật còn liên quan.
## Giao diện tạo nhân vật lần đầu

Xem [thiết kế nhân vật, mục 3](PHASE_SHIFT_CHARACTER_DESIGN.md) và các ảnh [Ngoại hình](assets/ui/avatar-01-appearance.png), [Trang phục V2.0](assets/ui/avatar-02-outfits-v2.png), [Phụ kiện V2.0](assets/ui/avatar-03-accessories-v2.png).

## Bản thiết kế chi tiết theo map
- [Cốt truyện sáu thế giới](PHASE_SHIFT_STORY_V1.md) — biến thể, năm điều kiện mở kết, kịch bản Sáu mái nhà và Hai người đưa thư. Xem thêm Rift Engine ở gameplay §2.4.
- [Đề cương chơi thử Lavaheart P1](PHASE_SHIFT_LAVAHEART_P1_BRIEF.md) — bản nháp chuẩn bị cho GDD/TDD, chưa triển khai.
- [Verdant Paradox V1.0](PHASE_SHIFT_VERDANT_PARADOX_DESIGN_V1.md) — chủ dự án duyệt toàn bộ thiết kế ngày 2026-12-26. Chưa triển khai hay chơi thử.
- [Lavaheart Cavern V1.0](PHASE_SHIFT_LAVAHEART_DESIGN_V1.md) — bản đề xuất đã trình bày, chủ dự án muốn chuyển map tiếp; chưa chốt hoặc triển khai.
## Tiếp theo
Hoàn thiện thiết kế avatar và phản ứng nhân vật, art direction map/lobby, GDD/TDD; kiểm tra trải nghiệm hai người trong P1 trước khi mở rộng.
## Phạm vi
Hub là tài liệu; source game ở workspace riêng. Không tự sửa source, AGENTS cục bộ, Git game, Studio, cấu hình, mua hàng hoặc publish. Quy tắc đúng 2 client thật và mô phỏng 3–4 vẫn áp dụng; không yêu cầu đo RAM đến khi user yêu cầu lại.

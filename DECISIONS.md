# Các quyết định hiện hành

## PHASE SHIFT · 2026-12-30 · Cooling Sanctum Roblox 01

Chủ dự án duyệt bản thử Roblox độc lập từ Blender gồm van A/B/C, collider và CP2. Dùng đúng hai client Studio và giữ phạm vi chạy cục bộ. [Bản thử và QA](projects/roblox/prototypes/lavaheart-cooling-sanctum/roblox-01/README.md).
## PHASE SHIFT · 2026-12-29 · R15 Motion 03

Chủ dự án duyệt rig Phase và Anchor, kiểm tra bốn hướng lăn theo từng khung và chỉnh tiếp đất trên bản Lavaheart P1 độc lập. Giới hạn đúng hai client Studio. Không sửa gameplay hoặc Publish. [Bàn giao kiểm thử](projects/roblox/handoffs/2026-12-29-lavaheart-r15-roll-contact.md).

## PHASE SHIFT · 2026-12-28 · [Motion 03](projects/roblox/reviews/2026-12-28-motion-03/)

Chủ dự án duyệt bản lăn trước, sau, trái, phải trên mặt đất của Phase và Anchor. Giữ nguyên bộ 02 để đối chiếu. Tiếp theo chỉ làm map đầu Lavaheart, bổ sung tiếng dung nham sôi, hoàn thiện âm trạng thái bất lợi và xem động tác nhảy có tiếng tiếp đất. Bản mới cần duyệt riêng.

## Hub
- 2026-12-28 · Chủ dự án yêu cầu lưu tệp, quyết định và kết quả sau **mỗi** thay đổi vào Master Hub, kiểm tra lại trên main và báo commit. Nếu thiếu quyền hoặc chưa xác minh được, phải báo rõ. Xem [quy trình](AGENTS.md#đồng-bộ-sau-mỗi-thay-đổi).
- Kho GitHub private `duongapluc/ai-master-hub`, main, làm bộ nhớ chung ChatGPT/Codex; quyền theo kết nối thực tế, không lưu bí mật. User xác nhận MASTER PROJECT ở hai tài khoản.
- Chủ dự án yêu cầu dọn toàn bộ kế hoạch/tài liệu Roblox cũ không phục vụ PHASE SHIFT ra khỏi main, không xóa lịch sử Git hoặc mã nguồn game. Các quy tắc kỹ thuật còn hiệu lực được bảo toàn.
## PHASE SHIFT — 2026-12-28
- Chủ dự án yêu cầu bốn hướng lộn dùng chung một âm, bật nhảy có tiếng “hự” và tiếp đất có âm nhẹ riêng. Khi nóng chỉ có một giọt mồ hôi trên trán mỗi nhân vật. Biểu diễn choáng nhẹ, suy yếu, nhiễm độc và tách từng âm môi trường theo tương tác. [Bản 02](projects/roblox/reviews/2026-12-28-motion-02/) đã được duyệt toàn bộ tại phiên bản 6d8347e2, gồm cả rét run và nhiễm điện. Chủ dự án yêu cầu bắt đầu triển khai, đo độ mượt và kiểm tra phối hợp trong bản thử map 1 Lavaheart P1. Chưa duyệt phát hành hay áp sát thương và thời gian khóa điều khiển.
- Chủ dự án yêu cầu xem và duyệt ngoại hình, trang phục, động tác theo map, hiệu ứng tương tác và âm thanh môi trường trước khi đưa phần tương ứng vào thử nghiệm Roblox. Ngày 2026-12-28, chủ dự án đã phê duyệt toàn bộ [bộ 01 tại 62b56f53](https://github.com/duongapluc/ai-master-hub/tree/62b56f53ca9ede813d2b65b7ace63763a7199f02/projects/roblox/reviews/2026-12-28-phase-anchor) và cho phép thử trong Roblox Studio. Áp dụng cho cả hai mẫu 3D, ngoại hình, trang phục, động tác, VFX và âm thanh tương tác của 9 cảnh đã trình bày. Tài sản mới ngoài bộ này vẫn cần được duyệt. Chưa có quyết định phát hành. Hai hình tham chiếu V1.0 đã duyệt trước đó vẫn là cơ sở thiết kế. Việc minh họa đổi thiết bị không thay đổi luật phân vai ngẫu nhiên 50/50.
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

## Bổ sung bản đồ và World Convergence — 2026-12-26
- Chủ dự án chốt tỷ lệ World Convergence **35% tổng số lượt map được chơi trong ngày**; không phải mọi lượt/map đều có, không báo trước, giữ cảm giác hiếm và bất ngờ. Phạm vi đếm, mẫu số, cách tính hai nhóm, ranh giới ngày và thuật toán điều phối chưa chốt; trong khi không có nhóm hợp lệ, vẫn tiếp tục 2-player. Không áp tỷ lệ này cho sinh vật/ECR hoặc mặc định là roll độc lập 35% mỗi trận.
- Chủ dự án muốn map không chỉ là Obby nhảy qua vật cản rồi mở cửa. Giữ 6 map chính, 3 khu hợp nhất, 27 thử thách dự kiến; bổ sung bản sắc và sự kiện theo [gameplay §2.1 và §3](projects/roblox/PHASE_SHIFT_GAMEPLAY_V1.md).
  - Lavaheart Cavern: dơi bay qua có tiếng động hù dọa, nhện/mạng nhện trang trí.
  - Tide Vault: xúc tu bạch tuộc nổi/vẫy; đôi lúc đập bệ nhảy gây khó nhẹ nhưng vẫn vượt được, đa phần chỉ hù dọa.
  - Echo Ruins: lối thật/lối ảo, va gương khi đi nhầm gây choáng khoảng 5 giây.
  - Skyforge: rồng bay uốn lượn, bay nhanh qua tạo gió cản người chơi ngắn; thời lượng/cường độ chưa chốt.
  - Verdant Paradox: khủng long xuất hiện giả cạp, không trúng người chơi; khỉ leo/chuyền cành chỉ trang trí.
  - Rift Engine: thực thể đám mây tối có mắt chớp bay qua và đôi lần xuyên avatar gây choáng ngắn (thời lượng chưa chốt); tia chớp, sao, hành tinh trang trí.
- Phân biệt sự kiện trang trí, tác động gameplay nhẹ, ECR không mất điều khiển và Phase Fracture. Tần suất/cooldown, tín hiệu báo trước cục bộ, giới hạn hiệu ứng, đường hồi phục và cân bằng là việc thiết kế tiếp; chưa triển khai source hoặc kiểm thử.

- Chủ dự án tạm duyệt phương án B — Semi-open (map bán mở) làm định hướng chung cho 6 map chính: tuyến nhiệm vụ chính, nhánh phụ, khu khám phá, bí mật và sự kiện môi trường; mỗi map có bố cục/cơ chế riêng, không phải Obby tuyến tính hay open world quy mô lớn. Giữ nguyên 3 thử thách chính mỗi map; xem [gameplay §2.0](projects/roblox/PHASE_SHIFT_GAMEPLAY_V1.md). Chi tiết layout và cân bằng chưa chốt, chưa triển khai.

## Skyforge — 2026-12-26

Chủ dự án duyệt cả ba bổ sung trong [gameplay §2.2](projects/roblox/PHASE_SHIFT_GAMEPLAY_V1.md). Hai người dùng vị trí đứng để giữ thăng bằng cho bè bay. Người chơi có thể đón gió rồng để lượn xa hơn. Khám phá Tổ Rồng (Dragon's Nest) là cách mở khóa miễn phí một trứng rồng đồng hành đặc biệt. Các thông số cân bằng và điều kiện nhận trứng cụ thể còn mở.

## Verdant Paradox — 2026-12-26

Chủ dự án duyệt toàn bộ [thiết kế V1.0](projects/roblox/PHASE_SHIFT_VERDANT_PARADOX_DESIGN_V1.md). Giữ ba thử thách, hiệu ứng cánh bướm, hươu ánh sáng Lumina, bốn nhánh khám phá, thú cưng Mini Lumina, các loài vật và phản ứng môi trường, cảnh chuyển sang Emberroot và đoạn kết Dấu ấn thời gian. Thiết bị của mỗi người vô tình để lại một biểu tượng trên cây non. Cả hai nhận ra hai biểu tượng ấy trên cùng cây đã trở thành đại thụ sau một nghìn năm. Tiếp tục thảo luận Rift Engine.

## PHASE SHIFT — Rift Engine và biến thể Cốt truyện, 2026-12-26

Chủ dự án đồng ý với sáu ý tưởng Rift Engine trong [gameplay §2.4](projects/roblox/PHASE_SHIFT_GAMEPLAY_V1.md), [biến thể thử thách sáu map và hệ thống năm kết thúc](projects/roblox/PHASE_SHIFT_STORY_V1.md). Năm thế giới đầu dùng quyết định chung Giữ hoặc Chuyển làm thay đổi chặng sau. Tại Rift Engine, mỗi người đặt lõi riêng. Hai quyết định cùng hướng kết hợp với đa số trong năm map đầu cho bốn kết. Hai quyết định khác nhau mở đường phối hợp trên cầu cho kết thứ năm.

Đã duyệt kịch bản mẫu của Sáu mái nhà và Hai người đưa thư. Ba kết còn lại đã có tên và điều kiện mở, chưa có kịch bản chi tiết được duyệt. Cách chọn map ngoài Cốt truyện còn mở. Ghi nhận yêu cầu pet cực hiếm 0,1% ở [Rift Companions](projects/roblox/PHASE_SHIFT_COMPANIONS.md). Chưa duyệt bán lượt ngẫu nhiên hoặc chi tiêu.

## PHASE SHIFT · Nhân vật V1.0 · 2026-12-26

Chủ dự án duyệt [hình mẫu Phase và Anchor ở hai góc nhìn](projects/roblox/PHASE_SHIFT_CHARACTER_DESIGN.md) và yêu cầu lưu vào Master Hub. Phase mặc Astral Scout, Anchor mặc Ember Nomad trong ảnh. Giữ thiết bị theo vai và trang phục theo lựa chọn riêng. Mẫu giao diện tùy chỉnh lần đầu và Wild Wanderer còn chờ xem xét. Chưa chốt giá hoặc giao dịch.

## PHASE SHIFT · Trang phục và Phụ kiện V2.0 · 2026-12-26

Chủ dự án duyệt [giao diện khởi đầu tại Rift Station, mục 3](projects/roblox/PHASE_SHIFT_CHARACTER_DESIGN.md). Giữ nguyên hai bộ thám hiểm Astral Scout và Ember Nomad miễn phí. Người chơi có thể ẩn hoặc hiện găng tay và túi đeo hông. Thiết bị theo vai tự trang bị. Không giới thiệu hàng trả phí trong bước tạo nhân vật. Chưa có quyết định về giá hoặc triển khai thanh toán.

## PHASE SHIFT · Phân vai khi vào game · 2026-12-27

Chủ dự án chốt phân vai ngẫu nhiên khi vào game. Máy chủ bốc thăm một lần cho cả cặp. Người thứ nhất có xác suất 50% nhận Phase và 50% nhận Anchor. Người thứ hai tự động nhận vai còn lại, nên xác suất của mỗi người đều là 50/50. Không có bước tự chọn vai. Trang phục vẫn tùy chọn. Xem [cách áp dụng khi chơi lại trong P1](projects/roblox/prototypes/lavaheart-p1/).

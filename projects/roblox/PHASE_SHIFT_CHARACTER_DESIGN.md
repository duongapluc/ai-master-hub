# PHASE SHIFT — Nhân vật, tùy biến và phản ứng môi trường

**2026-12-28 · [Motion 03](reviews/2026-12-28-motion-03/) đã duyệt.** Ưu tiên lăn qua vai, lưng và hông, thu chân và đứng lên. Hai model chỉnh tóc, áo, găng, giáp gối, đai và giày. Mẫu Blender độc lập. Giữ các chuyển động khác ở bộ 02 cho tới khi có bản mới được duyệt.

**2026-12-28 · [Bộ chuyển động 02](reviews/2026-12-28-motion-02/) đã duyệt toàn bộ cho thử nghiệm.** Lộn bốn hướng dùng chung âm, nhảy và đáp có mốc riêng. Nóng có một giọt mồ hôi trên trán mỗi người. Tách phản ứng trang trí và các biểu hiện trạng thái. Chưa ấn định tác động lên gameplay.

Ngày: 2026-12-26 (Việt Nam). Thiết kế, không phải tính năng đã triển khai. Nguồn: chủ dự án phê duyệt hướng Hybrid và bổ sung yêu cầu trong cuộc trao đổi này.

## 1. Quyết định đã duyệt
- Hybrid C+A+B: trang phục kiểu nhà phiêu lưu sinh tồn, khuôn mặt, kiểu tóc, biểu cảm và sự năng động của Rift Runner (C); thiết bị công nghệ, hiệu ứng năng lượng của Rift Expedition (A); tinh thể Shardbound (B) cho trang phục/phụ kiện đặc biệt. Thiết kế nguyên bản, không sao chép asset/model/game có sẵn; concept không phải mesh hoặc rig đã kiểm thử.
- Hai vai Phase/Anchor không bị giới hạn giới tính. Vai được nhận diện bằng silhouette/thiết bị/biểu tượng, không chỉ màu: Phase lõi tam giác, kính ba mảnh, năng lượng teal; Anchor vòng cổ tay, thiết bị ổn định, lõi tròn/lục giác, ánh hổ phách. Màu trang phục có thể độc lập với role.
- Chủ dự án yêu cầu ba bộ trang phục có màu sắc khác hẳn nhau; đã duyệt hình mẫu Astral Scout và Ember Nomad tại mục 1.1. Wild Wanderer vẫn là đề xuất.
- Chủ dự án muốn lần đầu tham gia trải nghiệm được tùy chỉnh nhân vật miễn phí một lần, trước khi vào trận; sau khi chốt, lần chỉnh sửa ngoại hình cơ bản tiếp theo có thể yêu cầu Robux. Giá/chính sách chính xác chưa quyết định; mới là định hướng, chưa triển khai thanh toán hoặc chi tiêu.
- Lavaheart: nhân vật biểu hiện nóng, thở gấp nhẹ định kỳ; khi gặp tia dung nham nhỏ/đốm năng lượng môi trường, có phản ứng "Ouch!" hoặc giật mình, phủi trang phục trong 0,5–0,7 giây (user đã chốt); không gây mất lợi thế gameplay. Chủ dự án yêu cầu suy nghĩ cơ chế phản ứng đặc trưng cho tất cả map.

## 1.1 Phase và Anchor · Thiết kế ngoại hình V1.0 đã duyệt

Ngày 2026-12-26, chủ dự án duyệt cặp hình tham chiếu tại Rift Station. Phase bên trái, Anchor bên phải ở cả hai góc. Đây là hình minh họa định hướng tạo hình 3D. Tại thời điểm duyệt ảnh chưa có model, rig hay kiểm thử trong Roblox Studio.

**2026-12-28 · [Bộ duyệt 01](reviews/2026-12-28-phase-anchor/).** Đã có hai mẫu 3D tĩnh và bản phác chuyển động trong Blender. Chủ dự án đã duyệt cả hai mẫu 3D, ngoại hình, trang phục thực dựng, động tác, hiệu ứng và âm thanh trong 9 cảnh của bộ 01 để thử trong Roblox Studio. Chưa có rig R15 hoặc kiểm thử Studio.

### Góc trước

![Phase với kính ba mảnh và Anchor đeo vòng ổn định đôi ở Rift Station](assets/characters/phase-anchor-v1-front.png)

### Góc sau khi chơi ở ngôi thứ ba

![Mặt lưng thiết bị Phase hình tam giác và Anchor hình lục giác với lõi tròn](assets/characters/phase-anchor-v1-back.png)

| Chi tiết | Phase · Astral Scout | Anchor · Ember Nomad |
| --- | --- | --- |
| Gương mặt và tóc mẫu | Tóc chàm búi cao, mái lệch, cười nhẹ | Tóc nâu dựng, nụ cười rộng |
| Trang phục | Áo thám hiểm xanh navy cổ bạc, viền cyan, túi hông và giày buộc dây xanh | Áo đỏ rượu, khăn cam đồng, quần túi hộp than, giày đi địa hình |
| Thiết bị nhận diện phía trước | Kính ba mảnh, lõi tam giác xanh ngọc ở ngực, vòng tay nhỏ | Lõi hổ phách tròn trong viền lục giác, hai vòng ổn định trên cẳng tay trái |
| Nhìn từ sau | Khung tam giác bạc ôm tinh thể xanh ngọc | Khung lục giác sẫm có vòng tròn đồng tâm và lõi sáng màu hổ phách |

Giữ hình khối gọn để thấy lối đi trước mặt. Khi đổi vai, thay thiết bị và dấu hiệu của vai, giữ diện mạo và bộ đồ đã chọn. Các nhân vật trong ảnh chỉ là hai ví dụ phối trang phục. Người chơi có thể dùng mỗi bộ với cả hai vai, tùy chỉnh tóc, da, khuôn mặt và giới tính độc lập với năng lực.

Chuyển động đề xuất để thử sau gồm kính Phase hạ khi quan sát, tinh thể xoay nhẹ, hai vòng Anchor quay ngược chiều khi cố định, hai lõi sáng đồng bộ lúc phối hợp. Cần kiểm tra độ rõ từ xa, khi hai người mặc đồ cùng màu và trên màn hình nhỏ.

## 2. Bảng màu tham khảo

Đã duyệt hướng hình ảnh của hai bộ đầu. Các mã màu dưới đây dùng để dựng thử và so với hai ảnh gốc. Bộ thứ ba chưa duyệt.

| Bộ | Màu chủ đạo | Màu phụ | Điểm nhấn |
| --- | --- | --- | --- |
| Astral Scout | Navy #202F46 | Bạc #E0E7ED | Cyan #2ACAD0 |
| Ember Nomad | Đỏ rượu #862D39 | Đen #25262C | Cam đồng #E57E30 |
| Wild Wanderer | Tím #59429B | Be #DDC9AD | Xanh chanh #B4CF56 |
Cả ba có thể dùng cho Phase/Anchor. Không dùng màu để phân biệt role một cách duy nhất. Tinh thể là lớp phụ kiện riêng, không phải tất cả bộ đồ phát sáng giống nhau; giữ phong cách low-poly có cá tính, hiệu năng phù hợp PC/mobile.

## 3. Tạo nhân vật lần đầu

Ngày 2026-12-26 · Mẫu giao diện tại Rift Station. Giữ màn hình Ngoại hình ban đầu và hai tab Trang phục, Phụ kiện V2.0 đã được chủ dự án duyệt. Đây là bộ ảnh tham chiếu cho thiết kế, chưa triển khai trong Roblox Studio.

### 3.1 Ngoại hình

Bên trái là nhân vật toàn thân trên bệ xoay. Bên phải, người chơi thử khuôn mặt, kiểu tóc, màu tóc và màu da. Có thể xoay, tạo ngẫu nhiên và đặt lại trước khi chọn **Tiếp tục**. Hiển thị **Lần đầu miễn phí** trong suốt quá trình.

![Ngoại hình · Xem trước Phase mặc Astral Scout tại Rift Station](assets/ui/avatar-01-appearance.png)

### 3.2 Trang phục · V2.0

Chỉ có hai bộ thám hiểm miễn phí ban đầu, **Astral Scout** và **Ember Nomad**. Cả hai dùng được cho mỗi vai. Giữ nguyên bộ đồ đã chọn khi đổi vai. Không dùng phương án áo phông, quần jeans và giày lẻ. Wild Wanderer vẫn là đề xuất riêng, ngoài tủ đồ khởi đầu.

![Trang phục · Hai bộ thám hiểm, Astral Scout đang được chọn](assets/ui/avatar-02-outfits-v2.png)

### 3.3 Phụ kiện · V2.0

Có thể bật hoặc tắt **găng tay** và **túi đeo hông** độc lập. Thiết bị nhận diện tự đi theo vai, gồm kính ba mảnh và lõi tam giác của Phase hoặc vòng ổn định và lõi hổ phách của Anchor. Biểu tượng khóa chỉ thiết bị cố định theo vai. Người chơi được cấp miễn phí khi nhận vai.

![Phụ kiện · Hai công tắc và thiết bị tự động theo vai Phase](assets/ui/avatar-03-accessories-v2.png)

### 3.4 Xác nhận và tủ đồ

Không hiển thị lời mời mua hàng khi tạo nhân vật lần đầu. Trang phục, phụ kiện và hiệu ứng cao cấp dự kiến có trong cửa hàng riêng sau khi vào Rift Station. Giá và chi tiết thương mại chưa chốt.

- First-time onboarding: có bản xem trước, thử tùy ý trong cùng lần tạo (mặt, tóc, tông màu, trang phục, màu và phụ kiện), xác nhận rõ trước khi lưu. Lưu profile bền qua đăng nhập lại; không tính là đã sử dụng lượt nếu chưa xác nhận lưu thành công.
- User đã duyệt tách chỉnh sửa ngoại hình cơ bản và tủ đồ: người chơi đổi miễn phí giữa mọi trang phục/phụ kiện đã mở khóa qua các màn chơi hoặc đã sở hữu; tính năng đổi diện mạo trả phí là tùy chọn, không chặn gameplay. Có hướng xử lý lỗi lưu và trường hợp người chơi không muốn mua. Không bắt trả tiền để khắc phục lỗi hệ thống. Không áp giá chưa duyệt.
- Chỉ cosmetic, không bán lợi thế, không giao dịch ngẫu nhiên/loot box, không liên kết Robux với vòng Phase Fracture hoặc Rift Secrets. Giá rõ ràng trước xác nhận; không thúc ép; không triển khai mua thực tế, chi tiêu hay production DataStore khi chưa có phạm vi/kiểm chứng riêng.

## 4. Environmental Character Reactions (ECR) — phản ứng môi trường, không phải debuff
Mục tiêu: nhân vật phản ứng với thế giới và thể hiện cá tính, không chỉ là animation chạy/nhảy. Phân biệt ECR trang trí với hazard có hậu quả và Phase Fracture 30–60s.
- Hiểu đề xuất lava là một nhịp thở gấp ngắn xuất hiện khoảng mỗi 40–50 giây khi ở vùng nóng, không phải thở gấp liên tục suốt 40–50 giây. Xác nhận lại nếu user muốn nghĩa khác. Âm thanh ngắn, nhẹ, không lặp khó chịu.
- Hiệu ứng dung nham nhỏ là đốm hư cấu/ánh năng lượng lên trang bị, không phải hazard thật, không gây thương tích, mất máu, mất nhiệm vụ, thay đổi tốc độ, khóa input hoặc reset. Animation phản ứng nhỏ kéo dài 0,5–0,7 giây (user chốt); khi đứng an toàn có thể trông như khựng lại, nếu đang chạy/nhảy thì dùng animation upper-body giữ nguyên điều khiển. Không ép nhân vật rơi hoặc bỏ thao tác đúng lúc. Khi bận tương tác, defer/skip.
- Các phản ứng dưới đây vẫn là đề xuất, ngoại trừ những nội dung đã duyệt riêng. Xem [năm phản ứng đã duyệt của Verdant Paradox](PHASE_SHIFT_VERDANT_PARADOX_DESIGN_V1.md) tại mục 7. Các biến thể bổ sung như bào tử trên ba lô vẫn chờ góp ý.

| Map | Ambient response | Micro-event | Phản ứng |
| --- | --- | --- | --- |
| Lavaheart Cavern | Nóng, quạt tay, lau trán, nhịp thở ngắn | Đốm sáng dung nham trên găng/áo | "Ouch!" nhẹ, phủi; thiết bị ánh đỏ thoáng qua |
| Tide Vault | Giọt nước trên kính, vắt nước khỏi tay áo khi đứng yên | Sóng nhỏ/tia nước từ van bắn lên kính | Chớp mắt/lắc đầu, lau kính hoặc vẫy nước; màn hình không mất thông tin |
| Echo Ruins | Nhìn quanh khi tiếng vọng xuất hiện, đưa tay gần tai | Bóng phản chiếu xuất hiện lệch nhịp | Quay mắt theo bóng, vẫy tay thử; bóng đáp lại chậm, tiếng thì thầm hư cấu nhỏ |
| Skyforge | Khăn/áo bay theo gió, nghiêng đầu theo luồng gió | Luồng gió cuốn nhẹ phụ kiện ở khu an toàn | Chụp/giữ kính, chỉnh khăn, lắc vai; không đẩy avatar khỏi bệ |
| Verdant Paradox | Nhìn đốm sáng, cử động tay đón sinh vật | Bào tử phát sáng hoặc lá mắc trên ba lô | Ngạc nhiên, phủi lá hoặc sinh vật sáng bay đi |
| Rift Engine | Thiết bị rung nhẹ/nhấp nháy ổn định, nhìn cổ tay | Bóng hình học avatar lệch vài khung hình | Chạm/kiểm tra mô-đun, nhìn hình chiếu; không đổi hitbox/physics |
- Fusion (đề xuất): Emberroot = tro sáng bám lá rồi tỏa hạt ánh sáng, avatar phủi trang bị; Drowned Echo = nước phản chiếu phản ứng avatar chậm, avatar lau visor và nhìn bóng; Fractured Horizon = hướng bay của khăn/đèn lệch pha, avatar đỡ kính và kiểm tra thiết bị. Không phát cả hai hiệu ứng map cùng lúc; chọn biến thể có bản sắc mới.
- Phản ứng chủ động giữa hai người (đề xuất): tựa tay kiểm tra thiết bị đồng đội khi đứng yên cùng vùng; đập tay/ăn mừng tự nguyện theo emote sau checkpoint, đèn role phản hồi đối phương; không khóa hoặc chiếm điều khiển nhân vật khác, không cản nhiệm vụ.
- User duyệt nguyên tắc reaction không khóa điều khiển và thời lượng 0,5–0,7 giây. Chi tiết đề xuất: chỉ một reaction tại một thời điểm/nhân vật; timer theo vùng + jitter; ưu tiên gameplay, tắt trong parkour, cắt cảnh chuyển map hoặc thao tác quan trọng; hạn chế âm thanh lặp; có tắt/giảm âm thanh động tác, giảm chuyển động/VFX. Phản ứng nên đa dạng 2–3 biến thể mỗi map để tránh nhàm; cooldown và thông số chốt sau prototype.
- Prototype ECR ở Lavaheart: một idle nóng và một đốm năng lượng/phủi tay; test cả đứng, chạy, nhảy, tương tác, chuyển map, respawn, co-op 2 client. Xác minh không thay đổi speed, input, hitbox, hazard state, progress, cooldown hoặc thời gian thử thách; animation/VFX sạch sau kết thúc. Chỉ triển khai sau phê duyệt scope; mẫu khác còn TBD.

## 5. Rift Companions
- Chủ dự án bổ sung thú cưng, mở trứng, bộ sưu tập và vật phẩm cao cấp về sau; ví dụ gà, vịt, lợn, bò, chim, phượng hoàng, rồng phương Đông/phương Bắc. Xem [PHASE_SHIFT_COMPANIONS.md](PHASE_SHIFT_COMPANIONS.md). Loại pet, cách mở khóa cụ thể và avatar/pet cosmetic chưa chốt chi tiết; mọi vật phẩm trả phí phải biết rõ trước khi chọn, không paid random, không ảnh hưởng gameplay.

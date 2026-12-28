# PHASE SHIFT · Chuyển động và âm thanh 02

**2026-12-28 · Chủ dự án đã duyệt toàn bộ để thử trong Roblox Studio.** Bản 02 dùng lại tạo hình [bộ 01](../2026-12-28-phase-anchor/) đã duyệt. Phạm vi mới gồm chuyển động, VFX trạng thái và các âm minh họa. Chưa chạy trong Roblox Studio.

## Xem và nghe

- [Bảng duyệt HTML](Phase-Shift-Studio.html) chạy ngoại tuyến. Tải tệp gốc và mở trong trình duyệt, chọn động tác, xem chậm hoặc lặp đoạn. Mục **Âm theo map** có 9 bản phối cũ và 30 lượt phát đã tách theo sự kiện. Mục **20 âm riêng** phát từng âm ở tốc độ gốc.
- [Video MP4](Phase-Shift-Motion.mp4) dài 33 giây với 11 đoạn, 24 hình/giây. Cả hai nhân vật minh họa cùng động tác nên phim chỉ phát một lượt âm cho mỗi sự kiện.
- [Gói 3D](Phase-Shift-3D.zip) gồm [Phase](Phase.glb), [Anchor](Anchor.glb), [Blender](Phase-Shift-Motion.blend) và hướng dẫn. Mỗi GLB có 11 đoạn độc lập. Chỉ bật một đoạn tại một thời điểm. Tệp Blender có cả hai nhân vật và VFX 3D. Chọn mốc tương ứng trên dòng thời gian. Tệp 3D không chứa âm thanh.
- [20 WAV và bảng thời điểm](Phase-Shift-SFX.zip) · [Đọc bảng âm thanh](SFX.md) · [Mã kiểm tra](SHA256SUMS).

| Giây | Khung Blender | Động tác và dấu hiệu |
|---|---|---|
| 00–12 | 1–288 | Lần lượt lộn trước, sau, trái, phải. Mỗi hướng 3 giây, tính theo nhân vật. Một tệp Roll.wav dùng cho cả bốn. |
| 12–15 | 289–360 | Bật chân ở 0,55 giây, tiếng “hự” ở 0,625 giây, tiếp đất ở 1,625 giây tính từ đầu đoạn. |
| 15–18 | 361–432 | Choáng nhẹ, chao người và ba sao xoay quanh đầu. |
| 18–21 | 433–504 | Suy yếu, hạ vai và dấu hướng xuống. |
| 21–24 | 505–576 | Nhiễm độc, co người ho, bọt xanh nổi dần. |
| 24–27 | 577–648 | Nóng, quạt tay và một giọt mồ hôi trên trán mỗi người. |
| 27–30 | 649–720 | Đề xuất rét run, co tay và tinh thể tuyết. |
| 30–33 | 721–792 | Đề xuất nhiễm điện, giật nhẹ theo xung và tia điện tím. |

## Nguồn âm và phạm vi

Ba âm mới là lộn, tiếng lấy sức và tiếp đất. Âm bật chân được cắt và lọc từ tiếng sượt vải. Sáu âm trạng thái là các biến thể đã xử lý từ echo, rift và tide của bộ 01. Mười WAV tương tác cũ được giữ nguyên. Bảng HTML dùng bản nén để nghe nhanh. Âm tách theo map giữ tốc độ, vị trí trái phải và cắt đuôi theo cảnh, không áp dụng toàn bộ xử lý của bản phối lên từng tệp gốc.

Mốc phim chỉ dùng để xem duyệt. Trong game cần gắn âm theo sự kiện tương ứng, đặc biệt khi chân chạm nền. Đoạn nóng minh họa phản ứng môi trường. Chưa đặt sát thương, thời gian choáng, giảm tốc, mất điều khiển hoặc lịch lặp.

## Đã kiểm tra

- Mở lại cả hai GLB trong Blender 4.3.2, mỗi tệp có đủ 11 đoạn. Kiểm tra 660 phép biến đổi của nhân vật và đối chiếu VFX ở các khung mẫu trong tệp Blender. Kiểm tra độ cao so với mặt sàn trên 792 khung hình và số giọt trên từng nhân vật khi nóng.
- Giải mã phim H.264/AAC, 1280 × 720, 33 giây. Đối chiếu 4 đoạn lộn dùng cùng âm, kiểm tra các mốc nhảy và nghe bản trích âm từ video.
- Giải mã 59 đoạn âm nhúng. Kiểm tra mô phỏng các nút, lặp, tốc độ, 13 lượt phát cho chuyển động, 30 lượt phát theo map và 20 âm riêng. Môi trường thiếu tệp thực thi Chromium nên chưa kiểm tra giao diện trên trình duyệt thực.
- Hai ZIP qua kiểm tra CRC. Chưa có rig R15, kiểm thử va chạm trong game hoặc playtest Studio. [Bàn giao](../../handoffs/2026-12-28-motion-02.md).

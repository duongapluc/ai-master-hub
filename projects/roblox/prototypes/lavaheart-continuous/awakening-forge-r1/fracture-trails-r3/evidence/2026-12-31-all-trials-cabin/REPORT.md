# Fracture Trails R3 · Qua cả ba thử thách Lavaheart

**PASS** ngày 2026-12-31, giờ Việt Nam. Một phiên Roblox Studio Server & Clients cục bộ với đúng **2 client** từ cổng Obsidian tới sau cổng cuối. Player1 là Phase và Player2 là Anchor.

Bản kiểm tra `Lavaheart-The-Awakening-Fracture-Trails-R3.rbxlx`, SHA-256 trước và sau `ca42e19b20877ec9216d2e10ef1a47b8be6018f9a8f2b0c9b5169fbef33751b1`.

| Ca kiểm | Kết quả và quan sát |
| --- | --- |
| Molten Bridge | **PASS.** Phase báo nguy hiểm ở cầu 1, Anchor chọn và nâng cầu. Cầu 2 đổi vai báo, Phase chọn và Anchor khóa. Cả hai đi qua mặt cầu ở mỗi chặng và cùng tới CP1 trong lượt 1. Server mở cổng CP1 và tự chuyển cả hai sang Cooling Sanctum. `LavaheartServer.Enabled` được xác nhận `true` lúc đầu, sau CP1 và ở cuối phiên. |
| Cooling Sanctum | **PASS.** Phase quét bia, gửi ping rồi giữ cần nước. Anchor nhận ping và mở đúng van C của lượt này. Cả hai đi qua cầu basalt. Phase đứng một mình thì CP2 vẫn đóng. Khi Anchor vào đúng bệ, server xác nhận CP2 và mở The Awakening. |
| The Awakening | **PASS.** Hai vai vận hành cầu A/B, gồm van xả B đúng pha mở và khóa B từ đầu bên kia. Phase qua đủ bốn hốc khi đá lăn 3 giây đang hoạt động rồi qua cầu cao. Anchor hoàn thành cả bảy cú nhảy trên lối tắt. |
| Gọi cabin trống ở bến trên | **PASS.** Phase dùng prompt bến trên. `Lower → ToUpper → Upper` mất **4,41 giây**. Không có người trên cabin trong 121 mẫu server. Cả hai client thấy cabin ở bến trên. |
| Gọi cabin trống ở bến dưới | **PASS.** Anchor dùng prompt bến dưới. `Upper → ToLower → Lower` mất **4,39 giây**. Không có người trên cabin trong 110 mẫu server. Cả hai client thấy cabin ở bến dưới. |
| Cổng cuối | **PASS.** Cổng giữ đóng khi chỉ Phase đứng bệ. Server mở khi cả hai về đúng bệ. Hai client đều tới phía sau cổng, tọa độ dọc tuyến khoảng 262 studs, còn 100 máu. |

## Phương pháp và kết thúc phiên

Hai client gửi thao tác giải đố qua giao thức có sẵn và dùng prompt ở đúng vị trí. Đi bộ và nhảy dùng điều khiển Humanoid ở các mốc thật trên map. Không dịch chuyển avatar, ép mở checkpoint hoặc cổng. Lần gọi tự động của ca lối tắt chưa khởi chạy, nên gọi lại lệnh khi Anchor vẫn ở bệ đầu trong cùng phiên. Kết quả kiểm khả năng hoàn thành và hồi quy logic. Độ khó với người chơi mới ngoài phạm vi ca này. Cabin được kiểm bằng hai lượt gọi trống.

Đã End Session, xác nhận R3 về Edit rồi đóng cửa sổ R3. Kiểm tra cuối không còn phiên kết nối hay tiến trình Roblox Studio. Không sửa tệp place, không Publish và không dùng tác tử con.

- [Quan sát hai client và log server](observations.json)
- [Ảnh hai vai sau cổng cuối](Studio-R3-All-Trials-Final-Gate.jpg)

# The Awakening · Fracture Trails R3 · CP2 đến cổng cuối

2026-12-31, giờ Việt Nam. **PASS** lượt chạy lại với đúng 2 client trong một phiên Roblox Studio Server & Clients. Player1 là Phase, Player2 là Anchor.

Bản kiểm tra `Lavaheart-The-Awakening-Fracture-Trails-R3.rbxlx`, SHA-256 `ca42e19b20877ec9216d2e10ef1a47b8be6018f9a8f2b0c9b5169fbef33751b1`. Bản place chạy cục bộ. Tệp trong thư mục này ghi kết quả kiểm thử.

## Phạm vi và cách chạy

- Dùng điểm vào Cooling của server để chuẩn bị ca CP2. Đặt avatar gần các điểm tương tác trước CP2. Hai client dùng prompt quét bia, ping, giữ nước và xoay van để mở cầu. Server tự xác nhận CP2 khi cả hai cùng đứng đúng bệ trong lượt 1. Chỉ Phase đứng thì cổng vẫn đóng.
- Sau lần thử dốc đầu thất bại, đưa cả hai avatar về điểm bắt đầu CP2 và tạm ngừng script Molten Bridge trong DataModel Play để loại ảnh hưởng của bước chuẩn bị CP1. Trong lượt được ghi PASS, điều khiển hai avatar qua các waypoint bằng Humanoid và lệnh nhảy. Từ CP2 đến qua cổng cuối không dịch chuyển trực tiếp, ép cổng, tắt đá lăn hay tắt sóng lava.
- Lượt này kiểm đường đi với hai avatar kết nối. Kỹ thuật điều khiển theo waypoint chưa đo độ khó với người chơi mới. CP1 và tuyến cabin ngoài phạm vi lượt kiểm.

## Kết quả

| Ca | Kết quả | Bằng chứng |
| --- | --- | --- |
| CP2 mở đúng điều kiện | PASS | Một vai đứng bệ, cổng đóng. Hai vai sống và cùng lượt 1, CP2 xác nhận và mở The Awakening. |
| Đá lăn hoạt động | PASS | Chu kỳ 3 giây. Lượt đầu có log server `[Forge] Boulder hit Phase`. Phase bị hạ ở lối nhập dốc. Lượt lại chờ tại mốc phía ngoài trước khi nhập dốc. |
| Bốn hốc né | PASS | Trong lượt lại, Phase đứng trong từng hốc khi đá ngang qua tại t+10,38 / 12,91 / 15,45 / 18,03 giây. Cả bốn lần còn 100 máu. |
| Tuyến chính | PASS | Phase qua cầu cao và đến bệ hội quân tại t+25,02 giây. |
| Lối nhảy tắt | PASS | Anchor qua hốc 1 và 2, đáp trên sáu mỏm và nhảy vào bệ hội quân. Đủ 7 lần đáp, đến bệ tại t+41,32 giây. |
| Cổng cuối | PASS | Phase đứng một mình, cổng vẫn đóng tại t+43,84 giây. Anchor vào đúng bệ, server mở cổng tại t+46,87 giây. Cả hai ở phía sau cổng tại t+48,86 giây và còn 100 máu. |

Ảnh từ client Phase cho thấy CP2 đã xác nhận, cổng cuối đã mở và cả hai avatar đã đi qua. Xem [ảnh](Studio-R3-CP2-Final-Gate.jpg) và [log JSON](r3-cp2-to-exit.json).

Trước khi chạy đã đóng 5 cửa sổ bản thử cũ. Sau End Session, đã kiểm tra chỉ còn một tiến trình Studio với R3 ở Edit, không còn server hoặc client test. Không sửa tệp place, không Publish, không dùng tác tử con.

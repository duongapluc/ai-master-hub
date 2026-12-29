# Cooling Sanctum · Thác lava và mặt hồ basalt

Bản chỉnh thác và hồ của khoang làm nguội, tiếp nối [bản phòng Anchor và hành lang Phase](https://github.com/duongapluc/ai-master-hub/commit/f6225c51d307f68b549f1d1a23af3dcc82c5cc3e).

![Hai thác lava tại khoang làm nguội](Cooling-Lava-Spillways.png)

- [Tệp Blender](Lavaheart-Cooling-Sanctum-Lava-Flow.blend)
- [Cận mặt hồ](Cooling-Hot-Fissures.png) · [Mép đỡ bằng đá](Cooling-Rock-Ledge.png)
- [Mã dựng](build_lava_spillways.py) · [Mã kiểm tra](verify_lava_spillways.py) · [Kết quả](verification.json) · [SHA-256](SHA256SUMS)

## Tạo hình

Mỗi miệng chảy có trụ và gờ đá basalt. Dòng bò theo mặt gờ đến mép, rơi gần thẳng rồi chạm hồ. Những mạch nóng vàng cam đi giữa vỏ sẫm. Màu sáng tập trung ở chân thác và vùng vừa lộ dung nham. Các mảng vỏ bám theo độ cao của mặt hồ khi hệ làm nguội hoạt động.

Ảnh do chủ dự án cung cấp được dùng để so màu và quan sát cách tạo hình, không đưa trực tiếp vào vật liệu. Vật liệu lava, đá và màu phát sáng được dựng trong Blender. Hình học và tốc độ là lựa chọn tạo hình dựa trên dòng chảy có gờ đỡ.

## Xem cảnh và kiểm chứng

Mở với Blender 5.3.1. Tệp mở ở khung 204 và camera 21. Nhấn F12 để xem toàn cảnh hoặc chọn Z → Rendered rồi nhấn Space để xem chuyển động. Camera 22, khung 208 nhìn cận mặt hồ. Camera 23, khung 205 nhìn điểm lava tràn khỏi gờ.

- Đã kiểm 60 điểm lava bám gờ, hai dòng rơi giao mặt hồ ở ba khung trước và sau khi làm nguội, 48 mảng vỏ theo mực hồ và 20 tia khoảng trống trên đường cầu. Đối chiếu hoạt ảnh van, nước, cầu và CP2 với bản trước. Đã kiểm ba ảnh render từ Blender 5.3.1.
- Phiên này kiểm trong Blender. Hiệu năng và tích hợp Roblox ở giai đoạn sau.

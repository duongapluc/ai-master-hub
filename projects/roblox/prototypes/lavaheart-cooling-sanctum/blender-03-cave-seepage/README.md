# Cooling Sanctum · Nước rỉ từ vòm hang

Bản Blender nâng chi tiết phần mái của khoang làm nguội và thêm chuyển động của nước từ trần tới mặt bể. Dòng lava và hồ nước có màu khác nhau để dễ đọc trong cùng cảnh.

![Vòm hang và đường tới CP2](Cooling-Water-and-Lava.png)

- [Tệp Blender](Lavaheart-Cooling-Sanctum-Water.blend)
- [Giọt và vòng gợn](Cooling-Water-Ripples.png) · [Cận cảnh vòm đá](Cooling-Wet-Roof.png)
- [Mã dựng](build_cave_seepage.py) · [Mã kiểm tra](verify_cave_seepage.py) · [Bằng chứng](verification.json) · [SHA-256](SHA256SUMS)

## Xem chuyển động

Mở tệp bằng Blender 5.3.1 ở khung mặc định 204. Nhấn Space để phát. Camera 15 cho toàn cảnh, 16 nhìn bể và 17 nhìn lên trần. Khung 209 dùng cho ảnh bể, 211 cho ảnh vòm. Dùng F12 với góc và khung tương ứng để thấy vật liệu, ánh sáng và hơi nóng như ảnh.

Vòm đá có địa tầng gãy và các mạch khoáng ướt. Ba điểm có màng nước nhỏ và giọt rơi xuống bể đá bên lối đi. Lúc giọt chạm bể, vòng gợn lan ra và tia nước bắn lên. Đốm phản sáng chuyển dọc hai đường ống hồi nước đang có. Hiệu ứng hơi nóng được đặt hiển thị dạng dây trong viewport để tránh các khối đặc của chế độ Solid che ảnh.

## Kiểm chứng

- Đối chiếu 750 phép kiểm trên đối tượng gốc qua 6 khung, kiểm 12 thời điểm giọt chạm bể và 12 tia kiểm khoảng trống dọc đường đi. Đã xem ba góc render và kiểm tệp mở ở khung 204.
- Bản trên Master Hub dựng từ [mốc đồ họa chính thức trước](https://github.com/duongapluc/ai-master-hub/commit/4b7837931e225fb5896310f96b3503206843bfcb). Người dùng đang làm việc trên bản sao riêng lấy từ phiên Blender mở lúc bắt đầu.
- Đây là hoạt ảnh và hình ảnh Blender. Phần chuyển sang Roblox vẫn ở giai đoạn duyệt.

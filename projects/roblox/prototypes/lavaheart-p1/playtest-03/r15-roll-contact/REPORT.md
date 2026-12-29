# Lavaheart P1 · Tiếp đất khi lăn trên Phase và Anchor R15

**PASS phép đo tiếp đất trên sàn phẳng.** Dùng Motion 03 đã duyệt, 144 khung gốc ở 60 Hz cho mỗi hướng. Có 1.152 khung nguồn và 2.304 phép đo trực tiếp sau khi Studio cập nhật khớp trên hai client. [CSV Studio](studio-roll-frames.csv) · [Log lọc](playtest.log).

## Điều chỉnh

- Bản đối chứng R15 Lite xuyên tối đa 0,636 stud hoặc hở tới 0,301 stud khi áp chuyển động cũ trên rig R15 mẫu. Trên 1.152 mẫu đối chứng trong Studio Edit, có 184 khung xuyên quá 0,045 stud và 903 khung hở quá 0,070 stud. Sau khi đổi tỉ lệ chi và hình dáng giáp, độ cao tính cho rig cũ bị lệch so với sàn.
- Lấy tư thế từ GLB Motion 03 đủ 60 Hz. Tính lại độ cao theo hình khối của trang phục và raycast xuống sàn Lavaheart. Điều chỉnh khoảng cách từ đầu đến sàn và hòa tư thế đầu và cuối vào dáng hiện tại.
- Giữ gốc nhân vật tại chỗ khi xem thử. Trong lúc lăn, neo lớp ngoại hình vào gốc để tránh khớp thân thay đổi giữa hai lần cập nhật. Khi kết thúc, nối ngoại hình lại với từng chi R15. Lượt trung gian phát hiện Phase lăn trước hở 0,077 stud ở khung 54 tính từ 0 trên C1. Bản cuối đã đo lại đủ bốn hướng trên cả hai client.

## Kết quả Studio

| Hướng | Phase · khoảng hở | Anchor · khoảng hở |
| --- | ---: | ---: |
| Trước | 0,009–0,023 stud | 0,009–0,023 stud |
| Sau | 0,009–0,024 stud | 0,009–0,024 stud |
| Trái | 0,009–0,021 stud | 0,009–0,024 stud |
| Phải | 0,009–0,020 stud | 0,009–0,024 stud |

Vai, lưng, hông và chân đều có khung trong 0,065 stud tính từ sàn trên mỗi hướng và mỗi rig. Lăn trước, trái và phải chuyển từ chân qua vùng tay, vai, lưng và hông rồi trở về chân. Lăn sau đặt hông sát sàn trước khi lưng chịu tải, sau đó chuyển qua vai, tay rồi về chân. Đầu cách sàn ít nhất 0,049 stud. Chỉ số dịch chuyển gốc được log là 0,000 stud. Khoảng hở được đo trên hình học trang phục. Ca chạy thực tế diễn ra trên sàn phẳng. Chưa có duyệt riêng của chủ dự án về độ tự nhiên thị giác.

Server ghi `COMPLETE | scripted checks only`. Cả hai client chạy đủ 11 đoạn xem thử. Đi, nhảy, rơi và reset, ping, Relay, CP1 và hai phiếu chơi lại hoàn tất theo kịch bản. Đã End Session và xác nhận trở lại Edit. Âm thực tế vẫn thiếu ID. Reconnect đúng UserId giữ BLOCKED.

[Lavaheart-P1-R15-Roll-Contact-Final.rbxlx](Lavaheart-P1-R15-Roll-Contact-Final.rbxlx) có SHA-256 `a4725fbcd3cbbb18d60d4f167e9c643774b34121bba35cb228f3462aba30be0b`. Đã dựng lại trùng từng byte. Đối chiếu với bản R15 Lite xác nhận phần thay đổi chỉ gồm trình diễn hoạt ảnh, dữ liệu chuyển động và chẩn đoán.

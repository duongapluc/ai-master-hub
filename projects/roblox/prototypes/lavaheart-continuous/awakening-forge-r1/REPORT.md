# The Awakening · Forge R1

**PARTIALLY VERIFIED · Bản thử cục bộ với đúng hai client Studio.** Cả hai vượt đường đá lăn. Đường tắt qua hai cầu tạm đã được kiểm tới lối nối cabin. Các ca bên dưới dùng bản Roblox liền mạch với ba thử thách. [Thiết kế](DESIGN.md) · [Bằng chứng đo](qa-observations.json).

## Kết quả trên bản cuối

| Ca | Kết quả | Quan sát |
|---|---|---|
| Mở CP2 | PASS trong lượt QA | Setup vào Cooling bằng handoff của bản liền mạch trong Play. Phase quét, ping, giữ cần nước. Anchor chọn van NORMAL đúng ký hiệu. Hai người đặt chân lên bệ CP2 và collider cổng mở. |
| Đường vòng, bốn hốc né | PASS | Hai client xuất phát ở lối vào dốc, đi trên collider qua từng hốc 1–4 và tới mặt sàn West reunion, cả hai còn 100 máu. Dùng đồng hồ để đặt nhịp di chuyển tự động khi kiểm. |
| Trúng đá và hồi sinh | PASS trên lượt trước của Forge R1 | Phase trúng đá, rơi về CP2 ở z = 94. Anchor vẫn ở lối vào tại z = 166. Bản cuối thử lại đường lên sau khi thêm dốc nối thấp. |
| Giữ A, gài A | PASS | Anchor giữ bệ. Phase qua SpanA và gài chốt. Anchor rời bệ và qua cầu A sang đối trọng B. |
| B sai nhịp và đúng nhịp | PASS | Xả lúc áp cao bị từ chối. Lượt hợp lệ ở giây 1,85 của chu kỳ xả mở cầu. Phase tới bàn đạp bến bên kia còn đủ máu. Server ghi đã khóa B, sau đó Anchor qua SpanB và tới lối nối cabin. |
| B hết hạn | PASS trên lượt trước của Forge R1 | B mở, đóng khi hết cửa sổ rồi mở lại đúng pha. Lượt sau đổi chốt bằng tay ở bến bên kia thành chốt bằng bàn đạp. |
| Tóc, trang bị sau lưng, chạy và nhảy | PASS kiểm hoạt động | Cả hai vai xuất hiện với tóc MeshPart và trang bị riêng. Giữ W và Space lần lượt trên hai client, đạt tốc độ 16 stud/giây, nhảy cao khoảng 7,24–7,26 stud rồi ghi nhận Landed. [Ảnh từ Studio](Studio-Phase-Anchor-Rear.jpg). |
| Cân bằng cảm nhận, chơi cảm ứng và cabin–cổng cuối trên bản sửa | CHỜ KIỂM | Chưa có lượt đo người chơi mới, so sánh thời gian hai tuyến hoặc xem động tác từng khung hình. |

## Nhịp đường vòng

Tổng thời gian ở 16 đoạn di chuyển quan sát được là 8,22 giây cho Phase và 7,52 giây cho Anchor, chưa gồm các lần chờ đá qua. Cả hai chạm đủ bốn hốc và tới bệ hợp lưu, nên giữ nhịp 3 giây trong bản này. Khoảng cách giữa tâm hốc là 11 stud. Thời gian vượt có người chơi mới và mức dễ đọc tín hiệu vẫn cần kiểm trước khi chốt độ khó.

## Mẫu hiệu năng

Camera cố định cùng góc nhìn từ bệ đầu The Awakening. Thu khoảng 10 giây `PreRender` trên mỗi client với hai người đang ở bệ. P95 tính theo thứ hạng gần nhất và ms.

| Vai | Khung | FPS | P95 (ms) |
|---|---:|---:|---:|
| Anchor | 388 | 38,75 | 56,21 |
| Phase | 387 | 38,63 | 58,70 |

Kết thúc Server & Clients, xác nhận cả các place đều ở Edit. Roblox Studio tự đổi chế độ chiếu sáng khi mở RBXLX. Một cửa sổ Forge cũ còn thay đổi trong Edit, và lần đóng bỏ thay đổi bị bộ duyệt tự động chặn để tránh mất dữ liệu. Đã bảo toàn cửa sổ đó. Không Publish.

## Tệp xem

- [Roblox Studio](Lavaheart-The-Awakening-Forge-R1.rbxlx) · [Blender](Lavaheart-The-Awakening-Forge-R1.blend)
- [Tổng quan hang](Awakening-Forge-Overview.png) · [Dốc đá lăn](Awakening-Forge-Boulder.png) · [Buồng xả áp](Awakening-Forge-Shortcut.png) · [Đá chạm hồ lava](Awakening-Forge-Impact.png)
- [Thiết kế và nguồn tham khảo](DESIGN.md) · [Kiểm cấu trúc](verify_forge.py)

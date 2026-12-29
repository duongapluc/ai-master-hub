# Kết quả Studio · Lavaheart P1 · Motion 03 R15

**PASS theo kịch bản trên hai client Studio.** Chạy ngày 2026-12-29 trên Studio `0.751.0.7511605`. Mỗi lượt có đúng một server và hai client. Đã End Session và xác nhận bản nhẹ trở về Edit.

| Kiểm tra | Kết quả quan sát |
| --- | --- |
| Hai rig | Cả hai client xác nhận Phase 15 phần với 285 khối và Anchor 15 phần với 270 khối. Mỗi phần gắn đúng vào phần thân R15. Hình khối trang trí không va chạm, không nhận chạm và không tham gia truy vấn. |
| Đi | C1 Phase tiến 4,40 stud. C2 Anchor tiến 4,14 stud. Góc chân thay đổi khi đi và độ lệch vị trí phần trang phục so với khớp nối là 0,000 stud tại mẫu kiểm. |
| Nhảy | Cả hai client có nhảy thật, phần đầu trang phục đi lên cùng avatar, sau đó tiếp đất. Kịch bản ghi đúng một yêu cầu Lift, Effort và Land trên mỗi client. |
| Lăn | Lăn trước, sau, trái và phải đều chạy trên cả hai client. Cả 11 đoạn xem thử đạt tiêu chí chuyển động và sự kiện của kịch bản. Lăn là hiệu ứng xem thử tại chỗ, không thêm hành động né hoặc dịch chuyển. |
| Relay | Hiệu ứng nóng từ môi trường tự kích hoạt. C1 đo Phase 0,682 giây và Anchor 0,683 giây. C2 đo cả hai 0,669 giây. WalkSpeed 16 và máu 100 ở cả hai client. |
| Luồng P1 | Hai nhịp cầu, kiểm tra sai vị trí và sai làn, ping, rơi và reset, Relay, CP1 và hai phiếu chơi lại hoàn tất. |

## Điều đã điều chỉnh

Lượt đầu dùng lưới động từ GLB. Cả hai client báo `R15 editable mesh budget`. Lượt dừng trước khi gắn xong rig. Bản đã đạt dùng khối Roblox khớp theo từng cụm hình học và màu của hai GLB 03. Khi đổi vai, bộ đồ theo người và ký hiệu vai cập nhật. Trang bị nằm sẵn trong hình học vẫn theo bộ đồ.

Bài thử xác nhận động tác và sự đồng bộ. Chưa đánh giá độ tự nhiên khi vai hoặc lưng chạm đất trong từng khung lăn, độ trung thực của từng đường cong so với GLB hoặc âm nghe thực tế. Bản thử có 0/16 ID âm. Reconnect đúng UserId giữ trạng thái BLOCKED.

## Số đo tại bờ

Ba mẫu ít nhất 5 giây mỗi nhóm, viewport 962 × 646. FPS có trọng số theo tổng số khung và thời lượng. P95 là giá trị cao nhất trong ba cửa sổ. Tiêu điểm ban đầu và mức đồ họa chưa ghi nhận.

| Client | Chế độ | FPS có trọng số | P95 cao nhất |
| --- | --- | ---: | ---: |
| C1 | MODEL | 45.86 | 48.9 ms |
| C1 | AVATAR | 40.68 | 57.8 ms |
| C2 | MODEL | 28.77 | 55.1 ms |
| C2 | AVATAR | 26.50 | 63.3 ms |

## Bản bàn giao

`Lavaheart-P1-R15-Motion03-Lite.rbxlx` · SHA-256 `12ca5b55c6f9daab9681a06510438679c774ae61c32e4551eaaf76d64d920249`.

Đối chiếu byte giữ nguyên bản đồ, script máy chủ và luật P1 bên ngoài ngoại hình, dữ liệu và chẩn đoán. Không Save, Publish, tích hợp Rojo hoặc sửa mã trong RobloxGame. Đã xác nhận server và hai cửa sổ client đóng sau End Session. Bản thử còn mở ở Edit.

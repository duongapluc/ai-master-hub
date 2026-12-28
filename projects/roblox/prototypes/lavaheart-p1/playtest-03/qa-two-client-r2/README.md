# Lavaheart P1 / 03 · QA R2

**2026-12-29 · Đã qua lượt kiểm lại trên Roblox Studio với hai client.** [Báo cáo](evidence/2026-12-29-000747-windows/REPORT.md) · [Số đo](evidence/2026-12-29-000747-windows/metrics.csv).

Mở [Lavaheart-P1-03-QA-R2.rbxlx](Lavaheart-P1-03-QA-R2.rbxlx) trong Studio trên Windows. Bản này độc lập, không cần cài plugin để chạy bằng F7. Không Publish và không ghi đè dự án đang phát triển.

1. Chọn **Server & Clients** với đúng **2 Clients**, nhấn **F7** một lần. Chỉ mở một phiên. Không bấm các nút trong game trong lúc chạy tự động.
2. Kiểm tra nhãn **P1 / 03 R2**. Giữ hai cửa sổ ở cùng kích thước, tránh thu nhỏ khi đo. Mỗi client đo ba khoảng 5 giây cho mỗi chế độ MODEL và AVATAR.
3. Sao chép kết quả trên client hoặc các dòng `[P1QA]` trong Output. Nếu có `STOP` và `INCOMPLETE`, giữ dòng lỗi đầu tiên. Các bước sau lỗi chưa được kiểm tra. Chọn **End Session** rồi kiểm tra đã trở về Edit.

## Sửa model transition và QA 05

- Bắt đầu đo khi cả hai client đã xác nhận chế độ sẵn sàng. Khi hết hạn chuyển MODEL, log ghi số avatar và từng model còn thiếu.
- Gửi cùng lệnh trong hai vị trí để nhận lý do từ chối riêng. Một ca kiểm vùng chọn. Ca còn lại kiểm làn sai. Hai client phải giữ nguyên epoch, serial, chặng và bước sau từng ca.

## Quy tắc đếm trong R2

Đếm số yêu cầu phát âm phát sinh riêng trong từng bước, trước khi tra ID tài sản. Lift là đạp chân, Effort là lấy sức, Land là tiếp đất.

| Bước | Client | Lift | Effort | Land |
| --- | --- | ---: | ---: | ---: |
| Rơi khi nâng cầu rồi trở về bờ | C1 | 0 | 0 | 1 |
| Nhảy bằng Humanoid | C1 và C2, tính riêng | 1 | 1 | 1 |
| Xem thử động tác nhảy số 5 | C1 và C2, tính riêng | 1 | 1 | 1 |

Cả hai client xác nhận giữ vai và sang lượt mới sau khi rơi. Chỉ C1 đi khỏi mép cầu. Sau khi lượt đổi, C1 chờ tối đa 1,6 giây để xác nhận nhân vật chạm sàn bên bờ xuất phát rồi theo dõi thêm 0,85 giây để phát hiện tiếng đáp lặp. Nếu chưa quan sát được mặt đất, bài thử dừng với lý do riêng. Các tín hiệu xuất hiện sau khoảng quan sát không nằm trong phép đo này.

Ví dụ `fall C1 | Land expected=1 actual=2` cho biết C1 yêu cầu phát tiếng đáp hai lần. `preview C2 | Effort expected=1 actual=0` cho biết C2 thiếu tiếng lấy sức trong đoạn xem thử. Máy chủ cũng dừng khi báo cáo bộ đếm bị thiếu hoặc sai. Các quy tắc này không tạo âm giả, không sửa luật chơi và không điều chỉnh vị trí nhân vật để làm bài kiểm tra đạt.

## Bằng chứng

- [Bản QA cũ](../qa-two-client/) và [bằng chứng trước khi sửa](../qa-two-client/evidence/2026-12-28-20869b5/) vẫn được giữ nguyên. Trong XML, chỉ hai script chẩn đoán phía client và máy chủ khác bản trước.
- [Kết quả](results.txt) chứa cả lượt kiểm tra cũ và mới với cùng bốn đầu vào lỗi. Bản cũ bỏ sót 4/4. R2 phát hiện 4/4. Toàn bộ 35 trường hợp mô phỏng đạt kỳ vọng, gồm 33 ca phải dừng và hai ca phải hoàn tất. Không dùng dữ liệu thời gian mô phỏng để báo FPS thực.
- Các kiểm tra bổ sung chạy trực tiếp trên mã giải ra từ bản R2, gồm Playtest, 144 kịch bản với 9.648 phép kiểm tra luật, hai mẫu có 11 đoạn mỗi mẫu, HUD và số liệu khung hình tổng hợp.
- 16 ID âm vẫn bằng 0. COMPLETE không xác nhận người chơi nghe được âm, chất lượng hoạt ảnh hay rig tùy chỉnh. Lượt kiểm lại có đủ 12 khoảng thực. Xem [SHA-256](SHA256SUMS) và [báo cáo Windows](evidence/2026-12-29-000747-windows/REPORT.md).

## Tái tạo

Dùng Python 3 và texlua. Từ thư mục này, thay `PATH_TO_P1` bằng đường dẫn tới thư mục Lavaheart-P1 giải nén từ gói 03 có src và tests. Chỉ chạy bước build trong bản sao làm việc vì nó ghi lại tệp R2.

```text
python build_qa.py
python verify_qa.py
python test_flow.py PATH_TO_P1 --four
python test_flow.py PATH_TO_P1
python test_embedded.py PATH_TO_P1 ../qa-two-client/Lavaheart-P1-03-QA.rbxlx
```

Để tái hiện lỗi cũ, chạy `python test_flow.py PATH_TO_P1 ../qa-two-client/Lavaheart-P1-03-QA.rbxlx --four`. Lệnh này dự kiến trả mã 1 và báo 0/4. Bộ mô phỏng dùng dịch vụ thay thế và đọc hai script chẩn đoán từ chính XML. Bài kiểm tra thừa người dùng một mục dữ liệu giả, không khởi chạy client thứ ba.

# Kết quả kiểm thử Cooling Sanctum · Roblox 01

Ngày 2026-12-30 theo giờ Việt Nam. Roblox Studio 0.751.0.7511605, một local server và đúng hai client trong lượt R3. Cả hai client tải đủ 7 lô mesh, 14.780 tam giác. Tất cả mesh art của cả hai client đều Anchored và tắt CanCollide, CanTouch, CanQuery. Studio được xác nhận ở chế độ Edit sau End Session. Place thử dùng tệp cục bộ.

## Kiểm thử gameplay và collider

| Ca kiểm | Kết quả |
| --- | --- |
| Quy tắc ba cấu hình van | PASS trong Luau Studio. Mỗi cấu hình có một van NORMAL khớp ký hiệu. Các điều kiện thiếu Phase ở cần nước, van sai và CP2 với người đã rời bệ có ca kiểm riêng. |
| Mặt sàn và lối grotto | PASS trong Edit. 137 tia tìm mặt sàn CP1/phòng vai và hai lối quay về Anchor có sàn, đủ khoảng trống tại các điểm đo. |
| Cầu lúc chưa phối hợp | PASS trong lượt hai client. Cả năm tấm cầu chưa chặn raycast và cửa CP2 vẫn chặn. |
| Rơi gần đồng thời trước CP2 | PASS. Cả đội quay về CP1 trong đúng một lần tăng lượt và giữ vai. |
| Gợi ý Phase | PASS. Chỉ Phase nhận sau quét bia. Anchor nhận sau thao tác ping. |
| Van sai và trạng thái cổng | PASS. Cả hai client thấy cổng chuyển đỏ, hơi xả sau cảnh báo rồi người chơi có thể sửa ngay tại chỗ. |
| Van đúng và qua cầu | PASS. Năm collider mở khi Phase giữ vị trí ở cần và Anchor chọn theo ping. Hai Humanoid thực sự đi qua cầu. |
| Checkpoint CP2 | PASS. Phase đứng rồi rời bệ; Anchor tới sau và cổng vẫn khóa. Hai người còn sống cùng đứng trên đúng bệ thì CP2 xác nhận và cửa bỏ collider. |
| Rơi sau CP2 | PASS. Phase hồi sinh tại CP2, trạng thái xác nhận được giữ. |

Ca gameplay dùng hai client và nhân vật thật trong Studio, với thao tác lặp lại điều khiển qua kịch bản QA. Hai client gọi cùng hàm xử lý mà ProximityPrompt dùng ở bản chơi. Phạm vi kết quả là logic server, phản hồi client và vật lý. Thao tác UI của từng prompt chưa qua lượt chơi tay. Các hook âm thanh là chỗ gắn asset.

## FPS

Mỗi cửa sổ lần lượt được đặt ở tiền cảnh, giữ cùng góc nhìn ở CP2 và khoảng đo khoảng 5 giây. Client còn lại vẫn kết nối. Độ phân giải viewport của cả hai là 962 × 646.

| Client | Khung đo | Giây | FPS trung bình | P95 thời gian khung |
| --- | ---: | ---: | ---: | ---: |
| Phase | 227 | 5,0009 | 45,39 | 48,94 ms |
| Anchor | 236 | 5,0318 | 46,90 | 46,32 ms |

Các mẫu tự động ở hành lang, vị trí xả hơi và CP2 có trong `metrics.csv`. Mẫu Corridor của Phase chỉ có một khung và viewport đổi trạng thái khi cửa sổ ở nền, nên không dùng để đánh giá hiệu năng. Số liệu áp dụng cho thử nghiệm Studio trên máy này.

## Các lần sửa và kiểm lại

- Bản art 32 lô, 87.190 tam giác chạm giới hạn EditableMesh trên hai client. Rút về 7 lô, 14.780 tam giác. Giữ đủ năm chi tiết của đợt art upgrade, giảm mật độ hình học nền.
- Lượt thử sau tải đủ art, nhưng một cửa sổ nền có viewport 1 × 1 và không giao khung. Tách thu FPS khỏi các ca gameplay, đo lại từng cửa sổ ở tiền cảnh và ghi số mẫu.
- Lượt R2 chưa kích hoạt được prompt Phase tự động. R3 dùng đường kiểm thử kết nối tới cùng bộ xử lý server. Cửa sổ chơi chỉ chứa chức năng QA khi mở tệp QA.
- `ps_technical_architect` rà soát điều kiện phối hợp; `ps_code_reviewer` rà soát hồi sinh và bằng chứng QA. Cả hai hoạt động chỉ đọc; phiên điều khiển Studio do luồng chính thực hiện. Vai trò được công cụ xác nhận khi gọi, model thực tế không được xác minh độc lập.

Bằng chứng đã lọc nằm trong [evidence.log](evidence.log), [metrics.csv](metrics.csv) và [static-checks.log](static-checks.log).

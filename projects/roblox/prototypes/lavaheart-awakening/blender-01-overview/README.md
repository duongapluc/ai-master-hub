# Lavaheart Cavern · The Awakening

Bản tổng quan Blender của thử thách 3, nối qua cửa sau CP2 từ bản [Cooling Sanctum](https://github.com/duongapluc/ai-master-hub/commit/47bab8a8214a559103553df4be26b73d318d9074). Tệp có đủ The Molten Crossing, Cooling Sanctum và The Awakening. [Thiết kế Lavaheart trên Master Hub](https://github.com/duongapluc/ai-master-hub/blob/47bab8a8214a559103553df4be26b73d318d9074/projects/roblox/PHASE_SHIFT_LAVAHEART_DESIGN_V1.md).

![Hai tuyến lên tầng cao trong The Awakening](Awakening-Route-Overview.png)

- [Cảnh Blender](Lavaheart-The-Awakening-Overview.blend)
- [Toàn tuyến Lavaheart](Lavaheart-Three-Trials.png) · [Góc từ CP2](Awakening-From-CP2.png)
- [Mã dựng](build_awakening_overview.py) · [Mã kiểm](verify_awakening_overview.py) · [Bằng chứng](verification.json) · [SHA-256](SHA256SUMS)

## Bố cục và cách chơi đề xuất

1. Cửa sau CP2 mở. Cả hai vào khoang núi lửa, nhìn thấy đèn báo đợt lava và lên **tầng nghỉ 1** để chọn đường.
2. **Đường vòng** bám vách, có nhiều chỗ dừng. Phase đọc lối ổn định và ping. Anchor giúp mở hoặc giữ cơ cấu khi cần, rồi tiếp tục di chuyển cùng đội.
3. **Đường tắt** dùng một thang nâng đủ chỗ cho hai người. Phase báo lúc lối lên an toàn. Anchor kích hoạt thang từ sàn chờ. Đề xuất thang chỉ khởi hành khi cả hai đã lên, với cách gọi về nếu một người lỡ nhịp.
4. Cả hai đường gặp tại **tầng nghỉ 2**. Gác đá cổ là hốc khám phá bên cạnh, có đường quay về tầng này.
5. Cả hai lên sân cuối và xác nhận trên hai bệ trước khi cổng thoát mở.

## Điều chỉnh cần kiểm khi chơi thử

- **Dùng các đợt dâng có cảnh báo.** Lava dâng liên tục từ lúc rời CP2 sẽ bóp thời gian quan sát và phạt đội chơi không mic. Thử cho đội đủ thời gian nhận ra chỗ đứng an toàn, quyết định đường rồi mới tăng áp lực. Khi vào bản Roblox, kết hợp biểu tượng, ánh sáng và âm thanh báo sớm.
- **Đừng để đường vòng thành đường luôn thắng.** Đường vòng nên dễ đọc, có bệ nghỉ, nhưng chậm hơn với đội phối hợp tốt. So thời gian từ tầng nghỉ 1 đến tầng nghỉ 2, tỷ lệ mắc kẹt và số lần một người phải đứng chờ ở cả hai hướng.
- **Ngăn tình huống bỏ lại bạn đồng hành.** Giữ vị trí đón trên thang đủ lâu để Anchor lên cùng Phase. Đề xuất cho cả đội thử lại từ điểm an toàn gần nhất trong thử thách, sau khi đã kiểm quy tắc hồi phục và thời điểm lava hạ.
- **Giữ lựa chọn có ý nghĩa.** Gác đá cổ chỉ là khám phá tùy chọn. Tín hiệu tại điểm hợp lưu cần cho người đến trước biết người kia đang ở đâu và lối nào còn phù hợp.

## Xem bản tổng quan

Mở bằng Blender 5.3.1. Tệp mở ở camera 30, khung 352, khi hai tuyến hiện rõ. Đặt khung 300 và nhấn Space để xem cửa CP2 mở, lava dâng, hai người lên thang và tới cổng cuối. Camera 31 nhìn từ CP2. Các khung chỉ minh họa trình tự, thời gian chơi và cơ chế nhập liệu còn cần thử thực tế.

- Kiểm 335 trạng thái của các phần đã có tại 5 khung, 9 tia qua cửa CP2 sau khi mở và 513 mẫu mặt đường trên hai hướng, gác đá và tuyến chung. Kiểm ba vị trí thang nâng so với mực lava, dấu báo từng đợt và thứ tự hai bệ xác nhận cổng trong hoạt ảnh.
- Quy tắc co-op, tín hiệu trong game, hồi sinh và cân bằng chưa có kết quả Roblox. Cảnh giữ ở mức khảo sát bố cục và nhịp di chuyển.

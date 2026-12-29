# Roll Contact · Phase và Anchor R15

Mở `Lavaheart-P1-R15-Roll-Contact-Final.rbxlx` trong Studio. Chọn **Server & Clients → 2 Clients → F7**. Bộ QA kiểm theo từng khung trước, rồi chạy lại các đoạn xem thử và các bước Lavaheart P1. Chọn **End Session** sau khi Output có `COMPLETE`.

- `contacts-all-frames.csv` chứa 1.152 khung chuyển từ GLB, ở 60 Hz. Số khung bắt đầu từ 0.
- `studio-roll-frames.csv` là dữ liệu từng khung thực đo trên hai client Studio. `gap_studs` là độ cao của điểm thấp nhất trên hình khối so với sàn. `near_support` đánh dấu các vùng trong vòng 0,065 stud tính từ sàn.
- Rig và gameplay được lấy nguyên từ bản Motion 03 Lite. Lăn vẫn là xem thử tại chỗ. Hai bản GLB gốc ở [Motion 03 đã duyệt](https://github.com/duongapluc/ai-master-hub/tree/ed599efca6507a9cfd4b695a8a40b8ed486aad8b/projects/roblox/reviews/2026-12-28-motion-03).

## Dựng lại

Đặt `Phase-Roll03.glb` và `Anchor-Roll03.glb` vào một thư mục. Chạy bằng Python ở thư mục này. Công cụ đóng gói xác minh băm và giữ nguyên mọi byte ngoài mã ngoại hình, dữ liệu chuyển động và chẩn đoán.

```powershell
python -B build_roll_frames.py 'C:\DuongDan\Lavaheart-P1-R15-Motion03-Lite.rbxlx' 'C:\DuongDan\Motion03' .
python -B package_roll.py 'C:\DuongDan\Lavaheart-P1-R15-Motion03-Lite.rbxlx' 'Lavaheart-P1-R15-Roll-Contact-Final.rbxlx'
```

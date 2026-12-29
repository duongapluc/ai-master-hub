# PHASE SHIFT · Lavaheart P1 · Motion 03 trên R15

Mở `Lavaheart-P1-R15-Motion03-Lite.rbxlx` trong Roblox Studio và chạy **Server & Clients → 2 Clients → F7**. Bản thử tự ghi kết quả `[P1QA]` trong Output. Chọn **End Session** để trở về Edit.

## Hai mẫu

- **Astral Scout · Phase** dùng hình học từ `Phase-Roll03.glb`, chia thành 15 phần thân với 285 khối trang trí.
- **Ember Nomad · Anchor** dùng hình học từ `Anchor-Roll03.glb`, chia thành 15 phần thân với 270 khối trang trí. Phần khăn đi theo UpperTorso.
- Mỗi phân đoạn gắn với phần thân có cùng tên trong Character R15. Đi và nhảy dùng chuyển động của avatar R15. Lăn xem thử dùng dữ liệu chuyển động 03 đã đưa vào P1. Phản ứng nóng ở Relay dùng một giọt mồ hôi và chuyển động nhẹ của trang phục.
- Hai bộ trang phục được giữ theo người trong lượt chơi lại. Ký hiệu tam giác và vòng tròn cập nhật theo vai hiện hành. Chi tiết trang bị có sẵn trong lưới đi theo bộ trang phục.

Đây là bản thử Studio độc lập. Hình khối được suy ra từ từng cụm hình học và màu vật liệu của GLB 03. Lượt dùng lưới động dừng do giới hạn EditableMesh trên hai client. Bản nhẹ giữ dáng và màu chủ đạo bằng các khối Roblox. Phần trang trí có khối lượng bằng 0, tắt va chạm, chạm và truy vấn. Hình học không cần ID asset. Không có công đoạn tải rig lên Roblox hoặc công bố trải nghiệm.

## Tạo lại tệp thử

Dùng Python 3.9 trở lên. Đặt hai GLB từ [Motion 03 đã duyệt](https://github.com/duongapluc/ai-master-hub/tree/ed599efca6507a9cfd4b695a8a40b8ed486aad8b/projects/roblox/reviews/2026-12-28-motion-03) trong cùng một thư mục. Dùng [bản R2 đã sửa](https://github.com/duongapluc/ai-master-hub/blob/ed599efca6507a9cfd4b695a8a40b8ed486aad8b/projects/roblox/prototypes/lavaheart-p1/playtest-03/qa-two-client-r2/Lavaheart-P1-03-QA-R2.rbxlx) làm tệp nguồn.

```powershell
python -B build_r15.py 'C:\DuongDan\Lavaheart-P1-03-QA-R2.rbxlx' 'C:\DuongDan\Motion03' 'Lavaheart-P1-R15-Motion03-Lite.rbxlx'
```

Bộ dựng xác minh băm nguồn và từ chối ghi đè đầu ra. Nó đối chiếu XML theo byte ngoài bốn script ngoại hình/QA và dữ liệu lưới. Server, luật game, cầu và checkpoint giữ nguyên.

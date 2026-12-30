# Lavaheart Cavern · Bộ thử hình ảnh núi lửa

Mở một place trong Roblox Studio, chọn **Server & Clients → 2 Clients → F7**. Server dựng hình học khi Play và gửi mesh hiển thị cho hai client. Kết thúc bằng **End Session**.

- [Molten Crossing](Lavaheart-Molten-Crossing-Volcanic-Art-V3.rbxlx) bắt đầu ở Obsidian Gate và kết thúc tại CP1. Mặt sông giữ hai dòng chảy từ Kīlauea, có vỏ basalt, sáu thác lava và ánh hắt dưới cầu. Màu bề mặt được nội suy theo đỉnh.
- [Cooling Sanctum và The Awakening](Lavaheart-Cooling-Awakening-Volcanic-Art-V3.rbxlx) bắt đầu ở CP1, qua CP2 đến cổng cuối. Cooling Sanctum thêm ba màn nước và các vũng từ cảnh Blender, với ánh lạnh ở tinh thể và ánh nóng ở hồ. The Awakening dùng mặt lava dạng mảng vỏ nứt. Lớp hình ảnh bám theo cao độ lava do server điều khiển.

Hai place giữ phiên chơi và checkpoint riêng ở CP1. Mặt lava Roblox dùng mesh và màu đỉnh. Shader, compositing và dòng chảy vật liệu theo thời gian của Blender nằm trong các tệp Blender. [Kết quả kiểm thử](REPORT.md).

## Nguồn dựng

- [Kīlauea · Molten Crossing](../lavaheart-p1/playtest-03/blender-kilauea/README.md)
- [Cooling Sanctum · Art Upgrade R2](../lavaheart-cooling-sanctum/blender-08-low-poly-upgrade/README.md)
- [The Awakening · Blender Overview](../lavaheart-awakening/blender-01-overview/README.md)

Từ thư mục này, có thể dựng lại hai place bằng `python -B build_places.py ..`. Lệnh dùng các batch Luau đã xuất và kiểm SHA-256 của hai place gốc. Để xuất lại batch, chạy Blender 5.3.1 ở chế độ nền với từng cảnh.

```powershell
blender -b $blendPath -Y --python-exit-code 1 --python .\export_volcanic_art.py -- $trial .
```

Giá trị `$trial` lần lượt là `molten`, `cooling`, `awakening`. [SHA-256 của hai place](SHA256SUMS).

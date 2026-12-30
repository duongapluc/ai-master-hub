# The Awakening · Docking R2

Mở [place Docking R2](Lavaheart-CP2-The-Awakening-Docking-R2.rbxlx), chọn **Server & Clients → 2 Clients → F7** rồi giải Cooling Sanctum tới CP2. Tại Tầng nghỉ 1, đi theo biển **THANG NÂNG HAI NGƯỜI** và vạch vàng tới cabin. Khi cả hai đã vào, đưa Anchor vào giữa cabin và giữ **E** ở prompt khởi hành. Có thể quay về bằng cabin hoặc đi tiếp theo [checklist The Awakening](../roblox-01/README.md#kiểm-vật-lý-bằng-tay). Kết thúc bằng **End Session**.

[Báo cáo kiểm thử](REPORT.md) · [Dữ liệu quan sát](observations.json) · [SHA-256](SHA256SUMS)

## Dựng lại từ Master Hub

Trong thư mục này, chạy bằng Python. Script dùng art và dữ liệu bố cục từ thư mục `roblox-01` liền kề.

```powershell
python -B .\build_awakening.py ..\..\lavaheart-cooling-sanctum\roblox-01\Cooling-Sanctum-P2-Studio.rbxlx
```

# RunPod 烘焙 image（已建置切換，2026-12-26）

三支自建工作流烘焙 image 已建置成功、GHCR 公開可拉、endpoint 已切換並實測：

| 工作流 | Image | 建置 | 大小 | 實測冷啟動 |
|---|---|---|---|---|
| Sulphur-3 T2V/I2V | ghcr.io/eve93593-create/sulphur3-comfyui:latest | run #8 約15分33秒 | 約58.96GB/44 layers | 首次等待428.6/執行700.4秒；快取後等待449.9/執行217.2秒 |
| Z-Image | ghcr.io/eve93593-create/zimage-comfyui:latest | run 51965419780 約12分鐘 | 約36.3GB/39 layers | 等待263.1/執行27.3秒 |
| 換臉 REF2VA | ghcr.io/eve93593-create/faceswap-comfyui:latest | run 51965472448 約16分鐘 | 約59GB/45 layers | 圖片換臉等待545.7/執行52.5秒 |

## 設計（已驗證版）
- 單階段 Dockerfile，每段模型 8 連線平行 Range 下載（download.py：斷線續傳、指數退避重試、大小驗證），每層 <6.1GB（GHCR 單層上限 10GB）。
- entrypoint.sh 啟動時把分段 cat 接回模型檔（冪等：已存在跳過），再 exec /start.sh。
- Workflow（.github/workflows/build-*.yml）：加強清碟（swap/hostedtoolcache/swift/powershell/jvm 等）、zstd level 1、關 provenance/sbom、timeout-minutes 350、df -h 前後對照。不用 GHA cache（10GB 上限裝不下）。
- 永遠不使用 Network Volume。Muse GitHub App 無 .github/workflows/ 寫入權限，workflow 變更須使用者手動 commit；各工作流資料夾檔案 Muse 可推，推送即觸發對應 run。
- sulphur3/Dockerfile 已與 repo 實建版（multiconn 單階段）對齊；多階段版保留為 Dockerfile.multistage-unused（峰值磁碟 base+90GB 以上，未使用，勿推送覆蓋）。

## 注意
- 首次拉 image 等待仍長（約4.4–9分鐘），烘焙主要省執行段下載；快取後執行段大幅縮短。
- 模型 URL 用 HF main 分支未 pin revision、無 checksum：上游改檔會使分段大小失效，建置失敗時先核對檔案大小再更新分段。
- 舊目錄 ../image/、../image-repo/、../image-push-staging/ 已於 2026-12-28 經使用者核准移入可復原垃圾桶（30 天內可還原）。
- 磁碟教訓：run #7 曾因 runner no space left 失敗（加強清碟後 run #8 成功）。若日後再爆磁碟，第一選項是 workflow 加 easimon/maximize-build-space@v10 合併 /mnt LVM（舊 image-repo workflow 有此片段；需使用者手動 commit workflow，LVM 合併有失敗/變慢風險）。
- 已知待改（下次實質變更批次推送、觸發重建時一併做，勿為小修單獨推）：entrypoint 改 tmp 接回+大小驗證+mv 原子取代（防截斷檔靜默上線）；download.py 加 Content-Range 驗證與可選 sha256；HF URL pin revision、ComfyUI/faceswap 節點 pin commit；workflow 加 SHA tag 與 concurrency。接回後刪分段省不了磁碟（lower layer whiteout），不要做。

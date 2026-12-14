# VCDEMO Studio — 數位影像處理實驗平台（Tauri 桌面版）

期末作業桌面軟體：以 Tauri v2 將 VCDEMO Studio 網頁程式封裝成
Windows / macOS / Linux 原生視窗程式。前端在 `src/index.html`（單檔），
Rust 殼在 `src-tauri/`。

## 功能

- 亮度（Bri）/ 對比（Con）0.00–3.00
- RGB 通道增益 0.00–2.00，含 Solo（S）/ Mute（M）
- YUV 色彩空間偏移（BT.601）Y/U/V -100～+100，含「僅保留 Y」
- 快速實驗預設、4 種檢視模式（並排 / 拉桿 / 殘差差異 / 分量平面）
- PSNR / MSE / MAE / Mean Y / Std Y、RGB/Y 直方圖、像素檢視器
- 4 張內建測試圖、載入自己的影像、匯出 PNG

## 先安裝工具（每台電腦只需一次）

### Windows

1. Node.js LTS：<https://nodejs.org>
2. Rust：<https://rustup.rs>（下載 rustup-init.exe 執行，選預設安裝）
3. Microsoft C++ Build Tools：安裝 Visual Studio Installer，勾選
   「使用 C++ 的桌面開發」工作負載
4. WebView2 Runtime：Windows 10/11 多半已內建，沒有再到微軟官網安裝

### macOS

1. Node.js LTS：<https://nodejs.org>
2. Xcode Command Line Tools：終端機執行 `xcode-select --install`
3. Rust：終端機執行
   `curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh`

## 執行與打包

在本資料夾開啟終端機（Windows 用 PowerShell）：

```bash
npm install          # 第一次才需要，安裝 Tauri CLI
python scripts/generate-icon.py   # 產生 app-icon.png（Windows 用 python，macOS/Linux 可用 python3）
npm run tauri icon app-icon.png   # 產生各平台圖示到 src-tauri/icons/
npm run tauri dev    # 開發模式：直接開啟桌面視窗測試
npm run tauri build  # 正式打包
```

打包成品位置：

| 系統 | 成品 | 路徑 |
| --- | --- | --- |
| Windows | `.msi` 安裝檔、NSIS `.exe` 安裝檔 | `src-tauri/target/release/bundle/msi/`、`.../bundle/nsis/` |
| macOS | `.app`、`.dmg` | `src-tauri/target/release/bundle/macos/`、`.../bundle/dmg/` |
| Linux | `.AppImage`、`.deb`、`.rpm` | `src-tauri/target/release/bundle/` |

注意：Tauri 原則上要在目標系統上打包（Windows 版在 Windows 上 build、
macOS 版在 macOS 上 build），不能直接在 Windows 上產出 `.dmg`。

## 沒有 Mac 也想要 macOS 版：GitHub Actions

本專案附 `.github/workflows/build-desktop.yml`：

1. 把整個資料夾推上 GitHub repo
2. 到 repo 的 **Actions** 分頁，選
   「Build VCDEMO Studio (Windows / macOS / Linux)」→ **Run workflow**
3. 跑完後在該次執行頁面下方 **Artifacts** 下載
   `vcdemo-studio-windows`、`vcdemo-studio-macos-apple-silicon`、
   `vcdemo-studio-macos-intel`，裡面就是安裝檔

## 常見問題

- **macOS 說「無法驗證開發者」**：本作業未做 Apple 簽章/公證。
  在 Finder 對 App 按右鍵 →「打開」，或執行
  `xattr -cr "/Applications/VCDEMO Studio.app"`。
- **Windows SmartScreen 警告**：未做程式碼簽章，點「其他資訊」→「仍要執行」。
- **改程式內容**：直接編輯 `src/index.html`，再重新 `npm run tauri build`。
- **換圖示**：準備 1024×1024 PNG，執行
  `npm run tauri icon path/to/icon.png`，會自動產生各平台圖示。

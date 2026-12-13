![Glimtop](docs/images/banner.png)

<p align="center"><a href="README.md">English</a> &nbsp; · &nbsp; <a href="README.zh-TW.md">繁體中文</a></p>

# Glimtop · 在終端機裡看懂 Linux 系統負載

同時查看 CPU、記憶體和 GPU 用量。負載突然升高又回落時，按 **t** 回到歷史紀錄中的整機 CPU 峰值，選取程序再按 **Enter**，就能對照程序與系統的趨勢。

**[↓ x86-64](dist/v0.9.1/glimtop-0.9.1-linux-x86_64.tar.gz)** &nbsp; · &nbsp; **[↓ ARM64](dist/v0.9.1/glimtop-0.9.1-linux-aarch64.tar.gz)** &nbsp; · &nbsp; [Ubuntu / Debian](#deb) &nbsp; · &nbsp; [SHA256](dist/v0.9.1/SHA256SUMS) &nbsp; · &nbsp; [版本說明](releases/v0.9.1.md)

![Glimtop 系統總覽，顯示 CPU、記憶體、GPU 和選取的程序](docs/images/overview-zh.png)

## 安裝

執行 `uname -m` 確認處理器架構。從下表選一個套件，進入 GitHub 檔案頁後按 **Download raw file** 下載。Linux 執行檔需要 glibc 2.31 以上與 libgcc_s。

| `uname -m` | 免安裝版 | Ubuntu / Debian |
| --- | --- | --- |
| x86_64 | [x86-64 · tar.gz](dist/v0.9.1/glimtop-0.9.1-linux-x86_64.tar.gz) | [amd64 · deb](dist/v0.9.1/glimtop_0.9.1_amd64.deb) |
| aarch64 | [ARM64 · tar.gz](dist/v0.9.1/glimtop-0.9.1-linux-aarch64.tar.gz) | [arm64 · deb](dist/v0.9.1/glimtop_0.9.1_arm64.deb) |

將 [SHA256SUMS](dist/v0.9.1/SHA256SUMS) 下載至相同目錄，執行 `sha256sum --ignore-missing -c SHA256SUMS`，確認你下載的檔名旁顯示 `OK`。

### 免安裝版

```sh
tar -xzf "glimtop-0.9.1-linux-$(uname -m).tar.gz"
./glimtop-0.9.1/gtop --lang zh -i 0.5
```

<a id="deb"></a>

### Ubuntu / Debian

```sh
sudo apt install "./glimtop_0.9.1_$(dpkg --print-architecture).deb"
glimtop --lang zh
```

移除套件可執行 `sudo apt remove glimtop`。免安裝版的 `gtop` 只放在解壓目錄內。

## GPU 監控

按 **6** 對照最多 60 秒的 GPU 負載、顯存和功耗，按 **g** 切換顯卡。溫度條以驅動回報的降頻溫度為上限。**≈** 表示耗電量包含估算值，**—** 表示缺少讀值。

![GPU 監控頁的三組歷史趨勢、溫度、功耗與程序清單](docs/images/gpu-zh.png)

畫面來自 WSL2 與 RTX 5070，帳號與程序編號已匿名化。整卡數據可能包含 Windows 工作負載。NVML 和 Linux DRM 可讀取的欄位依驅動而異。

## 鍵盤操作

| 按鍵 | 功能 |
| --- | --- |
| `0` · `1` · `2` | 總覽 · CPU 核心 · 硬體感測器 |
| `3` · `4` · `5` | 儲存 · 網路 · Docker |
| `6` · `7` | GPU 監控 · 硬體規格 |
| `/` · `Enter` | 搜尋名稱或 PID · 查看選取程序的趨勢 |
| `←` `→` · `Space` | 逐筆回看 · 暫停或返回即時 |
| `F2` · `l` | 設定主題、版面與更新間隔 · 切換語言 |
| `?` · `q` | 說明 · 離開 |

## 終端機相容性

最小尺寸為 60 × 16，建議 108 × 28 以上。遇到亂碼可加上 `--ascii --color mono`，SSH 配色異常可試 `--color 256`。不需要 GPU 與 Docker 時可加上 `--no-gpu --no-docker`。

Glimtop 使用 Rust 和 Ratatui 開發。這個專案提供 Linux 執行檔、文件與自動發布流程。套件內附第三方授權聲明。

![Glimtop](docs/images/banner.png)

<p align="center"><a href="README.md">English</a> &nbsp; · &nbsp; <a href="README.zh-TW.md">繁體中文</a></p>

# Glimtop · 在終端機裡看懂 Linux 系統負載

同時查看 CPU、記憶體和 GPU 用量。負載突然升高又回落時，按 **t** 回到歷史紀錄中的整機 CPU 峰值，選取程序再按 **Enter**，就能對照程序與系統的趨勢。

## 一行安裝 · Ubuntu / Debian

```sh
curl -fsSL https://dragon4514.github.io/glimtop/install.sh | bash
```

支援 amd64 和 arm64，需要 Bash、curl 和 glibc 2.31 以上。腳本會驗證公鑰、加入已簽章的 APT 來源並安裝 Glimtop。系統可能要求輸入 sudo 密碼。

安裝後輸入 `glimtop` 啟動。[檢視安裝腳本](https://github.com/dragon4514/glimtop/blob/gh-pages/install.sh) · [手動設定 APT](#apt)

**[↓ x86-64](dist/v0.9.1/glimtop-0.9.1-linux-x86_64.tar.gz)** &nbsp; · &nbsp; **[↓ ARM64](dist/v0.9.1/glimtop-0.9.1-linux-aarch64.tar.gz)** &nbsp; · &nbsp; [SHA256](dist/v0.9.1/SHA256SUMS) &nbsp; · &nbsp; [版本說明](releases/v0.9.1.md)

![Glimtop 系統總覽，顯示 CPU、記憶體、GPU 和選取的程序](docs/images/overview-zh.png)

<a id="apt"></a>

## 手動設定 APT

支援 amd64 與 arm64，需要 glibc 2.31 以上及 curl。第一次使用[已簽章的 APT 套件庫](https://dragon4514.github.io/glimtop/)時，執行下列指令。指令會先核對公鑰，再將它限定給這個來源使用。

```sh
(
  set -eu
  key=$(mktemp)
  trap 'rm -f "$key"' EXIT
  curl -fsSL https://dragon4514.github.io/glimtop/glimtop.gpg -o "$key"
  echo "deeb15d4efd399abb7fe0a9d4945e1e58f2a3e840de704ddaa6f7c586c8fb0fe  $key" | sha256sum -c -
  sudo install -d -m 0755 /etc/apt/keyrings
  sudo install -m 0644 "$key" /etc/apt/keyrings/glimtop.gpg
  echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/glimtop.gpg] https://dragon4514.github.io/glimtop/ stable main" | sudo tee /etc/apt/sources.list.d/glimtop.list
  sudo apt update
  sudo apt install glimtop
)
```

執行 `glimtop` 啟動。日後可用 `sudo apt update && sudo apt install --only-upgrade glimtop` 更新。

<details>
<summary>公鑰指紋與移除方式</summary>

[glimtop.gpg](https://dragon4514.github.io/glimtop/glimtop.gpg) · `1344BF667AEE68785EAFE9BB9900A5FCB9555B4F`

```sh
sudo apt remove glimtop
sudo rm -f /etc/apt/sources.list.d/glimtop.list /etc/apt/keyrings/glimtop.gpg
sudo apt update
```

</details>

## 手動下載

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

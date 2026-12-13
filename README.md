![Glimtop](docs/images/banner.png)

<p align="center"><a href="README.md">English</a> &nbsp; · &nbsp; <a href="README.zh-TW.md">繁體中文</a></p>

# Glimtop · A Linux system monitor for your terminal

Watch CPU, memory and GPU activity together. When a spike passes, press **t** to revisit the highest CPU sample in history, then **Enter** to inspect a process alongside the system charts.

## One-line install · Ubuntu / Debian

```sh
curl -fsSL https://dragon4514.github.io/glimtop/install.sh | bash
```

For amd64 and arm64 with Bash, curl and glibc 2.31+. The installer verifies the key, adds the signed APT repository and installs Glimtop. You may be prompted for your sudo password.

Launch with `glimtop --lang en`. [Review the installer](https://github.com/dragon4514/glimtop/blob/gh-pages/install.sh) · [Manual APT setup](#apt)

**[↓ x86-64](dist/v0.9.1/glimtop-0.9.1-linux-x86_64.tar.gz)** &nbsp; · &nbsp; **[↓ ARM64](dist/v0.9.1/glimtop-0.9.1-linux-aarch64.tar.gz)** &nbsp; · &nbsp; [SHA256](dist/v0.9.1/SHA256SUMS) &nbsp; · &nbsp; [Release notes](releases/v0.9.1.md)

![Glimtop overview showing CPU, RAM, GPU and the selected process](docs/images/overview-en.png)

<a id="apt"></a>

## Manual APT setup

Use the [signed APT repository](https://dragon4514.github.io/glimtop/) on amd64 or arm64 with glibc 2.31 or newer. Run this once with curl installed. It checks the public key before adding it and restricts that key to this source.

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

Launch with `glimtop --lang en`. To update later, run `sudo apt update && sudo apt install --only-upgrade glimtop`.

<details>
<summary>Key fingerprint and removal</summary>

[glimtop.gpg](https://dragon4514.github.io/glimtop/glimtop.gpg) · `1344BF667AEE68785EAFE9BB9900A5FCB9555B4F`

```sh
sudo apt remove glimtop
sudo rm -f /etc/apt/sources.list.d/glimtop.list /etc/apt/keyrings/glimtop.gpg
sudo apt update
```

</details>

## Manual downloads

Run `uname -m` to identify your CPU. Choose one package below and open its **Download raw file** button on GitHub. Linux binaries require glibc 2.31 or newer and libgcc_s.

| `uname -m` | Portable | Ubuntu / Debian |
| --- | --- | --- |
| x86_64 | [x86-64 · tar.gz](dist/v0.9.1/glimtop-0.9.1-linux-x86_64.tar.gz) | [amd64 · deb](dist/v0.9.1/glimtop_0.9.1_amd64.deb) |
| aarch64 | [ARM64 · tar.gz](dist/v0.9.1/glimtop-0.9.1-linux-aarch64.tar.gz) | [arm64 · deb](dist/v0.9.1/glimtop_0.9.1_arm64.deb) |

Download [SHA256SUMS](dist/v0.9.1/SHA256SUMS) into the same directory. Run `sha256sum --ignore-missing -c SHA256SUMS` and check that your package shows `OK`.

### Portable archive

```sh
tar -xzf "glimtop-0.9.1-linux-$(uname -m).tar.gz"
./glimtop-0.9.1/gtop --lang en -i 0.5
```

<a id="deb"></a>

### Ubuntu / Debian

```sh
sudo apt install "./glimtop_0.9.1_$(dpkg --print-architecture).deb"
glimtop --lang en
```

Remove the installed package with `sudo apt remove glimtop`. The portable archive keeps `gtop` inside its own folder.

## Read GPU activity

Press **6** to compare up to 60 seconds of GPU load, VRAM and power. Use **g** to cycle through cards. The temperature bar uses the driver’s slowdown threshold. **≈** marks estimated energy and **—** indicates a missing reading.

![GPU dashboard with three histories, temperature, power and processes](docs/images/gpu-en.png)

Captured in WSL2 with an RTX 5070. Usernames and process IDs are anonymized. Device totals may include Windows activity. NVML and Linux DRM metrics depend on the driver.

## Keyboard shortcuts

| Key | Action |
| --- | --- |
| `0` · `1` · `2` | Overview · CPU cores · Hardware sensors |
| `3` · `4` · `5` | Storage · Network · Docker |
| `6` · `7` | GPU · Hardware inventory |
| `/` · `Enter` | Filter by name or PID · Inspect selected process |
| `←` `→` · `Space` | Step through samples · Pause or resume live view |
| `F2` · `l` | Edit theme, layout and interval · Switch language |
| `?` · `q` | Help · Quit |

## Terminal compatibility

Use at least 60 × 16 cells, preferably 108 × 28. For missing glyphs try `--ascii --color mono`. For SSH try `--color 256`. Disable optional probes with `--no-gpu --no-docker`.

Glimtop is built with Rust and Ratatui. This repository distributes Linux binaries, documentation and release automation. Third-party notices are included in the packages.

![Glimtop](docs/images/banner.png)

<p align="center"><a href="README.md">English</a> &nbsp; · &nbsp; <a href="README.zh-TW.md">繁體中文</a></p>

# Glimtop · A Linux system monitor for your terminal

Watch CPU, memory and GPU activity together. When a spike passes, press **t** to revisit the highest CPU sample in history, then **Enter** to inspect a process alongside the system charts.

**[↓ x86-64](dist/v0.9.1/glimtop-0.9.1-linux-x86_64.tar.gz)** &nbsp; · &nbsp; **[↓ ARM64](dist/v0.9.1/glimtop-0.9.1-linux-aarch64.tar.gz)** &nbsp; · &nbsp; [Ubuntu / Debian](#deb) &nbsp; · &nbsp; [SHA256](dist/v0.9.1/SHA256SUMS) &nbsp; · &nbsp; [Release notes](releases/v0.9.1.md)

![Glimtop overview showing CPU, RAM, GPU and the selected process](docs/images/overview-en.png)

## Install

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

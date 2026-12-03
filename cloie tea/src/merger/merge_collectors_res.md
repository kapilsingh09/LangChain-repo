# Collected stories and resources

Generated: 2026-12-02T18:25:08.666155+00:00

## Ars Technica (1 items)

### 1. German company sets its sights on super heavy rocket after historic launch

- **source:** Ars Technica
- **source_id:** https://arstechnica.com/space/2026/12/germanys-isar-aerospace-unveils-plan-for-europes-first-super-heavy-rocket/
- **title:** German company sets its sights on super heavy rocket after historic launch
- **url:** https://arstechnica.com/space/2026/12/germanys-isar-aerospace-unveils-plan-for-europes-first-super-heavy-rocket/
- **score:** 500
- **topics:** ["Space", "Commercial space", "germany", "isar aerospace", "launch", "spectrum heavy", "spectrum rocket"]
- **published_at:** Tue, 01 Dec 2026 21:21:33 +0000
- **created_at:** Tue, 01 Dec 2026 21:21:33 +0000
- **collected_at:** 2026-12-02T18:25:06.513006+00:00
#### Description

```
European VC firms must break free of restraints for Isar's Spectrum Super Heavy to reach the launch pad.
```

#### Article Text

```
European VC firms must break free of restraints for Isar's Spectrum Super Heavy to reach the launch pad.
```


## GitHub repositories (5 items)

### 1. nvdriver

- **source:** github
- **source_id:** 1474889702
- **name:** QuixiAI/nvdriver
- **title:** nvdriver
- **description:** null
- **url:** https://github.com/QuixiAI/nvdriver
- **stars:** 5385
- **forks:** 702
- **language:** Rust
- **topics:** []
- **created_at:** 2026-11-27T20:42:34Z
- **updated_at:** 2026-12-02T18:24:29Z
- **pushed_at:** 2026-12-02T18:10:48Z
- **collected_at:** "2026-12-02 18:25:05.166398+00:00"
#### Readme

````
# nvdriver

<img width="2172" height="724" alt="image" src="https://github.com/user-attachments/assets/a8c2c70c-a365-4ad2-a738-7e89e749555e" />

I am taking applications for co-maintainer, if you have been contributing and wish to help maintain this project, please reach out.  eric@quixi.ai

**`nvdriver` (`nvidia_rs.ko`) is a clean-room, open-source `#![no_std]` Rust Linux kernel driver for NVIDIA GPUs** — built to be a drop-in replacement for NVIDIA's proprietary kernel driver while giving you back full control of the hardware you own. It works out of the box with unmodified NVIDIA userspace (`CUDA`, `PyTorch`, `cuDNN`, `NCCL`, `llama.cpp`, `nvidia-smi`, `NVENC`/`NVDEC`) and unmodified stock companion modules (`nvidia-uvm.ko`, `nvidia-modeset.ko`, `nvidia-drm.ko`), without reproducing the artificial software locks NVIDIA ships in its closed driver. That means PCIe & BAR1 P2P across consumer and datacenter GPUs, Resizable BAR1 enabled by default, GPUDirect RDMA, unlocked NVENC sessions, no vGPU/hypervisor/CSP allowlists, and native support for pre-GSP architectures (Maxwell, Pascal, Volta) alongside modern Turing–Blackwell–Rubin GSP-RM GPUs. On **Tesla V100 (GV100)** cards, `nvdriver` also unlocks HBM2 memory clocks to **1107 MHz (V100S factory spec, +26.2% memory bandwidth, `1,041.7 GB/s` per card / `8.33 TB/s` across 8× V100)** alongside dynamic P0 boost (`1290 MHz` all-bin stable default / `1425 MHz` golden-bin OC, `1380 MHz` XBAR, and a 1 Hz on-die thermal guard) and live hardware `nvidia-smi` telemetry — made possible by the pioneering hardware research of **[arikamidotnet](https://github.com/arikamidotnet)** and **[FBR-ROM/FBR-RAM-Downloader](https://github.com/FBR-ROM/FBR-RAM-Downloader)**.

---

## Why `nvdriver`?

- **Drop-In Compatibility:** Runs unmodified `libcuda.so`, `libnvidia-ml.so`, `nvidia-smi`, `libnvidia-encode.so`, `libnvcuvid.so`, PyTorch, cuDNN, NCCL, and `llama.cpp` — plus unmodified stock `nvidia-uvm.ko` and `nvidia-modeset.ko` / `nvidia-drm.ko` via exact `CONFIG_MODVERSIONS` bridges.
- **Unlocks Artificial Software Restrictions:** Removes NVIDIA's closed-driver product-tier and chipset gates — enabling **PCIe & Dynamic BAR1 P2P** (`RMDynBar1P2PEnable=1` + `RMDisableFeatureDisablement=1`, including optional PCIe P2P Atomics), **Resizable BAR1** by default, **Native Linux `dma-buf` + `P2PDMA` / GPUDirect RDMA**, unrestricted **NVENC** sessions/telemetry, **CMP Mining Card Full Compute Unlock** (`CMP 100-210`, `170HX`, `90HX`, `70HX`, `50HX`, `40HX`, `30HX`), **Ada Lovelace SM Speed-Select Tensor Unlock** (`unlock_ada_tensor=1`), **Unprivileged Hardware Profiling** (`unpriv_profiling=1` default for non-root `ncu`/`nsys`/CUPTI), **Zero-Reboot Dynamic ECC Toggle** (`disable_ecc=1`), and **vGPU / SR-IOV** without CPUID or GRID licensing timers.
- **+26.2% Tesla V100 Memory Bandwidth Out of the Box (`1,041.7 GB/s` / `8.33 TB/s` on 8× V100):** On the tested V100-SXM2-32GB system, nvdriver raised HBM2 clocks from the stock `877.5 MHz` cap to **`1107.0 MHz`** (`v100_hbm_ndiv=82`, V100S factory spec) with dynamic P0 boost (`1290 MHz` all-bin stable GPC / `1380 MHz` XBAR + 1 Hz thermal guard, `1425 MHz` configurable), live runtime-writable sysfs clocks (no module reload), per-partition lock verification, automatic rollback on error, and clean restore on unload — thanks to **[arikamidotnet](https://github.com/arikamidotnet)** and **[FBR-ROM/FBR-RAM-Downloader](https://github.com/FBR-ROM/FBR-RAM-Downloader)**.
- **Live Hardware Telemetry (`nvidia-smi` / NVML + Native Linux `/sys/class/hwmon`):** Exposes per-GPU Linux `hwmon` sensors (`temp1_input`, `power1_average`, `in0_input`, `gpc_clock_mhz`, `mem_clock_mhz`, `gpu_util_pct`, `mem_util_pct` for `lm-sensors`, `btop`, `nvtop`, and Prometheus `node_exporter`) alongside NVML/RMAPI telemetry (PROM BIT VBIOS version `88.00.80.00.01`, hardware `NV_PPWR_PMU_IDLE_COUNT` GPU & memory utilization counters `0x2080a097` / `0x20802087`, and PMGR I2C INA3221 power probe).
- **x86_64 & ARM64 / SBC PCIe Support (`ARCH=arm64`):** Builds for both `x86_64-unknown-none` and `aarch64-unknown-none` (`-C target-feature=-neon,-fp-armv8`) with explicit non-coherent DMA cache sync (`dma_sync_single_for_cpu`/`device`) for ARM64 PCIe boards (RK3588, Ampere Altra, Apple Silicon Linux).
- **Maxwell Through Blackwell & Rubin in One Driver:** Supports pre-GSP GPUs (Maxwell, Pascal, Volta) natively in Rust alongside Turing, Ampere, Hopper, Ada Lovelace, Blackwell (`620.70.06` GSP-RM default, `580` compat), and Rubin (`GR100`).
- **Built in `#![no_std]` Rust with Strict Kernel Hygiene:** Pure `#![no_std]` Rust core statically linked into a minimal Linux C shim, passing the full kernel ABI & hardening audit (zero GOT relocations, zero SIMD/x87, zero `memcpy`/`memset`/`memmove`/`strlen` runtime leaks, zero unwind sections, every stack frame `<= 1,024` bytes, plus `CONFIG_MITIGATION_RETHUNK`, `CONFIG_MITIGATION_SLS`, `CONFIG_X86_KERNEL_IBT`, and `CONFIG_CALL_PADDING` support across Linux 5.15–7.0+).
- **Verified on Real 8-GPU Hardware:** Battle-tested side-by-side against stock NVIDIA `580.178.04` on **8× physical Tesla V100-SXM2-32GB (256 GiB VRAM)** — passing 77/77 CUDA Parity Suite checks, 8-GPU PyTorch/NCCL `AllReduce` (`59.71 GB/s` BusBW, `max_err = 0.0`), 8-GPU `8.33 TB/s` HBM2 STREAM Triad, multi-GPU FP16/FP32 GEMM & `llama.cpp`, 25.781 Gbps NVLink 2.0, H.264/HEVC NVENC & NVDEC, S3/S4 suspend/resume, and automatic Xid 31 fault recovery with clean module unload.

---

## Performance vs. Proprietary NVIDIA `580.178.04` (Tesla V100-SXM2-32GB)

### Single-GPU & 2-GPU NVLink Head-to-Head (Identical VFIO VMs, `0000:b2/b3:00.0`)

| Benchmark | Proprietary `580.178.04` | **`nvdriver` (Default)** | Delta |
|---|---:|---:|---:|
| **PyTorch STREAM Triad** (768 MiB) | `821.85 GB/s` | **`1,041.72 GB/s`** | **+26.8% (>1 TB/s!)** |
| **HBM2 D2D Copy** (512 MiB) | `819.01 GB/s` | **`1,013.65 GB/s`** | **+23.8%** |
| **FP16 Tensor Core GEMM** (8192³) | `97.69 TFLOPS` | **`107.17 TFLOPS`** | **+9.7%** |
| **FP32 GEMM** (8192³) | `14.18 TFLOPS` | **`14.37 TFLOPS`** | **+1.3%** |
| **Memory-Bound LayerNorm + GELU** | `2.612 ms` | **`2.126 ms`** | **1.23× faster** |
| **`llama.cpp` Prompt Eval (`pp512`)** | `31,067 tok/s` | **`34,884 tok/s`** | **+12.3%** |
| **Transformer Layer Fwd + Bwd** | `13.245 ms` | **`12.885 ms`** | **+2.7% faster** |
| **CUDA Graph 50-op Replay** | `76.17 µs` | **`80.20 µs`** | **95.0% parity** |
| **PCIe Pinned H2D / D2H** (256 MiB) | `12.39 / 13.16 GB/s` | **`12.40 / 13.16 GB/s`** | **100% parity** |
| **2-GPU NVLink 2.0 `NV2` Bidir / Unidir** | `94.0 / 48.1 GB/s` | **`96.98 / 48.49 GB/s`** | **+3.2% (25.781 Gbps)** |

### Bare-Metal 8× Tesla V100-SXM2-32GB (`geodd03`, 256 GiB VRAM)

| Workload | Measured on `nvidia_rs.ko` |
|---|---|
| **8× V100 HBM2 STREAM Triad (`1107 MHz`)** | **`8,334.1 GB/s` (`8.33 TB/s`)** aggregate (`1,041.3–1,041.9 GB/s` per GPU) |
| **8-GPU PyTorch/NCCL `AllReduce` (FP16 256 MiB)** | **`59.71 GB/s` BusBW** (`34.12 GB/s` AlgBW, `max_err = 0.0`) |
| **8-GPU PyTorch DDP Transformer (92.4M, FP16 AMP)** | **`497,072 tok/s`** (`970.8 samples/s`, **`275.4 TFLOPS`** eff., `0.0e+00` weight parity) |
| **8-GPU Simultaneous FP16 / FP32 GEMM (`8192³`)** | **`776.14 TFLOPS` FP16 / `103.44 TFLOPS` FP32** aggregate (`1290 MHz`, `97.00–97.03 TFLOPS`/GPU; `106.8 TFLOPS`/GPU @ `1425 MHz`) |
| **8-GPU Layer-Split `llama.cpp` (`-sm layer`, 256 GiB)** | **`30,169.8 tok/s` `pp512`**, **`492.28 tok/s` `tg128`** across all 8 GPUs |

See [docs/PARITY_AND_UNLOCKS.md](docs/PARITY_AND_UNLOCKS.md) for the complete 3-way benchmark breakdown (including stock-clock `877.5 MHz` vs. unlocked `1107 MHz` HBM2).

---

## Supported GPUs (At a Glance)

| Family | Representative GPUs | Status |
|---|---|---|
| **Volta (`GV100`)** | Tesla V100 PCIe / SXM2 16GB & 32GB, Quadro GV100, Titan V, **CMP 100-210** | **Live physical silicon verified (0-diff)** on 8× V100-SXM2-32GB (with default `1107 MHz` HBM2 + dynamic P0 boost + 25.781 Gbps NVLink 2.0) |
| **Maxwell & Pascal** | GTX 750–1080 Ti, Titan X, Tesla M40/M60/P4/P40/P100, P102-100 | **Native Rust HALs, HS-Falcon ACR extraction, arch class/SM/runlist tables & Unicorn-verified offline** *(community silicon validation in progress)* |
| **Turing, Ampere, Hopper, Ada, Blackwell, Rubin** | RTX 20/30/40/50 series, T4, A100, H100/H200, L40S, B100/B200/GB200, GR100, **CMP 30HX–170HX** | **GSP-RM `580.178.04` multi-gen runtime (`ga10x_gsp.rs` + Hopper/Blackwell FMC) & `620` framing wired** *(verified on RTX 3090, RTX 3050 Ti Laptop, RTX 4060)* |

For the full **43-chip architecture matrix**, **verified workload parity table**, and **disassembly-backed table of unlocked NVIDIA restrictions**, see **[docs/PARITY_AND_UNLOCKS.md](docs/PARITY_AND_UNLOCKS.md)**.

---

## Quick Start

### Prerequisites
- Linux `x86_64` or `arm64` (`aarch64`) with kernel headers (`/lib/modules/$(uname -r)/build`)
- Rust toolchain with `x86_64-unknown-none` (or `aarch64-unknown-none` for ARM64/SBCs) target
- Existing NVIDIA userspace libraries (`libcuda.so`, `nvidia-smi`, etc.)

### Build & Validate
```sh
# Build nvidia_rs.ko and run the 30-step unit, oracle, QEMU guest & kernel-hygiene gate
sh tools/validate_all.sh

# ARM64 / SBC PCIe build (RK3588, Ampere Altra, Apple Silicon Linux)
ARCH=arm64 make modules

# Optional: x86_64 Unicorn binary oracles & companion module bridges
python3 tools/mock_gv100_diff.py
make uvm-bridge && python3 tools/check_uvm_symbol_conformance.py
make modeset-bridge && python3 tools/check_modeset_symbol_conformance.py
```

### Install & Useful Module Options
Use `./install.sh` (zero-friction defaults: `runtime_engines=1`, `pci_target=*`, `BIND_DEV_NODES=1`, auto-extracts pre-GSP firmware packs + copies GSP blobs, writes `/etc/modprobe.d/nvdriver.conf` and udev rules, supports Secure Boot MOK signing, and on Volta `GV100` / Tesla V100 installs pinned [`volta-forever`](https://github.com/nbald/volta-forever) for CUDA 13 compatibility — pass `SKIP_VOLTA_FOREVER=1` to opt out). `MODPROBE_ARGS` is written to `/etc/modprobe.d/nvdriver.conf`, so the same options apply after a reboot. `./uninstall.sh` reverses the install: it unloads the modules and removes them along with the modprobe.d, modules-load.d, udev and systemd files the installer wrote (`REMOVE_FIRMWARE=1` also removes `/lib/firmware/nvidia-rs`). Or override defaults in `/etc/modprobe.d/nvdriver.conf`:

```text
options nvidia_rs pci_target=* runtime_engines=1
```

Key tunable parameters:
- `v100_hbm_ndiv=82` *(default, runtime-writable `0644`)* — GV100 / CMP 100-210 HBM2 clock divider (`82` = `1107 MHz` V100S spec / +26.2%, `80` = `1080 MHz` / +23%, `78` = `1053 MHz` / +20%, `0` = stock `877.5 MHz`). One V100-PCIe-32GB field report observed inference hangs or NaN results at 1107 and 1053 MHz, including when the divider was set at module load. The same system ran the reported workload at stock clocks. Results vary by card. [Issue #76](https://github.com/QuixiAI/nvdriver/issues/76)
- `v100_hbm_ndiv_map=""` *(optional, runtime-writable `0644`)* — Per-PCI-BDF GV100 HBM2 NDIV overrides (e.g. `v100_hbm_ndiv_map="0000:81:00.0=67,82:00.0=82"`), falling back to `v100_hbm_ndiv` for unlisted GPUs.
- `v100_p0_gpc_ndiv=190` *(default, runtime-writable `0644`, auto-capped to `172` / `1290 MHz` unless Level-3 HS voltage scaling succeeds)* — GV100 dynamic P0 boost GPC NAFLL divider; can be updated live via `/sys/module/nvidia_rs/parameters/v100_p0_gpc_ndiv` without reloading the module.
- `v100_p0_gpc_ndiv_map=""` *(optional, runtime-writable `0644`)* — Per-PCI-BDF GV100 P0 GPC NDIV overrides (e.g. `v100_p0_gpc_ndiv_map="0000:81:00.0=172,82:00.0=190"`), falling back to `v100_p0_gpc_ndiv` for unlisted GPUs.
- `v100_p0_volt_uv=0` *(default, experimental)* — Optional GV100 LOGIC rail voltage target in µV (hard-clamped to `[800_000, 1_050_000] µV` in `<= 25 mV` steps; `0` keeps VBIOS boot voltage and caps GPC to `1290 MHz`).
- `unlock_ada_tensor=0` *(opt-in)* — Pre-G
````


### 2. opengame

- **source:** github
- **source_id:** 1471624301
- **name:** nexu-io/opengame
- **title:** opengame
#### Description

```
The Super Game Agent — ship your first $100K game with AI. Unity & Unreal for 20+ coding agents (Claude Code, Codex, DeepSeek) with 100+ viral games to remix. Publish 3D & mini-games to TapTap, WeChat, Douyin, Telegram & itch.io, and playable ads to 9 networks (AppLovin, Meta, TikTok & more).
```

- **url:** https://github.com/nexu-io/opengame
- **stars:** 4889
- **forks:** 732
- **language:** TypeScript
- **topics:** ["agent-skills", "ai-agents", "ai-game-generator", "claude-code", "codex", "deepseek", "deepseek-harness", "dsh", "game-development", "game-engine", "indie-game", "local-first", "mcp", "mini-games", "playable-ads", "threejs", "unity", "unreal-engine", "vibe-coding", "wechat-minigame"]
- **created_at:** 2026-11-25T10:35:45Z
- **updated_at:** 2026-12-02T18:19:57Z
- **pushed_at:** 2026-12-02T18:15:09Z
- **collected_at:** "2026-12-02 18:25:05.166398+00:00"
#### Readme

````
<p align="center"><img src="docs/readme/opengame-logo.svg" width="400" alt="OpenGame"></p>

<p align="center"><strong>The First Super Game Agent — Ship Your First $100K Game</strong></p>

<p align="center">
  <img src="docs/readme/opengame-hero.webp" width="100%" alt="OpenGame — The First Super Game Agent. Remix, re-style, test, and publish playable 3D, anime, pixel, and 9:16 mini-games from 25 built-in playable templates across 22 local AI agents.">
</p>

<p align="center">
  <a href="package.json"><img src="docs/readme/badges/node.svg" alt="Node.js 22.18+"></a>
  <a href="LICENSE"><img src="docs/readme/badges/license.svg" alt="Apache 2.0 license"></a>
  <a href="https://github.com/nexu-io/open-design"><img src="docs/readme/badges/built-by-opendesign.svg" alt="Built by OpenDesign"></a>
</p>

<p align="center">
  <a href="https://go.open-design.ai/?utm_source=github&amp;utm_medium=referral&amp;utm_campaign=opengame&amp;utm_content=readme_en"><img src="docs/readme/badges/opendesign-go.svg" alt="OpenDesign Go model subscriptions" /></a>
  <a href="https://discord.com/invite/M7NnHS9gNa"><img src="docs/readme/badges/discord.svg" alt="Join the OpenGame Discord" /></a>
  <a href="https://applink.feishu.cn/client/chat/chatter/add_by_link?link_token=b6cs46dc-acb2-48ed-941d-c45642ead841"><img src="docs/readme/badges/feishu.svg" alt="Join the OpenGame Feishu group" /></a>
  <a href="https://x.com/OpenDesignHQ"><img src="docs/readme/badges/x-opendesignhq.svg" alt="OpenDesign on X (@OpenDesignHQ)" /></a>
  <a href="https://x.com/OpenDesignDevs"><img src="docs/readme/badges/x-opendesigndevs.svg" alt="OpenDesign Developers on X (@OpenDesignDevs)" /></a>
  <a href="https://www.youtube.com/channel/UChtshixMhvtgBWzoD9R_Qfg"><img src="docs/readme/badges/youtube.svg" alt="OpenDesign on YouTube" /></a>
</p>

<p align="center"><a href="#quick-start">Quick Start</a> · <a href="#agent-wall">Agents</a> · <a href="#showcase">Playable Templates</a> · <a href="#features">Why OpenGame</a> · <a href="#publish-monetize">Publish &amp; Monetize</a> · <a href="#technical-guide">Setup &amp; MCP</a> · <a href="#community">Community</a></p>

<div align="center">

**English** · [简体中文](README.zh-CN.md) · [日本語](README.ja.md)

</div>

# Introducing OpenGame

OpenGame is **the first open-source Super Game Agent** — turning **DeepSeek (DSH)**, **Claude Code**, **Codex**, or any of your local coding agents into an AI Unreal Engine / Unity and full-stack game studio. Go from a single idea to **AAA-grade 3D worlds** or **monetization-ready viral mini-games** in one end-to-end pipeline.

- 🚀 **Build AAA-Grade 3D Games with Your Agent.** Drive full-stack 3D gameplay, art, music, and voice straight from **DeepSeek (DSH)**, **Claude**, **Codex**, or **Gemini** — from one prompt to playable 3D action, racing, and open-world games.
- 🎮 **One-Click Remix & Re-style Any Game.** Start from **25 built-in playable templates** (3D, voxel, anime, pixel & 9:16 hits) with full editable source — keep proven mechanics while swapping characters, worlds, and art styles in minutes.
- 💰 **Ship Your First $100K Game: Create → Verify → Monetize.** Automated logic checks, balance simulation, headless playtesting, covers, and gameplay trailers — publish to **8 game platforms** (including **TapTap** Agent-guided via official CLI, **WeChat / Douyin / QQ Mini Games**, **Xiaohongshu**, **Telegram**, and **itch.io**) or export **9:16 Playable Ads** for **9 ad networks** (AppLovin, Google Ads, Unity, Meta, TikTok / Pangle, Mintegral, Moloco, Liftoff & MRAID).
- 🔓 **Full-Stack Open Source (BYOA + BYOK).** Code, art, video, music, voice, SFX, and Three.js 3D are all open source — plug in your favorite [local agent](#agent-wall) and own API keys, or connect [OpenDesign Go](https://go.open-design.ai/?utm_source=github&utm_medium=referral&utm_campaign=opengame&utm_content=readme_en) (Black Friday lowest-ever discount, with free access to **DeepSeek V4.1 Flash**, **Seedream**, and more).

<a id="quick-start"></a> <a id="快速开始"></a>

## ⚡ Quick Start

### 1. Give one prompt to your local Agent

Paste this instruction into **DeepSeek TUI / Harness**, **Claude Code**, **Codex**, **WorkBuddy**, **Cursor**, **Gemini CLI**, or any of the [22 supported local agents](#agent-wall):

```text
Follow https://github.com/nexu-io/opengame/blob/main/docs/opengame-setup.md to connect OpenGame to this agent and open the Game Studio template gallery.
```

### 2. Install the Main OpenGame Skill with Skills CLI

Install the main `opengame` entry Skill (which guides local setup and routes into `openmotion-game` + 18 game craft, 3C, animation, playable-ad, and QA reference handbooks) with the [Skills CLI](https://github.com/vercel-labs/skills):

```sh
npx skills add https://github.com/nexu-io/opengame/tree/skills --skill opengame
```

> Installing the Skill copies the OpenGame entry instructions into your agent (you can also install `--skill openmotion-game` directly). Complete the local Studio & MCP setup below so your agent can call the 12 `openmotion_game_*` tools and open Game Studio.

### 3. Run OpenGame Studio locally from source

Requires **Git**, **Git LFS**, **npm**, and **Node.js 22.18+** (CI pins Node.js 26.11.1). Browse the catalog immediately after startup. Playing or remixing a template downloads its assets on first use. Tidebreaker works offline.

```sh
git -c filter.lfs.process= -c filter.lfs.smudge= -c filter.lfs.required=false clone --depth 1 --single-branch --branch main https://github.com/nexu-io/opengame.git
cd opengame
git lfs install --local --skip-smudge
npm ci
npm run build:studio
npm start
```

<a id="agent-wall"></a>

**Works with 22 local agents (BYOA)** · [Choose your agent](#choose-agent)

<p align="center"><a href="#choose-agent"><picture><source media="(max-width: 600px)" srcset="docs/readme/agents/local-agents.mobile.png"><img src="docs/readme/agents/local-agents.png" width="100%" alt="WorkBuddy, Codex CLI, Claude Code, OpenCode, Hermes, Antigravity, Gemini CLI, Grok Build, Kimi CLI, Cursor Agent, Qwen Code, Qoder CLI, GitHub Copilot, Pi, Kiro CLI, Kilo, Mistral Vibe, DeepSeek TUI, Reasonix, Aider, Devin, Trae CLI"></picture></a></p>

<a id="showcase"></a>

## 🕹️ Playable Game Templates & Showcase

OpenGame ships with **25 ready-to-play games** right inside [`templates/games/`](templates/games/) — complete with playable HTML5 / Three.js source, artwork, controls, and localization. Play them locally in Game Studio, **Remix** any title with one click, or **Re-style** it into your own IP, theme, or brand.

### 3D, Voxel & Action Games (16:9)

<table width="100%">
<tr>
<td width="50%" valign="top">
<img src="templates/games/tidebreaker/cover.webp" width="100%" alt="Tidebreaker — 3D storm archipelago speedboat racing"><br>
<strong>Tidebreaker</strong> · <code>3D · Racing · Three.js</code><br>
Race a speedboat through a storm-lashed archipelago, jump wave crests, dodge reefs, and beat the tide across eight checkpoints.<br>
<a href="templates/games/tidebreaker/">Inspect source &amp; DESIGN.md →</a>
</td>
<td width="50%" valign="top">
<img src="templates/games/starlight-bastion/cover.webp" width="100%" alt="Starlight Bastion — Voxel space crystal wave shooter"><br>
<strong>Starlight Bastion</strong> · <code>Voxel · Shooter · Upgrades</code><br>
Defend a luminous crystal against five escalating waves of voxel invaders, choosing roguelite upgrades between waves.<br>
<a href="templates/games/starlight-bastion/">Inspect source &amp; DESIGN.md →</a>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<img src="templates/games/skyline-courier/cover.webp" width="100%" alt="Skyline Courier — 3D cyberpunk rooftop parkour platformer"><br>
<strong>Skyline Courier</strong> · <code>3D · Platformer · Cyberpunk</code><br>
Run, leap, and wall-kick across rain-soaked cyberpunk skyscrapers to deliver three final parcels in 90 seconds.<br>
<a href="templates/games/skyline-courier/">Inspect source &amp; DESIGN.md →</a>
</td>
<td width="50%" valign="top">
<img src="templates/games/neon-drift/cover.webp" width="100%" alt="Neon Drift — 3D synthwave night highway racer"><br>
<strong>Neon Drift</strong> · <code>3D · Racing · Cyberpunk</code><br>
Weave through rain-slick neon highway traffic, chain near-misses to recharge boost, and chase a new distance record.<br>
<a href="templates/games/neon-drift/">Inspect source →</a>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<img src="templates/games/comet-guard/cover.webp" width="100%" alt="Comet Guard — Orbital defense space shooter"><br>
<strong>Comet Guard</strong> · <code>Shooter · Space</code><br>
Pilot an orbital interceptor in a painted starfield, shatter molten comets, and defend the station through escalating waves.<br>
<a href="templates/games/comet-guard/">Inspect source →</a>
</td>
<td width="50%" valign="top">
<img src="templates/games/harbor-skirmish/cover.webp" width="100%" alt="Harbor Skirmish — 3D first-person island shooter"><br>
<strong>Harbor Skirmish</strong> · <code>3D FPS · Grapple &amp; Slide</code><br>
A stylized 3D first-person shooter on a curved island with double-jump, slide, dash, and grappling-hook mobility.<br>
<a href="templates/games/harbor-skirmish/">Inspect source →</a>
</td>
</tr>
</table>

### Stylized, Narrative & Atmospheric Games (16:9)

<table width="100%">
<tr>
<td width="50%" valign="top">
<img src="templates/games/glyph-garden/cover.webp" width="100%" alt="Glyph Garden — Anime fantasy match-3 puzzle"><br>
<strong>Glyph Garden</strong> · <code>Anime · Puzzle · Fantasy</code><br>
Trade moonlit petals and trigger cascading combo blooms to reach 2,200 points in 24 moves.<br>
<a href="templates/games/glyph-garden/">Inspect source →</a>
</td>
<td width="50%" valign="top">
<img src="templates/games/lantern-hop/cover.webp" width="100%" alt="Lantern Hop — Pixel fantasy rooftop platformer"><br>
<strong>Lantern Hop</strong> · <code>Pixel · Platformer · Fantasy</code><br>
Guide a scarf-wearing pixel fox across layered moonlit rooftops, double-jumping gaps and collecting glowing paper lanterns.<br>
<a href="templates/games/lantern-hop/">Inspect source →</a>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<img src="templates/games/lighthouse-log/cover.webp" width="100%" alt="Lighthouse Log — Anime stormy-night narrative survival"><br>
<strong>Lighthouse Log</strong> · <code>Anime · Visual novel · Survival</code><br>
Keep a coastal lighthouse burning through seven stormy nights, rationing fuel and making impossible radio choices.<br>
<a href="templates/games/lighthouse-log/">Inspect source →</a>
</td>
<td width="50%" valign="top">
<img src="templates/games/last-light/cover.webp" width="100%" alt="Last Light — Torch-beam horror escape"><br>
<strong>Last Light</strong> · <code>Horror · Atmospheric</code><br>
Search an abandoned school for three keys before your torch dies while keeping the pursuing shade pinned in your beam.<br>
<a href="templates/games/last-light/">Inspect source →</a>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<img src="templates/games/night-train/cover.webp" width="100%" alt="Night Train Letters — Interactive branching story"><br>
<strong>Night Train Letters</strong> · <code>Visual novel · Branching Narrative</code><br>
Three unsent letters on a rain-soaked night train to the sea — an intimate branching narrative built in pure HTML.<br>
<a href="templates/games/night-train/">Inspect source →</a>
</td>
<td width="50%" valign="top">
<img src="templates/games/stack-the-moon/cover.webp" width="100%" alt="Stack the Moon — One-tap moonlit tower stacker"><br>
<strong>Stack the Moon</strong> · <code>Casual · One-Tap Arcade</code><br>
Build a moonlit observatory above the clouds one timed stone at a time; chain perfect landings to widen your tower.<br>
<a href="templates/games/stack-the-moon/">Inspect source →</a>
</td>
</tr>
</table>

### Viral Portrait Mini-Games & Playable Ads (9:16)

Built for mobile thumbs, instant first-frame engagement, short high-retention loops, and **mini-game / play
````


### 3. llm.asm

- **source:** github
- **source_id:** 1471422729
- **name:** alesha-pro/llm.asm
- **title:** llm.asm
#### Description

```
Qwen3-0.6B inference (12 KB), bare-metal bootable OS (22 KB), and from-scratch Mini-GPT trainer with live Braille TUI (32 KB) in 100% pure x86-64 NASM assembly. Zero C, zero libc, zero dependencies.
```

- **url:** https://github.com/alesha-pro/llm.asm
- **stars:** 4793
- **forks:** 742
- **language:** Assembly
- **topics:** ["assembly", "avx2", "bare-metal", "llm", "machine-learning", "nasm", "osdev", "qwen", "transformer", "x86-64"]
- **created_at:** 2026-11-25T07:28:51Z
- **updated_at:** 2026-12-02T18:22:01Z
- **pushed_at:** 2026-12-02T17:45:57Z
- **collected_at:** "2026-12-02 18:25:05.166398+00:00"
#### Readme

````
<div align="center">

# llm.asm

**AI where it doesn't belong: bare metal, Ring `-1` hypervisors, and Linux kernel eBPF.**  
*Zero libc. Zero runtime dependencies. Tens of kilobytes.*

[Projects](#projects) · [Benchmarks](#benchmarks) · [Proof](#proof) · [Quick Start](#quick-start) · [Ecosystem](#ecosystem) · [Contributing](#contributing) · [MIT License](LICENSE)

</div>

---

## Projects

| Phase | Target | Size | Stack | Headline Result |
|---|---|---:|---|---|
| [`00`](00-engine/) | [`00-engine/`](00-engine/) · **Zero-Linux Bare-Metal GPU Engine & UEFI OS** (`Qwen3.6-35B-A3B` / `Qwen3.5-35B-A3B`) | **528 KB** (`BOOTX64.EFI`) | Pure x86-64 NASM + SM86 SASS | `204–234 tok/s` bare-metal RTX 3090 (64K ctx), **`+44..46%` vs `llama.cpp` CUDA**, live `nvtop` HUD + Ring-0 `e1000` OpenAI API & Web Chat |
| [`01`](01-qwen3-inference/) | [`01-qwen3-inference/`](01-qwen3-inference/) · `Qwen3-0.6B` static ELF | **33.2 KB** (`33,248 B`) | Pure x86-64 NASM | `126.8 tok/s` (40T), `+18%..+36%` vs `llama.cpp` CPU, `64/64` PyTorch parity |
| [`02`](02-baremetal-os/) | [`02-baremetal-os/`](02-baremetal-os/) · Bootable Bare-Metal OS | **39.2 KB** (`39,188 B`) | Pure x86-64 NASM | `74–94 ms` boot, `134.9 tok/s` KVM (16 vCPU), Proxmox `0 GB` disk (`55.4 tok/s`) |
| [`03`](03-minigpt-train/) | [`03-minigpt-train/`](03-minigpt-train/) · Mini-GPT Trainer + TUI | **33.9 KB** (`33,872 B`) | Pure x86-64 NASM | `27,662 tok/s`, `1.0000000000` grad cosine vs PyTorch, `80x24` Braille UI |
| [`04`](04-ring1-kernel-surgeon/) | [`04-ring1-kernel-surgeon/`](04-ring1-kernel-surgeon/) · Ring `-1` SVM Hypervisor | **75.4 KB** (`75,424 B`) | NASM + zero-libc C | MiniCPM5-2B live kernel crash patcher, `97.54%` pass@1 (`119/122`), `0%` dangerous |
| [`05`](05-ebpf-jev/) | [`05-ebpf-jev/`](05-ebpf-jev/) · Linux `6.12` eBPF LSM | **21.3 KB** (`21,280 B`) | eBPF C + INT8 RNN | `5.65 µs` median hook, `0` floats, `500/500` `0-LSB` parity, atomic hot-swap |
| [`06`](06-zero-app-os/) | [`06-zero-app-os/`](06-zero-app-os/) · Zero-App Ephemeral OS | **113 KB** (`115,160 B`) | Pure x86-64 NASM | `0` apps, `0` C, `0 GB` disk, MiniCPM5-2B writes x86-64 games live + Ring-0 `#PF` PATCH in ~0.3s |

---

## Benchmarks

**`Qwen3-0.6B Q8_0` CPU Decode** - AMD EPYC 7642 (47C online, CPU-only `-ngl 0`, `.asmbin` v2 `613.66 MiB` vs GGUF `604.15 MiB`, `pp34 / tg64`, 3-run avg):

| Threads | `llm.asm` (`FAST_Q8=0`) | `llama.cpp` (`Q8_0`) | **`llm.asm` (`FAST_Q8=1`, 21.2 KB)** | **vs `llama.cpp`** | **Bare-Metal OS KVM** |
|---:|---:|---:|---:|---:|---:|
| **1** | 7.18 tok/s | 16.63 tok/s | **20.70 tok/s** | **1.24x (+24.5%)** | **23.67 tok/s** |
| **4** | 28.12 tok/s | 51.08 tok/s | **69.24 tok/s** | **1.36x (+35.6%)** | **78.89 tok/s** |
| **8** | 53.09 tok/s | 80.79 tok/s | **103.64 tok/s** | **1.28x (+28.3%)** | **118.08 tok/s** |
| **16** | 77.50 tok/s | 103.03 tok/s | **121.86 tok/s** | **1.18x (+18.3%)** | **134.94 tok/s** |
| **24** | 91.88 tok/s | 104.11 tok/s | **123.72 tok/s** | **1.19x (+18.8%)** | **132.90 tok/s** |
| **32** | 96.63 tok/s | 103.82 tok/s | **122.51 tok/s** | **1.18x (+18.0%)** | **133.75 tok/s** |
| **40** | 98.50 tok/s | 105.08 tok/s | **125.86 tok/s** *(peak 126.81)* | **1.20x (+19.8%)** | - |

<sub>`FAST_Q8=1` uses an INT8xINT8 AVX2+F16C kernel (`vpmaddubsw`/`vpmaddwd`, `.asmbin` v2 FP16 block scales via `vcvtph2ps`), contiguous head-major KV-cache, and parallel GQA; Bare-Metal OS gains another ~10% from 2 MiB huge-page identity mapping (bit-exact across all thread counts).</sub>

<sub>Prompt prefill runs in batches of 32 tokens (each weight row streamed once per batch, logits bit-identical to token-by-token prefill): 667-token prompt on a Ryzen 9 7900, 60.8 -> 163.7 tok/s at 2 threads (2.7x) and 52.2 -> 372.0 tok/s at 8 threads (7.1x) vs `--no-batch`; decode, measured above, is unchanged.</sub>

---

## Proof

<table>
<tr>
<td align="center" width="50%">
<img src="assets/baremetal-vga.png" alt="Bare-Metal Qwen3-0.6B OS VGA Console" width="480" />
<br />
<sub><b>Phase 2:</b> QEMU KVM · AMD EPYC 7642 (16 vCPUs)</sub>
</td>
<td align="center" width="50%">
<img src="assets/proxmox-vm250-vga.png" alt="Proxmox VE VM 0 GB Disk Intel Xeon VGA Console" width="480" />
<br />
<sub><b>Phase 2:</b> Proxmox VE · Intel Xeon E5-2670 v3 (0 GB Disk)</sub>
</td>
</tr>
</table>

<details>
<summary><b>Phase 3: Live 80x24 UTF-8 Braille TUI (<code>build/asm-gpt-train</code>, pure assembly)</b></summary>

```text
╭──────────────────────────────────────────────────────────────────────────────╮
│ asm-gpt-train │ 100% Pure x86-64 Assembly (Zero libc, AVX2+FMA)              │
│ L=6 D=192 H=6 FF=512 V=65 │ params=2681664 │ B=16 T=128 │ threads=20         │
├──────────────────────────────────────────────────────────────────────────────┤
│ Loss Curve (0..400)    ⣿⣿⣿ train   ◆ val    best_val=1.8399                  │
│ 4.34 ┤◆   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·  │
│      │⡇                                                                      │
│ 3.61 ┤⢱   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·  │
│      │ ⢱                                                                     │
│ 2.87 ┤· ⠣⣀·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·  │
│      │    ⠑⠢⠤⣀◆                                                              │
│ 2.14 ┤·   ·   ·⠉⠉⠑⠒⠒⠢⠤⠤◆⠤⣀⣀⣀⡀⣀⣀◆  ·   · ◆ ·   ·   ·   ·   ·   ·   ·   ·   ·  │
│      │                      ⠈  ⠉⠉⠉⠊⠉⠊⠒⠊⠒⠊⠒⠔⠒⠢⠤⠤⠔⠢◆⠤⠤⠤⢄⣀⣀⢄◆⣀⣀⣀⣀⡀⣀⣀⢀◆⡀ ⡀⢀   ⣀◆ │
│ 1.40 ┤·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ·   ⠈  ⠁⠁⠈⠉⠈⠁⠉⠉⠉·⠈ │
│      └step 0 ───────────────────────── 200 ────────────────────────── 400    │
├──────────────────────────────────────────────────────────────────────────────┤
│ Step 400/400 [████████████████████████████] 100% │ elapsed 35.2s             │
│ loss=1.6604  val=1.8399  best=1.8399  gnorm=0.53  lr=0.000200  25470 tok/s   │
├─ Live Sample (step 400) ─────────────────────────────────────────────────────┤
│ ROMEO:                                                                       │
│ Nay, to lond, in if as my kears, some with death.                            │
│                                                                              │
│ DUKE VINCENTIO:                                                              │
╰──────────────────────────────────────────────────────────────────────────────╯
```

</details>

---

## Quick Start

```bash
git clone https://github.com/alesha-pro/llm.asm.git && cd llm.asm
make all   # Builds Phase 1 (asm-llm, test_math), Phase 2 (asm-llm-os.elf), Phase 3 (asm-gpt-train)
```

- **00 · Bare-Metal GPU Engine & UEFI OS (`528 KB`, Pure NASM + SM86 SASS):** `make -C 00-engine engine` (zero-libc Linux binaries) or `make -C 00-engine/baremetal qwen35-efi` (Zero-Linux UEFI ISO for RTX 3090, `Qwen3.6-35B-A3B` / `Qwen3.5-35B-A3B` + `e1000` OpenAI API & Web Chat) → [00-engine/README.md](00-engine/README.md)
- **01 · Qwen3 Inference (`33.2 KB`):** `python3 scripts/export_weights.py --model-dir models/qwen3-0.6b-bf16 --out models/qwen3-0.6b-q8_0.asmbin --scale-dtype fp16 && ./build/asm-llm -m models/qwen3-0.6b-q8_0.asmbin --chat -t 16` → [01-qwen3-inference/README.md](01-qwen3-inference/README.md)
- **02 · Bare-Metal OS (`39.2 KB`):** `make os-run MODEL=models/qwen3-0.6b-q8_0.asmbin SMP=16` *(or `make os-iso` for BIOS+UEFI ISO; Qwen3.5-2B runs on a separate kernel, `make os-qwen35`)* → [02-baremetal-os/README.md](02-baremetal-os/README.md)
  - **USB boot:** there is no prebuilt ISO to download - build it with `make os-iso MODEL=models/qwen3-0.6b-q8_0.asmbin` (needs the `grub-pc-bin`, `grub-efi-amd64-bin`, `mtools`, `xorriso` packages from the 02 README). It produces a hybrid BIOS+UEFI ISO at `build/asm-llm-os.iso` (~661 MiB); write that file to a USB stick (e.g. `dd`, Rufus, or balenaEtcher) and boot the machine from USB. Full steps: `02-baremetal-os/README.md`, Option B.
- **03 · Mini-GPT Trainer (`33.9 KB`):** `./build/asm-gpt-train --data data/tinyshakespeare.txt --steps 400 --seq 128 -t 16 --save checkpoints/shakespeare.ckpt` → [03-minigpt-train/README.md](03-minigpt-train/README.md)
- **04 · Ring `-1` Kernel Surgeon (`75.4 KB`):** `cd 04-ring1-kernel-surgeon && make hv && python3 verifier/kvm_verifier.py --selftest` → [04-ring1-kernel-surgeon/README.md](04-ring1-kernel-surgeon/README.md)
- **05 · Linux `6.12` eBPF LSM (`21.3 KB`):** `cd 05-ebpf-jev && bash testbed/build.sh && testbed/run_vm.sh verify` → [05-ebpf-jev/README.md](05-ebpf-jev/README.md)
- **06 · Zero-App Ephemeral OS (`113 KB`, Pure NASM):** `cd 06-zero-app-os && make && make iso` *(weights + ready-to-boot ISO on [Hugging Face](https://huggingface.co/alesha-pro/I-Deleted-Linux-ZeroApp-2B))* → [06-zero-app-os/README.md](06-zero-app-os/README.md)

<details>
<summary><b>System Requirements, Repository Layout &amp; Verification Summary</b></summary>

- **Requirements:** x86-64 CPU with **AVX2 + FMA + F16C** (Phases 1–2 also build for AVX + SSE4.1 only with `AVX1=1`, Sandy / Ivy Bridge: [details](01-qwen3-inference/README.md#avx1-build-for-sandy-bridge--ivy-bridge-avx11); `make BUILD=build-sse2 SSE2=1 os` builds the bare-metal OS for any x86-64 CPU, SSE2 only, checked by `scripts/check_isa.py --profile sse2`), `nasm`, and GNU `binutils` (`ld`, `objcopy`). Phase 2 ISOs use `grub-mkrescue` (`grub-pc-bin`, `grub-efi-amd64-bin`, `mtools`, `xorriso`) and `qemu-system-x86_64` (KVM). Phase 4 requires AMD SVM + NPT (`nested=1`) and kernel headers; Phase 5 targets Linux `6.12` (`CONFIG_BPF_LSM=y`). Python (`numpy`, optional `torch`/`transformers`) is only used for offline weight export and reference harnesses.
- **Repository Map:** [`00-engine/`](00-engine/) (Zero-Linux Bare-Metal GPU Engine, SM86 SASS kernels, UEFI OS, `e1000` TCP/HTTP/SSE stack, HAL & porting guide), [`shared/`](shared/) (3,857-line shared NASM core reused across Phases 1–3), [`01-qwen3-inference/`](01-qwen3-inference/), [`02-baremetal-os/`](02-baremetal-os/), [`03-minigpt-train/`](03-minigpt-train/), [`04-ring1-kernel-surgeon/`](04-ring1-kernel-surgeon/), [`05-ebpf-jev/`](05-ebpf-jev/), [`06-zero-app-os/`](06-zero-app-os/), [`scripts/`](scripts/), [`assets/`](assets/), [`Makefile`](Makefile).
- **Verification Highlights:**
  - **Phase 1:** `FAST_Q8=1` matches PyTorch FP32 `Qwen3-0.6B` (`cosine = 0.9996517`, `64/64` exact greedy tokens; `FAST_Q8=0` hits `1.000000000` vs Python Q8_0), deterministic across `1T..40T`.
  - **Phase 2:** 100% token-exact & byte-identical to Phase 1 across `1..32` KVM vCPUs (`134.9 tok/s` at 16 vCPUs) and real Proxmox VE (`55.4 tok/s`, `0 GB` disk).
  - **Phase 3:** `1.0000000000` min cosine (`3.35e-8` worst max diff) across all 21 gradient tensors vs PyTorch CPU; 10-step AdamW `max_loss_diff = 4.77e-7`; `val_loss 4.19 -> 1.51` in 4 min.
  - **Phase 4:** MiniCPM5-2B GRPO achieves `97.54%` pass@1 (`119/122` unseen scenarios vs `16.39%` base, `0%` dangerous continues) and live Ring `-1` `#PF`/`#DE`/`#UD` patching over 24 LAPIC cores.
  - **Phase 5:** Passed Linux `6.12.118` eBPF verifier (`74` / `5,775` / `6,035` / `21,457` insns / 1M limit, `0` floats, `0` tail calls), `500/500` `0-LSB` parity, `0` false denies / 1,000 across 3,840 unseen workflows (`75%` strict-gate recall, `0.947` evasion F1), and live atomic hot-swap.
  - **Phase 6:** `115,160 B` (`113 KB`) 100% pure handwritten NASM (`19,138` lines, `0` C, `0` `gcc`), beats `GCC -O3` by `+11.6%` prefill (`277.6` vs `248.7 tok/s`) and `+9.6%` decode (`37.6` vs `34.3 tok/s`) with byte-exact parity, `142.8x` bare-metal Prefix KV-Cache (`13.3s -> 93 ms`), `90.0%` `v2.1` surgical `PATCH@1`, and live 0-shot Flappy Bird / Tetris / Arkanoid on a diskless 2014 Xeon Proxmox VM.

</details>

---

## Ecosystem

**Built on `llm.asm`:**
- [`ringzero`](https://github.com/tcsenpai/ringzero) - Rust `no_std` Limine OS running the `llm.asm` engine in ring 0.
- [`jpr5/llm.asm`](https://github.com/jpr5/llm.asm) - AArch64 Linux port of Phase 01 in pure A64 assembly (AWS Graviton, Apple silicon), byte
````


### 4. Reloc

- **source:** github
- **source_id:** 1472124387
- **name:** Reukix/Reloc
- **title:** Reloc
#### Description

```
iOS accessory-level location simulator(iAP2 / MFi-v3 / NMEA)
```

- **url:** https://github.com/Reukix/Reloc
- **stars:** 4612
- **forks:** 1299
- **language:** Swift
- **topics:** []
- **created_at:** 2026-11-25T17:29:48Z
- **updated_at:** 2026-12-02T18:12:50Z
- **pushed_at:** 2026-11-30T07:42:12Z
- **collected_at:** "2026-12-02 18:25:05.166398+00:00"
#### Readme

````
<div align="center">
  <img src="docs/icon.png" alt="Reloc Icon" width="96" height="96" />
  <h1>Reloc</h1>
  <p><strong>面向 iPhone 与 iPad 的本机虚拟外设定位模拟工具</strong></p>
  <p>
    基于 Swift 与 Objective-C 构建 · 支持简体中文、繁體中文、英文、日文、韩文与阿拉伯文 · 通过本机虚拟外设实现外设级定位注入
  </p>
  <p>
    <strong>中文</strong> · <a href="./README_en.md">English</a> · <a href="./README_ja.md">日本語</a> · <a href="./README_ar.md">العربية</a>
  </p>
  <p>
    <a href="#停更说明"><img src="https://img.shields.io/badge/Status-Discontinued-6E7781?style=flat-square" height="20" /></a>
    <a href="#系统兼容性"><img src="https://img.shields.io/badge/Platform-iOS%20%7C%20iPadOS%2016.0%2B-0A84FF?style=flat-square" height="20" /></a>
    <a href="#从源码构建"><img src="https://img.shields.io/badge/Stack-Swift%20%7C%20ObjC-F05138?style=flat-square" height="20" /></a>
    <a href="#免责声明与许可证"><img src="https://img.shields.io/badge/License-AGPL--3.0-red?style=flat-square" height="20" /></a>
  </p>
</div>

---

## 停更说明

> [!NOTE]
> **本项目现已停止更新与维护。**
>
> Reloc 始终免费开源且**仅限用于开发调试**，但因近期出现倒卖、灰黑产滥用及部分不可控原因，决定停止更新与维护，后续不再提供新版本发布、系统兼容适配及技术支持。也请大家注意甄别，切勿花钱购买，更请勿将本项目用于任何灰黑产或违法违规用途。

---

## 简介

**Reloc** 是一款运行在 iPhone 与 iPad 本机的外设级定位模拟应用。应用直接通过系统 `CoreAccessories` 在本机创建虚拟外设连接与 iAP2 端点，完成 iAP2 链路同步、MFi-v3 鉴权及 NMEA-0183（`$GPGGA` / `$GPRMC`）报文流式下发，使系统以标准外设 GPS 身份接收实时坐标。

**无需实体外设、无需电脑、无需设备配对文件、无需代理回环、VPN 或依赖 Wi-Fi**，蜂窝网络下同样可单机完成定位注入。

---

## 核心功能

| 模块 | 能力说明 |
| :--- | :--- |
| **定格定位** | 地图点击选点、视野内实时搜索联想（Apple `MKLocalSearch` + OpenStreetMap Nominatim 兜底）、手动输入 WGS-84 / GCJ-02 坐标与海拔、自动查询真实地形海拔、多级反地理编码兜底、选点距真实位置测距与 >15 km 远距离预警、运行中浏览并热更新目标位置 |
| **轨迹模拟** | 支持 **贴路规划**（多途经点沿路规划、长按拖动途经点微调）、**手绘轨迹**（单指描画操场跑道/公园环线，靠近起点自动平滑闭合）与 **GPX 导入/导出**（GPX 1.0/1.1），支持 **中段起跑**（拖动起跑进度条从路线任意位置出发）；内置步行/跑步/骑行/驾车 4 档预设、实时调速与 **配速（min/km）显示**、拟真配速波动与转弯减速、可选 **模拟红绿灯/短暂停顿**；支持单次/折返/闭合循环及 **目标里程 / 目标圈数自动停止** |
| **虚拟摇杆** | 独立 **360° 悬浮虚拟摇杆** 自由漫游模式，支持实时推杆转向、4 档快捷速度与自由调速，支持 **锁定航向自动巡航**（后台持续按锁定方向匀速行进） |
| **多源地图与纠偏** | 默认使用 **Apple 地图（MapKit 原生）** 并内置精确中国大陆多边形 GCJ-02 ↔ WGS-84 双向纠偏（港澳台与海外零偏移）；同时内置免 API Key 的 **全球街道图（Esri） / OpenStreetMap / 全球卫星图** 纯原生 WGS-84 瓦片地图；可选 ±0.6 m 自然微漂移与关闭灵动岛后台提示 |
| **本机直连与防回弹** | 本机虚拟外设通道断线自动退避重连；提供 **一键刷新定位服务（画中画悬浮倒计时，支持自动 7s/18s 或自定义 7s/15s/30s）**；内置 Surge / Shadowrocket / Loon / Clash 安全防回弹代理规则（仅屏蔽 `gs-loc`，保留 Apple 地图与搜索） |
| **长时后台保活** | 纯原生定位后台运行（无静默音频冲突与额外功耗）、事件驱动低唤醒循环、单调时钟防校时卡死、瞬态断线与意外退订自动退避自愈 |
| **快捷指令与自动化** | 提供原生 Apple 快捷指令：**开始虚拟定位**、**开始收藏路线**、**指定坐标定位**（支持 WGS-84/GCJ-02）与 **关闭虚拟定位**（均支持开关画中画浮窗）；同时支持 `reloc://start`、`reloc://route`、`reloc://favorite`、`reloc://stop` URL Scheme |
| **数据与实测** | 收藏夹支持 **分组标签、关键词搜索与完整编辑（坐标/海拔/备注）**；支持收藏与路线 **JSON 整库备份/迁移与去重合并导入**；内置简中、繁中、英、日、韩、阿 6 语切换（含阿拉伯语 RTL 适配）；内置 `CoreLocation` 实测面板与协议日志 |

---

## 与其他定位方案的差异

非越狱 iOS 生态中常见的单机定位工具主要分为三类技术路线：**本机虚拟外设（Reloc）**、**MitM 网络定位改写（MitM 版 Wloc）** 与 **开发者定位模拟（RoamControl 等）**。三者在注入层级、前置依赖、系统标识与策略兼容性上存在本质区别：

| 对比维度 | Reloc（本机虚拟外设） | MitM 类 Wloc（网络定位改写） | RoamControl（开发者定位模拟） |
| :--- | :--- | :--- | :--- |
| **底层原理** | 通过系统 `CoreAccessories` 创建本机虚拟外设与 iAP2 端点，完成 MFi-v3 鉴权后流式注入 NMEA-0183（`$GPGGA` / `$GPRMC`） | 通过代理模块或本地 Packet Tunnel 对 `gs-loc`（`/clls/wloc`）执行 HTTPS 解密（MitM），改写返回的 Wi-Fi / 基站定位坐标 | 通过 `LocalDevVPN` 本地回环与设备配对，调用系统开发者位置模拟服务（与 Xcode `Simulate Location` 同源） |
| **前置环境依赖** | 仅需签名安装 App；**无需电脑、配对文件、VPN/代理回环或 CA 证书**，蜂窝网络可单机运行 | 需第三方代理工具（Surge / Shadowrocket / Loon / QX 等）或内置 Packet Tunnel，且须**安装并完全信任自签 CA 根证书** | 需安装并连接 **`LocalDevVPN`**、完成设备配对（部分系统首次需借助电脑） |
| **VPN 槽位占用** | **不占用**（本地 ≤15 km 无需代理；远距离可选防回弹规则可复用现有代理） | **占用**（依赖代理软件或 Packet Tunnel 接管流量） | **占用**（需保持 `LocalDevVPN` 隧道连接，难以直接与其他代理并存） |
| **`CoreLocation` 来源标识** | `isProducedByAccessory = true`<br>`isSimulatedBySoftware = false`（标准外设 GPS 身份） | `isProducedByAccessory = false`<br>`isSimulatedBySoftware = false`（常规网络定位） | `isProducedByAccessory = false`<br>`isSimulatedBySoftware = true`（系统明确标记为软件模拟） |
| **受信任资产版本 `1014` 影响** | **不受影响**（不进行 HTTPS MitM 解密，可选防回弹规则仅 `REJECT` 拦截） | **受信任资产版本为 `1014` 时失效，此前版本有效** | **不受影响**（不依赖 `gs-loc` MitM 解密） |
| **主要局限** | 需自签/侧载安装；>15 km 远距离受 `CLNmeaScreener` 筛查（需配防回弹规则或关闭 Wi-Fi/飞行模式）；后台受 Jetsam 管控 | **受信任资产版本 `1014` 下 MitM 失效**；高版本 iOS `locationd` 缓存顽固，常需飞行模式或重启清缓存 | 需维护设备配对状态与 `LocalDevVPN` 隧道；系统层面带有 `isSimulatedBySoftware = true` 软件模拟标记 |

---

## 系统兼容性

| 设备 / 系统 | 支持状态 | 说明 |
| :--- | :---: | :--- |
| **iPhone · iOS 16.0+** | 支持 | 已在 iOS 16.0 及以上未越狱真机实测通过 |
| **iPad · iPadOS 16.0+** | 支持 | 已在 iPadOS 16.0 及以上真机实测通过，支持 Wi-Fi 与蜂窝版 iPad |

> 本机虚拟外设通道仍需有效的 **MFi-v3** 凭据才能通过系统的外设鉴权。

---

## 使用方式

1. 打开 Reloc，在 **「定位」** 页通过地图选点、地址搜索或手动输入 WGS-84 坐标（自动匹配地形海拔，也支持手动修改），点击 **开始定位**。
2. 若开始定位后系统位置尚未切换，点击首页的 **「一键刷新定位服务」**，按画中画浮窗提示关闭系统「定位服务」，等待 7 秒后重新开启。
3. 首页显示 **「外设定位已生效」** 后，即可切换到其他 App 使用。
4. 结束时点击 **「停止并恢复」**；若系统仍保留旧位置缓存，可按提示执行恢复真实位置的刷新流程。

> 协议握手与数据 ACK 仅代表报文已送达外设通道，定位是否真正生效请以首页状态或 **「实测与日志」** 页的 `CoreLocation` 实测坐标及外设来源标志为准。
>
> **远距离提示（>15 km）**：本地 15 km 以内定位与轨迹在正常开启 Wi-Fi 与蜂窝网络下即可持续平滑运行；如模拟距离真实位置超过 15 km 的跨城/跨国坐标或轨迹，建议配置下方 **[远距离防回弹代理规则](#远距离防回弹代理规则)**（屏蔽 `gs-loc`，无需断网），或开启飞行模式并在「设置 → 无线局域网」中彻底关闭 Wi-Fi，以避免系统 `CLNmeaScreener` 按附近 Wi-Fi/基站回弹坐标。

---

## 远距离防回弹代理规则

当模拟坐标与真实位置相距 **>15 km**（跨城 / 跨国）时，iOS `locationd` 会通过 `gs-loc.apple.com` 与 `gs-loc-cn.apple.com` 查询附近 Wi-Fi / 基站数据库以复核位置，可能导致外设定位被 `CLNmeaScreener` 拦截、航位推算冻结或回弹。

通过代理工具仅拒绝（`REJECT`）这两个定位校验域名，即可在**保持正常联网、无需开启飞行模式**的前提下大幅提升远距离与长时后台会话稳定性。可在 App 内 **「设置 → 防回弹代理规则」**（或首页 >15 km 预警条右侧 **「代理规则」** 按钮）一键复制或导出模块文件，也可直接添加以下规则：

**Surge（`.sgmodule`）/ Shadowrocket（`.module`）/ Loon（`.plugin`）**

```ini
#!name=Reloc Anti-Snapback
#!desc=Block Apple Wi-Fi/Cell location verification domains (gs-loc) to stabilize long-distance virtual GPS without breaking Apple Maps.

[Rule]
DOMAIN,gs-loc.apple.com,REJECT
DOMAIN,gs-loc-cn.apple.com,REJECT
```

**Clash / Stash / Mihomo**

```yaml
rules:
  - DOMAIN,gs-loc.apple.com,REJECT
  - DOMAIN,gs-loc-cn.apple.com,REJECT
```

**Quantumult X**

```ini
[filter_local]
host, gs-loc.apple.com, reject
host, gs-loc-cn.apple.com, reject
```

> **重要提示**：仅屏蔽 `gs-loc.apple.com` 与 `gs-loc-cn.apple.com` 即可，**切勿**泛域名拦截 `ls.apple.com`，否则会导致 Apple 地图底图加载、地点搜索与沿路规划失效。启用规则后，如系统已有旧网络缓存，配合执行一次「一键刷新定位服务」效果最佳。

---

## 快捷指令

Reloc 提供 4 项 iOS 原生 **Apple 快捷指令（App Intents）**，均支持开关「显示画中画刷新浮窗」并支持 `reloc://` URL Scheme：

| 动作名称 | 功能说明 |
| :--- | :--- |
| **开始虚拟定位** | 弹窗选择收藏地点（或固定某点）→ 启动虚拟外设定位 → 可选拉起刷新倒计时浮窗并跳转系统「定位服务」页清除缓存（同时输出 `prefs:root=Privacy&path=LOCATION`） |
| **开始收藏路线** | 直接加载并启动一条已收藏的轨迹路线，可选弹出刷新浮窗并跳转系统「定位服务」页 |
| **指定坐标定位** | 直接传入任意经纬度（支持 WGS-84 与 GCJ-02）与海拔启动虚拟外设定位，适合 NFC 与自动化联动 |
| **关闭虚拟定位** | 断开虚拟外设通道 → 可选拉起恢复倒计时浮窗并跳转系统「定位服务」页清除残留缓存，快速切回本机真实 GPS |

> 建议在系统设置中将 Reloc 的定位权限设为 **「始终」**，以保证切换至其他 App 或锁屏后的长时后台稳定性。

---

## 从源码构建

### 环境要求

- macOS 与 Xcode
- [XcodeGen](https://github.com/yonaskolb/XcodeGen)（`brew install xcodegen`）

项目采用纯 Swift + Objective-C 实现，无需 Rust 或额外桥接库。

### 1. 准备 MFi-v3 凭据

自行准备有效的 MFi-v3 凭据并放入以下本地路径（已配置 `.gitignore`，请勿提交到仓库）：

- `Reloc/Resources/MFi/certificate.p7b`
- `Reloc/Resources/MFi/identity.pk8`

### 2. 生成工程并构建

```bash
xcodegen generate

xcodebuild build \
  -project Reloc.xcodeproj \
  -scheme Reloc \
  -configuration Release \
  -sdk iphoneos \
  -derivedDataPath build/DerivedData \
  CODE_SIGNING_ALLOWED=NO
```

### 3. 打包未签名 IPA（可选）

```bash
rm -rf build/Payload && mkdir -p build/Payload
ditto build/DerivedData/Build/Products/Release-iphoneos/Reloc.app build/Payload/Reloc.app
(cd build && zip -qr Reloc.ipa Payload)
```

在 Xcode 中配置自己的签名直接安装，或对打包后的 `build/Reloc.ipa` 自行签名安装。应用 Bundle ID 为 `dev.reloc.ios`，显示名称为 `Reloc`。

---

## 常见问题

<details>
<summary><strong>1. 开始定位或停止定位后，系统位置没有立刻切换 / 恢复？</strong></summary>

定位数据进入 `locationd` 后仍可能受到系统筛选与缓存策略影响：

- **开始定位后未切换**：点击首页的 **「一键刷新定位服务」**，按画中画浮窗提示关闭系统「定位服务」7 秒后再重新开启，即可促使系统立即切换到外设定位源。
- **停止定位后仍停留在旧位置**：Reloc 停止时会释放本机外设端点并恢复本机定位；若室内弱信号下系统仍缓存上次位置，使用停止后的刷新流程即可恢复真实定位。
</details>

<details>
<summary><strong>2. 为什么协议日志显示握手 / ACK 成功，但地图位置没有变化？</strong></summary>

iAP2 握手与 NMEA ACK 仅表示数据已成功发送至本机虚拟外设通道，不代表 `locationd` 已采纳该坐标作为当前定位源。请结合首页状态和 **「实测与日志」** 页的 `CoreLocation` 实测数据与 `isProducedByAccessory` 标志判断，必要时执行一次定位服务刷新。
</details>

<details>
<summary><strong>3. 为什么默认 Apple 地图在中国大陆会显示「高德地图」？</strong></summary>

受中国大陆测绘合规要求影响，iOS 原生 `MapKit` 在中国大陆环境下会自动使用高德地图底图与角标。如需无高德字样的纯国际 WGS-84 地图，可在地图右侧图层按钮或 **「设置」** 页切换为 **全球街道图 / OpenStreetMap / 全球卫星图**（全部免 API Key）。
</details>

<details>
<summary><strong>4. 为什么轨迹定位不生效、出发后不动或中途回弹？</strong></summary>

轨迹定位不生效通常由以下两类系统机制引起：

1. **尚未在起点完成外设锁定**：为避免系统还未切换到外设源就空跑路线，Reloc 启动轨迹后会先在起点高频发送 NMEA，直到 `CoreLocation` 实测确认外设来源（`isProducedByAccessory = true` 且与起点误差 `< 25 m`）后才会真正开始沿轨迹推进；若一直提示「等待锁定起点」，请先执行一次定位服务刷新。
2. **iOS 底层 `CLNmeaScreener` 远距离筛查拦截**：`locationd` 在接收外设 NMEA 时，会持续比对手机扫描到的附近 **Wi-Fi（约 15 km 阈值）** 与 **蜂窝基站 / LAC（约 1.4 km ~ 149 km 阈值）**：
   - **本地 15 km 以内轨迹**：正常开启 Wi-Fi 与蜂窝网络即可持续平滑移动；
   - **超过 15 km 的跨城 / 跨国轨迹**：一旦系统扫描到附近 Wi-Fi 或基站与模拟坐标距离过远，后续移动点位会被 `CLNmeaScreener` 拦截并退化为 `@ClxADL` 航位推算冻结或直接回弹到真实位置（此时 Reloc 会自动原地暂停等待重新锁定）。

**解决方法**：模拟距离真实位置 **超过 15 km** 的连续轨迹时，推荐启用 **[远距离防回弹代理规则](#远距离防回弹代理规则)**（在 Surge / Shadowrocket / Loon / Clash / Quantumult X 中 `REJECT` `gs-loc.apple.com` 与 `gs-loc-cn.apple.com`，可保持正常联网）；或开启 **飞行模式** 并在「设置 → 无线局域网」中彻底关闭 Wi-Fi（控制中心关闭仍会扫描），即可稳定持续沿道路移动。
</details>

<details>
<summary><strong>5. 为什么远距离（跨城 / 跨国）定位刷新后仍然不生效？</strong></summary>

画中画浮窗给出的 **7 秒倒计时** 仅是常规近距离场景下的参考时长，**不要完全死守 7 秒提示**：

- 远距离切换坐标时，iOS `locationd` 对本机真实 GNSS、Wi-Fi 与基站融合缓存的保留周期更长，仅关闭 7 秒后立即重新打开，系统仍可能沿用旧缓存并拒绝新的外设坐标。
- **解决方法**：如果重新开启「定位服务」后位置没有切换成功，请**再次关闭系统「定位服务」，耐心等待更长的时间（例如 15–30 秒，必要时可延长至 45–60 秒，或在设置中将画中画刷新倒计时调整为自动 7s/18s 或 15s/30s）后再重新启用**；若依然受附近网络干扰回弹，请启用 **[防回弹代理规则](#远距离防回弹代理规则)**，或在「设置 → 无线局域网」中彻底关闭 Wi-Fi / 开启飞行模式后再试。
</details>

<details>
<summary><strong>6. 为什么不能无限期长时间在后台运行（挂机一段时间后可能中断）？</strong></summary>

Reloc 的本机虚拟外设通道直接运行在 App 进程内，受非越狱 iOS 系统后台管控机制制约，无法像越狱系统守护进程（daemon）一样永久常驻：

1. **系统内存回收（Jetsam）**：在后台挂机期间，若前台使用相机、大型游戏、视频剪辑等高内存占用应用，iOS 会优先清理后台应用进程；一旦 Reloc 被系统终止，虚拟外设通道即刻断开，系统会逐步切回真实 GPS。
2. **后台定位权限与休眠策略**：若未将定位权限设为 **「始终」**，或设备开启了 **低电量模式**、长时间锁屏进入深度休眠，系统（RunningBoard / CoreLocation）会主动挂起或回收后台定位资格。
3. **后台周期性网络重校验**：长时间挂机时，系统 `locationd` 仍会定期通过 Wi-Fi / 蜂窝基站复核位置，远距离坐标可能因此被重新拦截或回弹。

**延长稳定运行时间的建议**：

- 在系统设置中将 Reloc 的定位权限设为 **「始终」** 并保持 **「精确位置」** 开启；
- 远距离（>15 km）长时挂机建议开启 **[防回弹代理规则](#远距离防回弹代理规则)**（屏蔽 `gs-loc.apple.com` 与 `gs-loc-cn.apple.com`）；
- 关闭 **低电量模式**，挂机期间尽量减少切换高内存消耗应用；
- 在设置页开启 **「自然微漂移」**，并可将 NMEA 发送间隔适当调大至 **2.0–3.0 秒** 以降低后台 CPU 唤醒频率与功耗；
- 若会话意外被系统回收，重新打开 Reloc 首页后可直接点击 **「恢复」** 一键续接上次定位。
</details>

<details>
<summary><strong>7. 为什么配置了 <code>gs-loc</code> 代理规则后，远距离定格定位仍可能出现 <code>dead_reckoning_screening_block</code> 并回弹？</strong></summary>

日志中的 `dead_reckoning_screening_block` **不是**运动传感器/陀螺仪检测，而是 `CLNmeaScreener` 拦截外设 NMEA 后，`locationd` 的 `@ClxADL` 航位推算模块在 10–30 秒内滑行、垂直精度持续膨胀（`>= 20 m`）并最终回退真实位置的表现；**无论是定格定位还是轨迹模拟，超过 15 km 都会经过同一套筛查机制**。

代理规则可屏蔽 `locationd` 联网查询新瓦片，但在跨城/跨国场景下仍有三种绕开网络的触发途径：

1. **本机离线缓存**：`locationd` 已在本地持久化缓存常驻地（家/公司）的附近 Wi-Fi BSSID 与基站/LAC 瓦片，断网也能命中；
2. **系统守护进程绕过代理**：`locationd` 属于系统进程，若代理软件未接管系统全局流量，校验请求可能直连；
3. **本机双频 GNSS 信号**：靠近窗边或户外时，本机卫星芯片无需网络即可搜星并与远距离 NMEA 冲突。

**最稳操作建议**：

- **务必前往「设置 → 无线局域网」彻底关闭 Wi-Fi**（仅在控制中心点击关闭只是断开当前连接，后台仍会持续扫描附近 Wi-Fi 触发筛查）；
- 需要最高稳定性时，在室内远离强卫星信号处同时开启 **飞行模式 + 设置内彻底关闭 Wi-Fi**；若缓存极其顽固，可先关闭系统「定位服务」并重启手机一次，开机后再开启 Reloc 并打开定位服务。
</details>

<details>
<summary><strong>8. 自签安装或导入 IPA 时报错损坏 / Bundle ID 不匹配（如 <code>does not match "Reloc.i"</code>）怎么办？</strong></summary>

在 iOS 上直接通过 **Safari** 下载 GitHub Release 中的 `.ipa` 文件时，部分系统版本存在概率性的下载截断/损坏问题，导致导入 AltStore、SideStore、LiveContainer 或其他自签工具时提示安装包损坏或 Bundle ID 不匹配。

- **解决方法**：避免使用 iOS Safari 直接下载 IPA，改用 **Chrome、电脑端浏览器或第三方下载工具** 重新下载，确认文件完整后再导入签名工具安装。
</details>

<details>
<summary><strong>9. 为什么「一键刷新」跳转到了设置首页而不是「定位服务」？可以全自动开关定位吗？</strong></summary>

- **无法自动开关定位服务**：iOS 沙盒严格禁止未越狱第三方 App 修改系统的「定位服务」总开关，因此每次切换远距离坐标或清除顽固缓存时仍需手动开关一次。
- **无法直接从 App 跳进子菜单**：iOS 18 及更新系统限制第三方 App 直接打开 `App-Prefs:` / `prefs:` 深度链接，因此 App 内按钮只能跳转到系统设置。
- **一步直达方案**：使用 Reloc 内置的 **Apple 快捷指令**（或在 **「设置 → 快捷指令」** 一键复制 `prefs:root=Privacy&path=LOCATION`），在系统「快捷指令」App 中配合「打开 URL」动作即可一步直达「隐私与安全性 → 定位服务」。
</deta
````


### 5. f-ck_data_brokers

- **source:** github
- **source_id:** 1473500322
- **name:** gary23w/f-ck_data_brokers
- **title:** f-ck_data_brokers
#### Description

```
f*ck_data_brokers.py is a free, open-source Python script that sends opt-out and deletion requests to data brokers on your behalf.
```

- **url:** https://github.com/gary23w/f-ck_data_brokers
- **stars:** 3987
- **forks:** 388
- **language:** Python
- **topics:** ["ccpa", "cli", "data-brokers", "data-deletion", "gdpr", "lgpd", "mcp", "mcp-server", "opt-out", "personal-data", "pipeda", "privacy", "privacy-tools", "python"]
- **created_at:** 2026-11-26T17:53:07Z
- **updated_at:** 2026-12-02T18:23:37Z
- **pushed_at:** 2026-12-02T16:00:25Z
- **collected_at:** "2026-12-02 18:25:05.166398+00:00"
#### Readme

````
<a href="https://madebyhuman.iamjarl.com"><img src="https://madebyhuman.iamjarl.com/badges/made-white.svg" alt="Made by Human" width="180" height="60"></a>

# f*ck_data_brokers.py

[![Tests](https://github.com/gary23w/f-ck_data_brokers/actions/workflows/tests.yml/badge.svg)](https://github.com/gary23w/f-ck_data_brokers/actions/workflows/tests.yml)
[![Stars](https://img.shields.io/github/stars/gary23w/f-ck_data_brokers?style=flat)](https://github.com/gary23w/f-ck_data_brokers/stargazers)
[![Forks](https://img.shields.io/github/forks/gary23w/f-ck_data_brokers?style=flat)](https://github.com/gary23w/f-ck_data_brokers/forks)
[![License](https://img.shields.io/github/license/gary23w/f-ck_data_brokers)](LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/gary23w/f-ck_data_brokers)](https://github.com/gary23w/f-ck_data_brokers/commits/main)

[![Join the Agent Garrett Discord](https://img.shields.io/badge/Discord-Join%20Agent%20Garrett-5865F2?logo=discord&logoColor=white)](https://agent.garrettstimpson.ca/discord)

[![f-ck_data_brokers MCP server](https://glama.ai/mcp/servers/gary23w/f-ck_data_brokers/badges/score.svg)](https://glama.ai/mcp/servers/gary23w/f-ck_data_brokers)

> **Free and open source, for anyone to use. By using it you accept the [policy](policy.md):** you send the letters and you are responsible for them. The people who make this tool are not responsible for how anyone uses it.

I remove people's data from data brokers. It is one of my main part-time jobs, and it has been a wild ride.

All I want to do is help people. In the world of AI, that has become next to impossible. From where I sit, data brokers have ramped up production almost 1000x since GPT-4 came out. Every scraper got smarter, every profile got fatter, and every "people search" site got a hundred cousins.

Then it hit me: I do not have a trillion dollars. By my rough estimate that is what it would cost in compute to clean up everyone's data for them, properly and automatically. I cannot do it for everyone.

I am fed up with what everyone is put through. So here is my response:

**`f*ck_data_brokers.py`**

One Python file. No dependencies. Free. It runs on your computer, keeps your details on your computer, and makes data brokers delete you.

## Star this repository

Every star is one more person these companies have to answer. The more stars, the sooner they learn their lesson.

It costs you one click. It costs them a compliance department.

## The platinum option: let Agent Garrett do it

This tool is free and always will be. It is also work: nearly 900 companies, their excuses, their forms, their silence, and then next month they collect you again.

[Agent Garrett](https://agent.garrettstimpson.ca/remove) is the service I built to do all of it for you. Set it and forget it (you can do it for free with this tool if you cannot afford the subscription!).

**Persistence is guaranteed.** Agent Garrett does not get bored, does not get tired and does not take "use our form" for an answer. A broker can stall a person. It cannot outlast a machine that never stops asking, and that is how removal happens: not with one letter, but with the one that never stops coming.

## Who these people are

Data brokers are companies you have never heard of. They collect your name, your address, your phone number, your relatives and your habits, without asking. They sell all of it to anyone with a credit card. Then they write "we value your privacy" at the bottom of the page and expect you to keep a straight face.

More than 700 of them signed a government registry admitting, in writing, that selling people is their business. That makes them very easy to find.

## What this does to them

1. Gets the list of registered data brokers. All 600 and more.
2. Writes each one a real legal deletion and opt-out letter in your name, quoting the law where you live.
3. Sends the letters from your own free mailbox, or hands them to you ready to send.
4. Reads what they write back and tells you which excuse it is and what to answer.
5. Chases the ones that go quiet and tells you where to file a complaint about the ones that refuse.

The tool is rude about data brokers. The letters are not. They are firm, correct and legal, because the goal is to leave a broker with nothing to hide behind.

## What you need

- Python 3.8 or newer. Check with `python --version`. If you do not have it, get it free from [python.org](https://www.python.org/downloads/).
- An email address. A free one is fine.

That is all. No account, no subscription, no AI required.

## Use it without AI

Download `fuck_data_brokers.py`, open a terminal in that folder, and run:

```
python fuck_data_brokers.py
```

You get a menu. Go down the list:

1. **Tell it who you are.** Name, email, city, and where you live. No street address, no birthday, no ID. Brokers get the minimum.
2. **Get the list of data brokers.**
3. **Write the deletion letters.** It writes 20 at a time.
4. **Send them.** See below.
5. Come back when a broker answers, and pick **A broker answered. What now?** Paste the reply. It tells you what they are up to and writes your answer.
6. Now and then, pick **Chase the quiet ones**. They will be quiet. They are counting on you giving up.

Every menu item is also a command, if you prefer: `python fuck_data_brokers.py --help`.

**Or install it** with pip, lists included:

```
pip install fuck-data-brokers
```

Then type `fuck-data-brokers` wherever this page says `python fuck_data_brokers.py`. Update with `pip install -U fuck-data-brokers`.

## Sending the letters, for free

You do not need to pay for an email service. Pick whichever is easier.

**The send page (no setup at all).** After writing letters, the tool gives you a page called `send.html`. Open it in your browser. Each letter has a button that opens it in your email, already addressed and written. Press send. Next. If the button does not open your email, the page also has copy buttons for the address, the subject and the letter. When you are done, run `python fuck_data_brokers.py sent all` so the clock starts.

**Let the tool send them.** Run `python fuck_data_brokers.py send`. It sends through your own mailbox and knows the settings for Gmail, Outlook, Yahoo and iCloud. It asks for an *app password*, which you create in your email account's security settings after turning on two-step sign-in. The password is used once and never saved.

A separate free address just for this is a good idea. Their replies stay out of your real inbox.

## Put it on a schedule

One command does everything that needs no decision from you:

```
python fuck_data_brokers.py auto
```

It refreshes the broker list, writes the next 20 letters, writes reminders for brokers that are late, and rebuilds your send page. Run it as often as you like; it never writes to the same broker twice. Add `--send` and it also sends, using the app password in the `FDB_SMTP_PASS` environment variable.

Run it once a week and the whole list is covered in a few months without you thinking about it. On Linux or macOS, add a line to your crontab. On Windows, create a weekly task in Task Scheduler that runs the same command.

```
0 9 * * 1  python3 /path/to/fuck_data_brokers.py auto
```

It can read the replies too. `python fuck_data_brokers.py inbox`, or `auto --inbox`, signs in to your mailbox with the same app password, only looks, and acts only on mail from the broker's own domain that names your request. No app password? Paste each reply into `reply`.

## When a broker says "use our form"

Some will not act on an email. They want you on their web form, behind a CAPTCHA, because a company that scrapes the internet with bots would like to be sure you are not a bot.

Run `python fuck_data_brokers.py forms`. You get a page with a link to each broker's own form and copy buttons for exactly what to paste. You fill it in, you do the CAPTCHA, you press submit. Then tell the tool: `python fuck_data_brokers.py sent req-1a2b3c4d`.

If a form demands a photo of your ID, close the tab. They sell personal data. They are not getting more of it from you.

Then tell the tool, so the request does not die there:

```
python fuck_data_brokers.py noid req-1a2b3c4d
```

The request carries on in writing without the form. See [What happens when I refuse to send ID?](#what-happens-when-i-refuse-to-send-id)

## Use it with your AI

The tool is also an MCP server, so an AI assistant that supports MCP can do the boring part for you. Add this to your AI app's MCP settings, with the real path to the file:

```json
{
  "mcpServers": {
    "fuck_data_brokers": {
      "command": "python",
      "args": ["/path/to/fuck_data_brokers.py", "mcp"]
    }
  }
}
```

Then say: *"Use fuck_data_brokers to get me deleted from data brokers."*

Your AI will ask who you are, fetch the broker list, write the letters, read the replies you give it, and write the answers. It is told to ask you before sending anything, never to invent your details, never to send an ID, and never to click a link from a broker.

If your AI has a browser, it can fill in a broker's form while you watch. You still do the CAPTCHA and press submit yourself.

They used AI to build a file on you. Use AI to make them delete it.

## What the excuses mean

| They say | It means | The tool does |
|---|---|---|
| "Your data has been deleted" | They say it is done | Closes the request |
| "We found no records" | They hold nothing on you | Closes the request |
| "We received your request" | A robot said hello | Keeps the clock running |
| "Please send your ID" | A seller of personal data wants more personal data | Writes a refusal |
| "Use our form" | They prefer a CAPTCHA to a letter | Puts it on your forms page |
| "Click this link to confirm" | Maybe real, maybe not | Tells you to check where the link goes; never clicks it |
| "We need more details" | Same trick, different wording | Writes a refusal |
| "We cannot process this" | They refused and hoped you would go away | Writes one answer, then a final notice |

A broker that refuses twice gets a final notice with seven days to act. After that, the tool tells you which privacy regulator takes complaints for your law and how to file. Regulators read those.

## What it will never do

- Send your street address, your birthday or your ID.
- Click a link in a broker's email.
- Get past a CAPTCHA for you.
- Write to a broker twice with the same request.
- Tell you that you are deleted when all it knows is that a letter was sent.

## Where it works

The letter quotes the law of the place you live. You pick it once, in setup.

| You live in | The letter quotes | Who takes complaints |
|---|---|---|
| California | California Consumer Privacy Act | California Privacy Protection Agency |
| Another US state | Your state's privacy law | Your state attorney general |
| Canada, outside Quebec | PIPEDA | Office of the Privacy Commissioner of Canada |
| Quebec | Law 25 | Commission d'accès à l'information |
| European Union, Norway, Iceland or Liechtenstein | GDPR, Articles 17 and 21 | Your national data protection authority |
| United Kingdom | UK GDPR | Information Commissioner's Office |
| Brazil | LGPD, Article 18 | ANPD |
| Australia | Privacy Act 1988, Australian Privacy Principles 7 and 11 | Office of the Australian Information Commissioner |
| Switzerland | Federal Act on Data Protection, Articles 25, 30 and 32 | Federal Data Protection and Information Commissioner |
| Mexico | LFPDPPP, Articles 7 and 24 | Secretaría Anticorrupción y Buen Gobierno |
| South Africa | POPIA, sections 11 and 24 | Information Regulator |
| Japan | Act on the Protection of Personal Information, Articles 27 and 35 | Personal Information Protection Commission |
| Chile | Law 19.628, Articles 3, 4 and 12 | A civil court (Chile's data protection agency starts in October 2027) |
| Argentina | Law 25,326, Articles 16 and 27 | Agencia de Acceso a la Información Pública |
| Colombia | Law 1581 of 20
````


## Hacker News (5 items)

### 1. Amazon Ergo: A fast, cost-effective open-weights model

- **source:** Hacker News
- **source_id:** 50718402
- **title:** Amazon Ergo: A fast, cost-effective open-weights model
- **url:** https://www.aboutamazon.com/amazon-ergo
- **points:** 1735
- **comments:** 670
- **published_at:** 1796147550
- **collected_at:** "2026-12-02 18:25:06.872416+00:00"
#### Article Text

```
Today we are introducing Amazon Ergo, an agentic reasoning model built for real-world work. We’ve designed Ergo to excel at enterprise agent and software development work while being one of the fastest and lowest-cost models available today.
We’re also excited to be releasing Ergo as a fully open-weights model. Customers have told us that open-weights put them in control of their AI, whether they want to run a model on their own hardware or customize it with their own data. With Ergo, users get a highly capable model along with the control and flexibility of open-weights.
Ergo performs strongly on common agentic benchmarks, such as DeepSWE, AutomationBench-AA, and Terminal-Bench Science 0.1. It ranks first among U.S. open-weights models on all seven coding benchmarks we report, and first or second among all the open-weights models we compare against.
We’ve also tested Ergo on real-world tasks drawn from across Amazon’s businesses, ranging from retail to chip design. These are held-out tasks: their data is kept out of training, so we believe they are the most objective measure of how Ergo will perform on the varied, real problems customers use AI to solve. On this held-out set, Ergo outperforms every open-weights model we tested, as well as the previous generation of proprietary models, GPT-5.5 and Opus 4.8.
Benchmark results
Among open-weights models, Ergo ranks first across our held-out evals and competitively on public coding benchmarks like DeepSWE, AutomationBench-AA and Terminal-Bench Science 0.1.
We compare Ergo with leading open-weights models and, for reference, with current- and previous-generation closed models.
Ergo is also faster and cheaper per task. On AI SWE, it averages 14.3 minutes and $1.41 per task: 50% faster than Kimi K3.1 Pro, at about 10% lower cost.
Ergo at work
Ergo can carry out long, multi-step tasks autonomously: it explores the problem, verifies its work, and stops once the task is complete. Engineers can hand it a design document and get a working feature, researchers and educators can turn an idea into an interactive demo in minutes, and analysts and legal teams can have it check documents against a policy or uncover errors hidden in their data. In the examples below, working from a single prompt with no human input, Ergo wrote a complete chess game with a computer opponent, rendered starlight bending around a black hole, and triaged a weekend’s worth of customer support email.
Built for speed
Ergo runs at over 400 output tokens per second on Amazon Bedrock, where it is served on AWS Trainium3. That’s more than twice as fast as comparable models. It costs $1 per million input tokens and $3 per million output tokens, a fraction of the cost of models with similar capabilities. Ergo’s speed comes from co-designing the model, hardware, and software.
Turbo mode. Ergo can also run on Trainium3SR, which pairs Trainium3 with a specialized SRAM-based chip designed to take on work from the token generation phase of inference. Running on both chips, Ergo reaches 2,200 output tokens per second, nearly 5x its already industry-leading standard speed. Turbo mode is available in limited preview, and its pricing will be announced later.
How we built Ergo
We built the infrastructure behind Ergo from scratch in 11 months, allowing us to scale pretraining, data, and post-training. Ergo was pretrained on large GPU clusters on AWS and post-trained on a mix of accelerators, including Trainium. Our pretraining infrastructure is fault-tolerant and bitwise deterministic, achieving 96% goodput throughout pretraining.
Architecture
Ergo is a mixture-of-experts transformer. Each token passes through only a small part of the network, so the model has 1.1 trillion parameters in total but uses only 55 billion of them for each token.
Compute efficiency
Compute is one of the largest costs of building a frontier model. By our estimate, Ergo’s base model is 19.6 times as efficient as Kimi K2 Base on code, and 5.9 times as efficient on documents.
How we measure it. Efficiency is defined as the ratio of compute necessary to achieve a fixed loss (in nats per byte, NPB). We measure loss on two held-out datasets: code, from a snapshot that predates widespread use of AI coding agents, and documents. Neither is publicly available, and both were deduplicated against Ergo’s training data.
With much less training compute, Ergo’s base model has lower loss on code than every model we scored from other labs, including the post-trained Kimi K3.1 Pro and Kimi K3 (0.1559 vs 0.1564 NPB), and is 0.0002 behind Kimi K3 on documents.
Scaling ladder
We used scaling laws to predict the performance of our largest models by fitting against a ladder of smaller ones. Our intermediate and largest models match the prediction almost exactly, indicating near-perfect extrapolation even over two orders of magnitude more training compute. We achieved this through research into architecture, optimization, and data methods that stabilize training, resulting in a pretraining run with no loss spikes from start to finish.
Safety and privacy
Ergo is built to work as a coding agent, and an agent that can run commands can also delete files or expose credentials. We evaluated Ergo before release in three areas: harmful content, agentic behavior, and privacy. In each area we tested both sides: that Ergo declines what it should, and that it still helps with legitimate requests.
In our tests, Ergo consistently declines requests for harmful content, including requests disguised as role-play, fiction, or claimed authority, while still answering legitimate questions on sensitive topics. In sandboxed agentic scenarios, we checked that it stops and asks before a dangerous action and simply does the work when a request is safe. Ergo is trained to be resistant to malicious instructions planted in the content it reads. We also checked that it avoids outputting private information about people. These behaviors are enabled by safety-focused scaling: data curation and processing in pretraining and safety post-training. In addition, we worked with specialized firms to evaluate Ergo under Amazon’s Frontier Model Safety Framework, including on Offensive Cyberoperations, Chemical, Biological, Radiological and Nuclear (CBRN) capabilities, Loss of Control, and Harmful Manipulation. You can read more about our approach to evaluations in Ergo’s AI Service Card and our upcoming Frontier Model Safety Report.
Privacy on Amazon Bedrock. On Bedrock, Ergo runs with zero data retention: Amazon does not store your prompts or outputs, and your data is never used to train models. It runs on infrastructure built on the AWS Nitro System, with zero operator access. Amazon Bedrock Guardrails add another optional layer of protection.
Self-hosted deployments. Because the weights are open, customers who fine-tune or self-host Ergo are responsible for evaluating and safeguarding their own deployments, including protecting their own runtime data, and applying appropriate runtime controls.
License
Ergo’s weights are available under the Amazon Ergo Open-Weights License. The license is free of charge. You can run, fine-tune, modify, and redistribute Ergo, and build it into commercial products, as long as you follow the acceptable use policy.
What's next
Ergo is the first step on our path to safe frontier intelligence. We are still early on the scaling trajectory, and we will continue to train larger and more capable models.
Read more on the Amazon Ergo product page, or get started today on Amazon Bedrock. Ergo will be available in Kiro today.
Latest stories from AWS re:Invent
```


### 2. Cryptopocalypse

- **source:** Hacker News
- **source_id:** 50716305
- **title:** Cryptopocalypse
- **url:** https://www.argmin.net/p/cryptopocalypse
- **points:** 741
- **comments:** 411
- **published_at:** 1796139469
- **collected_at:** "2026-12-02 18:25:06.814411+00:00"
#### Article Text

```
Hi there, argmin readers. Today’s post is about quantum computing, cryptography, and AI fearmongering. Someone page Neal Stephenson.
32 years ago, Peter Shor presented a world-changing breakthrough in the theory of computing, showing that the problems of integer factorization and discrete logarithm could be solved efficiently on a quantum computer. Now, quantum computers did not exist, but the concept had been floating around in interdisciplinary engineering circles. Inspired by the laws of quantum mechanics, quantum computer scientists modeled bits as Schroedinger cats. They envisioned logical operations, like AND and OR, as physical interactions between the cats. These quantum gates could be combined to build a complex web of states where the cats are combinatorially dead and alive. With this imaginary computing tool, Shor showed you could solve these tricky edge-case problems in NP intersect coNP. His paper meant that RSA, a method from 1977 used to encrypt data on the internet by assuming factoring integers was very hard, could be easily broken if we ever built a quantum computer.
32 years later, we’re still using RSA.
That’s because quantum computers don’t exist. Yes, a bunch of startups offer quantum snake oil to you from cloud providers, but those computers don’t do anything useful at all. Quantum computer engineers have never factored a number larger than 15 with a quantum computer.1 There are many reasons we don’t yet have a quantum computer, and plenty of people think we’ll never have one.2 I’m not against people trying to build one to prove the skeptics wrong. In trying to do the impossible, we learn a lot of important things along the way. In trying to build quantum computers, we have already learned a lot about engineering quantum systems and about the interplay between quantum mechanics and thermodynamics. Research is good! But I’m also not frightened by the prospect of a quantum computer destroying encryption systems.
Now, I could bore you with more complexity theory today and tell you about the class BQP, which is the set of goofy number theory problems solvable with a hypothetical quantum computer. But I’d rather discuss the irresponsible actions of AI companies, cryptocurrency peddlers, and theoretical computer scientists this last week.
On Thanksgiving (November 26), quantum computing blogger turned AI doomsday preacher Scott Aaronson released a post with the title
HOLY SHIT HOLY SHIT HOLY SHIT HOLY SHIT
He described a dinner party where he and his friends read abstracts of new theory papers by OpenAI that resolved a bunch of problems in theoretical computer science. In the middle of this hyperventilation, he wrote a sentence about cryptography: “I’m virtually certain, from multiple reliable sources, that the AI labs are now sitting on one or more bombshells in that area.”3
This started a whisper campaign on the internet. On Friday, someone tweeted that rumors said one of the AI companies had cracked 2048-bit RSA. On Saturday, I posted what I thought was a funny tweet about complexity classes, and paranoid androids started pleading with Grok to tell them they’d be safe. That same day, the Guardian parroted Aaronson’s claims, writing that AI companies were “sitting on ‘bombshell’ revelations that could cause global chaos, experts believe.” On Sunday, Elon Musk endorsed the RSA rumor. If this were true, we’d face a period of incredible computational turmoil, forcing us to rapidly switch to some post-public-key encryption world.
Finally, on Monday, Anthropic released the actual result. The bombshell was a pure theory result that shouldn’t even be a big deal in theoretical cryptography. It was a galactic quasipolynomial-time quantum algorithm for a very particular proposed post-quantum encryption scheme. Galactic means it would require a computer that uses more bits than atoms in the universe. Quasipolynomial means it runs slower than polynomial time for all polynomials.4 Quantum means it has to run on a quantum computer. Quantum computers don’t exist.
This is a total nothing result. It was “surprising” because the encryption scheme it broke was supposed to be impervious to quantum computers. Technically, the scheme is still impervious to quantum computers because the algorithm requires a quantum computer larger than the universe, and quantum computers don’t exist.
To reiterate, Peter Shor published a non-galactic quadratic-time quantum algorithm to break RSA 32 years ago. The world didn’t end. Just because Anthropic has started working on cryptography doesn’t mean the world will end now. Moronic AI toadies will take to Twitter to inform us how this is the worst AI will ever be at cryptography. That’s fine. But also, quantum computers don’t exist.
The breathless rumormill started after arrogant Anthropic employees presented their “bombshell” to a group of cryptography experts and cryptocurrency swindlers at a conference at MIT on November 16. Knowing what we know now, there was absolutely no need to embargo these results. They could have posted this paper to arXiv or GitHub and bragged on Twitter, and nothing would have happened. Instead, Anthropic and their cryptographer friends let the rumors run amok, causing unnecessary panic. This company loves to tell us that they care deeply about safety and has deep connections to the rationalist community that constantly warns about infohazards. They clearly know better. And they also clearly haven’t figured out how to assemble a competent communications team.
What a ridiculous world we live in. Anthropic ran a scare campaign around four useless crypto theory papers while their madman employee Levent Alpoge just casually dropped a proof of the Riemann Hypothesis on Twitter. The company consistently displays shady, arrogant, dangerous behavior. And its stock is going through the moon. This childish behavior is rewarded, and it’s what we should by now expect from these AI companies. Anthropic the AI company is the true AI safety threat. And our society is in a very bad position with said company having as much power as it does.
In 2026, a group claimed to have factored 21, but they did so only by cooking the circuit in advance, knowing that 21=3x7.
I’m one of them, but even though I wrote my master’s thesis on quantum computing, I don’t care enough to have internet fights about this.
Can we please stop calling these companies “labs?” They are trillion-dollar corporations filled with bad actors.
Technically speaking, quasipolynomial means the running time scales like
To get a handle on what that means, use my friend Dimitris Papailiopoulos’s rule of thumb: if n^(log n) is quasi-polynomial, then 2^(log2 n) is quasi-constant. Any polynomial, no matter the degree, is quasi-constant!
```


### 3. Ty 1.0: Fast Python type checker and language server

- **source:** Hacker News
- **source_id:** 50717444
- **title:** Ty 1.0: Fast Python type checker and language server
- **url:** https://astral.sh/blog/ty-1.0
- **points:** 700
- **comments:** 152
- **published_at:** 1796144120
- **collected_at:** "2026-12-02 18:25:06.468006+00:00"
#### Article Text

```
TL;DR: ty is an extremely fast Python type checker and
language server, written in Rust, and designed as an alternative to tools like mypy, Pyright, and
Pyrefly.
ty is now the default and most widely-deployed type checker at
OpenAI, providing coverage for many millions of lines of critical Python. Internally, migrating to
ty resulted in a median 24x speedup and 73% reduction in peak memory usage.
We’re ready to recommend it for production use, for all users.
At Astral, we build high-performance developer tools for the Python ecosystem. We're best known for
uv, our Python package manager, and
Ruff, our linter and formatter.
Today, we're announcing the 1.0 release of ty, an extremely fast
Python type checker and language server, written in Rust.
You can install ty today with uv tool install ty@latest, or via our
VS Code extension.
Like the rest of the Astral toolchain, ty was built with an
obsessive focus on performance.
In our benchmarks, ty was the fastest type checker on 16 out of 18 ecosystem projects: 1.46x faster
than Pyrefly and 3.56x faster than Zuban (both written in Rust), by geometric mean.
ty’s architecture is built around "incrementality", which makes live updates extremely fast in the
context of an editor or long-lived process. (In the future, we plan to leverage this incrementality
to power workflows beyond the editor.)
In our editor benchmarks, ty was the fastest language server on 14 out of 17 ecosystem projects
(7.73x faster than Pyrefly, and 3.22x faster than Zuban).
ty has grown rapidly over the past few months (despite its Beta status), with adoption in widely
used projects like FastAPI and tox.
In a November audit of the 25,000 most-downloaded PyPI packages, 11.6% of repositories with a type
checker used ty, placing it third behind mypy and Pyright. Among those repositories created in the
last year, 22.6% used ty, 26.0% used Pyright, and 62.9% used mypy.
ty takes a novel approach to Python typing based on gradual and set-theoretic typing. It’s our
belief that this foundation will enable us to build more than a “faster type checker.” We want to
build a better type checker, and one that can co-evolve with Python’s type system.
On the Python typing conformance suite, an imperfect proxy for real-world correctness, ty now
records just 14 false positives and 13 false negatives, down from 224 and 405 at the Beta release.
(For comparison, mypy reports 190 false positives and 109 false negatives.)
The 1.0 release includes extensive improvements to core type checking, including a novel generics
solver and support for extensive bidirectional inference. Of the eight type checkers we tested, only
ty both reported the misspelled key below and accepted the function after we corrected it.
For a more extreme example, consider satisfies_all, which conjoins an arbitrary number of
predicates. ty infers that valid_batch needs an input that has a length and yields integers,
accepting [1, 2, 3] and rejecting iter([1, 2, 3]).
Mypy infers Never for the conjoined predicates’ input and rejects both calls. Pyright infers
Sized from large_enough and flags the call to satisfies_all. Pyrefly infers
Sized | Iterable[int] and accepts the iterator, which fails at runtime.
We’ve also added opt-in return type inference for functions without return annotations. In the
example below, decode checks that a log record has an id before returning it. ty carries that
information to the caller, so it accepts record.id.
With return type inference enabled, Pyright, Pyrefly, and Zuban infer LogRecord and flag the
access to record.id. Mypy infers Any.
In the Beta announcement, we highlighted our best-in-class diagnostic
system and editor integrations. A single ty diagnostic can connect a warning to its cause, even
across files, and suggest a fix.
In 1.0, we also support applying those fixes automatically via ty check --fix.
When migrating an existing project, you can now run ty check --add-ignore to add suppression
comments in one pass.
Alternatively, configure a
diagnostic baseline and run
ty check --update-baseline to record existing diagnostics in a separate file. Commit that file,
and CI can flag new errors while you fix existing diagnostics over time.
In our uv and ty integration announcement, we introduced
support for type checking standalone Python scripts that declare their dependencies and Python
requirements through inline metadata (PEP 723).
By integrating with uv, ty can automatically prepare a separate environment for each script,
allowing you to check an entire project and its scripts together, even when they require different
Python versions or conflicting dependencies. The same integration powers completions, code
navigation, and diagnostics in your editor.
With the 1.0 release, this integration is available in preview
and can now be enabled directly in your ty configuration with project-manager.script = "uv".
Finally, we’ve made ty stricter in some places and more permissive in others.
For example, ty now infers more precise types for containers and attributes without annotations,
enabling it to catch errors even in lightly typed code.
We've also relaxed some of the rules for narrowing types after checks like isinstance, so common
Python patterns need fewer casts or annotations.
In the example below, the parameter is annotated as Term | list[Term]. After
isinstance(terms, list), we’d usually expect each item to be a Term. But a subclass of Term
could also inherit from list[str], so the list could contain strings. ty now accepts term.text
by default and flags the access when strict generic narrowing is enabled.
These changes were informed by iterating with users and reviewing real projects in the ecosystem,
balancing precision and usefulness with soundness. For users who want to prioritize soundness, ty
offers opt-in settings like
strict generic narrowing
that often go beyond what other type checkers support.
Similarly, ty supports many of the type-enforcement rules popular in mypy’s strict mode, sometimes
going further. For example, ty can warn when a function returns Any, including partially-Any
cases that mypy’s warn-return-any misses:
ty is the most technically ambitious project I have ever worked on. Our goal was to build something
genuinely new: an architecture designed around fine-grained incrementality, a novel application of
gradual and set-theoretic typing to Python, and a foundation for entirely new kinds of developer
tools. I feel immense pride in the core team as we ship 1.0 (Alex, Andrew, Aria, Carl, David, Dhruv,
Doug, Ibraheem, Jack, Lérè, Micha, and Shunsuke).
As in the Beta release, our immediate priority from here is supporting users as they adopt ty.
Now that we’ve built the core of our type checker, though, we can start exploring its broader
applications: type-aware linting, dead-code elimination, unused dependency analysis, type-aware test
selection, and more.
We want to make Python the most productive version of itself. And with ty, we can power an entirely
new set of tools and capabilities for the language based on the most sophisticated Python type
engine in the world.
Just as with Ruff and uv, our commitment from here is that ty will get significantly better every
week by working closely with our users. Thank you for building with us.
```


### 4. Advent of Code 2026

- **source:** Hacker News
- **source_id:** 50698717
- **title:** Advent of Code 2026
- **url:** https://adventofcode.com/
- **points:** 678
- **comments:** 651
- **published_at:** 1796039570
- **collected_at:** "2026-12-02 18:25:07.075187+00:00"
#### Article Text

```
ASI - AI software that orchestrates critical infrastructure and defense. Fast track your application: asi.com/squawk
  -    _||    -   __       - ///////  ///////// #       
      /__\       /__\   -   ///////  ///////// #@   1 **
.--_T |_n|  /\   |_n|      ///////  ///////// ###       
'o-OO\IIIII/__\IIIIIIIIIIIIIIIIIIIIIIIIIIIIIII/##
||_     *  |n_|      -     ////////// ____ ###H##       
/__\    |         -    -  ////////// /|XX|\ ##H##   2 **
|_n|     /\              //////////  |_[]_| #@H@#       
        /__\                      ###@####@###H##
        |__|                     IIIIIIIIIIIII\##       
                                 #######@###@###@   3
                                   #@#####
```


### 5. Don't Trust People Who Talk Like This

- **source:** Hacker News
- **source_id:** 50728302
- **title:** Don't Trust People Who Talk Like This
- **url:** https://www.honest-broker.com/p/dont-trust-people-who-talk-like-this
- **points:** 670
- **comments:** 311
- **published_at:** 1796215043
- **collected_at:** "2026-12-02 18:25:07.048920+00:00"
#### Article Text

```
A few days ago, David Ellison took control of Warner Bros for $111 billion—and is now merging it into Paramount (which he acquired back in 2024). But he needed some help from Dad to make this happen. Tech titan Larry Ellison gave personal guarantees to the tune of $40 billion in order to seal the deal.
As a result, this son of a Silicon Valley CEO is now the most powerful person in Hollywood. So I watched with interest when David Ellison appeared on CNBC to talk about his plans for the future.
I’m still in a state of shock—because he speaks a language that, a few years ago, nobody in the creative community would even have understood.
You might think that Ellison would talk about making great movies or bringing audiences back to theaters—or, at a minimum, creating entertainment for the masses, if not something more artistic.
But that’s not what he has in mind.
Please support my work—by taking out a premium subscription for just $6 per month.
Instead Ellison boasts: “We are positioned to win in every single vertical that we operate in….We have the greatest content engine with marquee intellectual properties. You’re immediately getting to scale in streaming” he adds; and then there’s his “incredibly profitable linear portfolio.”
Of course, it wasn’t easy to get to this point. Ellison recalled his previous visit to CNBC. “We launched the hostile on your show,” he tells the host, “so coming full circle today is quite remarkable.”
Have people in the creative world ever talked like this? Did Picasso win in every vertical? Did Shakespeare brag about his “content engine”? Did Beethoven ever achieve a “profitable linear portfolio”?
But those saps were losers by today’s standards. Maybe they should have launched a hostile, instead of wasting so much time on their craft.
I still remember the first time I heard someone describe different vocations and livelihoods as verticals. That was right before the dotcom bubble burst, and I’d been called in to help a web business that, a few weeks later, went broke. The people who spoke in such a cavalier way were soon unemployed.
I felt sorry for them. But I viewed that obfuscating way of speech as a contributor to the problems that brought them down. I still feel that way. I just can’t trust people who talk like this. It’s like they just took a Voight-Kampff test, and failed miserably. I fear I’m talking to replicants, not human beings.
Judging by the news stories out of Hollywood, there are a lot of replicants in the film business nowadays.
On the other hand, I’ve talked to hundreds (or maybe thousands) of artistic people over the years. Against long odds, they somehow manage to make a living in creative pursuits. That is their vertical, so to speak. Sometimes they don’t even want to talk about how creativity happens—it seems almost magical, and the process is very fragile, even for the greatest artists.
Just talking about it puts it at risk. You got blessed with a gift—maybe a hit song, or an inspired poem, or something else of that sort—and if you deal it with too glibly, it might never come back. So it’s best not to boast or strut, and instead just focus on your craft.
“Did Picasso win in every vertical? Did Shakespeare brag about his ‘content engine’? Did Beethoven ever achieve a ‘profitable linear portfolio’?”
But when people like this do speak about creativity, they treat it with reverence.
Shakespeare called the creative process a “fine frenzy.” Plato described it as a “form of possession or madness.” But the most common way of explaining this inspiration, over the centuries, has been to assign credit to a divine woman known as the Muse.
- More than 2,500 years ago, Hesiod helped invent Western poetry, and he happily told people how it happened. Goddesses appeared to him and, in his own words, “they taught Hesiod glorious song while he was shepherding his lambs.”
- The first poet in English, Cædmon, had a similar experience. He was illiterate, but he had a visitation during a dream—and was thus able to create “poetical expressions of much sweetness and humility.”
- Even in modern times, poet Robert Graves continued to insist that the Muse was real, and he had firsthand experience of her existence.
I could give many other examples, and I have devoted a lot of effort to studying this magical process. I’ve learned, along the way, that a surprising number of hit songs were composed during dreams—just like Cædmon’s. Not long ago, I thought Robert Graves was crazy for talking about the Muses as if they were real, but I don’t mock him anymore.
That world of magic and inspiration is under attack now, assaulted by the over-rationalization of the overseers. So you will look in vain for an entertainment industry CEO who embraces the “sweetness and humility” that actually define the creative process.
But I can’t just blame David Ellison, because he’s not alone. Business and finance jargon is now the only language spoken among the people who make the final decisions on almost every aesthetic or artistic matter.
So when the head of Warner Bros music gets asked about AI, he describes it as “an incredible value creation opportunity.” Say what? But at least that’s better than the CEO who praised AI’s ability to “eliminate lower-value human capital.”
The brutal reality is that we have reached the stage where artistry can be discussed without any consideration of the artist—who is now an inconvenience in the value chain.
And that value chain is all that matters anymore.
Barbara Broccoli, whose family long controlled the James Bond films, was horrified when an Amazon exec described these cherished movies as content. She walked away from the meeting in a huff, griping that “these people are fucking idiots.”
But Broccoli eventually sold out total control to Amazon. The money was too good to turn down. And that was one more victory for tech and web interests in their takeover of the creative world.
I’m not naive. I know that movie studios and record labels have never been perfect. The bosses are often greedy or sometimes outright criminals. But even the gangsters knew that art isn’t content.
There was a day when the mob ran the big music venues. But Al Capone treated the musicians with respect—he knew that they were special people with gifts. They weren’t just a content engine for his linear portfolio (and, in his case, a highly liquid portfolio).
I ran a record label for a short period in my twenties. Dealing with record distributors was a royal pain—it was like negotiating with Tony Soprano. But as hard as it was collecting from those thugs, it was better than dealing with today’s streaming platforms. The old-time power brokers at least understood that artists paid everybody’s bills with their creativity—without them, film studios and record labels and publishing houses don’t exist.
Nowadays the decision-makers have other priorities. They have verticals to dominate. If they could, they would do it with bots instead of artists.
We deserve better stewards for our creative culture.
It’s not clear that we will get them. I’ve predicted that tech will eventually swallow up almost the entire creative economy—and I shudder to see how rapidly that forecast is coming true. It’s gotten so bad that I’ve called for creators and fans to support alternative channels.
We need to create our own parallel ecosystem—and as fast as possible. We’re fortunate that some people and organizations are already working on it.
But we also need to educate the tech people invading our world. My guidance here comes from a simple proverb (from Confucius):
“The beginning of wisdom is calling things by their right names.”
So when the new bosses talk like technocrats, we must remind them, again and again, that artists aren’t content engines. The work of art is not a brand franchise. And the magical source of inspiration can never be reduced to a vertical.
And, hey, if that doesn’t work, we can always try launching a hostile. We may not have deep pockets or billionaire dads. But there are other ways to win a battle. If it comes to that, I wouldn’t bet against the creative folk. Because, let’s face it, they are the value chain.
```


## Hugging Face daily papers (5 items)

### 1. Freehand: The Bitter Lesson Comes to Agent Harnesses

- **source:** hf_papers
- **title:** Freehand: The Bitter Lesson Comes to Agent Harnesses
- **url:** https://huggingface.co/papers/2612.02442
- **score:** 135
- **metrics:** {"upvotes": 135}
- **created_at:** 2026-12-01T00:00:00.000Z
- **description:** 
#### Content

```
The Bitter Lesson holds that knowledge we build into AI systems helps at first and is eventually outgrown by general methods. We show that this lesson has now come to agent harnesses. Mainstream harnesses decide a great deal on the model's behalf -- prompts prescribe how to approach a task, tool suites and timeouts fix how to act, and threshold compaction decides what to remember -- and every such decision is fixed before the model has seen the task. For weaker models these presets are a crutch; for frontier models they become a cage. We introduce Freehand, a general-purpose harness built on one rule: give the model a shell, its own memory, and a meter -- and let it decide everything else. Across five domains and three frontier model families, Freehand is better, cheaper, and faster at the same time. It outscores the first-party harness of every model (Codex, Claude Code, and Gemini CLI) in all 11 settings, by 5.1 points on average at 49% lower cost, and runs fastest on average: in a controlled side-by-side rerun, each of the other harnesses takes 17-62% longer. It also outperforms OpenCode, Pi, DeepSeek Harness, and a bash-only harness that still fixes its workflow and timeouts, while with lower-tier models the first-party harnesses win again. As models grow stronger, the best harness is the one that decides the least. Code: https://github.com/microsoft/FreeHand
```


### 2. EvalOpt: Evolving Evaluators for Open-Ended Tasks with Human Feedback

- **source:** hf_papers
- **title:** EvalOpt: Evolving Evaluators for Open-Ended Tasks with Human Feedback
- **url:** https://huggingface.co/papers/2612.02431
- **score:** 62
- **metrics:** {"upvotes": 62}
- **created_at:** 2026-12-01T00:00:00.000Z
- **description:** 
#### Content

```
Evaluating open-ended outputs requires task-dependent judgments across multiple aspects of quality that must be balanced in context. Existing proxy metrics and model-based evaluators do not consistently align with human preferences. Although humans can often identify the better of two outputs, converting those judgments into an effective evaluation procedure remains difficult. We present EvalOpt, a framework that evolves evaluators for open-ended tasks from human feedback while keeping base-model weights fixed. EvalOpt combines disagreement-based preference mining with depth-first evaluator evolution. It maintains a promising improvement direction across revisions until diagnostics support moving on or a rejection or resource limit is reached, while unsuccessful candidates guide further revisions without replacing the best evaluator retained on validation data. Across 19 domains, EvalOpt achieves 69.6% held-out decisive-pair accuracy, outperforming the initial Seed evaluator and GEPA, the strongest baseline, by 8.0 and 5.5 percentage points under matched feedback and search budgets. On four analysis domains, it exceeds fixed-patience continuation by 3.9 points, while preference mining improves over random sampling by 1.8 points in existing-label replay at the same feedback budget. Independent blinded judgments favor EvalOpt-guided over Seed-guided outputs at tie-aware preference rates of 60.8% for critique-guided refinement and 59.1% for reward-guided training.
```


### 3. Sage-Med-Harness: Scaling Medical Agents with a Co-Evolving Component Ecosystem

- **source:** hf_papers
- **title:** Sage-Med-Harness: Scaling Medical Agents with a Co-Evolving Component Ecosystem
- **url:** https://huggingface.co/papers/2612.02356
- **score:** 57
- **metrics:** {"upvotes": 57}
- **created_at:** 2026-12-01T00:00:00.000Z
- **description:** 
#### Content

```
Artificial intelligence (AI) co-scientists and co-clinicians are rapidly advancing across biomedical research and clinical care. However, scaling such agents to diverse medical tasks is hindered by manual harness configuration across domain resources and runtime controls. Here we introduce Sage-Med-Harness, an open framework that builds medical agents on demand by pairing a unified component ecosystem with a co-evolving harness composer. The ecosystem standardizes over 10,000 medical components, combining open-source domain resources with runtime controls extracted from published studies. It audits each component for runnability and safety, and links dependencies, compatibility, and alternatives in a relation graph. For each task, the composer queries this graph to assemble a candidate agent, and an independent evaluator reviews trial runs to guide revisions before verified configurations return to the ecosystem for reuse. We applied Sage-Med-Harness in five case studies spanning cancer target prioritization, clinical trial analysis, viral genomics, clinical diagnosis, and digital pathology. Notably, assembled agents surpassed the per-rank best of 74 nucleotide foundation models across all five viral taxonomic ranks on ViroBench (85.8% versus 76.0% Macro-F1), and reproduced AI-based PD-L1 whole-slide scoring with 0.930 intraclass correlation against pathologist scores. More broadly, Sage-Med-Harness turns community-wide biomedical advances and verified workflows into an open, continually evolving foundation for generalist medical AI.
```


### 4. DominoPlanner: Making Physical Dynamics Programmable in Video Generation

- **source:** hf_papers
- **title:** DominoPlanner: Making Physical Dynamics Programmable in Video Generation
- **url:** https://huggingface.co/papers/2612.02403
- **score:** 22
- **metrics:** {"upvotes": 22}
- **created_at:** 2026-12-01T00:00:00.000Z
- **description:** 
#### Content

```
Physically grounded video generation aims to synthesize visually realistic videos that faithfully obey physical laws. While existing approaches offer effective control over appearance and coarse motion, they struggle to model complex physical interactions and their underlying causal dependencies. To address this deficiency, we propose DominoPlanner, a framework that learns to compose code tools into physically grounded, executable plans, explicitly computing interactions and coordinating dependent events prior to video synthesis. To turn these symbolic plans into reliable generator inputs, we introduce PhyHarness to execute each plan and verify it against event specifications. It then routes the resulting numerical, structural, and appearance controls into frozen video generators across diverse conditioning modes. Training a planner to produce the verifiable plans requires supervision over tool execution. Therefore, we curate DominoPlanner-100K, a dataset of verified code tool trajectories and routing decisions. With it, we employ supervised finetuning to bootstrap tool composition and reinforcement learning to further refine decisions via solver feedback and selective video rollouts. Extensive experiments on PhyGenBench, VideoPhy-2, and the VBench-2.0 physics suite demonstrate consistent improvements across diverse general video generation backbones. To further evaluate cascading causal interactions beyond single events, we propose DominoChainBench, a benchmark of multistage event chains on which our method achieves substantial gains in causal consistency. In essence, physical reasoning becomes a policy over executable controls, shifting causal dynamics from implicit pixel prediction to verifiable code execution.
```


### 5. DOMINO: A Cause-and-Effect-Aware Graph-based Agent and Real-World Benchmark for Physically Plausible Multi-Turn Image Editing

- **source:** hf_papers
- **title:** DOMINO: A Cause-and-Effect-Aware Graph-based Agent and Real-World Benchmark for Physically Plausible Multi-Turn Image Editing
- **url:** https://huggingface.co/papers/2611.39488
- **score:** 20
- **metrics:** {"upvotes": 20}
- **created_at:** 2026-11-29T00:00:00.000Z
- **description:** 
#### Content

```
Instruction-guided image editors can perform requested edits while overlooking their physical consequences. In multi-turn editing, these consequences depend on states established by earlier edits, requiring both physical updates and state preservation. To this end, we propose DOMINO, a training-free, cause-and-effect-aware graph-based agent for physically plausible multi-turn image editing. Our framework consists of two stages: cause-and-effect-aware planning (Stage 1) and physically plausible image editing (Stage 2). In Stage 1, Weaver builds a scene graph of physical states and interactions to support reasoning about physical consequences. Using this graph, Forecaster infers these consequences and constructs an editing plan specifying which attributes to update or preserve. Sentinel reviews the plan for physical plausibility and conflicts between update and preservation requirements, providing feedback for refinement. In Stage 2, Consequence-to-Region Attention (CRA) translates the reviewed plan into spatial guidance for a frozen editor. Each edited image provides the scene state for planning the next turn. We further construct DOMINO-Bench, a real-world benchmark comprising 151 editing sequences with single- and mixed-physics scenarios. It uses photographed outcomes to evaluate physical consequences and cause-and-effect continuity, testing how earlier changes affect later outcomes. Together, the framework and benchmark connect physical reasoning, spatial edit control, and real-world evaluation of state consistency across successive edits.
```


## Hugging Face trending models (5 items)

### 1. Amazon-FMR/Ergo

- **source:** hf_models
- **title:** Amazon-FMR/Ergo
- **full_name:** Amazon-FMR/Ergo
- **url:** https://huggingface.co/Amazon-FMR/Ergo
- **score:** 1384
- **metrics:** {"likes": 1384, "downloads": 3035, "trending_score": 1269}
- **topics:** ["transformers", "safetensors", "ergo", "text-generation", "conversational", "moe", "coding", "en", "base_model:Amazon-FMR/Ergo-bf16", "base_model:quantized:Amazon-FMR/Ergo-bf16"]
- **created_at:** 2026-11-23T19:59:25.000Z
#### Description

```
Task: text-generation | Tags: transformers, safetensors, ergo, text-generation, conversational, moe, coding, en, base_model:Amazon-FMR/Ergo-bf16, base_model:quantized:Amazon-FMR/Ergo-bf16
```

#### Content

```
---
library_name: transformers
base_model: Amazon-FMR/Ergo-bf16
base_model_relation: quantized
license: other
license_name: amazon-ergo-open-weight-license
license_link: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
pipeline_tag: text-generation
language:
- en
tags:
- conversational
- moe
- coding
---

<h1 align="center">Amazon Ergo</h1>

<p align="center">
  <a href="https://www.aboutamazon.com/amazon-ergo">Launch Blog</a> |
  <a href="https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html">Try on Amazon Bedrock</a> |
  <a href="https://huggingface.co/Amazon-FMR/Ergo">MXFP4</a> |
  <a href="https://huggingface.co/Amazon-FMR/Ergo-mxfp8">MXFP8</a> |
  <a href="https://huggingface.co/Amazon-FMR/Ergo-bf16">BF16</a> |
  <a href="https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md">License</a>
</p>

<p align="center">
  <a href="https://x.com/AmazonFMR" target="_blank"><img alt="@AmazonFMR on X" src="https://img.shields.io/badge/X-%40AmazonFMR-black?logo=x&logoColor=white"/></a>
</p>

Amazon Ergo is a frontier open-weights model for software engineering and agentic workflows. Ergo is designed to tackle complex, long-running tasks while being fast and cost efficient. Ergo is a 1.1 trillion parameter mixture-of-experts model with 55 billion active parameters and a 1M-token context window.

<p align="center"><img src="assets/benchmarks.png" alt="Ergo and leading open-weights models on five coding benchmarks" width="100%"></p>

## Highlights

- **Software engineering:** 74.2% on DeepSWE, 31.5% on FrontierSWE v2, 46.2% on Terminal-Bench 4.0, and 65.4% on FMR-Bench AI SWE, our internal benchmark of real engineering tasks.
- **Speed:** Over 400 output tokens per second on Amazon Bedrock. Turbo mode reaches 2,200 and is available in limited preview, with pricing to be announced later.
- **Safety:** Evaluated for release under Amazon's Frontier Model Safety Framework. For more information, refer to the forthcoming Ergo Frontier Model Safety Report.

## Get started

**Amazon Bedrock.** Ergo is available on [Amazon Bedrock](https://docs.aws.amazon.com/bedrock/latest/userguide/model-card-amazon-ergo-1-0.html) at $1 per million input tokens, $0.03 per million cached input tokens, and $3 per million output tokens, at over 400 output tokens per second. Zero data retention: Amazon does not store your prompts or outputs, and never uses them to train models. Ergo runs on the AWS Nitro System with zero operator access.

**Your own hardware.** [SGLang](https://docs.sglang.io/cookbook/autoregressive/Amazon/Ergo) and [vLLM](https://recipes.vllm.ai/Amazon-FMR/Ergo) support Ergo from day one. For inference or fine-tuning with Hugging Face Transformers, please use the BF16 checkpoint (`Amazon-FMR/Ergo-bf16`).

| Precision | Repository | Download size |
|---|---|---|
| MXFP4 | [Amazon-FMR/Ergo](https://huggingface.co/Amazon-FMR/Ergo) | 626 GB |
| MXFP8 | [Amazon-FMR/Ergo-mxfp8](https://huggingface.co/Amazon-FMR/Ergo-mxfp8) | 1.17 TB |
| BF16 | [Amazon-FMR/Ergo-bf16](https://huggingface.co/Amazon-FMR/Ergo-bf16) | 2.22 TB |

## Recommended sampling parameters

| Parameter | Value |
|---|---|
| `temperature` | 1.0 |
| `top_p` | 0.99 |
| `max_tokens` | Up to 131,072 (128K) |
| Context window | 1,048,576 tokens (1M) |

## Evaluations

<table>
<thead>
<tr><th style="text-align:left;padding:5px 8px">Benchmark</th><th style="text-align:center;padding:5px 6px;background-color:rgba(37,99,235,0.08);font-size:12px">Ergo</th><th style="text-align:center;padding:5px 6px;font-size:12px;font-weight:500">Kimi<br>K3.1 Pro</th><th style="text-align:center;padding:5px 6px;font-size:12px;font-weight:500">GLM<br>5.3</th><th style="text-align:center;padding:5px 6px;font-size:12px;font-weight:500">Mistral<br>Large 4</th><th style="text-align:center;padding:5px 6px;font-size:12px;font-weight:500">Muse Spark<br>Open</th><th style="text-align:center;padding:5px 6px;font-size:12px;font-weight:500">Beam</th><th style="text-align:center;padding:5px 6px;font-size:12px;font-weight:500">Inkling 2<br>Small</th><th style="text-align:center;padding:5px 6px;font-size:12px;font-weight:500">Nemotron 3<br>Ultra</th></tr>
</thead>
<tbody>
<tr><td colspan="9" style="padding:5px 8px;background-color:rgba(128,128,128,0.1);font-weight:600">FMR-Bench <span style="font-weight:400;opacity:0.7">(internal)</span></td></tr>
<tr><td style="padding:5px 8px">AI SWE<br><span style="font-size:11px;opacity:0.7">pass@1</span></td><td style="text-align:center;padding:5px 6px;background-color:rgba(37,99,235,0.08)"><b>65.4</b></td><td style="text-align:center;padding:5px 6px">58.6</td><td style="text-align:center;padding:5px 6px">44.3</td><td style="text-align:center;padding:5px 6px">39.4</td><td style="text-align:center;padding:5px 6px">28.1</td><td style="text-align:center;padding:5px 6px">26.4</td><td style="text-align:center;padding:5px 6px">51.3</td><td style="text-align:center;padding:5px 6px">4.1</td></tr>
<tr><td style="padding:5px 8px">Ultra Long Horizon<br><span style="font-size:11px;opacity:0.7">pass@1</span></td><td style="text-align:center;padding:5px 6px;background-color:rgba(37,99,235,0.08)"><b>20.5</b></td><td style="text-align:center;padding:5px 6px">13.1</td><td style="text-align:center;padding:5px 6px">9.7</td><td style="text-align:center;padding:5px 6px">7.5</td><td style="text-align:center;padding:5px 6px">1.2</td><td style="text-align:center;padding:5px 6px">0.8</td><td style="text-align:center;padding:5px 6px">6.0</td><td style="text-align:center;padding:5px 6px">0.0</td></tr>
<tr><td style="padding:5px 8px">Code Quality<br><span style="font-size:11px;opacity:0.7">Rubric score</span></td><td style="text-align:center;padding:5px 6px;background-color:rgba(37,99,235,0.08)"><b>32.1</b></td><td style="text-align:center;padding:5px 6px">28.1</td><td style="text-align:center;padding:5px 6px">19.7</td><td style="text-align:center;padding:5px 6px">20.4</td><td style="text-align:center;padding:5px 6px">8.3</td><td style="text-align:center;padding:5px 6px">5.4</td><td style="text-align:center;padding:5px 6px">26.6</td><td style="text-align:center;padding:5px 6px">1.4</td></tr>
<tr><td colspan="9" style="padding:5px 8px;background-color:rgba(128,128,128,0.1);font-weight:600">Agentic coding <span style="font-weight:400;opacity:0.7">(public)</span></td></tr>
<tr><td style="padding:5px 8px">DeepSWE<br><span style="font-size:11px;opacity:0.7">pass@1</span></td><td style="text-align:center;padding:5px 6px;background-color:rgba(37,99,235,0.08)">74.2</td><td style="text-align:center;padding:5px 6px"><b>77.9</b></td><td style="text-align:center;padding:5px 6px">69.5</td><td style="text-align:center;padding:5px 6px">59.1</td><td style="text-align:center;padding:5px 6px">56.6</td><td style="text-align:center;padding:5px 6px">42.0</td><td style="text-align:center;padding:5px 6px">67.3</td><td style="text-align:center;padding:5px 6px">3.7</td></tr>
<tr><td style="padding:5px 8px">FrontierSWE v2<br><span style="font-size:11px;opacity:0.7">Score</span></td><td style="text-align:center;padding:5px 6px;background-color:rgba(37,99,235,0.08)"><b>31.5</b></td><td style="text-align:center;padding:5px 6px">29.3</td><td style="text-align:center;padding:5px 6px">30.2†</td><td style="text-align:center;padding:5px 6px">15.8</td><td style="text-align:center;padding:5px 6px">11.1</td><td style="text-align:center;padding:5px 6px">9.0</td><td style="text-align:center;padding:5px 6px">25.9†</td><td style="text-align:center;padding:5px 6px">3.6</td></tr>
<tr><td style="padding:5px 8px">Terminal-Bench 4.0<br><span style="font-size:11px;opacity:0.7">pass@1</span></td><td style="text-align:center;padding:5px 6px;background-color:rgba(37,99,235,0.08)">46.2</td><td style="text-align:center;padding:5px 6px"><b>63.3</b></td><td style="text-align:center;padding:5px 6px">36.9</td><td style="text-align:center;padding:5px 6px">30.1</td><td style="text-align:center;padding:5px 6px">5.1</td><td style="text-align:center;padding:5px 6px">4.5</td><td style="text-align:center;padding:5px 6px">12.9</td><td style="text-align:center;padding:5px 6px">0.0</td></tr>
<tr><td style="padding:5px 8px">ProgramBench<br><span style="font-size:11px;opacity:0.7">Almost resolved</span></td><td style="text-align:center;padding:5px 6px;background-color:rgba(37,99,235,0.08)">23.5</td><td style="text-align:center;padding:5px 6px"><b>24.1</b></td><td style="text-align:center;padding:5px 6px">14.8</td><td style="text-align:center;padding:5px 6px">12.7</td><td style="text-align:center;padding:5px 6px">2.0</td><td style="text-align:center;padding:5px 6px">2.5</td><td style="text-align:center;padding:5px 6px">12.2</td><td style="text-align:center;padding:5px 6px">0.0</td></tr>
<tr><td colspan="9" style="padding:5px 8px;background-color:rgba(128,128,128,0.1);font-weight:600">Science and ML <span style="font-weight:400;opacity:0.7">(public)</span></td></tr>
<tr><td style="padding:5px 8px">Terminal-Bench Science 0.1<br><span style="font-size:11px;opacity:0.7">pass@1</span></td><td style="text-align:center;padding:5px 6px;background-color:rgba(37,99,235,0.08)">21.3</td><td style="text-align:center;padding:5px 6px"><b>35.7</b></td><td style="text-align:center;padding:5px 6px">5.7†</td><td style="text-align:center;padding:5px 6px">3.1</td><td style="text-align:center;padding:5px 6px">1.0</td><td style="text-align:center;padding:5px 6px">1.0</td><td style="text-align:center;padding:5px 6px">2.9</td><td style="text-align:center;padding:5px 6px">0.2</td></tr>
<tr><td style="padding:5px 8px">FrontierML<br><span style="font-size:11px;opacity:0.7">Score</span></td><td style="text-align:center;padding:5px 6px;background-color:rgba(37,99,235,0.08)">24.5</td><td style="text-align:center;padding:5px 6px"><b>29.6</b>†</td><td style="text-align:center;padding:5px 6px">19.6†</td><td style="text-align:center;padding:5px 6px">12.7</td><td style="text-align:center;padding:5px 6px">2.3</td><td style="text-align:center;padding:5px 6px">4.1</td><td style="text-align:center;padding:5px 6px">8.8</td><td style="text-align:center;padding:5px 6px">0.0</td></tr>
<tr><td colspan="9" style="padding:5px 8px;background-color:rgba(128,128,128,0.1);font-weight:600">Professional work <span style="font-weight:400;opacity:0.7">(public)</span></td></tr>
<tr><td style="padding:5px 8px">AutomationBench-AA<br><span style="font-size:11px;opacity:0.7">AA score</span></td><td style="text-align:center;padding:5px 6px;background-color:rgba(37,99,235,0.08)">70.0†</td><td style="text-align:center;padding:5px 6px"><b>73.3</b>†</td><td style="text-align:center;padding:5px 6px">62.2†</td><td style="text-align:center;padding:5px 6px">57.8†</td><td style="text-align:center;padding:5px 6px">49.7†</td><td style="text-align:center;padding:5px 6px">48.5†</td><td style="text-align:center;padding:5px 6px">45.6†</td><td style="text-align:center;padding:5px 6px">3.0†</td></tr>
<tr><td style="padding:5px 8px">GDPval-AA 1.0<br><span style="font-size:11px;opacity:0.7">Weighted score</span></td><td style="text-align:center;padding:5px 6px;background-color:rgba(37,99,235,0.08)">86.2</td><td style="text-align:center;padding:5px 6px"><b>89.0</b></td><td style="text-align:center;padding:5px 6px">87.4</td><td style="text-align:center;padding:5px 6px">86.7</td><td style="text-align:center;padding:5px 6px">86.3</td><td style="text-align:center;padding:5px 6px">81.9</td><td style="text-align:center;padding:5px 6px">88.4</td><td style="text-align:center;padding:5px 6px">78.7</td></tr>
<tr><td style="padding:5px 8px">Briefcase-AA 1.1<br><span style="font-size:11px;opacity:0.7">Elo</span></td><td style="text-align:center;padding:5px 6px;background-color:rgba(37,99,235,0.08)">1615†</td><td style="text-align:center;padding:5px 6px"><b>1672</b>†</td><td style="text-align:center;padding:5px 6px">1498†</td><td style="text-align:center;padding:5px 6px">1347†</td><td style="text-align:center;padding:5px 6px">1281†</td><td style="text-align:center;padding
```


### 2. baidu/Unlimited-SVG

- **source:** hf_models
- **title:** baidu/Unlimited-SVG
- **full_name:** baidu/Unlimited-SVG
- **url:** https://huggingface.co/baidu/Unlimited-SVG
- **score:** 1204
- **metrics:** {"likes": 1204, "downloads": 5610, "trending_score": 1060}
- **topics:** ["transformers", "safetensors", "deepseek_vl_v2", "feature-extraction", "baidu", "vision-language", "image-text-to-text", "custom_code", "license:mit", "region:us"]
- **created_at:** 2026-11-25T03:40:42.000Z
#### Description

```
Task: image-text-to-text | Tags: transformers, safetensors, deepseek_vl_v2, feature-extraction, baidu, vision-language, image-text-to-text, custom_code, license:mit, region:us
```

#### Content

````
---
pipeline_tag: image-text-to-text
tags:
- baidu
- vision-language
license: mit
library_name: transformers
---
<div align="center">

<img src="assets/logo.png" width="40%" alt="Baidu Inc." />

</div>

<hr>

<h1 align="center">Unlimited SVG Works</h1>

<div align="center">
  <a href="https://github.com/baidu/Unlimited-SVG">
    <img alt="GitHub" src="https://img.shields.io/badge/GitHub-Code-181717?logo=github&logoColor=white" />
  </a>
  <a href="https://huggingface.co/baidu/Unlimited-SVG">
    <img alt="Hugging Face" src="https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Model-ffc107?color=ffc107&logoColor=white" />
  </a>
 <a href="https://modelscope.cn/models/baidu/Unlimited-SVG">
   <img src="https://img.shields.io/badge/ModelScope-Model-624aff?logo=modelscope" />
 </a> 
  <a href="https://Unlimited-SVG.github.io" target="_blank">
    <img alt="Blog" src="https://img.shields.io/badge/Blog-Unlimited--SVG-5B5BD6?logo=gitbook&logoColor=white" />
  </a>
  <a href="https://x.com/Baidu_Inc" target="_blank">
    <img alt="Twitter Follow" src="https://img.shields.io/badge/Twitter-Baidu Inc.-white?logo=x&logoColor=white" />
  </a>
</div>

<h3 align="center">Unlimited SVG Works: Trace On — Projection of Visual Worlds into SVG-Anything.</h3>

<div align="center">


<img src="assets/unlimited-svg-case-studies.gif" width="100%" alt="Unlimited-SVG case studies" />

</div>


## Release
- [2026/12/01] 🤝 Thanks to [AK](https://x.com/_akhaliq) and [Hugging Face](https://huggingface.co/) for creating a demo for us. It is now available at [Hugging Face Spaces](https://huggingface.co/spaces/akhaliq/Unlimited-SVG-ZeroGPU).
- [2026/12/01] 🤝 Thanks to the [ModelScope community](https://github.com/modelscope) for their support. Our model is now available at [ModelScope](https://modelscope.cn/models/baidu/Unlimited-SVG).
- [2026/12/01] 🚀 We present [Unlimited-SVG](https://github.com/baidu/Unlimited-SVG/), a multimodal model that redraws any image as a structured, editable SVG using just 0.5B activated parameters.

## Overview

Generating a complete SVG for a complex image often exceeds 10,000 tokens—a long-context regime where large models quickly become slow and prohibitive. Built on DeepSeek-OCR, Unlimited SVG breaks this bottleneck from both ends.

On the input side, DeepEncoder compresses an entire 2048 × 2048 image into just 1024 vision tokens while preserving fine details such as small text, thin strokes, and exact spatial coordinates—dramatically shrinking the visual prefix before decoding even begins.

On the decoding side, its mixture-of-experts (MoE) architecture activates only ~0.5B parameters per token. Minimal visual prefix meets sparse active compute: Unlimited SVG sustains real-time generation well past 10,000 tokens—making long-horizon, complex SVG conversion practical on a compact, locally deployable model rather than relying on heavy frontier APIs like GPT-6.2 Astra and Claude Fable 5.2.

## Inference

Run from the repository root on x86-64 Linux with `uv`, a compatible NVIDIA
driver, and a free BF16-capable GPU. Use the Hugging Face model `baidu/Unlimited-SVG`, which supports
2048 × 2048 global inference. Both examples use `ImageOps.pad` to resize
the long edge to 2048 pixels while preserving the aspect ratio, then center
the image on a gray **2048 × 2048** canvas without tiling. Transparent pixels
are composited onto white first, so images with alpha do not turn black.

### Temperature

Both examples run greedily by default (`do_sample=False` in Transformers,
`temperature=0` in vLLM) for deterministic output. Tune the sampling
temperature to the image type:

- **CAD, diagrams, charts, and other images that need exact detail
  consistency**: keep the temperature low (e.g., `0–0.3`) to preserve
  precise geometry and text.
- **Natural scenes and photos**: raise the temperature (e.g., `0.5–0.8`) to
  avoid repetitive loops and encourage more varied strokes.

To sample with Transformers, pass `do_sample=True` and a `temperature`
instead of the greedy override above; with vLLM, set `temperature` in the
request.

### Transformers

Install dependencies.

```bash
uv venv .venv-svg-hf --python 3.12
uv pip install --python .venv-svg-hf/bin/python \
  torch==2.6.0 torchvision==0.21.0 transformers==4.46.3 tokenizers==0.20.3 \
  safetensors==0.8.0 pillow==13.0.0 einops==0.8.2 addict==2.4.0 \
  easydict==1.14 accelerate==1.16.0 requests==2.34.2 \
  huggingface_hub==0.36.0
```

Save the following code as `infer_hf.py`.

```python
import re
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from xml.etree import ElementTree

import torch
from PIL import Image, ImageOps
from huggingface_hub import snapshot_download
from safetensors import safe_open
from safetensors.torch import load_file
from transformers import AutoModel, AutoTokenizer

model_name = "baidu/Unlimited-SVG"
image_path = sys.argv[1]


def flatten_alpha(image):
    """Composite transparent pixels onto white so they do not turn black."""
    if image.mode not in ("RGBA", "LA", "PA") and "transparency" not in image.info:
        return image.convert("RGB")
    rgba = image.convert("RGBA")
    white = Image.new("RGB", rgba.size, (255, 255, 255))
    white.paste(rgba, mask=rgba.getchannel("A"))
    return white


model_path = snapshot_download(model_name)
tokenizer = AutoTokenizer.from_pretrained(model_path, trust_remote_code=True)
options = {"low_cpu_mem_usage": True}
weights = list(Path(model_path).glob("model*.safetensors"))
if len(weights) == 1:
    with safe_open(weights[0], framework="pt", device="cpu") as shard:
        metadata = shard.metadata()
    if metadata is None:
        options = {"low_cpu_mem_usage": False, "state_dict": load_file(weights[0])}

model = AutoModel.from_pretrained(
    model_path, trust_remote_code=True, use_safetensors=True,
    torch_dtype=torch.bfloat16, attn_implementation="eager", **options,
).eval().cuda()
original_generate = model.generate

def generate(*args, **kwargs):
    kwargs.pop("temperature", None)
    kwargs.update(max_new_tokens=30000, no_repeat_ngram_size=0,
                  do_sample=False, repetition_penalty=1)
    return original_generate(*args, **kwargs)

model.generate = generate
with TemporaryDirectory() as directory:
    prepared = Path(directory) / "input.png"
    with Image.open(image_path) as image:
        ImageOps.pad(
            flatten_alpha(ImageOps.exif_transpose(image)), (2048, 2048),
            method=Image.Resampling.BICUBIC, color=(127, 127, 127),
        ).save(prepared)
    with torch.inference_mode():
        raw = model.infer(
            tokenizer, prompt="<image> SVG:", image_file=str(prepared),
            output_path=directory, base_size=2048, image_size=2048,
            crop_mode=False, eval_mode=True,
        )

Path("output.txt").write_text(raw, encoding="utf-8")
match = re.search(r"<svg\b.*?</svg>", raw, re.DOTALL)
if match is None:
    raise RuntimeError("Incomplete SVG. See output.txt.")
svg = match.group()
ElementTree.fromstring(svg)
Path("output.svg").write_text(svg, encoding="utf-8")
```

```bash
CUDA_VISIBLE_DEVICES=0 .venv-svg-hf/bin/python infer_hf.py /path/to/image.png
```

The first run downloads the model weights from Hugging Face and stores them in
the local Hugging Face cache. Subsequent runs reuse the cached files.

### vLLM

Install dependencies.

```bash
uv venv .venv-svg-vllm --python 3.12
uv pip install --python .venv-svg-vllm/bin/python \
  vllm==0.33.0 torch==2.14.0 nvidia-cudnn-cu13==9.24.0.43 \
  openai==3.60.0 pillow==13.0.0
```

Set the server image processor to 2048 × 2048 without tiling.

```bash
.venv-svg-vllm/bin/python - <<'PY'
import re
import sysconfig
from pathlib import Path

path = Path(sysconfig.get_path("purelib")) / "vllm/transformers_utils/processors/deepseek_ocr.py"
source = path.read_text()
for name, value in {"BASE_SIZE": 2048, "IMAGE_SIZE": 2048, "CROP_MODE": False}.items():
    source, count = re.subn(rf"^{name} = .+$", f"{name} = {value}", source, flags=re.M)
    if count != 1:
        raise RuntimeError(f"Cannot configure {name}")
temporary = path.with_suffix(".py.tmp")
temporary.write_text(source)
temporary.replace(path)
PY
```

Start the server in a terminal.

```bash
VLLM_CUDNN_LIB="$PWD/.venv-svg-vllm/lib/python3.12/site-packages/nvidia/cudnn/lib"
LD_LIBRARY_PATH="$VLLM_CUDNN_LIB${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}" \
  CUDA_VISIBLE_DEVICES=0 VLLM_USE_V2_MODEL_RUNNER=0 TRITON_ALLOW_NON_CONSTEXPR_GLOBALS=1 \
  .venv-svg-vllm/bin/vllm serve baidu/Unlimited-SVG \
  --served-model-name Unlimited-SVG --trust-remote-code \
  --no-enable-prefix-caching --mm-processor-cache-gb 0 \
  --limit-mm-per-prompt '{"image":1}' --max-model-len 32768 --max-num-seqs 1 \
  --gpu-memory-utilization 0.8 \
  --compilation-config '{"cudagraph_mode":"FULL_DECODE_ONLY","cudagraph_capture_sizes":[1,2,4,8]}' \
  --host 127.0.0.1 --port 10000
```

Save the following code as `infer_vllm.py`.

```python
import base64
import io
import re
import sys
from pathlib import Path
from xml.etree import ElementTree

from openai import OpenAI
from PIL import Image, ImageOps


def flatten_alpha(image):
    """Composite transparent pixels onto white so they do not turn black."""
    if image.mode not in ("RGBA", "LA", "PA") and "transparency" not in image.info:
        return image.convert("RGB")
    rgba = image.convert("RGBA")
    white = Image.new("RGB", rgba.size, (255, 255, 255))
    white.paste(rgba, mask=rgba.getchannel("A"))
    return white


buffer = io.BytesIO()
with Image.open(sys.argv[1]) as image:
    ImageOps.pad(
        flatten_alpha(ImageOps.exif_transpose(image)), (2048, 2048),
        method=Image.Resampling.BICUBIC, color=(127, 127, 127),
    ).save(buffer, format="PNG")
url = "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode("ascii")
client = OpenAI(base_url="http://127.0.0.1:10000/v1", api_key="EMPTY", timeout=6000)
raw_path = Path("output-vllm.txt")
with client.chat.completions.create(
    model="Unlimited-SVG",
    messages=[{"role": "user", "content": [
        {"type": "image_url", "image_url": {"url": url}},
        {"type": "text", "text": "<image> SVG:"},
    ]}],
    temperature=0, top_p=1, max_tokens=30000, stream=True,
    extra_body={"top_k": 0, "repetition_penalty": 1},
) as stream, raw_path.open("w", encoding="utf-8") as output:
    for chunk in stream:
        if chunk.choices:
            output.write(chunk.choices[0].delta.content or "")

match = re.search(r"<svg\b.*?</svg>", raw_path.read_text(encoding="utf-8"), re.DOTALL)
if match is None:
    raise RuntimeError("Incomplete SVG. See output-vllm.txt.")
svg = match.group()
ElementTree.fromstring(svg)
Path("output-vllm.svg").write_text(svg, encoding="utf-8")
```

Run inference in a second terminal once the server is ready.

```bash
.venv-svg-vllm/bin/python infer_vllm.py /path/to/image.png
```

## Citation

```bibtex
@misc{unlimitedsvg2026,
  title  = {Unlimited SVG Works: Trace On -- Projection of Visual Worlds into SVG-Anything},
  author = {Baidu ERNIE, Multimodal Team},
  year   = {2026},
  url    = {https://unlimited-svg.github.io/}
}
```
````


### 3. thinkingmachines/Inkling-2-Mini

- **source:** hf_models
- **title:** thinkingmachines/Inkling-2-Mini
- **full_name:** thinkingmachines/Inkling-2-Mini
- **url:** https://huggingface.co/thinkingmachines/Inkling-2-Mini
- **score:** 3841
- **metrics:** {"likes": 3841, "downloads": 286752, "trending_score": 942}
- **topics:** ["transformers", "safetensors", "inkling2_loop", "image-text-to-text", "conversational", "moe", "license:apache-2.0", "eval-results", "endpoints_compatible", "8-bit"]
- **created_at:** 2026-11-17T00:26:57.000Z
#### Description

```
Task: image-text-to-text | Tags: transformers, safetensors, inkling2_loop, image-text-to-text, conversational, moe, license:apache-2.0, eval-results, endpoints_compatible, 8-bit
```

#### Content

```
---
license: apache-2.0
license_link: https://www.apache.org/licenses/LICENSE-2.0
pipeline_tag: image-text-to-text
tags:
- conversational
- image-text-to-text
- moe
library_name: transformers
---

# Inkling 2 Mini

<img src="https://cdn-uploads.huggingface.co/production/uploads/630e8f0bf6f6d700f50ebd2e/AvmDwmrWRMnKjOWvmLieg.png" style="display: block;margin-left: auto;margin-right: auto;width: 30%;">

<p align="center">
  <a href="https://tinker.thinkingmachines.ai/playground">Playground</a> |
  <a href="https://github.com/thinking-machines-lab/tinker-cookbook">Tinker Cookbook</a>
</p>

## 1. General Information

Inkling 2 Mini is a general-purpose multimodal model that accepts text and image inputs and generates text outputs. It is intended for use in English and other languages, and across multiple coding languages. The model is designed to be used by developers building AI-powered applications, including agentic and tool-use systems, coding assistants, chatbots, and retrieval-augmented generation systems, and is suitable for general-purpose conversational use, instruction-following, and other natural language and visual tasks. It is released with open weights to support research, fine-tuning and integration into third-party products by downstream developers.

**Languages:** English, general multilingual support

**Model provider:** Thinking Machines Lab, Inc.

**Date of release:** November 20, 2026

**License:** Apache 2.0

[Model Acceptable Use Policy](https://thinkingmachines.ai/model-acceptable-use-policy/)

## 2. Getting Started

The weights are available for download through Hugging Face [here](https://huggingface.co/thinkingmachines/Inkling-2-Mini).

Developers can also access the model using the Tinker fine-tuning platform, which provides API access.

* For accessing our model via Tinker, you can get started by referring to the Tinker Cookbook [here](https://github.com/thinking-machines-lab/tinker-cookbook), and installing the tml-renderers package [here](https://pypi.org/project/tml-renderers/).
* Tinker playground also provides inference-only access to the model [here](https://tinker.thinkingmachines.ai/playground).

### Required hardware

The model is distributed as a single checkpoint of about 20GB, in mixed NVFP4 and MXFP8 precisions.

Given its small size, it is possible to run this checkpoint on local AI compute for inference. We support:

* 1x NVIDIA DGX Spark
* Apple silicon devices with 32GB or more memory (MacBooks, Mac minis and Studios)
* Other GPUs and platforms are possible, with 32GB or more of VRAM recommended

### Required software

Inkling 2 Mini supports inference using the following frameworks, along with their dependency libraries:

* [Hugging Face](https://hf.co/blog/inkling2mini)
* [SGLang](https://docs.sglang.io/cookbook/autoregressive/ThinkingMachines/Inkling-2-Mini)
* [vLLM](https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini)
* [TokenSpeed](https://lightseek.org/tokenspeed/recipes/models#inkling-2-mini)
* NVIDIA [NIM](https://catalog.ngc.nvidia.com/orgs/nim/nvidia/resources/inkling-2-mini-recipe) and [Dynamo](https://docs.nvidia.com/dynamo/recipes/inkling-2-mini)
* [Unsloth](https://unsloth.ai/docs/models/inkling-2-mini), including quantized GGUF versions
* [llama.cpp](https://github.com/ggml-org/llama.cpp), for [quantized GGUF versions](https://huggingface.co/ggml-org/Inkling-2-Mini-GGUF)
* [Llama App](https://llama.app/)

On Apple Silicon
* [Ollama](https://ollama.com/library/inkling-2-mini) and Exo Labs

Inkling 2 Mini can also be post-trained with:

* [Miles](https://miles.radixark.com/docs/models/thinkingmachines/inkling-2-mini)
* [SkyRL](https://docs.skyrl.ai/docs/models/inkling2)

## 3. Model Properties

### Model type

Multimodal autoregressive looped transformer

### Architecture type

A 24-layer decoder-only transformer with sparse Mixture-of-Experts (MoE) feed-forward layers. The middle 12 layers run three times with shared weights, giving 48 layer applications per token from 24 layers of weights. In each layer, each token is routed to 8 of 128 experts. Attention is a hybrid of local and global layers. The model is natively multimodal – images are encoded via a vision transformer – with image and text inputs projected into a shared hidden space and processed jointly by the decoder.

### Parameters

26.4B, 3.4B active

Note: each extra pass through the looped layers adds about 1.0B effective active parameters. Since the model runs with three passes, there are 5.4B effective active parameters per token.

### Numerics support

NVFP4 and MXFP8

### Input modalities

* Text: UTF-8 encoded text
* Image: Any pixel-based image input. For optimal performance, each image dimension should be between 40px to 4096px.

Inkling 2 Mini supports a context window of up to 1M tokens.

### Output modalities

Text

## 4. Training

Training data includes a broad variety of content types, including text, images, video. Training data for the model was drawn from publicly available sources, acquired from third-parties, generated internally, or synthetically generated or augmented. Publicly available data includes content from the public internet and publicly accessible repositories.

Data curation includes cleaning, processing, and modifying datasets. These processing steps, which vary by data type, may include deduplication and filtering to remove junk or other low-quality data, or to advance safety or other objectives.

## 5. Evaluations

<table>
<thead>
<tr><th style="border-right-color:rgba(128,128,128,0.45)"></th><th style="border-right-color:rgba(128,128,128,0.45)">Inkling 2 Mini</th><th style="font-weight:400">Gemma 4 31B</th><th style="font-weight:400">Muse Glimmer</th><th style="font-weight:400">Qwen3.8-27B</th><th style="font-weight:400">Nemotron 3.5 Super VL</th></tr>
</thead>
<tbody>
<tr><td style="background-color:rgba(128,128,128,0.1);font-weight:600;border-right-color:rgba(128,128,128,0.45)">Model Info</td><td style="background-color:rgba(128,128,128,0.1);border-right-color:rgba(128,128,128,0.45)"></td><td style="background-color:rgba(128,128,128,0.1)"></td><td style="background-color:rgba(128,128,128,0.1)"></td><td style="background-color:rgba(128,128,128,0.1)"></td><td style="background-color:rgba(128,128,128,0.1)"></td></tr>
<tr style="white-space:nowrap"><td style="border-right-color:rgba(128,128,128,0.45);vertical-align:middle">Params (B)<br><span style="font-size:11px;opacity:0.7">activated / total</span></td><td style="text-align:center;vertical-align:middle;border-right-color:rgba(128,128,128,0.45)">5.4/26.4</td><td style="text-align:center;vertical-align:middle">30.7/30.7</td><td style="text-align:center;vertical-align:middle">30.0/30.0</td><td style="text-align:center;vertical-align:middle">27.0/27.0</td><td style="text-align:center;vertical-align:middle">12.0/124.5</td></tr>
<tr><td style="background-color:rgba(128,128,128,0.1);font-weight:600;border-right-color:rgba(128,128,128,0.45)">Third Party Index</td><td style="background-color:rgba(128,128,128,0.1);border-right-color:rgba(128,128,128,0.45)"></td><td style="background-color:rgba(128,128,128,0.1)"></td><td style="background-color:rgba(128,128,128,0.1)"></td><td style="background-color:rgba(128,128,128,0.1)"></td><td style="background-color:rgba(128,128,128,0.1)"></td></tr>
<tr style="white-space:nowrap"><td style="border-right-color:rgba(128,128,128,0.45)">AA Index (v5.0)</td><td style="text-align:center;border-right-color:rgba(128,128,128,0.45)"><span title="Best reported score in this row" style="display:block;margin:0 -4px;padding:2px 4px;border-radius:3px;background-color:rgba(255,206,82,0.75);color:#282828;font-weight:600">20.1</span></td><td style="text-align:center">4.4</td><td style="text-align:center">6.3</td><td style="text-align:center"><span title="Best reported score in this row" style="display:block;margin:0 -4px;padding:2px 4px;border-radius:3px;background-color:rgba(255,206,82,0.75);color:#282828;font-weight:600">20.1</span></td><td style="text-align:center">13.6</td></tr>
<tr style="white-space:nowrap"><td style="border-right-color:rgba(128,128,128,0.45)">Vals Index (v2.2)</td><td style="text-align:center;border-right-color:rgba(128,128,128,0.45)"><span title="Best reported score in this row" style="display:block;margin:0 -4px;padding:2px 4px;border-radius:3px;background-color:rgba(255,206,82,0.75);color:#282828;font-weight:600">46.5%</span></td><td style="text-align:center">–</td><td style="text-align:center">–</td><td style="text-align:center">–</td><td style="text-align:center"><span title="Second-best reported score in this row" style="display:block;margin:0 -4px;padding:2px 4px;border-radius:3px;background-color:rgba(255,206,82,0.28);color:inherit">29.8%</span></td></tr>
<tr><td style="background-color:rgba(128,128,128,0.1);font-weight:600;border-right-color:rgba(128,128,128,0.45)">Coding and Autoresearch</td><td style="background-color:rgba(128,128,128,0.1);border-right-color:rgba(128,128,128,0.45)"></td><td style="background-color:rgba(128,128,128,0.1)"></td><td style="background-color:rgba(128,128,128,0.1)"></td><td style="background-color:rgba(128,128,128,0.1)"></td><td style="background-color:rgba(128,128,128,0.1)"></td></tr>
<tr style="white-space:nowrap"><td style="border-right-color:rgba(128,128,128,0.45);vertical-align:middle">FrontierCode v2.0<br><span style="font-size:11px;opacity:0.7">stirrup v0.2.1</span></td><td style="text-align:center;vertical-align:middle;border-right-color:rgba(128,128,128,0.45)"><span title="Best reported score in this row" style="display:block;margin:0 -4px;padding:2px 4px;border-radius:3px;background-color:rgba(255,206,82,0.75);color:#282828;font-weight:600">15.1%</span></td><td style="text-align:center;vertical-align:middle">0.0%</td><td style="text-align:center;vertical-align:middle">1.5%</td><td style="text-align:center;vertical-align:middle"><span title="Second-best reported score in this row" style="display:block;margin:0 -4px;padding:2px 4px;border-radius:3px;background-color:rgba(255,206,82,0.28);color:inherit">14.9%</span></td><td style="text-align:center;vertical-align:middle">6.1%</td></tr>
<tr style="white-space:nowrap"><td style="border-right-color:rgba(128,128,128,0.45);vertical-align:middle">DeepSWE v1.1<br><span style="font-size:11px;opacity:0.7">mini-swe-agent v2.4.6</span></td><td style="text-align:center;vertical-align:middle;border-right-color:rgba(128,128,128,0.45)"><span title="Best reported score in this row" style="display:block;margin:0 -4px;padding:2px 4px;border-radius:3px;background-color:rgba(255,206,82,0.75);color:#282828;font-weight:600">48.2%</span></td><td style="text-align:center;vertical-align:middle">0.3%</td><td style="text-align:center;vertical-align:middle">4.4%</td><td style="text-align:center;vertical-align:middle"><span title="Second-best reported score in this row" style="display:block;margin:0 -4px;padding:2px 4px;border-radius:3px;background-color:rgba(255,206,82,0.28);color:inherit">42.2%</span></td><td style="text-align:center;vertical-align:middle">24.7%</td></tr>
<tr style="white-space:nowrap"><td style="border-right-color:rgba(128,128,128,0.45);vertical-align:middle">Terminal Bench v4.0<br><span style="font-size:11px;opacity:0.7">mini-swe-agent v2.4.6</span></td><td style="text-align:center;vertical-align:middle;border-right-color:rgba(128,128,128,0.45)"><span title="Best reported score in this row" style="display:block;margin:0 -4px;padding:2px 4px;border-radius:3px;background-color:rgba(255,206,82,0.75);color:#282828;font-weight:600">5.6%</span></td><td style="text-align:center;vertical-align:middle">0.0%</td><td style="text-align:center;vertical-align:middle">0.5%</td><td style="text-align:center;vertical-align:middle"><span title="Best reported score in this row" style="display:block;margin:0 -4px;padding:2px 4px;border-radius:3px;background-color:rgba(255,206,82,0.75);color:#282828;font-weight:600">5.6%</span></td><td style="text-align:center;vertic
```


### 4. prism-ml/Ternary-Bonsai-2.5-27B-GGUF

- **source:** hf_models
- **title:** prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- **full_name:** prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- **url:** https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- **score:** 1026
- **metrics:** {"likes": 1026, "downloads": 881090, "trending_score": 681}
- **topics:** ["llama.cpp", "gguf", "ternary", "2-bit", "llama-cpp", "cuda", "metal", "on-device", "hybrid-attention", "agentic"]
- **created_at:** 2026-11-24T16:32:20.000Z
#### Description

```
Task: text-generation | Tags: llama.cpp, gguf, ternary, 2-bit, llama-cpp, cuda, metal, on-device, hybrid-attention, agentic
```

#### Content

````
---
license: apache-2.0
library_name: llama.cpp
pipeline_tag: text-generation
tags:
- ternary
- 2-bit
- gguf
- llama-cpp
- cuda
- metal
- on-device
- hybrid-attention
- agentic
- tool-calling
- speculative-decoding
- mtp
- prismml
- bonsai
base_model:
- Qwen/Qwen3.8-27B
---

<p align="center">
  <img src="./assets/bonsai-logo.svg" width="280" alt="Bonsai">
</p>

<p align="center">
  <a href="https://prismml.com"><b>Prism ML Website</b></a> &nbsp;|&nbsp;
  <a href="https://github.com/PrismML-Eng/Bonsai-demo/blob/main/bonsai-2-5-27b-whitepaper.pdf"><b>Whitepaper</b></a> &nbsp;|&nbsp;
  <a href="https://github.com/PrismML-Eng/Bonsai-demo"><b>Demo &amp; Examples</b></a> &nbsp;|&nbsp;
  <a href="https://discord.gg/prismml"><b>Discord</b></a>
</p>

# Ternary Bonsai 2.5 27B — GGUF

A 27B ternary model built for agents, for llama.cpp (CUDA, Metal, CPU)

> **\~9×** smaller than FP16 | **FP16-level** agentic tool calling | **90%** of FP16 agentic coding | the **strongest agentic model under 10 GB**

Ternary Bonsai 2.5 27B is the agentic release of the Ternary Bonsai 27B line. It keeps the Qwen3.8-27B hybrid-attention architecture and the ternary weight format of Bonsai 2, so it is still **1.76 bits per weight** and **5.93 GB**, against 53.8 GB for the FP16 model. This release targets long-horizon, tool-driven work.

## Highlights

- **FP16-level agentic tool calling at one ninth of the size**: across five tool-calling benchmarks (τ²-Bench, τ³-Bench, BFCL v3, BFCL v4, and AppWorld), Bonsai 2.5 averages **77.2**, against **77.7** for FP16 — essentially indistinguishable from full precision
- **90% of FP16 on agentic coding, up from 63% for Bonsai 2**: on Terminal-Bench 2.1, SWE-bench Verified, and DeepSWE, DeepSWE rises from 0 to **27.0**, SWE-bench Verified from 60.8 to **75.6**, and Terminal-Bench 2.1 from 52.8 to **60.1**
- **The strongest agentic model under 10 GB**: the smallest of the low-bit GGUF builds of Qwen3.8-27B we compare against, and it leads every build under 10 GB on both tool calling and agentic coding. Against GSQ-RCO IQ3_XXS, which is 1.7× larger, it is ahead on tool calling (77.2 vs. 75.3) and close on coding (54.2 vs. 55.5)
- **General capability stays close to FP16**: averaged over five categories (16 benchmarks), Bonsai 2.5 scores **82.1** against 84.3 for FP16
- **Multi-token prediction (MTP) variants**: the MTP variants include a draft head that speeds up decode by **1.5–1.8×** on NVIDIA GPUs
- **2.3–3.0× faster decode than on Bonsai 2's release day** on six of the seven NVIDIA GPUs measured, with MTP and the kernels now in testing — reaching about **300 tokens/s** on H200 and B200
- **Runs on stock llama.cpp**: the `Q2_0` files run on upstream llama.cpp; `PTQ1_0` is under upstream review

## Resources

- **[Whitepaper](https://github.com/PrismML-Eng/Bonsai-demo/blob/main/bonsai-2-5-27b-whitepaper.pdf)** — benchmarks, evaluation setup, and inference-speed measurements for this release
- **[Bonsai 2 27B whitepaper](https://github.com/PrismML-Eng/Bonsai-demo/blob/main/bonsai-2-27b-whitepaper.pdf)** — the ternary format, storage accounting, and rotated weight basis, all unchanged in Bonsai 2.5
- **[Demo & examples](https://github.com/PrismML-Eng/Bonsai-demo)** — **the source of truth for running these models**: tested setup for every backend, pinned binaries, serving, MTP speculative decoding, benchmarking and integration, kept current as the runtimes move
- **Low-bit kernels**: [llama.cpp fork](https://github.com/PrismML-Eng/llama.cpp) (CUDA + Metal) · [MLX fork](https://github.com/PrismML-Eng/mlx) (Apple Silicon) · [mlx-swift fork](https://github.com/PrismML-Eng/mlx-swift) (iOS/macOS)
- **[Discord](https://discord.gg/prismml)** — join the community for support, discussion, and updates

## Model Overview

Changes from Bonsai 2 are marked with †.

| Item                   | Specification                                                                                    |
| :--------------------- | :----------------------------------------------------------------------------------------------- |
| Base model             | Qwen3.8-27B, a 27B hybrid-attention causal language model                                        |
| Parameters             | 24.35B language (64 blocks) + 0.47B vision tower (27 blocks) + 2.54B embedding/lm-head = 27.36B total |
| Architecture           | Hybrid attention (\~75% linear / \~25% full attention), SwiGLU MLP, RoPE, RMSNorm                   |
| Context length         | 262K tokens                                                                                      |
| Weight format          | Ternary g128 (FP16 group-wise scaling) in a blockwise Hadamard basis; 1.76 bits per weight, 5.93 GB (PTQ1_0) |
| Focus †                | Agentic and tool-use tasks                                                                       |
| Reasoning efforts      | `xhigh` (default, most accurate) or `medium`                                                     |
| Backends               | llama.cpp (CUDA, Metal, CPU, SYCL) and MLX (Python, Swift); GGUF packs PTQ1_0 and PQ2_0, plus Q2_0 for stock llama.cpp |
| Speculative decoding † | The MTP variants include a multi-token prediction (MTP) draft head                               |
| License                | Apache 2.0                                                                                       |

## Weight Representation: Ternary g128

The released weights are exactly ternary and use the Bonsai 2 format, unchanged. Each weight takes a value from {−1, 0, +1}, with one shared FP16 scale factor for every group of 128 weights; a ternary value carries log₂3 ≈ 1.585 bits of information.

The weights are stored in a **rotated basis**: each matrix is transformed blockwise by an orthogonal Hadamard rotation before the ternary assignment, and the runtime applies the matching transform to activations. The rotation is folded into the stored weights offline, so it costs no extra bits and no extra weight traffic.

The ternary format, storage accounting, and rotated weight basis are described in full in the [Bonsai 2 27B report](https://github.com/PrismML-Eng/Bonsai-demo/blob/main/bonsai-2-27b-whitepaper.pdf).

### Packings

| File       | Runtime                                   | Notes                                                                 |
| :--------- | :---------------------------------------- | :-------------------------------------------------------------------- |
| **PTQ1_0** | PrismML llama.cpp fork (upstream review)  | Dense trits; 1.76 bits per weight, 5.93 GB. Faster decode on every NVIDIA GPU measured; also runs on Apple Metal in the fork |
| **PQ2_0**  | PrismML llama.cpp fork                    | Each trit in a 2-bit slot; the format we benchmarked on Apple Metal, and the source for the MLX export |
| **Q2_0**   | Stock llama.cpp                           | llama.cpp's standard 2-bit type                                       |

All three are the same ternary model. The three base GGUF files do not include a draft head; the MTP variants include one for speculative decoding. The vision tower ships separately as an optional `mmproj` file, loaded only for image input, so text-only serving never pays for it.

## Best Practices

### Generation Parameters

We recommend using the following sets of sampling parameters for generation:
> - Thinking mode: `temperature=1.0`, `top_p=0.95`, `top_k=20`, `min_p=0.0`, `presence_penalty=0.0`, `repetition_penalty=1.0`
> - Instruct (or non-thinking) mode: `temperature=0.7`, `top_p=0.80`, `top_k=20`, `min_p=0.0`, `presence_penalty=1.5`, `repetition_penalty=1.0`

llama.cpp applies `min_p=0.05` by default, so pass `--min-p 0` explicitly (as in the commands below). The benchmark results below were measured with the sampling recommended by the Qwen3.8 model card (temperature 1.0, top-p 0.95, top-k 20, no presence or repetition penalty).

**The model uses `xhigh` reasoning effort by default (most accurate); use `medium` for shorter responses and a balance of speed and accuracy. `low` reasoning effort is not supported and when selected the model will behave close to `xhigh`.**

### System Prompt

You can use a simple system prompt such as:

```
You are a helpful assistant
```

### Choosing a Packing

**PTQ1_0** is the pick on NVIDIA GPUs: it is the smallest file, and the current kernels make it the faster decode on every NVIDIA GPU measured. Prefill is mixed: PQ2_0 is ahead on H200, H100, B200, and L40S, and PTQ1_0 is slightly ahead on the rest. **PQ2_0** is the format we benchmarked on Apple Metal, and all 27B Apple numbers in this card are for PQ2_0; PTQ1_0 also runs on Metal in the PrismML fork. **Q2_0** is for stock llama.cpp. See the speed tables below.

## Quickstart

> **For the most up-to-date instructions, see [PrismML-Eng/Bonsai-demo](https://github.com/PrismML-Eng/Bonsai-demo).**
> It has tested setups for every backend, pinned binary releases, and run scripts for serving, tool
> calling, and MTP speculative decoding, and it is updated as the kernels evolve. If anything below
> differs from it, follow Bonsai-demo.

### Which llama.cpp runs which file

`PTQ1_0` and `PQ2_0` need the ternary hybrid-attention kernels in the
[PrismML-Eng/llama.cpp](https://github.com/PrismML-Eng/llama.cpp) fork. Stock llama.cpp rejects them
as unknown types. Use a binary from the fork.

`Q2_0` runs on stock llama.cpp from release
[b11556](https://github.com/ggml-org/llama.cpp/releases/tag/b11556) onward, which added the Hadamard
activation runtime these weights need. **Older stock builds load `Q2_0` without any warning and
produce garbage**, so check your build first (`llama-cli --version`). Apps that bundle their own
llama.cpp need an engine built from b11556 or newer.

```bash
# prebuilt, pick the archive for your platform
# https://github.com/PrismML-Eng/llama.cpp/releases/latest
tar -xzf llama-<tag>-bin-<platform>.tar.gz -C bin --strip-components=1

# or build it
git clone https://github.com/PrismML-Eng/llama.cpp && cd llama.cpp
cmake -B build -DGGML_CUDA=ON && cmake --build build -j    # drop -DGGML_CUDA=ON on macOS, Metal is default
```

The examples below use `PTQ1_0`, the faster decode on NVIDIA GPUs. On Apple Silicon, `PQ2_0` is the
format we benchmarked on Metal (`PTQ1_0` also runs there in the fork): swap it in for the download and the `-m` path, with the same flags.

```bash
hf download prism-ml/Ternary-Bonsai-2.5-27B-gguf Ternary-Bonsai-2.5-27B-PTQ1_0.gguf --local-dir .
```

```bash
./bin/llama-cli -m Ternary-Bonsai-2.5-27B-PTQ1_0.gguf \
    -ngl 99 -fa on -c 32768 \
    --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0 \
    -p "Explain quantum computing in simple terms." -n 16384
```

With stock llama.cpp (b11556 or newer), use the `Q2_0` file and the same flags:

```bash
hf download prism-ml/Ternary-Bonsai-2.5-27B-gguf Ternary-Bonsai-2.5-27B-Q2_0.gguf --local-dir .
llama-cli -m Ternary-Bonsai-2.5-27B-Q2_0.gguf \
    -ngl 99 -fa on -c 32768 \
    --temp 1.0 --top-p 0.95 --top-k 20 --min-p 0 \
    -p "Explain quantum computing in simple terms." -n 16384
```

The binary is `./bin/llama-cli` from an extracted release archive, or `./build/bin/llama-cli` if you
built the fork yourself. `-ngl 99` offloads every layer, `0` is CPU-only; `-c` sets the context, up
to 262144. `-n 16384` leaves room for the thinking trace: the template defaults to `xhigh` reasoning
effort, so a small cap such as 256 tokens ends generation mid-thought, before any answer.
`--min-p 0` overrides llama.cpp's default of 0.05.

This is a reasoning model and it thinks by default. For the server, tool calling, reasoning budgets,
image input with the `mmproj` file, and **speculative decoding with the MTP variants**, follow
[Bonsai-demo](https://github.com/PrismML-Eng/Bonsai-demo), which ships run scripts that pick the
right flags for your hardware.

For one request at a time on a GPU with limited VRAM, add `-np 1` to your
`llama-server` command. See [Known issues](#high-vram-use-with-auto
````


### 5. kandinskylab/Kandinsky-ImageSR-2.0

- **source:** hf_models
- **title:** kandinskylab/Kandinsky-ImageSR-2.0
- **full_name:** kandinskylab/Kandinsky-ImageSR-2.0
- **url:** https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0
- **score:** 522
- **metrics:** {"likes": 522, "downloads": 5452, "trending_score": 499}
- **topics:** ["diffusers", "safetensors", "super-resolution", "image-super-resolution", "kandinsky", "image-to-image", "license:mit", "diffusers:KandinskyImageSRPipeline", "region:us"]
- **created_at:** 2026-11-24T08:51:19.000Z
#### Description

```
Task: image-to-image | Tags: diffusers, safetensors, super-resolution, image-super-resolution, kandinsky, image-to-image, license:mit, diffusers:KandinskyImageSRPipeline, region:us
```

#### Content

````
---
license: mit
library_name: diffusers
pipeline_tag: image-to-image
tags:
  - super-resolution
  - image-super-resolution
  - kandinsky
  - image-to-image
  - diffusers
---

<div align="center">
  <video controls width="100%" poster="https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0/resolve/main/assets/promo_poster.png" src="https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0/resolve/main/assets/promo.mp4"></video>
</div>

<br>

<div align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0/resolve/main/assets/Kandinsky_SR_2.0_LOGO_V2_small_second_line_white.png">
  <img alt="Kandinsky ImageSR 2.0" src="https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0/resolve/main/assets/Kandinsky_SR_2.0_LOGO_V2_small_second_line_black.png" width="80%">
</picture>
</div>

<br>

<div align="center">

<a href="https://kandinskylab.ai/"><img alt="KandinskyLab" src="https://img.shields.io/badge/KandinskyLab-76E0B7?style=for-the-badge"></a>
<a href="https://github.com/kandinskylab/kandinsky-image-sr"><img alt="GitHub" src="https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white"></a>
<a href="https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo"><img alt="HF Demo" src="https://img.shields.io/badge/HF%20Demo-D9622B?style=for-the-badge"></a>

</div>

# Kandinsky ImageSR 2.0

A Diffusers bundle for native-resolution enhancement (×1) and ×2/×4
upscaling. The BF16 transformer includes precomputed zero-text conditioning
and visual modulation for 26 timesteps. The transformer takes 7.39 GiB on disk.

[Run the demo](https://huggingface.co/spaces/kandinskylab/Kandinsky-ImageSR-2.0-Demo) ·
[GGUF Q8_0](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF) ·
[INT8 ConvRot](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-INT8-ConvRot) ·
[W4A8 ConvRot](https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-W4A8-ConvRot) ·
[ComfyUI node](https://registry.comfy.org/nodes/kandinsky-imagesr)

For video upscaling, see **Kandinsky 6.0 Video Super-Resolution**.
[Demo](https://huggingface.co/spaces/kandinskylab/Kandinsky-6.0-VSR-Demo) · [Model](https://huggingface.co/kandinskylab/Kandinsky-6.0-VSR-2.0-distilled2steps-Diffusers) · [GitHub](https://github.com/kandinskylab/kandinsky-video-sr)

## Use with ComfyUI

Search for **Kandinsky ImageSR 2.0** in ComfyUI Manager or run
`comfy node registry-install kandinsky-imagesr`. Restart ComfyUI and open the
example workflow from the [ComfyUI setup guide](https://github.com/kandinskylab/kandinsky-image-sr/tree/main/comfyui). The loader
downloads this BF16 model on first use.

## Inference

Install PyTorch for your CUDA version, then install the ImageSR runtime with
support for baked visual modulation.

```bash
pip install "kandinsky-image-sr @ https://huggingface.co/kandinskylab/Kandinsky-ImageSR-2.0-GGUF/resolve/main/python/kandinsky_image_sr-1.1.1-py3-none-any.whl"
```

```python
import torch
from kandinsky_image_sr import KandinskyImageSRPipeline

pipe = KandinskyImageSRPipeline.from_pretrained(
    "kandinskylab/Kandinsky-ImageSR-2.0",
    dtype=torch.bfloat16,
).to("cuda")
image = pipe("input.png", upscale_factor=1, creativity=4).images[0]
image.save("output.png")
```

Creativity ranges from 0 to 8 at each scale. Level 4 is the default.

| Scale | Default `t` | Range |
|---:|---:|---:|
| ×1 | 0.05 | 0.005–0.118 |
| ×2 | 0.15 | 0.07–0.30 |
| ×4 | 0.244 | 0.17–0.38 |

### H100 inference time

Median of three warmed runs on H100 80 GB with a 1024 × 1024 input,
25% overlap, and one tile per call. Measurements used `t = 0.025` at ×1 and
Creativity 4 at ×2 and ×4. The compiled column uses compiled DiT blocks, a
compiled VAE decoder, and FlashAttention-3. Timing excludes PNG export.

| Scale | Eager | Compiled |
|---:|---:|---:|
| ×1 | 0.327 s | 0.172 s |
| ×2 | 2.86 s | 1.46 s |
| ×4 | 7.96 s | 4.04 s |

The compiled ×4 run peaked at 9.35 GiB of PyTorch VRAM. For ×4 from
2048 × 2048 to 8192 × 8192, a paired compiled BF16 run took 19.56 s on one
H100 and 11.88 s on two H100s.

## License

The transformer and pipeline use the MIT License. The bundled VAE comes
from the Apache-2.0-licensed `black-forest-labs/FLUX.1-schnell` release.

````


## Lobsters (5 items)

### 1. Take care redacting WebP images

- **source:** lobsters
- **title:** Take care redacting WebP images
- **url:** https://octet-stream.net/b/scb/2026-11-29-take-care-redacting-webp-images.html
- **score:** 77
- **metrics:** {"score": 77, "comments": 10}
- **topics:** ["graphics", "privacy"]
- **created_at:** 2026-12-02T01:16:08.667-06:00
#### Description

```
graphics, privacy
```

#### Content

```
Take care redacting WebP images
29 November 2026
Suppose you are sharing an image and you want to redact the sensitive data first. You have to be careful if that original image was saved in a lossy format—the pixels of the redacted information can spread across the image as a result of the compression process. This is fairly well-known for JPEG, where the solution is also quite simple: the influence of the redacted content extends at most within 8x8 pixel blocks, so you are safe provided you maintain a minimum 8px buffer around the content you’re redacting. I was curious to try this out with WebP, and it turns out there is no such convenient 8x8 pixel containment.
Here is a synthetic example. The original JPEG had a large word “YES”; this was saved at quality 50. That image then had the YES painted over with a black box—a narrow box that extends only 2px past the glyphs—with the result saved as a lossless PNG.
If you do the same process to an image that actually contained the word “NO”, the ring of artifacts outside the redaction box changes in a deterministic way. If you diff the pixel magnitudes between the YES and NO images (and amplify the difference by 20x to make it clearer) you get this.
In principle you could use this difference to infer whether the redacted content was originally YES or NO. Hence, the recommendation to make the redaction box at least 8px beyond the sensitive content so that it cannot influence pixels beyond the redaction box.
If you repeat the experiment but use lossy WebP (VP8) instead of JPEG, then the diff between the YES and NO images looks like this.
It is clearly apparent that the presence of YES or NO has had an impact across the entire image. There is no obvious way to apply the redaction that would prevent leakage.
Now, image forensics is not my wheelhouse and I am not going to claim that it’s necessarily easy to work out what is behind an arbitrary redaction. However, this example clearly suggests we should not take that chance. If you need to redact and share something, I would advise against using any lossy WebP source material.
Serious Computer Business Blog by Thomas Karpiniec
Posts RSS, Atom
```


### 2. The Big List of Slop

- **source:** lobsters
- **title:** The Big List of Slop
- **url:** https://ohadravid.github.io/posts/2026-11-list-of-slop/
- **score:** 150
- **metrics:** {"score": 150, "comments": 35}
- **topics:** ["practices"]
- **created_at:** 2026-12-01T09:42:22.233-06:00
#### Description

```
practices
```

#### Content

```
Slop: code (or any writing) that is statistically likely but provides no value.
Of course, LLMs generate more slop than humans by design[citation needed], which is why we have so much more of it nowadays.
Since I still read the code1 (and I ain’t stopping now), I decided to collect the slop patterns I’ve seen in the wild, along with some remedies I’ve found useful.
And since this is the internet, I decided to RANK THEM. At least it’s not a tier list!
🤖🤖🤖 - How sloppy it is: from “maybe human” to “pure slop”.
😐☣️💥 - How bad it is: 😐 meh, almost a nitpick / ☣️ hazardous / 💥 ticking time bomb.
So, without further ado, here’s my Big List of Slop. Starting with my favorite, the MacGyver Class.
Note: while the code in this post is obviously inspired by LLMs, no LLMs were used to generate anything - code or prose.
Table of Contents:
Discuss on lobste.rs, where the comments have even more slop!
💥 MacGyver Class
A modern take on NIH (Not Invented Here) meets a god class.
It takes both to the next level by cobbling common building blocks into weird low-level-ish primitives that don’t have a clear purpose and are practically impossible to get right or hammer into a reusable shape.
class LockableSocket:
   socket: socket.Socket
   lock: threading.Lock
No matter what you are trying to do, the chances of someone needing ∧ correctly building something reusable with just a lock and a socket are virtually zero.
🤖🤖⚪ - It’s slop, but it’s usually disguised well enough to pass as real code if you aren’t looking for it.
💥 - It will cause hard-to-catch bugs and can become enshrined forever in the codebase if someone else ends up using it.
Treatment: Sometimes, you’re in the business of building lockable-socket-shaped services, but if you are working with other people then it’s much more likely someone already built one. If not, maybe at least put it in a different PR?
More often, these are symptoms of a design bug. Fix the design! Don’t document the lockable socket to convince me it’s the next big thing in microservice management.
😐 Validate, Don’t Parse
The inverse of Parse, don’t validate. The code does some preparation work that is required for correctness, but doesn’t encode the result in the type system.
For example, say you make or read some list that needs to be sorted:
def make_sorted_list():
    return [1,2,4]
data = make_sorted_list()
bisect(data, 3)
A classic slop move would be to add a check that the list is actually sorted:
 def make_sorted_list():
     return [1,2,4]
+def validate_list_is_sorted(input):
+    assert sorted(input) == input
 data = make_sorted_list()
+validate_list_is_sorted(data)
 bisect(data, 3)
🤖🤖⚪ - Classic slop - no value, but correct and would even catch rogue versions of make_sorted_list, which is probably why some TDD code looks like this.
😐 - There are more lines to read and more tests to run, and some edge cases can still slip by (it just looks like they can’t).
Treatment: Depending on how expressive your language of choice is, either remove the check or use a type that guarantees the list is sorted:
struct SortedVec<T>(Vec<T>);
fn make_sorted_list(...) -> SortedVec<u8> { ... }
fn bisect(data: SortedVec<u8>, needle: u8) -> usize { ... }
Other common forms: inserting an item into a dictionary and then checking the item is there, adding an item to a list and checking the list isn’t empty, doing string manipulation like trim and then validating the new string has a specific length, etc.
😐 Load-bearing Façade
In the before times, there was an infamous design pattern, the Facade.
Every action that has one or more steps can be Facade-d over:
class Bar: ...
class Foo:
    bar: Bar
def make_bar() -> Bar: ...
def make_foo(bar: Bar) -> Foo: ...
# `get_foo` is a facade.
def get_foo() -> Foo:
    bar = make_bar()
    bar = bar.with_timeout(1)
    foo = make_foo(bar)
    foo.start()
    return foo
🤖🤖⚪ - Facades always were almost-slop, but recent advances in slop generation pushed the envelope here.
What happens when a refactor causes Foo to no longer need a Bar?
 class Foo:
-    bar: Bar
+    baz: Baz
make_bar is load bearing (🙄): it is used in tests, it’s still part of get_foo and with_timeout could have unexpected side effects. Etc, etc.
“Best keep it.”
def test_make_foo():
    bar = make_bar()
    assert make_foo(bar) is not None
😐 - Fluff code didn’t kill anyone, probably.
Treatment: Exfoliate. Facades are common, making them a prime reason for keeping old cables code around for show.
Always check if the thing that claims to still need something is, itself, still needed.
☣️ Paranoia-Driven Tests
Tests! Tests are awesome. But how do you decide what to test?
We can always add another test that checks for things that don’t happen… but are these tests adding any value?
def sum(a, b): ...
def test_sum():
    with pytest.raises(ValueError, match="must be a number"):
        sum("1", None)
    assert sum(1, 2) != 5
Or even more extreme - what about testing the validation for things that don’t happen:
def validate_stuff() -> str: ...
def test_validate_stuff():
    assert "boogieman" not in validate_stuff()
🤖🤖⚪ - LLMs popularized this genre, but Mock.assert_not_called was shipped in Python 3.5 (2014), so it’s hard to say who is the Trope Maker in this case.
☣️ - See Change-Detector Tests Considered Harmful.
Treatment: Each test must produce shareholder value. You are the shareholder. Delete tests that don’t produce value.
☣️ Insanity-Driven Tests
Turning the paranoia to 11, we can also test each and every line of a function:
def do_request():
    ...
    request_took_metric.observe(took_ms) 
    logger.info("Request done.")
def test_request():
    do_request()
    assert request_took_metric.get_value() > 0
    assert logger.called_with(level=INFO, message="Request done.")
You would think that no sane human or bot would write this, but consider:
- This was in the dataset.
- I personally have seen this in old code.
- There’s a built-in assertLogs in unittest.
- I have seen much, much worse.
This is an endgame variety of the Change-Detector Tests. They take TDD and pretend it’s the Cold War and the Soviets are sabotaging the codebase.
Treatment: Same as the previous point - delete and move on.
💥 Sneaky Dict Side Dish
A subtle and sinister variation on the tried-and-tested Dict Soup:
# Party like it’s 2005.
def foo(): return {"foo": 1}
def foo_with_db(): return {"foo": 1, "db": ...}
🤖⚪⚪ - This went out of fashion years ago, but has made a comeback in the form of a side channel for anything that’s too painful to add to the “real” API:
# Party like it’s 2025.
def foo_with_extra_stuff(idx: int, stuff: dict):
     return Foo(idx, db, stuff=stuff)
def process_bar(bar: Bar) -> (int, dict):
    ...
    return 1, {"task_took_ms": now() - t0, "missed": ...}
💥 - It’s a bad one, and there’s a good reason it went out of fashion. Avoid at all costs. You will regret pushing this one to prod.
Treatment: Do or do not - if something is important, it should be typed and documented and be given attention and effort, but if it isn’t, it should be removed.
☣️ Thesaurus-Oriented Naming
Let’s say you look for
a word for two things connected at the middle
A thesaurus, or a creative individual, might suggest a Coupler, or a Junction, or a Nexus, or a Conduit.
They can link, couple, entwine, intersect, unite, and attach.
However,
def connect(source, dest) -> Connection: ...
is probably the only correct answer: there’s no need to open the thesaurus.
What if we need something that really, really, really has to have that specific connotation of “middle”?
def connect_mid(source, dest) -> MiddleConnection: ...
But honestly? Unless there’s a non-middle connection as well, just call it Connection. Less is more.
☣️ - It hurts humans reading your code the most, preventing them from grasping it and perpetuating LLM-only edits to the code.
😐 Pinching Keystrokes
Like the C developers of old, more recent vintages of LLMs were also RL-ed to use fewer tokens.
// Ahh, the good old days (?).
int *x, *p, *q, **dd;
There’s also some pretext for shortening long things like package names, which is how we got to this:
import numpy as np # good, honorable, classy
import json as j # evil, lazy, rowdy
Treatment: Unless it is a common abbreviation that’s well documented, always use the full name. Always.
☣️ Parsing XML with Regexes
You can’t parse XML with a regex.
But that didn’t stop generations of {beginners,LLMs} from trying.
Sometimes it’s just plucking a value from a JSON string:
data = '{"name": "Bob"}'
name = re.search(r'"name"\s*:\s*"([^"]*)"', data).group(1)
Sometimes it’s a more sneaky version like ad hoc string escaping with replace:
replace(
    var.some_url,
    var.some_str_template, 
    urlencode(
        replace(replace(replace(var.some_value, "\\", "\\\\"), "\"", "\\\""), "\n", "\\n")
    )
)
☣️ - It might even cover all the cases in a specific scenario, but it’s a bug waiting to be triggered!
Treatment: Avoid, but like in the MacGyver Class, these are usually signs that something went wrong somewhere else, and fixing the root issue will probably help more than importing-the-right-library.
☣️ Disposable Reusable {Closure,Struct,Interface}
Do you have a box of cables you don’t want to let go of? LLMs have a similar tendency towards any and all constructs - they’ll name them, document them, test them - but only use them once.
let make_i32 = |v| { v as i32 };
return optional_string.map(|s| make_i32(&s))
process := func(x int) {
    s.actuallyDoSomething(x)
}
for _, item := range items {
    process(item)
}
🤖🤖⚪ - Good code might also do this when it makes sense in context, but it should be used sparingly.
☣️ - It’s a good way to spaghettify code and make it less understandable.
See also: disposable classes that have two fields and are only used in one place, and interfaces with one function that are only used by one module.
P.S
Also, I’m thinking of updating this list as we invent (discover?) more interesting and strange forms of slop.
So send your slop my way at slop@bikinibottom.io!
Gotta catch them all.
- Why am I still reading code? Mostly, for the love of the game. ↩︎
```


### 3. Continuwuity v26.11.0

- **source:** lobsters
- **title:** Continuwuity v26.11.0
- **url:** https://forgejo.ellis.link/continuwuation/continuwuity/releases/tag/v26.11.0
- **score:** 25
- **metrics:** {"score": 25, "comments": 0}
- **topics:** ["distributed", "release"]
- **created_at:** 2026-12-02T07:26:41.031-06:00
#### Description

```
distributed, release
```

#### Content

```
- v26.11.0 Some checks failedChecks / Prek / Check changed files (push) Successful in 6sChecks / Prek / Pre-commit & Formatting (push) Failing after 1m4sBuild / Debian DEB / build (amd64, debian-oldstable) (push) Successful in 9m15sBuild / Debian DEB / build (amd64, debian-latest) (push) Successful in 13m42sBuild / Debian DEB / build (arm64, debian-latest) (push) Successful in 7m32sBuild / Debian DEB / build (arm64, ubuntu-latest) (push) Successful in 8m38sDocumentation / Build and Deploy Documentation (push) Failing after 33sBuild / Static via Nix / Build conduwuit-linux-static-arm64 Binary (push) Successful in 11m36sChecks / Prek / Clippy and Cargo Tests (push) Successful in 10m35sRelease Docker Image / Build linux-amd64 (max-perf) (push) Has been skippedRelease Docker Image / Build linux-arm64 (max-perf) (push) Has been skippedRelease Docker Image / Build linux-arm64 (release) (push) Successful in 12m27sRelease Docker Image / Build linux-amd64 (release) (push) Successful in 9m24sRelease Docker Image / Create Max-Perf Manifest (push) Has been skippedBuild / Debian DEB / build (amd64, ubuntu-latest) (push) Successful in 7m48sRelease Docker Image / Create Multi-arch Release Manifest (push) Successful in 17sRelease Docker Image / Mirror Images (push) Has been skippedBuild / Debian DEB / build (arm64, debian-oldstable) (push) Successful in 8m57sBuild / Debian DEB / build (arm64, ubuntu-previous) (push) Successful in 28m10sRelease Docker Image / Release Binaries (push) Successful in 19sBuild / Static via Nix / Build conduwuit-linux-static-amd64 Binary (push) Successful in 35m22sBuild / Static via Nix / Release Binaries (push) Successful in 25sBuild / Debian DEB / build (amd64, ubuntu-previous) (push) Successful in 42m19sStable 
							
							
								released this
							
							
								2026-11-30 21:58:12 +00:00
							
							
								| 6 commits to main since this release
							
						
- Experimental features are now opt-in
- Unauthenticated media has been fully removed, after being disabled by default in 26.9.0
- Packagers may need to update build configuration
- SEC25 fix. See https://forgejo.ellis.link/continuwuation/advisories at a later date for more info. Reported by @nex. Contributed by @jade. (SEC25)
- SEC29 fix. See https://forgejo.ellis.link/continuwuation/advisories at a later date for more info. Contributed by @nex. (SEC29)
- SEC48 fix. See https://forgejo.ellis.link/continuwuation/advisories at a later date for more info. Reported by @eleboucher. (SEC48)
- SEC50 fix. See https://forgejo.ellis.link/continuwuation/advisories at a later date for more info. Contributed by @jade. (SEC50)
- SEC51 fix. See https://forgejo.ellis.link/continuwuation/advisories at a later date for more info. Contributed by @jade. (SEC51)
- SEC53 fix. See https://forgejo.ellis.link/continuwuation/advisories at a later date for more info. Reported by @poolcritter. Contributed by @nex. (SEC53)
- Observability: Added opt-in OpenTelemetry metrics, exported over OTLP or scraped by Prometheus from /_continuwuity/metrics, and a Grafana dashboard. Contributed by @eleboucher. (prometheus-metrics)
- Networking: Add support for using custom DNS servers instead of using /etc/resolv.conf. Contributed by @s1lv3r. (#2056)
- Federation: 
  - Added support for acting as a trusted server, meaning the trusted_servers list can consist of servers that are either Synapse OR continuwuity. (#2314)
  - Added support for servers returning 410 gone to indicate they are no longer serving a Matrix server (MSC4188). Contributed by @nex and @silversys (#2355)
  - Check content-type header on federation responses, ignoring any that don't match (spec compliance)
  - Implemented unstable support for MSC4560 (Stripped state requests over federation). Contributed by @ginger.
- Appservices: Appservices now receive typing indicators and read receipts. Contributed by @Jade (#2327)
- Client: 
  - Added support for MSC4388, allowing compatible Matrix clients to log in to Continuwuity by scanning a QR code on an already logged-in client. Contributed by @ginger. (#2429)
  - Added the GET /_matrix/client/v1/rooms/{roomId}/timestamp_to_event endpoint as per MSC3030, letting clients find the event closest to a given timestamp. Contributed by @eleboucher.
  - Added support for the stable MatrixRTC transports discovery endpoint (GET /_matrix/client/v1/rtc/transports) from the accepted MSC4143, advertised via the org.matrix.msc4143.stable unstable feature. The unstable endpoint remains available. Contributed by @Henry-Hiles (QuadRadical).
  - Added experimental support for MSC2815, allowing room moderators to fetch the original content of redacted events, behind the allow_moderators_to_view_redacted_content config option. Contributed by @eleboucher.
  - Added experimental support for MSC4494: Membership-based invite blocking (#2297)
  - Advertise support for Matrix v1.6. Contributed by @jade (#2593)
- Authentication: 
  - Continuwuity will now request the profile OIDC scope from identity providers by default to improve compatibility with identity providers that require it to access users' profile claims, as recommended by the OIDC specification. Contributed by @ginger. (#2588)
  - Continuwuity now supports configuring additional trusted audience values for deployments using OIDC with an IDP that sends them. Contributed by @ginger (#2226)
  - Added support for MSC4363 (OAuth step-up authentication). Contributed by @ginger.
  - Added support for MSC4484. Clients which use the built-in Matrix server administration APIs will need to ask for the appropriate scope when signing in with OAuth. Contributed by @ginger.
  - The first-run version of the web UI now includes a link to the registration page. Contributed by @ginger
  - Profile banners are now treated as images when imported from OIDC claims, like avatars already were.
- Admin: 
  - "!admin users list" now hides deactivated users by default, but can display them with the optional "--show-deactivated" flag. "--hide-suspended" and "--hide-locked" have been added as well, which stop suspended and locked users from being displayed respectively. Contributed by @Clubs. (#2292)
  - !admin token issue can no longer issue registration tokens when allow_registration is false. Contributed by @Clubs.
- Changed the policy on unstable features, disabling most by default and making them configurable in a tidy little experiments configuration. See also: #1884. (#2517)
- Dropped support for hardened_malloc and add support for mimalloc instead. Contributed by @nex and @jade. (#2564)
- Remove support for legacy, unauthenticated media, including the allow_legacy_media and freeze_legacy_media options.
- Fixed /get_missing_events rejecting requests with more earliest_events than the limit. Contributed by @eleboucher. (get-missing-events-earliest-limit)
- Fix outgoing federation stalling after a sender worker panics. Contributed by @eleboucher. (sender-supervision)
- Invitees are now added as room creators when creating a v12+ trusted private chat. Contributed by @ginger. (#2162)
- Fixed push gateway URLs containing the configured notification path outside of their suffix. Contributed by @eleboucher. (#2261)
- "!admin users change-email" now verifies a user exists before attempting to change their email. Contributed by @Clubs. (#2298)
- Fixed URL preview image MIME types and rejected failed downloads. Contributed by @eleboucher. (#2308)
- Correctly set RocksDB column options, including enabling block caches. Contributed by @Jade (#2345)
- Fix some possible deadlocks/freezes and reduce lock contention (improving performance). Contributed by @Jade (#2351)
- Fixed Prometheus accounting for in-flight requests, federation PDU lag, latency buckets, and thumbnail sizes. Contributed by @eleboucher. (#2354)
- Once again fixed how room extremities are handled, fixing a problem that made continuwuity gradually make rooms needlessly complex, which also caused more frequent state resets. (#2356)
- Requests waiting on /_matrix/client/v3/sync can now be interrupted by the server shutdown, unblocking the 30-second shutdown delay imposed on a quiet server. (#2361)
- The OAuth identity reset page is no longer linked from the account management UI to reduce confusion. Contributed by @ginger. (#2383)
- Fixed a worker panic when knocking on a room over federation. Contributed by @eleboucher. (#2387)
- Perform more validation on events received during atomic gapfill from remote servers, fixing a panic if bad data was persisted by another server and later lazily fetched by us. (#2400)
- Fix remote server key signature verification when extra fields exist. Contributed by @hexchen (#2415)
- Redirect URIs in OAuth clients' metadata are now properly validated to be on a subdomain of the OAuth issuer URL domain. Contributed by @ginger. (#2421)
- Fix v12 rooms created by the same user in the same millisecond ending up as the same room. Contributed by @eleboucher. (#2424)
- Client-server API endpoints are now properly ratelimited for unauthenticated requests. Contributed by @ginger. (#2444)
- URL previews no longer completely fail if downloading auxiliary content (images/videos/audio) fails. Contributed by @nex. (#2448)
- Setting m.fully_read via the account data endpoints now returns 405 M_BAD_JSON as required by the spec, instead of 400. (#2451)
- Setting profile data that would make the profile exceed 64 KiB now returns 400 M_PROFILE_TOO_LARGE as required by the spec, instead of a 500 error. (#2451)
- Setting a profile key longer than 255 bytes now returns 400 M_KEY_TOO_LARGE as required by the spec, instead of 413 M_TOO_LARGE. (#2451)
- Appservices masquerading as a device that does not exist now receive 400 M_UNKNOWN_DEVICE as required by the spec, instead of 403 M_FORBIDDEN. (#2451)
- The m.forget_forced_upon_leave capability now reflects the forget_forced_upon_leave config option instead of always being advertised as enabled. (#2452)
- Fixed push notifications for membership events setting user_is_target based on the sender rather than the user being notified. (#2454)
- Ensure HTTP clients actually follow the dns_servers config option. Contributed by @silversys (#2460)
- /_matrix/client/v3/sync no longer waits 30 seconds if the timeout parameter is omitted or set to zero, correctly reflecting the specification's rule that such requests should return immediately, even if they are empty. (#2462)
- Reworked event relations to follow the spec more closely. Pagination of /relations now returns the correct pages and next_batch tokens, recursive relations are returned in the right order without duplicates, and bundled m.reference aggregations now include every reference. Contributed by @Henry-Hiles (QuadRadical). (#2465)
- Read receipts are now more spec compliant, will work better in threads and are less likely to end up causing loops with other software. Contributed by @Jade (#2481)
- Fix the DNS resolver failing to start without /etc/resolv.conf when dns_servers is configured. Contributed by @eleboucher. (#2495)
- Fixed OIDC logins failing after the identity provider rotates its signing keys. Contributed by @eleboucher. (#2497)
- Fixed the experiments implementation in #2517 not properly disabling some functionality when associated experiments weren't enabled. (#2533)
- The sticky events feature flag is correctly advertised in /_matrix/client/versions again after it was accidentally removed in #2517. (#2542)
- A message is now sent to the admin room when a user logs in for the first time through an OIDC provider, if admin room notices are enabled. Contributed by @ginger. (#2561)
- Fix soundness and correctness issues in the jemalloc interface, improving performance. Contributed by @Jade (#2565)
- Modernised the room knocking helper functions to make them match the behaviour of our room join helpers, which are safer and more efficient. This also fixes a bug that caused an error when knocking on rooms not local to the server. Cont
```


### 4. NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security

- **source:** lobsters
- **title:** NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security
- **url:** https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/
- **score:** 14
- **metrics:** {"score": 14, "comments": 4}
- **topics:** ["cryptography", "security"]
- **created_at:** 2026-12-02T10:29:47.376-06:00
#### Description

```
cryptography, security
```

#### Content

```
Access Denied
You don't have permission to access "http://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/" on this server.
Reference #18.a8dc55b8.1796235906.23cf0e16
https://errors.edgesuite.net/18.a8dc55b8.1796235906.23cf0e16
```


### 5. The Cabinet of Keyboard Curiosities

- **source:** lobsters
- **title:** The Cabinet of Keyboard Curiosities
- **url:** https://www.datagubbe.se/keycurcab/
- **score:** 19
- **metrics:** {"score": 19, "comments": 5}
- **topics:** ["hardware"]
- **created_at:** 2026-12-02T03:04:44.944-06:00
#### Description

```
hardware
```

#### Content

```
The Cabinet of Keyboard Curiosities
Advent 2026
As far as key placement is concerned, most computer keyboards today look roughly the same. There's Escape and F keys at the top, a Caps Lock key below Tab, and modifier keys on the outer edges of the space bar row. Unless it's some compact model, there's also usually a numpad and set of arrow keys in the "inverted T" configuration. Most of this is based on the layout of IBM's 1985 Model M keyboard, and I suppose nobody dares to stray too far from this standard, since it's what's everyone's gotten used to.
This hasn't always been the case, and there was a time when no two computer brands or keyboard manufacturers agreed on much of anything except the basic alphanumeric layout. I'm not going to pretend this, in particular, was the good old times, because inverted T arrows and an otherwise reasonably standardized layout are very convenient when switching between machines.
Nevertheless, there's been some spectacular keyboards through the ages. It would be impossible to mention all of them, but below is a small, curated selection. All the images can be clicked to view a higher-resolution version.
Lear Siegler ADM-3A (1976)
The LSI ADM-3A was an early terminal, and has had an inordinate amount of influence on the world of text editing. This model is, at least according to lore, what Bill Joy used when writing the vi text editor. There are certainly no inverted T arrow keys here, but the H, J, K and L keys are adorned with arrows. These indicate the function of Ctrl+H, Ctrl+J, etc, and correspond to the keys for cursor movement still used in vi, vim, and other derivatives. Also note how Esc is more conveniently placed close to the home row, and that Ctrl is in what some still consider "the correct place", above the left shift key.
Personally, I'm more interested in the "HERE IS" key. It was apparently used to send a sort of handshake to the remote host, so that the mainframe knew the terminal was still connected. More information is available here.
Space-cadet (1978)
Speaking of keyboards that influenced popular text editors, here's the Space-cadet. It was designed for use with Lisp programming on Lisp machines, which were computers built specifically to make Lisp run fast (which, according to some, is still an unsolved problem).
The Space-cadet was influential in the creation of what eventually became the Emacs text editor, and users might recognize the modifier keys called Meta, Hyper and Super. Hardcore fans can buy a modern recreation for a very large sum of money.
(I suppose I should also mention A Programming Language and APL keyboards here, since I don't want to get beat up by a mob of angry array aficionados.)
DEC LK201 (1982)
The DEC LK201 was designed for and shipped with DEC's VT220 terminal. At a first glance, it might look like any modern computer keyboard. Several keys are missing, however, and Ctrl is fighting for space (as in room, not the key) next to Caps Lock. The numpad is there, though, and the inverted T arrows. The LK201 wasn't first with the inverted T, but I dare say it helped popularize it. We've not quite arrived at the modern standard layout yet, but we're getting there.
IBM Model M (1985)
Here's the fabled IBM Model M, although in a funky variety with RGB modifier keys and a built-in trackball (this is a cabinet of curiosities, after all). Most modern typists would probably feel right at home here: Apart from the addition of Windows keys, the cheap Logitech keyboard I'm writing this text on has essentially the same layout - including the tall plus key on the numpad and the little gap on the right hand side of the Caps Lock key.
Sinclair ZX80 (1980)
So far, we've looked at expensive keyboards and computer systems intended for professional use. To make computing affordable for the average consumer, many manufacturers cut costs and corners by either 1) building the computer and keyboard into a single unit, 2) skimping on said keyboard, or 3) both of the above. The most glaring example is perhaps the cheap membrane keyboard on the Sinclair ZX80, a machine that sported a whopping 1 KB of RAM and blanked the entire display when a key was pressed.
The engineers probably knew just how bad the keyboard was, because each key also corresponds to a shorthand for a BASIC keyword: Instead of typing GOSUB, the user can just press V. Since it was mostly used for simple BASIC programming anyway, this made matters slightly better.
Sinclair ZX Spectrum (1982)
The Speccy is no doubt one of the most beloved home 8-bit home computers. It was cheap, it was cheerful, and true to Sinclair form, it had an abysmal keyboard. The cheap rubber keys, in the style of a pocket calculator, were certainly a step up from the membrane affair of the ZX80, but still not exactly a dream come true for touch typists. Like its predecessor, it features BASIC keyword shorthands, and a completely bizarre placement of the space "bar".
SAGA 1 Emperor (1984)
Since the ZX Spectrum was a popular computer with an unpopular keyboard, replacement hardware soon emerged. The SAGA 1 Emperor was one such offering, which clamped on top of the Spectrum's motherboard. Even further assembly was required: the key legends came on a sticker sheet, and the user had to apply them to the keycaps.
I've used an Emperor 1 a few times, mostly for playing Jetpac. The 1980s was a long time ago, but as I remember it, it was a fairly creaky and uncomfortable construction. Still, it was miles better than what it replaced.
Telenova COMPIS (1984)
COMPIS stands for COMPuter In School, and is indeed a computer specifically designed and manufactured for the Swedish school system. Despite kompis meaning mate (or buddy in the US), the computer itself was a fairly unfriendly concoction that ran CP/M-86 on an 80186 and came with a monochrome green screen - but it does have a spectacularly odd keyboard! I suppose the brown and beige aesthetic might feel retro-funky to some people these days. Personally, I'm just brought back to the stale air and annoyingly positive motivational posters of a school nurse waiting room, on a gloomy winter Tuesday, in a Sweden long lost in time. Which is why I've chosen similar colours for my website.
Astute readers might notice that a single key is missing from the particular keyboard depicted above. Coincidence? I think not!
The one key that's gone AWOL is of course UTPLÅNA - OBLITERATE in English. Who wouldn't want to steal that? The other keys depicted here, apart from START STOP, are INPASSA (Insert), SÖK (Search) and AVBRYT (Abort).
I'm old enough to have used COMPIS in a touch typing class in grade school (I did not, in fact, learn touch typing), but regrettably I don't remember what UTPLÅNA or any of the other peculiar keys were actually used for. It's probably something boring, like a bad translation of Delete.
Alas, I can't even remember if the keyboard was decent to type on. I'm sure it was a sturdy, efficient, government-approved piece of quality hardware, unlike the flimsy, glossy iPads used in education today.
Macintosh 128k (1984)
The first Mac keyboard was a minimalist affair: No function keys, no numpad, nothing. Unlike the Apple IIc and Apple IIgs, but exactly like the Apple Lisa, the Mac has no arrow keys at all - because who needs arrows when you've got a mouse?
Everybody, that's who, so those were added on later models.
Commodore PET 2001 (1977)
When Commodore pivoted to computers, they were already in the business of manufacturing electronic calculators and sheet metal filing cabinets. Hence, the PET 2001 keyboard combines these two products into a tour de force of unprecedented typing comfort.
The character graphics on the key legends are known as PETSCII, and followed along to both the VIC-20 and the immensely popular C64. Luckily, both of those machines were equipped with much better keyboards.
Atari ST (1985)
The Atari ST line of computers is instantly recognizable by their slanted F keys, which admittedly look rather cool. The keyboard itself feels terribly mushy, and I personally don't enjoy typing on it at all.
Layout-wise, the Model M era is starting to manifest, but there are some curious outliers to the right of the Return key, and Caps Lock has a particularly unique placement. The model depicted above is a never-released 130ST prototype, but the same layout was kept throughout Atari's ST line and its successors, up to and including their last computer, the Falcon 030 released in 1992.
Commodore Amiga 1000 (1985)
The A1000 is the only Amiga model not to have the "inverted T" arrows. The clever compromise between Ctrl and Caps Lock was however kept on later models, although the numpad was changed into something more recognizable to modern users. The Caps Lock indicator LED is placed inside the actual Caps Lock key, a concept that was also kept on all subsequent models. This LED placement wasn't unique to the Amiga: among others, some Sun keyboards also have this feature.
As can be seen on one of my Amigas above, all later Amiga models (from the 500 through to the 4000) had a layout more reminiscent of the Model M. This is the default keyboard for me, because it's what I grew up with. Consequently, I think it offers a great typing experience. Others might disagree, but the important thing is that it's better than the Atari ST's mush.
Amstrad CPC 472 (1984)
The Amstrad CPC line of of home computers came in a wide variety of models, all of them with interesting designs. The 472 depicted above is a modified version of the 464, created to circumvent Spanish import tariffs. I've always liked this look, with RGB colours on black and a built-in cassette player. The layout seems fairly reasonable, except for the rather lengthy distance between the home row and the arrow keys.
Photo © Igor Clukas, CC BY 2.5
Spectravideo SV-318 (1983)
Spectravideo released a whole range of 8-bit home computers. This one probably has the worst keyboard of the lot, but on the other hand, it's got a built-in joystick in lieu of arrow keys. I'm not sure if I'd find it fun or tedious to use a joystick for text editing, but I'd be willing to give it a go.
Sony HitBit F1XD (1987)
When it comes to futuristic computer designs, Japanese MSX machines are the best of the bunch. Look at all those LEDs and curious buttons! Look at the arrow keys, clearly designed with gaming in mind! Look at that cool splash of red on the floppy drive! LOOK, DAMNIT!
Apparently the sliders - Speed Controller and Ren-Sha Turbo - are useful in games, since they provide slow motion and autofire functions, respectively.
Al-Amiah Sakhr AX-170 (1986)
Al-Amiah was a Kuwaiti company importing MSX computers for resale on the Arabic market. This particular model was originally manufactured by Sanyo. Not quite as decked-out as the Sony F1XD, this design is still something out of the ordinary (and it's not cheating, because the the computer is the keyboard, and I decide the rules on my own website!). I can see Sony's HitBit above being used by some cyberpunk hero like Case in Neuromancer, whereas this slightly more corporate aesthetic would probably have been preferred by the Yakuza.
NeXT Cube (1990)
NeXT is what Steve Jobs did after he'd been ousted from Apple in the 1980s. Although never very successful, both the hardware and OS were extremely good-looking and rather pleasant to use. The keyboard layout is a fairly standard affair, with the exception of specific keys for controlling power, volume and screen brightness. It's not visible in the picture, but the mouse is supposed to be plugged into the back of the keyboard.
Typing-wise, I don't recall this keyboard being anything out of the ordinary: just a forgettable, decent, non-controversial experience.
Sun SPARCStation 5 (1994)
Sun Microsystems produced an impressive variety of workstations, and probably almost as many keyboard models. This particular one is for the SPARCStation 5/10/20 range and like the NeXT keyboard above, it's got special 
```


## RSS feeds (9 items)

### 1. Bringing dots to more people in ChatGPT

- **source:** openai_news
- **title:** Bringing dots to more people in ChatGPT
- **url:** https://openai.com/index/bringing-dots-to-more-people-in-chatgpt
- **score:** 500
- **metrics:** {}
- **created_at:** Wed, 02 Dec 2026 00:00:00 GMT
- **description:** 
#### Content

```
Dots are now available with ChatGPT Plus worldwide. Get a proactive assistant that handles everyday tasks, works across your apps, and helps at home and at work.
```


### 2. OpenAI and AWS expand partnership at re:Invent

- **source:** openai_news
- **title:** OpenAI and AWS expand partnership at re:Invent
- **url:** https://openai.com/index/openai-aws-reinvent-2026
- **score:** 500
- **metrics:** {}
- **created_at:** Tue, 01 Dec 2026 16:30:00 GMT
- **description:** 
#### Content

```
OpenAI and AWS are expanding their partnership to help enterprises strengthen cyber defenses and bring AI into production.
```


### 3. Netomi unlocks the agentic web for the enterprise

- **source:** openai_news
- **title:** Netomi unlocks the agentic web for the enterprise
- **url:** https://openai.com/business/customer-stories/netomi-2026
- **score:** 500
- **metrics:** {}
- **created_at:** Mon, 30 Nov 2026 08:00:00 GMT
- **description:** 
#### Content

```
Netomi’s Agentic Digital Experience Studio uses OpenAI’s frontier intelligence to shape a brand’s digital world as each customer explores it.
```


### 4. How agents are reshaping software engineering

- **source:** google_ai
- **title:** How agents are reshaping software engineering
- **url:** https://blog.google/innovation-and-ai/technology/developers-tools/google-antigravity-varun-mohan/
- **score:** 500
- **metrics:** {}
- **created_at:** Mon, 30 Nov 2026 17:00:00 +0000
- **description:** 
#### Content

```
Portrait of Google Antigravity lead Varun Mohan smiling outdoors, wearing glasses and a dark green knit polo shirt.
```


### 5. We're rolling out a new model training control for Search Services History.

- **source:** google_ai
- **title:** We're rolling out a new model training control for Search Services History.
- **url:** https://blog.google/products-and-platforms/products/search/search-services-history-controls/
- **score:** 500
- **metrics:** {}
- **created_at:** Mon, 30 Nov 2026 15:00:00 +0000
- **description:** 
#### Content

```
<img src="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Search_Control_social.max-600x600.format-webp.webp" />Manage your Google data with a new setting that lets you opt out of AI training while keeping your Search, Maps, and Shopping history. Update yours.
```


### 6. How Gemini is changing the game for Golden State's organization and fans.

- **source:** google_ai
- **title:** How Gemini is changing the game for Golden State's organization and fans.
- **url:** https://blog.google/products-and-platforms/products/gemini/gemini-golden-state/
- **score:** 500
- **metrics:** {}
- **created_at:** Tue, 24 Nov 2026 16:00:00 +0000
- **description:** 
#### Content

```
<img src="https://storage.googleapis.com/gweb-uniblog-publish-prod/images/Google_Gemini_1.max-600x600.format-webp.webp" />Google Gemini partners with Golden State to power fan experiences and business operations for the Warriors, Valkyries, and Chase Center. See the news.
```


### 7. Instagram bans ‘unlabeled realistic AI content’ from recommendations

- **source:** verge_ai
- **title:** Instagram bans ‘unlabeled realistic AI content’ from recommendations
- **url:** https://www.theverge.com/tech/1048699/instagram-unlabeled-ai-content-recommendations-blocked
- **score:** 500
- **metrics:** {}
- **created_at:** 2026-12-02T11:00:00-05:00
- **description:** 
#### Content

```
Meta is introducing new rules to help Instagram and Facebook users avoid seeing AI fakes in their feed that haven't been clearly labeled. In new changes announced today, Meta says its expanding AI labeling requirements to include photorealistic images, alongside making "unlabeled realistic AI content" ineligible to appear in recommendations. The new image labeling rule [&#8230;]
```


### 8. OpenAI just dropped the cost of Dots by $80 a month

- **source:** verge_ai
- **title:** OpenAI just dropped the cost of Dots by $80 a month
- **url:** https://www.theverge.com/ai-artificial-intelligence/1048500/openai-chatgpt-dots-plus-mobile-redesign
- **score:** 500
- **metrics:** {}
- **created_at:** 2026-12-02T09:30:00-05:00
- **description:** 
#### Content

```
OpenAI's Dots AI agents will be available on ChatGPT's $20-per-month Plus tier beginning today, the company announced. OpenAI originally launched Dots in September, but they were first available on ChatGPT Pro tiers, which start at $100 per month, and for Business Premium and Enterprise users. Dots are also coming to the European Economic Area, the [&#8230;]
```


### 9. Google makes it easier to find your favorite websites in Search, Discover, and AI Mode

- **source:** verge_ai
- **title:** Google makes it easier to find your favorite websites in Search, Discover, and AI Mode
- **url:** https://www.theverge.com/tech/1048580/google-favorites-search-news-discover-ai-summaries
- **score:** 500
- **metrics:** {}
- **created_at:** 2026-12-02T07:27:57-05:00
- **description:** 
#### Content

```
Google is rolling out Search updates that aim to surface more of your preferred websites and help publishers see how often they're appearing in AI Search features. One of the changes is a unified "Favorites" feature, which allows you to see more content from your go-to websites across Top Stories, Discover, AI Mode, and Search [&#8230;]
```


## TechCrunch (5 items)

### 1. AI software factories still need human help, says Sonar CEO Tariq Shaukat

- **source:** TechCrunch
- **source_id:** https://techcrunch.com/?p=3194377
- **title:** AI software factories still need human help, says Sonar CEO Tariq Shaukat
- **url:** https://techcrunch.com/2026/12/02/ai-software-factories-still-need-human-help-says-sonar-ceo-tariq-shaukat/
- **score:** 500
- **topics:** ["AI", "ai coding", "conference"]
- **published_at:** Wed, 02 Dec 2026 17:02:00 +0000
- **created_at:** Wed, 02 Dec 2026 17:02:00 +0000
- **collected_at:** 2026-12-02T18:25:04.864425+00:00
#### Description

```
"At least for the foreseeable future, there's a huge role for human beings in making sure the coding agent has the right information and the right context."
```

#### Article Text

```
AI has made writing code easier than ever. The trickier bit has been how to determine whether that code is any good and whether it works within a sprawling, complex codebase. That tension over the practical problems of AI-driven software development was a recurring theme this week at the AI Dev conference in New York, hosted this week by Andrew Ng’s DeepLearning.ai.
The software factory model remains hugely popular among AI-focused developers, but getting these factories to work effectively requires a lot of careful tinkering, both with the core models and with the harnesses and context surrounding them.
One of the sharpest voices at the conference was Sonar CEO Tariq Shaukat, who used his opening talk to highlight a growing problem in AI-driven development: confidence in the code it produces. Formerly the president of Google Cloud, Shaukat made the case that while code is now abundant, confidence has never been more scarce. It’s a common topic for Shaukat, and one with significant implications for the industry.
I sat down with Shaukat at the conference to talk through his ideas and what they mean for human software developers trying to thrive in the AI era.
Outside the industry, a lot of people see coding as something we can basically hand over to AI. But a big part of your talk was making the case that it’s more complicated than that. Where do you see problems cropping up in AI-driven development?
There’s a lot of demonstrations of how effective AI is at coding, but they’re all given in these pristine environments. The moment you get into anything more complicated, you see these problems emerge. The model can verify a small piece of code, but verifying a million lines of code, a whole codebase, is a much, much harder thing. It still requires a lot of judgment to do that.
In your talk, you cited research showing how often AI judges will change their mind when contradicted by another model, or even just when asked the same question twice. Should we not trust AI with that judgment?
I’ll give you an example: In this one codebase I was just looking at, Claude code found 40 issues. Then I ran it again and it found 11. I ran it again, and it found 18. So what’s right? You could ask the next agent to actually say what’s right and what’s not right. But you’re kind of compounding the problem at that point because that second agent will also have this variance in it.
I don’t think you can throw more agents at a problem and expect it to have a better outcome. It’s going to cost you a lot more tokens. It’s going to cost you a lot of time. And what we’ve seen is that it doesn’t always solve the problem.
Now, what you can do is tell the model, “We’re looking for this specific type of security issue. Here’s what a good result looks like. Here’s what it doesn’t look like, etc.” You teach the agent how to verify its own results, and build that knowledge into the harness itself. At that point, it all comes down to finding the expertise and encoding it into the harness.
Once you’ve set up that process, can you fully automate software development? Or are we still not there yet?
It depends on your appetite for risk. For most global 2,000 companies, the core software actually matters. But there are still certain parts of what you do that probably don’t matter that much, and so there you can make it fully automated and do what’s called a dark factory. There’s other parts that literally the regulations say you must review this code. A human must review it. So there, it’s going to be a completely light factory.
At Sonar, we talk a lot about dim factories, which means you don’t check every single piece. I think most software inside of large companies is going to take that approach. There are certain parts of the system that are low stakes, or you have high confidence in the automation. You’ll have oversight over it, trust but verify. And there are other parts where you’re going to want to have a more rigorous process. It may not be checking every line of code, but you look at all the work that was done and make sure it was done the right way.
If you’re spending that much time on verification, it sounds like you don’t have that much confidence.
There’s plenty of things we have confidence in that you still check, right? It’s just a matter of having evidence that it’s working. I know my washing machine cleans my clothes. Do I have to check it every single time? No. If I start finding my clothes being dirty, that’s a problem. But you have the evidence. You know through your own experience that it’s actually doing a good job.
What’s the role of the human being in all this? What sort of tasks end up falling to human software engineers?
The first step I would say is, figure out what it is you want to build. What should it look like? What does it need to do? What’s the definition of “good” and what’s the definition of “done”? You really need to plan out your verification process. You’re not just specifying the functional aspect but also things like the architecture and adherence to your codebase. When you have your developers writing things, you can trust that they’re going to build in a way that’s compatible with your codebase, but agents don’t know to be compatible, so they’re just going to find the shortest path to the answer.
At least for the foreseeable future, there’s a huge role for human beings in making sure the coding agent has the right information and the right context, and that you have all the right verification steps and reviews in place. Most of that work can be augmented with AI, but I don’t think you’re going to see a world where the human just completely steps away, particularly with mission-critical applications.
Now, is the person writing the code? I’d expect that they’re writing almost none of the actual code. But that doesn’t mean you just tell it what to build and then go away and let it build.
```


### 2. Android’s new voice broadcasting feature could make noisy places more accessible

- **source:** TechCrunch
- **source_id:** https://techcrunch.com/?p=3194380
- **title:** Android’s new voice broadcasting feature could make noisy places more accessible
- **url:** https://techcrunch.com/2026/12/02/androids-new-voice-broadcasting-feature-could-make-noisy-places-more-accessible/
- **score:** 500
- **topics:** ["Apps", "Media & Entertainment", "accessibility", "Android", "Google"]
- **published_at:** Wed, 02 Dec 2026 17:00:02 +0000
- **created_at:** Wed, 02 Dec 2026 17:00:02 +0000
- **collected_at:** 2026-12-02T18:25:05.028692+00:00
#### Description

```
Google's expanded support for Auracast could help Android users tune into airport or train station announcements, easily listen to muted TVs, and more.
```

#### Article Text

```
With the release of Android 17’s latest update, Google is expanding its support for Auracast, a Bluetooth Low Energy (BLE) technology that lets a single device transmit audio to multiple receiving devices at once. On Android 17, the company says users will now be able to broadcast their voice from their phone’s microphone — or a connected, wired headset’s mic.
At launch, these broadcasts could be heard by any Auracast-compatible headphones, hearing aids, or other compatible Android phones.
Google believes this type of voice broadcasting feature, combined with AI technologies, could be ideal for people in noisy environments. The company suggests that it could help people connect to a live broadcast in a busy train station or airport to hear important announcements. Elsewhere, Auracast could be used to tap into the audio from the game playing on TV at the sports bar where the sound is usually kept muted.
Of course, for any of these use cases to become widespread, more device makers will need to support Auracast, and businesses will need to adopt it.
There’s already good progress on that front. After being announced by the Bluetooth Special Interest Group (SIG) in 2022, SIG said in October that Auracast is now supported by the big five hearing aid manufacturers — Sonova, Demant, GN, WS Audiology, and Starkey, which combined account for 90% of the global hearing aid market.
Other consumer technology companies, including Sony, JBL, Bose, Samsung, Sennheiser, and several others, also support Auracast in select products.
Google itself introduced Auracast to Android in 2025, allowing users to share music, movies, and other media with multiple listeners, as well as tune into public audio broadcasts. With Android 17, the company is adding support for live voice broadcasts as well, while making nearby audio streams easier to discover and join.
The feature would also leverage real-time, on-device AI to provide other support for the broadcasts, like Live Captions and on-screen translation, Google says. In addition, Google is making it easy for people to join an Auracast stream, as users are able to join by scanning a QR code or, now, via NFC — the same technology that powers tap-to-pay services like Google Pay.
Android will also offer a new “Audio streams” Quick Settings tile where users would be able to browse nearby audio streams or configure their phone to get push notifications when a local broadcast is available.
In addition to making information delivered over audio more accessible to those who are deaf or hard of hearing, the new feature could also be useful to anyone who wants to wear noise-canceling headphones to block out disruptive sounds but doesn’t want to miss key announcements — like when their flight is boarding, for instance.
The new feature shipped on Tuesday alongside other Android 17 updates, including a new slider for more granular control over the smartphone’s color scheme and improved security features within Advanced Protection. (Now users can configure their device not to automatically reconnect to unsecured Wi-Fi networks and to use USB devices more safely.)
Hearing aid controls were also added to the lock screen in this release.
These features began shipping on Tuesday for supported Android phones and tablets, but the rollout will take place gradually over the coming months, Google says.
```


### 3. Nvidia CEO Jensen Huang’s hearing in a word: Yikes

- **source:** TechCrunch
- **source_id:** https://techcrunch.com/?p=3194388
- **title:** Nvidia CEO Jensen Huang’s hearing in a word: Yikes
- **url:** https://techcrunch.com/2026/12/02/nvidia-ceo-jensen-huangs-hearing-in-a-word-yikes/
- **score:** 500
- **topics:** ["AI", "Enterprise", "Government & Policy", "China", "nvidia", "Jensen Huang", "AI chips"]
- **published_at:** Wed, 02 Dec 2026 16:55:23 +0000
- **created_at:** Wed, 02 Dec 2026 16:55:23 +0000
- **collected_at:** 2026-12-02T18:25:05.080691+00:00
#### Description

```
In his 12 hour closed door testimony, Huang admitted to chip diversion to China. He also testified that JD Vance had pressured Nvidia's board to reinstate him.
```

#### Article Text

```
Nvidia CEO Jensen Huang testified for nearly 12 hours behind closed doors before House lawmakers on Tuesday, facing questions about his relationship with alleged Chinese spy Alice Huang, AI chip diversion to China, and his recent reinstatement as CEO.
Nvidia General Counsel Tim Teter is scheduled for his own closed-door questioning with leaders from the same groups — the House Foreign Affairs Committee and the House Select Committee on China — on Wednesday. And given the number of hospital passes Huang threw at him the day before, Teter is in for it.
Huang will also appear Thursday to deliver public testimony before the Senate Banking Committee.
While we’re still waiting for the transcript to be released, here are the main takeaways so far from Huang’s testimony.
Chip diversion to China
Huang acknowledged under oath that some Nvidia chips had been diverted to China, despite previously denying it. In 2025, Huang stated under oath that there was “no evidence of any AI chip diversion.” And in his prepared remarks before the hearing, Huang said Megaspeed didn’t divert chips to China, to the best of his knowledge, and that Nvidia did not knowingly sell restricted chips to customers who were diverting them.
When the committees pressed Huang to see if he’d stand by his previous statements from 2025, Huang dodged, pointing instead to Nvidia’s “strong” export compliance procedures, according to a statement from the Committee on Foreign Affairs.
‘Willful blindness’
House Foreign Affairs Chair Brian Mast criticized Huang for “willful blindness” and frequently answering even basic questions with “I do not recall” or “I don’t know,” despite having had 27 days to prepare for the hearing.
“Yet he told two Congressional committees that he did not recall or know the following basic facts: how many AI chips NVIDIA sold to Megaspeed, whether Megaspeed had any subsidiaries, what due diligence on Megaspeed or Alice Huang that NVIDIA undertook, why NVIDIA stopped selling chips to Megaspeed, and how much revenue NVIDIA derived from sales to Megaspeed,” stated a readout from the Foreign Affairs Committee.
Huang also said he didn’t recall whether he had an active security clearance, what level or kind of clearance he held, or if he disclosed his extramarital affairs to the U.S. government while holding a clearance, which is required. He also didn’t remember receiving training for his clearance, which he likely would have done.
According to the committee, Huang also testified that he wasn’t aware China would be interested in his technology, nor was he aware of the public FBI warnings regarding Chinese spying. Incredibly, he denied knowing that his technology could be used for national security or military purposes, that the Chinese military used Nvidia chips, or that China’s national security law requires Chinese nationals to comply with Beijing’s demands.
These denials occurred in spite of the fact that Washington has expressed concerns to Nvidia about the black market for its products since at least 2022.
In a statement, House Select Committee on China Chair John Moolenaar called Huang “naive” about the challenges the U.S. faces from China, and said he had a “hard time believing” the executive’s “professed obliviousness to the threat of Chinese espionage targeting our nation’s most advanced technology.”
“These answers show one of America’s most important companies is led by a CEO with no understanding of how the products his company makes are a target of Chinese espionage,” Moolenaar said. “Huang claims that NVIDIA considers national security in its decisions. However, it is very clear from his testimony that NVIDIA does not take national security considerations seriously.”
How many chips, Jensen?
Huang didn’t provide Congress with information about how many chips Nvidia sold to Megaspeed. Whether he would not or could not is another question. Huang told Bloomberg in October that Nvidia had studied all of Megaspeed’s deployments with its GPUs and “counted every one.” As Chris McGuire, a senior fellow at the Council on Foreign Relations, pointed out: “Both statements can’t be true.”
“There is no chance that Jensen did not anticipate that Congress would ask him how many chips Nvidia sold to Megaspeed—that is literally the #1 fact that Congress needs an answer to,” McGuire said. “The most important goal of this congressional investigation is to determine how many advanced Nvidia AI chips China obtained access to, and how badly national security was compromised.”
Or as Secretary of State Marco Rubio put it Wednesday morning: “The national security issue involves restrictions on exports of chips. If these chips wound up in places they should not have been, we need to know why that happened, how that happened, so that there’s accountability, but more importantly, so that it never happens again.”
While Huang may not know, others have found some answers. Reuters reported this week that Megaspeed recorded $13.3 billion in contracts for Nvidia hardware subject to U.S. export controls on China.
Talk to my lawyer
Teter might be the one left holding the bag in this whole saga.
Huang repeatedly testified yesterday that Teter was responsible for export control compliance, customer due diligence, and liaising with government entities. He also pointed to Teter as the responsible party for key details of Nvidia’s business, its relationship with Megaspeed, and any chip smuggling.
White House meddling
Rep. Ro Khanna, one of the members of the House Select Committee on China who interviewed Huang, said that the Nvidia CEO admitted that Vice President JD Vance called the company’s board to convince them to reinstate him after his brief ouster.
President Donald Trump has been vocal in his support for Huang, despite bipartisan pushback, comparing Huang to baseball player Babe Ruth and saying the CEO was vital to American technology leadership. (Trump’s accounts have held up to $53 million in Nvidia stock as of 2025.)
Alone, with a phone
In his prepared statements, Huang said he didn’t believe Alice Huang was a spy. Perhaps that’s why he admitted to leaving her alone with his devices, including a smartphone and PC, at least once while in China. The devices would have held sensitive Nvidia business information.
Huang also testified on Tuesday that he was in “sporadic” communication with Alice Huang between late 2023 and until they stopped talking a few months ago. He said he doesn’t know Alice Huang’s alleged husband, Kang Wei.
This story is developing. Please check back for updates.
```


### 4. Instagram cracks down on undisclosed realistic AI-generated content

- **source:** TechCrunch
- **source_id:** https://techcrunch.com/?p=3193981
- **title:** Instagram cracks down on undisclosed realistic AI-generated content
- **url:** https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/
- **score:** 500
- **topics:** ["AI", "Apps", "Social", "Instagram"]
- **published_at:** Wed, 02 Dec 2026 16:00:00 +0000
- **created_at:** Wed, 02 Dec 2026 16:00:00 +0000
- **collected_at:** 2026-12-02T18:25:05.101706+00:00
#### Description

```
AI-generated content that could be mistaken for an authentic photo needs to have an AI disclosure, the company says.
```

#### Article Text

```
Instagram announced on Wednesday that it’s making changes to help designate content that seems real but was made with AI. The platform is also going to limit the reach of realistic AI-generated content that isn’t properly disclosed.
AI-generated content that could be mistaken for an authentic photo needs to have an AI disclosure, the Meta-owned company says. Clearly stylized content doesn’t require disclosures, such as cartoons and digital artwork, or content that has undergone only minor AI modifications.
The change comes as AI-generated images are becoming harder to distinguish from real photos, which raises questions about how users can know whether what they’re seeing online is authentic. Instagram’s updated rules aim to make those distinctions clearer, while also supporting creators’ use of AI.
The social network notes that AI content labels are informational and don’t affect distribution.
Instagram says that it’s going to restrict the reach of realistic AI-generated content that isn’t properly labeled, making it ineligible for recommendations to new audiences. Additionally, profiles that repeatedly post content without disclosing that it’s AI-generated will no longer be eligible to appear in recommendations.
Creators will be notified when a post of theirs may be excluded from recommendations for lacking an AI label. They can restore eligibility by adding the required disclosure or by requesting a review if they believe Meta flagged the content by mistake.
Instagram will also begin notifying creators before they publish if their files contain industry-standard AI signals in order to give them a heads-up that their content may receive an AI label.
The company says it recently introduced a “Captured with a camera” label for photos and videos that it can confirm were captured by a camera and only edited in minor ways, such as cropping, trimming or adjusting brightness.
Over on Facebook, Meta is replacing the “AI creator” label with “AI-generated Page” for Pages that post content featuring AI-generated people. Pages that apply the label proactively won’t see any impact on their reach, while those that don’t apply the label may experience reduced distribution and lose eligibility for recommendations. If detected, unlabeled Pages will be notified and can see if they’re no longer eligible to appear in recommendations, Meta says.
```


### 5. Uber rival Bolt to acquire Bird and Spin assets in North American expansion

- **source:** TechCrunch
- **source_id:** https://techcrunch.com/?p=3194103
- **title:** Uber rival Bolt to acquire Bird and Spin assets in North American expansion
- **url:** https://techcrunch.com/2026/12/02/uber-rival-bolt-to-acquire-bird-and-spin-assets-in-north-america-expansion/
- **score:** 500
- **topics:** ["Transportation", "bird", "Bolt", "micromobility"]
- **published_at:** Wed, 02 Dec 2026 14:50:26 +0000
- **created_at:** Wed, 02 Dec 2026 14:50:26 +0000
- **collected_at:** 2026-12-02T18:25:05.095690+00:00
#### Description

```
Bolt, the Estonian transportation company,  is taking over some of Bird's permits in several U.S. cities, while numerous others are shutting down.
```

#### Article Text

```
Shared scooter company Bird is pulling out of multiple markets in the United States and Europe, and has asked some cities to transfer its operating permits to Estonian transportation and delivery company Bolt, TechCrunch has learned. Those requests and interviews with people familiar with the two companies suggest Bolt is buying up some of Bird’s assets.
Bolt, a ride-hailing, micromobility, car-sharing, and delivery company with operations in Europe and Africa, confirmed to TechCrunch on Wednesday that it has reached an agreement with Third Lane Mobility, the parent company of Bird and Spin, to acquire the two companies’ operations in certain markets. The transaction includes “select” operating markets across North America, along with the rider apps and technology that powers them, the companies said Wednesday following TechCrunch’s report.
The companies didn’t disclose the value of the transaction.
“Bolt is the right partner to take Bird and Spin into their next chapter,” Stewart Lyons, the CEO of Bird and Spin, said in a statement. “Bolt’s track record of growth and its safety-first technology will build on what our teams have created with our city and campus partners. I’m proud of the people who built
these businesses, and I’m confident riders and cities will be in great hands as Bolt grows its
micromobility business.”
As of Tuesday, Bird had pulled its shared scooters from dozens of markets, including Dallas, Los Angeles, New York, San Francisco, and the Minnesota cities of Minneapolis and St. Paul, according to city officials and notices to consumers. European markets have also been affected, with Bird exiting all cities in Italy and Spain, according to an updated list on the company’s website and sources familiar with the matter. Local media reported that in Spain, employees are being laid off and permits and scooters are being sold.
The companies said they’re working on a seamless transition. In the markets that remain active, riders can continue using the Bird and Spin apps as they do today, the companies said.
Bolt had already been identified as the potential recipient of Bird’s permits in several cities.
For instance, in Arlington County, Virginia and in Nashville, Bird has made a request to transfer the permit to Bolt, according to city officials who manage these licenses. Public documents from Pullman, Washington, indicate that Bolt’s Hopp brand has acquired Spin, and has requested a contract with Hopp for electric scooters and bicycles in the city, according to the document.
For Bolt, which has hinted at an IPO, the deal provides a quick way to expand in the United States and push deeper into micromobility. The company, which was founded in 2013 by Markus Villig, started out as Taxify with a narrow focus on digitizing taxi bookings. It has since evolved and expanded into ride-hailing, shared electric scooter and bikes, and even food delivery. But it has a limited footprint in the U.S., where its Hopp scooter brand can be found in Washington, D.C.
Bird’s sudden exit from markets in North America and Europe makes the latest stumble in a short, turbulent life. The buzzy startup was founded in 2017 by Travis VanderZanden, a former chief operating officer at Lyft and vice president at Uber, and quickly became a darling of the venture capital industry. Bird’s first electric scooters launched in Santa Monica, California and quickly scaled — to the joy of some consumers and the aggravation of city planners.
Bird’s valuation soared, with the company hitting the $1 billion unicorn status in record time with backing from Accel, Sequoia, and Craft Ventures, among others, as shared scooters became the hot business in the VC world. But the scale also came with massive losses and operational issues.
Meanwhile, Bird Canada was founded in 2019 with backing from Canadian investment firms and licensed the U.S. company’s brand and technology.
What would become Bird Global — the original U.S. company — continued to burn through cash on wobbly scooter economics, and turned to the public markets to access more capital. The company went public through a merger with a special purpose acquisition company in a 2021 deal that valued the business at about $2.3 billion.
MidCap Financial Trust, an affiliate of Apollo Global Management, also stepped in and provided a credit line of up to $150 million to help the company buy electric scooters. That relationship grew over the next several years as Bird’s financial standing faltered. The company made efforts to shore up its business, acquiring rival Spin for $19 million in September 2023, but just two months later, Bird filed for Chapter 11 bankruptcy.
Bird Canada, which would become profitable, ended up being the survivor in all of this.
Bird Global completed a merger with Bird Canada, a far more financially stable business, in early 2023. Stewart Lyons, who had co-founded the Canadian company alongside Toronto Raptors founder John Bitove, became president of Bird Global. Bitove also founded Obelysk, one of Bird Canada’s investors.
Bird emerged from bankruptcy after its assets were acquired by MidCap and Obelysk in a deal valued at $145 million. Third Lane Mobility became the parent company of Bird and Spin.
This article was originally published on Tuesday, December 2. It has since been updated with the company’s confirmation of the acquisition, and additional details.
```


## The Hacker News (5 items)

### 1. Google Fixes Android Video Decoder and IMS Flaws That Could Allow RCE Without User Interaction

- **source:** The Hacker News (Security)
- **source_id:** https://thehackernews.com/2026/12/google-fixes-android-video-decoder-and.html
- **title:** Google Fixes Android Video Decoder and IMS Flaws That Could Allow RCE Without User Interaction
- **url:** https://thehackernews.com/2026/12/google-fixes-android-video-decoder-and.html
- **score:** 500
- **topics:** []
- **published_at:** Wed, 02 Dec 2026 21:00:43 +0530
- **created_at:** Wed, 02 Dec 2026 21:00:43 +0530
- **collected_at:** 2026-12-02T18:25:05.927046+00:00
#### Description

```
Three security flaws fixed in Android 17 QPR2 could let an attacker run code on a device without any action from its user, according to the CVE descriptions Google wrote for them.

They sit among 85 flaws the company disclosed yesterday in the quarterly release's security notes, and a device is protected once it runs QPR2 with a security patch level of 2026-12-01 or later.

Two of them could be
```

#### Article Text

```
Three security flaws fixed in Android 17 QPR2 could let an attacker run code on a device without any action from its user, according to the CVE descriptions Google wrote for them.
They sit among 85 flaws the company disclosed yesterday in the quarterly release's security notes, and a device is protected once it runs QPR2 with a security patch level of 2026-12-01 or later.
Two of them could be exploited remotely. One sits in the component that decodes MPEG-2 video, the other in the IP Multimedia Subsystem (IMS), which carriers use to deliver voice and other services over their networks. The third requires an attacker nearby.
The company says it has had "no reports of active customer exploitation or abuse" of the newly disclosed flaws.
The security release notes list all three under the System component, each rated High. Per their CVE records:
- CVE-2026-59024: a logic error in the MPEG-2 decoder that could write outside memory bounds, leading to remote code execution.
- CVE-2026-59039: a race condition in IMS that could corrupt memory and lead to remote code execution.
- CVE-2026-49928: an integer overflow that could allow code execution, but only from a proximal or adjacent position. The record names no specific component.
None of the records says how an attacker would reach the vulnerable code, and each lists Android 17 QPR2 as the affected version.
Only one of the 85 flaws carries a Critical rating from the company, and it is not one of the three. CVE-2026-45530 is a permission bypass in the code that reads APEX manifests, the packaging format Android uses to update parts of the operating system. It can be exploited only with local access to the device.
The U.S. Cybersecurity and Infrastructure Security Agency (CISA), which adds its own scores to new CVE records, rates the decoder flaw 9.8 out of 10 on the flaw's CVE record. It gives the same 9.8 to CVE-2026-58897, a logic error that could allow a remote permission bypass with no user interaction, and scores the IMS flaw 8.1, with high attack complexity.
The two ratings measure different things. Google grades severity by the effect a working exploit could have on a device, assuming the platform's built-in protections are off or bypassed, while CISA's figures follow the separate CVSS formula.
The agency's analysts recorded no known exploitation in the records they assessed, and the decoder flaw was not in its Known Exploited Vulnerabilities catalog as of the November 30 release, as checked today.
QPR2 itself is not new. It began reaching supported Pixel phones on November 10, a month ahead of schedule, with the November patch levels, per a report by the Android news site 9to5Google on the November rollout.
The notes do not say whether those earlier builds already contained all 85 fixes, which is why the patch date, not the Android version, is the thing to check in the device's Settings.
Google lists QPR2 downloads for 23 Pixel models, from the Pixel 6a through the Pixel 11 Pro Fold, on its supported devices page. Its December update began rolling out yesterday and, the company said, will reach supported phones and tablets over the coming months.
For devices still waiting on the update, the notes list no workaround specific to these flaws. They point to Android's built-in protections and Google Play Protect as general measures that reduce the chance of successful exploitation.
The December release also adds opt-in features to Advanced Protection, including USB protection and an option that stops a phone from automatically rejoining unsecured Wi-Fi networks. They are separate from the 85 fixes.
The separate monthly November bulletin fixed 216 flaws, among them CVE-2026-58868, a Critical-rated bug in Android 14 through 17 that could also allow remote code execution without user interaction.
```


### 2. HPE Patches Two 10.0-Rated Flaws That Could Allow Full Appliance Takeover and Data Access

- **source:** The Hacker News (Security)
- **source_id:** https://thehackernews.com/2026/12/hpe-patches-two-100-rated-flaws-that.html
- **title:** HPE Patches Two 10.0-Rated Flaws That Could Allow Full Appliance Takeover and Data Access
- **url:** https://thehackernews.com/2026/12/hpe-patches-two-100-rated-flaws-that.html
- **score:** 500
- **topics:** []
- **published_at:** Wed, 02 Dec 2026 20:27:04 +0530
- **created_at:** Wed, 02 Dec 2026 20:27:04 +0530
- **collected_at:** 2026-12-02T18:25:05.905003+00:00
#### Description

```
Hewlett Packard Enterprise (HPE) has shipped security updates for two maximum-severity security flaws in Networking Central On-Premises (COP) that, if successfully exploited, could allow an attacker to seize control of affected devices and access sensitive information.

The vulnerabilities are listed below -


  CVE-2026-137285 (CVSS score: 10.0) - A hard-coded credentials vulnerability that
```

#### Article Text

```
Hewlett Packard Enterprise (HPE) has shipped security updates for two maximum-severity security flaws in Networking Central On-Premises (COP) that, if successfully exploited, could allow an attacker to seize control of affected devices and access sensitive information.
The vulnerabilities are listed below -
- CVE-2026-137285 (CVSS score: 10.0) - A hard-coded credentials vulnerability that could allow an unauthenticated attacker with network access to log in to the appliance over SSH and gain full administrative control of the affected appliance.
- CVE-2026-137286 (CVSS score: 10.0) - A hard-coded credentials vulnerability that could allow an unauthenticated remote attacker to obtain and/or modify sensitive information from the affected system.
Also patched are a number of other critical- and high-severity flaws -
- CVE-2026-137287 (CVSS score: 9.9) - A privilege escalation vulnerability in the API layer that could allow a low-privileged authenticated remote attacker to gain administrative access to the affected system.
- CVE-2026-137288 (CVSS score: 9.9) - Multiple command injection vulnerabilities that could allow a low-privileged authenticated attacker with network access to gain unauthorized access to an internal service, allowing them to view and modify the information it handles, and to disrupt the affected service.
- CVE-2026-137289 (CVSS score: 9.8) - Multiple insecure deserialization vulnerabilities in the API endpoint that could allow an unauthenticated attacker to circumvent existing authentication controls and gain unauthorized access to sensitive information and resources on the affected system and adjacent hosts.
- CVE-2026-137290 (CVSS score: 9.6) - A server-side request forgery (SSRF) vulnerability in the API that could allow a remote attacker authenticated with low privileges to obtain and/or modify sensitive information from the affected system.
- CVE-2026-137291 (CVSS score: 9.3) - An authentication bypass vulnerability in the API that could allow an unauthenticated remote attacker to circumvent existing authentication controls and gain unauthorized read-write access to the sensitive system information.
- CVE-2026-137292 (CVSS score: 9.3) - A cross-site request forgery (CSRF) vulnerability in the web-based management interface that could allow an unauthenticated remote attacker to perform actions on behalf of an authenticated user, when certain preconditions are met.
- CVE-2026-137293 (CVSS score: 9.3) - An authentication bypass vulnerability in the API that could allow an unauthenticated remote attacker to send arbitrary email messages on behalf of the affected system.
- CVE-2026-137294 (CVSS score: 9.1) - A hard-coded credentials vulnerability that could allow an unauthenticated remote attacker to gain unauthorized access to the affected system.
- CVE-2026-137295 (CVSS score: 9.1) - A broken authentication controls vulnerability that could allow an unauthenticated remote attacker to gain unauthorized access to the affected system and modify the configuration of managed devices.
- CVE-2026-137296 (CVSS score: 9.0) - An authentication bypass vulnerability in the API that could allow an unauthenticated remote attacker to gain unauthorized access to the affected system.
- CVE-2026-137297 (CVSS score: 8.3) - Multiple command injection vulnerabilities in the API endpoint that could allow a remote low-privilege authenticated attacker to perform actions on the underlying system and execute arbitrary commands on the underlying host with elevated privileges.
HPE noted that all the vulnerabilities were internally discovered, and that they affect Networking Central On-Premises (COP) versions 2.5.8.12 and below. Patches for the shortcomings have been released in version 2.5.8.13.
The company said it's not aware of any of the flaws being exploited in the wild. However, it urged customers to patch their instances as soon as possible given their "complexity, breadth, and impact."
"To minimize the likelihood of an attacker exploiting these vulnerabilities, HPE Networking recommends that the CLI and web-based management interfaces be restricted to a dedicated layer 2 segment/VLAN and/or controlled by firewall policies at layer 3 and above along with accounting controls for tracking and logging user activities and resource usage," it said.
```


### 3. New Django4Shell Vulnerability Enables Django RCE via GeoDjango Form Validation

- **source:** The Hacker News (Security)
- **source_id:** https://thehackernews.com/2026/12/new-django4shell-vulnerability-enables.html
- **title:** New Django4Shell Vulnerability Enables Django RCE via GeoDjango Form Validation
- **url:** https://thehackernews.com/2026/12/new-django4shell-vulnerability-enables.html
- **score:** 500
- **topics:** []
- **published_at:** Wed, 02 Dec 2026 19:00:23 +0530
- **created_at:** Wed, 02 Dec 2026 19:00:23 +0530
- **collected_at:** 2026-12-02T18:25:05.920155+00:00
#### Description

```
The maintainers of Django have released versions 6.1.4, 6.0.11, and 5.2.20 to address seven security vulnerabilities, including a critical security flaw that could potentially enable remote code execution.

The vulnerability, tracked as CVE-2026-124827 (CVSS score: 9.0), has been codenamed Django4shell by Mohamed K. Fathy, head of cybersecurity at Robusta Technology Group. It's an incomplete fix
```

#### Article Text

```
The maintainers of Django have released versions 6.1.4, 6.0.11, and 5.2.20 to address seven security vulnerabilities, including a critical security flaw that could potentially enable remote code execution.
The vulnerability, tracked as CVE-2026-124827 (CVSS score: 9.0), has been codenamed Django4shell by Mohamed K. Fathy, head of cybersecurity at Robusta Technology Group. It's an incomplete fix for CVE-2026-87890, which, in turn, is an incomplete patch for an earlier issue (CVE-2026-15307) that was addressed in August 2026.
CVE-2026-15307 is a high-severity flaw in GeoDjango's ("django.contrib.gis") spatial lookup raster parsing mechanism that enables server-side file writes, potentially resulting in remote code execution.
The subsequent vulnerability, CVE-2026-87890, also targets the same module, but enables server-side request forgery (SSRF) by making use of crafted Geospatial Data Abstraction Library (GDAL) Virtual Raster (VRT) payloads that reference an external raster source.
"This issue could be exploited by applications that passed attacker-controlled bytes directly to a spatial lookup," Django maintainers said in the October 2026 release notes. "It was overlooked in the fix for CVE-2026-15307."
"To mitigate this issue, raster values provided as bytes must now be wrapped in GDALRaster before being used in spatial lookups. Byte values representing valid hexadecimal geometries remain accepted. This is a backward incompatible change. As a reminder, all untrusted user input should be validated before use."
CVE-2026-124827, the latest vulnerability, stems from the fact that the protections don't extend to the RasterField assignment path, enabling an attacker to obtain arbitrary file write and remote code execution primitives.
"The attacker controls the target path, file content, and filename via a crafted JSON raster body," Fathy told The Hacker News via email. "This allows overwriting application source code, dropping web shells into static directories, or corrupting configuration files."
"By writing sitecustomize.py into the worker's current working directory (typically on sys.path), the attacker plants a file that Python automatically imports at interpreter startup — before any application code runs. On the next runserver reload, gunicorn worker fork, manage.py cron job, or subprocess execution, the payload executes with the privileges of the web server OS user."
An attacker can exploit this vulnerability to drop .pth files into site-packages, read secrets and environment variables, exfiltrate or modify data, and pivot into the host or network, without any database interaction or model.save() is ever called.
"Assigning a raster data definition to django.contrib.gis.db.models.RasterField with a user-controlled name parameter and a non-default driver could cause GDAL to write a file to an attacker-controlled location," Django maintainers said in an advisory released today.
"Depending on the raster driver, this could enable remote code execution. Because RasterField falls back to the CharField form field, the flaw was reachable by default on models with RasterField registered in the admin or using ModelForms or writable model serializers."
However, successful exploitation of the flaw hinges on four pre-conditions, three of which are satisfied by default in a standard Django/GeoDjango deployment, according to Fathy -
- django.contrib.gis with a RasterField model (moderate prevalence) - Common in government, mapping, GIS, agricultural, and environmental platforms.
- RasterField exposed via ModelForm or default admin (very high) - Django auto-generates admin forms for every registered model. Unless explicitly excluded or customized, this condition is met out of the box.
- GDAL with the EHdr driver (near-universal) - EHdr ships in every standard GDAL build across all platforms (apt, yum, Homebrew, conda) without requiring special compilation flags.
- Writable target path (very high) - The worker's current working directory (project root) is writable by definition and typically on sys.path, making it an ideal drop zone for sitecustomize.py.
"The primary requirement is staff-level authentication," Fathy added. "If an application uses RasterField, the remaining conditions are almost certainly met by default. Organizations running GeoDjango with raster data, standard admin access, and a default GDAL build should consider themselves exposed until patched."
Outside of CVE-2026-124827, the latest versions also address an SQL injection in range and in lookups (CVE-2026-132092), a potential cross-site scripting vulnerability (CVE-2026-115868) in the truncatechars_html template filter, and a cache poisoning flaw via dot segments in request paths (CVE-2026-125673).
```


### 4. Foundational Doesn't Mean Easy: The Security Questions Business Leaders Should Ask About AI

- **source:** The Hacker News (Security)
- **source_id:** https://thehackernews.com/2026/12/foundational-doesnt-mean-easy-security.html
- **title:** Foundational Doesn't Mean Easy: The Security Questions Business Leaders Should Ask About AI
- **url:** https://thehackernews.com/2026/12/foundational-doesnt-mean-easy-security.html
- **score:** 500
- **topics:** []
- **published_at:** Wed, 02 Dec 2026 17:00:00 +0530
- **created_at:** Wed, 02 Dec 2026 17:00:00 +0530
- **collected_at:** 2026-12-02T18:25:06.049644+00:00
#### Description

```
Almost every time I talk with people about AI, it's being pushed from the top down. Leadership decides the company needs it, and people in HR, finance, legal, and business development are expected to start using new tools. It rarely starts from the bottom up, and that gap shapes how those teams think about security.

People get so wrapped up in the complexity of these technologies that they
```

#### Article Text

```
Almost every time I talk with people about AI, it's being pushed from the top down. Leadership decides the company needs it, and people in HR, finance, legal, and business development are expected to start using new tools. It rarely starts from the bottom up, and that gap shapes how those teams think about security.
People get so wrapped up in the complexity of these technologies that they assume the security side has to be equally convoluted, technically heavy, and full of jargon. I don't think it has to be that way. AI isn't doing anything new or fantastical. It takes advantage of the same things this field has been talking about for two decades, including some we couldn't see before. For business professionals, that means the questions that matter most are ones they can learn to ask without a technical background.
Start With Why
The biggest issue I see on the business side is that there's no clear, coherent conversation about what the organization wants AI to do. That comes down to communication.
When someone hears "AI" at work, the first thought is usually that it's going to take their job. Gallup found that 23% of employees at organizations adopting AI think it's likely their job will be eliminated by AI or automation within five years. If leaders understood AI well enough to explain why the company is using it, much of that fear would ease. I'm a skeptic myself, and I still know there are real benefits to how we use AI. It can be used as the enemy, but by itself it isn't one. What matters is how it's positioned and how it's built into the organization.
Evaluate AI Like Any Other New Tool
Before AI, bringing a new tool or process into your role meant asking a few basic questions. What is this going to do for me? How am I going to manage it? How will I know if it's adding value?
AI deserves the same scrutiny, plus a point in your process where you can say this isn't working and back out. A lot of organizations dive in on AI at 100%, then realize it may not have been the best answer after they're already hooked. Leaders are often afraid to fire someone who isn't working out, and AI should be no different. Test it and figure out where it fits. If it doesn't do what you thought it would, don't be afraid to rip it out and find something else.
Two Old Models Still Do the Work
When I teach this material, I come back to two acronyms that have been around forever.
The first is CIA, which stands for confidentiality, integrity, and availability. Ask whether a particular AI agent, or a swarm of them, could affect any of those three things, and you'll know whether you're doing the right things correctly.
The second is AAA, which covers authentication, authorization, and accountability. Authentication asks how we verify the identity of whatever is acting, whether that's a person or an AI system. Non-human identities now far outnumber human ones, and Palo Alto Networks' 2026 Identity Security Landscape report puts the average at 109 machine identities for every human. Authorization is the fancy word for permissions. What's the least amount of access the AI needs to do its job? Over-permissioned tools end up with too much agency, and that's how things get out of their sandboxes. Accountability asks what we have in place to verify what the system actually did, which means logging.
That last part is where agentic AI struggles most right now. Nobody has a clear idea of what it's doing, and there's often no specific name attached to it that you can point to when something goes wrong. The fundamentals haven't changed because we're talking about artificial intelligence. You just have to think about them differently.
Foundational Doesn't Mean Easy
The biggest hurdle heading into 2027 is that we still have to defend the need for fundamentals, and people tend to hear "foundational" as "easy." Any profession that requires knowledge practices its fundamentals. NFL players didn't show up one Saturday and decide to play for the New England Patriots. They spent decades honing the basics, and at practice they still work on them. There might be a new play in the book, but the basics are what got them there.
Outside of tech-forward companies, most of an organization isn't technical and isn't made up of security practitioners. Those employees get annual awareness and workforce training, and I don't think that's adequate for the AI decisions they're now being asked to make.
Building Fluency Beyond the Security Team
I will be teaching SEC301: Cybersecurity Fluency for Business Professionals at SANS Boston 2027. The course is built for people in HR, legal, finance, procurement, operations, and other non-technical roles. It covers the CIA triad, identity, and the AAA model, how AI is changing both attacks and defenses, and how to frame technical risk in business terms. You can't send everybody in the company, but you can send enough people to come back, ask better questions, and help teach the rest of the organization.
Register for SEC301 at SANS Boston 2027.
Note: This article has been written and contributed by Rich Greene, SANS Institute
```


### 5. New TZRat Android Malware Silently Hijacks Phones and Streams Victims' Screens

- **source:** The Hacker News (Security)
- **source_id:** https://thehackernews.com/2026/12/new-tzrat-android-malware-silently.html
- **title:** New TZRat Android Malware Silently Hijacks Phones and Streams Victims' Screens
- **url:** https://thehackernews.com/2026/12/new-tzrat-android-malware-silently.html
- **score:** 500
- **topics:** []
- **published_at:** Wed, 02 Dec 2026 14:56:17 +0530
- **created_at:** Wed, 02 Dec 2026 14:56:17 +0530
- **collected_at:** 2026-12-02T18:25:05.952104+00:00
#### Description

```
Cybersecurity researchers have disclosed details of a new Android malware family called TZRat that's capable of taking control of infected devices and streaming the victim's screen to a remote server.

Campaigns distributing the malware have targeted Android device users in Romania and the U.A.E. toward the end of September and beginning of October 2026, according to Slovak cybersecurity
```

#### Article Text

```
Cybersecurity researchers have disclosed details of a new Android malware family called TZRat that's capable of taking control of infected devices and streaming the victim's screen to a remote server.
Campaigns distributing the malware have targeted Android device users in Romania and the U.A.E. toward the end of September and beginning of October 2026, according to Slovak cybersecurity company ESET. There is no evidence that TZRat was ever distributed via the official Google Play Store.
TZRat is also the latest addition to a long list of Android malware to abuse the operating system's accessibility services to realize its objectives, while mimicking a Google Chrome loading screen. The exact initial access vector used to distribute the malware is unknown.
"It can keylog user input, record the victim's screen, and exfiltrate sensitive data," ESET researcher Lukáš Štefanko said in a technical write-up. "Moreover, it can display various screen overlays, such as a fake update, a low battery warning, or just a black screen, while interacting in the background with other apps or the system."
TZRat has not been attributed to any threat actor or group. However, the presence of Chinese strings in the code as well as the use of the language in the malware's admin panel, point to a Chinese-speaking threat actor.
Once the victim grants the malware accessibility permissions, the "setup process" enables it to display an English-language version of Coindisco, a cryptocurrency on-ramp and off-ramp aggregator that allows users to buy and sell digital assets.
What's notable about the malware is its ability to abuse the accessibility services to capture credentials and manipulate the victim's screen by using a built-in phrasebook containing 38 languages that allows it to navigate device settings, enable developer mode, and turn on USB debugging.
In situations where it encounters a problem navigating the screen, it sends the current state to a remote server and proceeds based on guidance issued by the server. Although this may very well be the work of a human operator, it's suspected that the task may have been outsourced to an artificial intelligence (AI) agent that parses the data and generates the instructions, in a manner seen previously in malware like PromptSpy.
Central to TZRat's functionality is its abuse of the Android Debug Bridge (ADB) to control the Android device by enabling Wireless Debugging and completing the pairing process, all automatically via the accessibility services. This technique has been increasingly observed in a number of new Android malware families such as RedHook, ToxicPanda 2.0, Hagaseca, RatHat, Bazuka, and ArcticRAT.
Once paired, TZRat gains the ability to run shell commands, tap exact screen coordinates for remote control, toggle on/off its own accessibility permissions, stream the device screen via scrcpy, and turn on local ADB on port 5555 and pipe it to the attacker's server.
"The malware first flips the ADB daemon into an always-on mode on the fixed port 5555," Štefanko explained. "This means that the daemon keeps listening even in cases when wireless debugging would normally turn off, such as joining a different Wi-Fi, rebooting the phone, or the victim switching it off manually."
"TZRat then relays the local ADB connection over its C&C channel so that the operator can hold a live developer session on the compromised device. While the random wireless-debugging port dies with every setting change, port 5555 doesn't, meaning that the ADB tunnel can always stay enabled for the operators."
What's more, TZRat pairs the compromised device with itself to be able to abuse ADB, entering the six-digit code by reading it off the screen using accessibility services.
Beyond these features, the financially motivated malware connects to a hard-coded server ("v3.p9a[.]xyz") to register the infection and communicate over a WebSocket channel to receive over 100 commands that facilitate microphone recording, photo capture, location tracking, screenshot capture, keylogging, lock screen passcode harvesting, and execution of ADB commands.
It also employs a number of tricks to prevent itself from being uninstalled on the device, once again relying on accessibility services to enable device administrator rights, click "Cancel" on uninstall dialogs, and navigate to the previous screen to interfere with the process.
For persistence, TZRat plays a silent audio file ("res/raw/ka_silence.wav") on a loop at 1% volume so that the operating system treats the app as actively playing media and does not attempt to turn it off.
Interestingly, one of the command-and-control (C2) server's subdomains, v5.p9a[.]xyz, has been found to resolve to a Hong Kong-based IP address "38.22.89[.]117" that was flagged in August 2026 as hosting an admin panel for DarkSword, an iOS exploit kit that targets iPhones running iOS versions between 18.4 and 18.7.
"TZRat shows how far Android spyware has come, especially considering that it’s not a proof of concept, but malware used in the wild: it grants its own permissions, steals lock-screen passwords, unlocks the compromised device remotely, and fights every attempt at its removal," ESET said.
"The trojan's nastiest trick is silently pairing itself to the phone's developer channel – bypassing the normal permission system entirely – and then dropping scrcpy for a secret live video feed of victim's screen."
The disclosure comes as iVerify detailed five Android remote access trojans (RATs) that are sold as malware-as-a-service (MaaS), complete with a builder and a web panel, at prices aimed at cybercriminals rather than nation-states. The RATs are listed below -
- HyperRat, which is sold as a subscription and allows live screen control over VNC, call log and SMS theft, and credential harvesting using phishing overlays.
- Cellik ($150 per month), which streams the screen and intercepts notifications, including one-time passcodes.
- ZeroDayRAT, which is openly sold on Telegram and supports live camera and microphone access, screen recording, keylogging, and bank and crypto stealer.
- Oblivion RAT (from about $300 per month), which features a "Wealth Assessment" feature that sorts the victim's apps into banks, crypto, government, and other categories.
- Octagon ($1,400 per month), which collects SMS one-time codes, PINs, passwords, and unlock patterns, and serves fake login screens on banking and crypto apps.
The mechanism that unites all of them together is the abuse of Android's accessibility services to capture sensitive data, overlay fake login screens, and prevent its own removal from the device.
"Most kits follow the same model," the mobile security company said. "A subscriber gets a builder that produces the malicious app and a web panel to run attacks from. Some kits add extras such as a Telegram bot for command and control or a tool that wraps the payload inside a legitimate app."
"Because the builder does the hard work, the buyer needs little technical skill: they pick options, deliver the resulting APK through a phishing message or a fake download page, and manage infected phones from the panel."
```


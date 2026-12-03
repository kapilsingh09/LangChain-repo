# Collected stories and resources

Generated: 2026-12-03T14:19:20.535420+00:00

## Ars Technica (0 items)

_No items returned._

## GitHub repositories (5 items)

### 1. nvdriver

- **source:** github
- **source_id:** 1474889702
- **name:** QuixiAI/nvdriver
- **title:** nvdriver
- **description:** null
- **url:** https://github.com/QuixiAI/nvdriver
- **stars:** 6068
- **forks:** 795
- **language:** Rust
- **topics:** []
- **created_at:** 2026-11-27T20:42:34Z
- **updated_at:** 2026-12-03T14:17:26Z
- **pushed_at:** 2026-12-03T14:10:50Z
- **collected_at:** "2026-12-03 14:19:15.658681+00:00"
#### Readme

```
# nvdriver

<img width="2172" height="724" alt="image" src="https://github.com/user-attachments/assets/a8c2c70c-a365-4ad2-a738-7e89e749555e" />

I am taking applications for co-maintainer, if you have been contributing and wish to help maintain this project, please reach out.  eric@quixi.ai

`nvdriver` (`nvidia_rs.ko`) is a clean-room, open-source `#![no_std]` Rust Linux kernel driver for NVIDIA GPUs. The goal is a full drop-in replacement for NVIDIA's proprietary kernel driver across core Linux hardware support, CUDA compute, 3D graphics (Vulkan/OpenGL), and Linux desktop video output (Wayland/X11/KMS), without the software restrictions NVIDIA ships in the closed driver.

It works with unmodified NVIDIA userspace (`libcuda.so`, `libnvidia-ml.so`, `nvidia-smi`, `NVENC`/`NVDEC`, PyTorch, cuDNN, NCCL, `llama.cpp`, Vulkan/OpenGL) and ships both standalone companion modules (`nvidia_rs_modeset.ko`, `nvidia_rs_drm.ko`, `nvidia_rs_peermem.ko`) and `CONFIG_MODVERSIONS` bridges for stock `nvidia-uvm.ko` and `nvidia-modeset.ko`/`nvidia-drm.ko`. One codebase covers pre-GSP GPUs (Maxwell, Pascal, Volta) alongside Turing, Ampere, Hopper, Ada Lovelace, Blackwell, and Rubin.

On Tesla V100 (`GV100`), `nvdriver` also supports opt-in HBM2 overclocking to 1107 MHz (V100S factory spec, +26.2% memory bandwidth, `1,041.7 GB/s` per card / `8.33 TB/s` across 8x V100) using `v100_hbm_ndiv=82`, along with dynamic P0 boost (`1290 MHz` default / `1425 MHz` configurable, `1380 MHz` XBAR, 1 Hz thermal guard) and live `nvidia-smi` / `hwmon` telemetry. The V100 HBM2 clock unlock builds on the hardware work of [arikamidotnet](https://github.com/arikamidotnet) and [FBR-ROM/FBR-RAM-Downloader](https://github.com/FBR-ROM/FBR-RAM-Downloader).

---

## Goals

- **Core Linux driver:** Native `#![no_std]` Rust bring-up for Maxwell through Blackwell and Rubin. Handles PCI/MMU/Pre-GSP and GSP-RM boot, `nvidia-smi`/NVML, `/sys/class/hwmon` sensors, clocks/power/thermals, NVENC/NVDEC, multi-GPU P2P/NVLink/RDMA, S3/RTD3 suspend, and both `x86_64` and `arm64`.
- **CUDA and compute:** Drop-in support for unmodified `libcuda.so`, UVM, PyTorch, cuDNN, NCCL, and `llama.cpp`, matching or beating the proprietary driver where hardware locks can be removed.
- **3D graphics (Vulkan and OpenGL):** Full hardware-accelerated rendering and compute with unmodified Vulkan and OpenGL stacks, including headless and PRIME render offload on datacenter and mining cards.
- **Linux desktop (video output):** Native display output for Wayland and X11 through `nvidia_rs_modeset.ko` and `nvidia_rs_drm.ko`: VBIOS DCB connector enumeration, KMS CRTC/plane/encoder pipelines, DP/HDMI/eDP link training, EDID, hotplug, and VRR/G-Sync on display-capable cards.

---

## What It Does Today

- **Unmodified userspace compatibility:** Runs stock `libcuda.so`, `libnvidia-ml.so`, `nvidia-smi`, `libnvidia-encode.so`, `libnvcuvid.so`, Vulkan/OpenGL userspace, PyTorch, cuDNN, NCCL, and `llama.cpp`, plus stock `nvidia-uvm.ko` and `nvidia-modeset.ko`/`nvidia-drm.ko` via version-aware bridges.
- **No artificial software locks:** Enables PCIe and Dynamic BAR1 P2P (`RMDynBar1P2PEnable=1` + `RMDisableFeatureDisablement=1`, plus optional PCIe P2P Atomics), Resizable BAR1 by default, native Linux `dma-buf` + `P2PDMA` / GPUDirect RDMA, unrestricted NVENC sessions and telemetry, full compute on mining cards (`CMP 100-210`, `170HX`, `90HX`, `70HX`, `50HX`, `40HX`, `30HX`, `P102-100`), opt-in SM Speed-Select FP32-accumulate Tensor unlock (`unlock_tensor_fp32_acc=1`), unprivileged hardware profiling (`unpriv_profiling=1` by default for non-root `ncu`/`nsys`/CUPTI), zero-reboot ECC toggle (`disable_ecc=1`), and vGPU/SR-IOV without CPUID or GRID licensing timers.
- **Opt-in HBM2/HBM2e and GDDR5X memory tuning:** Supports live runtime-writable HBM2 clock scaling on V100 (`v100_hbm_ndiv=82` for `1107 MHz` / +26.2% bandwidth, stock `877.5 MHz` by default for safety across all cards), multi-gen HBM2/HBM2e profiles for P100 and A100 (`p100_hbm_ndiv`, `ga100_hbm_ndiv`, verified with `tools/hbm_gate.py`), and Pascal GP102/GP104 GDDR5X timing profiles (`gddr5x_timing_profile`), with per-partition lock checks, automatic rollback on error, and clean restore on unload.
- **Native telemetry (`nvidia-smi` + `/sys/class/hwmon`):** Exposes per-GPU Linux `hwmon` sensors (`temp1_input`, `power1_average`, `in0_input`, `gpc_clock_mhz`, `mem_clock_mhz`, `gpu_util_pct`, `mem_util_pct` for `lm-sensors`, `btop`, `nvtop`, Prometheus `node_exporter`) alongside NVML/RMAPI telemetry (PROM BIT VBIOS version, `NV_PPWR_PMU_IDLE_COUNT` GPU/memory utilization, and PMGR I2C INA3221 power readings).
- **x86_64 and ARM64 PCIe (`ARCH=arm64`):** Builds for `x86_64-unknown-none` and `aarch64-unknown-none` (`-C target-feature=-neon,-fp-armv8`) with explicit non-coherent DMA cache sync (`dma_sync_single_for_cpu`/`device`) for ARM64 PCIe boards (RK3588, Ampere Altra, Apple Silicon Linux).
- **Pre-GSP and GSP-RM in one driver:** Drives Maxwell, Pascal, and Volta natively in Rust alongside Turing, Ampere, Hopper, Ada Lovelace, Blackwell (`620.70.06` GSP-RM default, `580` compat), and Rubin (`GR100`).
- **Kernel ABI hygiene:** `#![no_std]` Rust core linked into a thin Linux C shim, audited on every build for zero GOT relocations, zero SIMD/x87, zero `memcpy`/`memset`/`memmove`/`strlen` leaks, zero unwind sections, stack frames `<= 1,024` bytes, and `CONFIG_MITIGATION_RETHUNK`, `CONFIG_MITIGATION_SLS`, `CONFIG_X86_KERNEL_IBT`, and `CONFIG_CALL_PADDING` compatibility across Linux 5.15–7.0+.
- **Tested on 8x physical V100s:** Verified side-by-side against stock NVIDIA `580.178.04` on 8x physical Tesla V100-SXM2-32GB (256 GiB VRAM): 77/77 CUDA Parity Suite checks, 8-GPU PyTorch/NCCL `AllReduce` (`59.71 GB/s` BusBW, `max_err = 0.0`), `8.33 TB/s` aggregate HBM2 STREAM Triad (at `1107 MHz`), multi-GPU FP16/FP32 GEMM and `llama.cpp`, 25.781 Gbps NVLink 2.0, H.264/HEVC NVENC & NVDEC, S3/S4 suspend/resume, and automatic Xid 31 fault recovery with clean module unload.

---

## Performance vs. Proprietary NVIDIA `580.178.04` (Tesla V100-SXM2-32GB)

### Single-GPU & 2-GPU NVLink Head-to-Head (Identical VFIO VMs, `0000:b2/b3:00.0`)

| Benchmark | Proprietary `580.178.04` | **`nvdriver` (`1107 MHz` HBM2)** | Delta |
|---|---:|---:|---:|
| **PyTorch STREAM Triad** (768 MiB) | `821.85 GB/s` | **`1,041.72 GB/s`** | **+26.8%** |
| **HBM2 D2D Copy** (512 MiB) | `819.01 GB/s` | **`1,013.65 GB/s`** | **+23.8%** |
| **FP16 Tensor Core GEMM** (8192³) | `97.69 TFLOPS` | **`107.17 TFLOPS`** | **+9.7%** |
| **FP32 GEMM** (8192³) | `14.18 TFLOPS` | **`14.37 TFLOPS`** | **+1.3%** |
| **Memory-Bound LayerNorm + GELU** | `2.612 ms` | **`2.126 ms`** | **1.23x faster** |
| **`llama.cpp` Prompt Eval (`pp512`)** | `31,067 tok/s` | **`34,884 tok/s`** | **+12.3%** |
| **Transformer Layer Fwd + Bwd** | `13.245 ms` | **`12.885 ms`** | **+2.7% faster** |
| **CUDA Graph 50-op Replay** | `76.17 µs` | **`80.20 µs`** | **95.0% parity** |
| **PCIe Pinned H2D / D2H** (256 MiB) | `12.39 / 13.16 GB/s` | **`12.40 / 13.16 GB/s`** | **100% parity** |
| **2-GPU NVLink 2.0 `NV2` Bidir / Unidir** | `94.0 / 48.1 GB/s` | **`96.98 / 48.49 GB/s`** | **+3.2% (25.781 Gbps)** |

### Bare-Metal 8x Tesla V100-SXM2-32GB (`geodd03`, 256 GiB VRAM)

| Workload | Measured on `nvidia_rs.ko` |
|---|---|
| **8x V100 HBM2 STREAM Triad (`1107 MHz`)** | **`8,334.1 GB/s` (`8.33 TB/s`)** aggregate (`1,041.3–1,041.9 GB/s` per GPU) |
| **8-GPU PyTorch/NCCL `AllReduce` (FP16 256 MiB)** | **`59.71 GB/s` BusBW** (`34.12 GB/s` AlgBW, `max_err = 0.0`) |
| **8-GPU PyTorch DDP Transformer (92.4M, FP16 AMP)** | **`497,072 tok/s`** (`970.8 samples/s`, **`275.4 TFLOPS`** eff., `0.0e+00` weight parity) |
| **8-GPU Simultaneous FP16 / FP32 GEMM (`8192³`)** | **`776.14 TFLOPS` FP16 / `103.44 TFLOPS` FP32** aggregate (`1290 MHz`, `97.00–97.03 TFLOPS`/GPU; `106.8 TFLOPS`/GPU @ `1425 MHz`) |
| **8-GPU Layer-Split `llama.cpp` (`-sm layer`, 256 GiB)** | **`30,169.8 tok/s` `pp512`**, **`492.28 tok/s` `tg128`** across all 8 GPUs |

See [docs/PARITY_AND_UNLOCKS.md](docs/PARITY_AND_UNLOCKS.md) for the full 3-way breakdown comparing stock `877.5 MHz` vs. unlocked `1107 MHz` HBM2 (`v100_hbm_ndiv=82`).

---

## GPU Support Matrix

Every discrete NVIDIA GPU series this driver targets, ordered newest (Rubin) to oldest (Maxwell 1), split by silicon family and whether the card has physical display outputs.

- **Core:** kernel bring-up, Pre-GSP/GSP-RM boot, `nvidia-smi`/NVML, `hwmon`, clocks and power
- **CUDA:** compute, UVM, PyTorch, `llama.cpp`, NCCL
- **Graphics:** Vulkan and OpenGL 3D rendering, including headless/PRIME offload
- **Display:** Linux desktop video output (KMS/DRM, DP/HDMI/eDP, Wayland/X11)
- **vs. Proprietary:** measured speedup over the proprietary NVIDIA driver

**Legend:** *(blank)* = supported target, not started · <img src="docs/assets/dial-25.svg" width="16" height="16" alt="25%" align="absmiddle" /> **25%** = offline HAL/firmware wired · <img src="docs/assets/dial-50.svg" width="16" height="16" alt="50%" align="absmiddle" /> **50%** = active silicon bring-up · <img src="docs/assets/dial-75.svg" width="16" height="16" alt="75%" align="absmiddle" /> **75%** = working on silicon (some dies or partial features) · <img src="docs/assets/dial-100.svg" width="16" height="16" alt="100%" align="absmiddle" /> **100%** = verified on silicon · `n/a` = no physical video outputs.

| GPU Series | Arch / Silicon | Core | CUDA | Graphics | Display | vs. Proprietary |
|---|---|:---:|:---:|:---:|:---:|:---:|
| **Rubin Datacenter** (`GR100`) | Rubin (`GR100`) | <img src="docs/assets/dial-25.svg" width="18" height="18" alt="25% offline" title="25% - R620 GSP-RM arch profile and framing wired offline" /> | | | `n/a` | |
| **Blackwell Datacenter** (`GB300`, `GB200`, `B300`, `B200`, `B100`) | Blackwell 1 (`GB100`/`GB102`) | <img src="docs/assets/dial-25.svg" width="18" height="18" alt="25% offline" title="25% - GSP-RM 620/580 + MMU V3 + FMC wired offline" /> | <img src="docs/assets/dial-25.svg" width="18" height="18" alt="25% offline" title="25% - MMU V3 + compute/CE classes wired offline" /> | | `n/a` | |
| **RTX PRO Blackwell Server** (`RTX PRO 6000 Blackwell Server`) | Blackwell 2 (`GB202`) | <img src="docs/assets/dial-25.svg" width="18" height="18" alt="25% offline" title="25% - GSP-RM 620/580 + MMU V3 wired offline" /> | <img src="docs/assets/dial-25.svg" width="18" height="18" alt="25% offline" title="25% - MMU V3 + compute/CE classes wired offline" /> | <img src="docs/assets/dial-25.svg" width="18" height="18" alt="25% offline" title="25% - DRM/NVKMS UAPI scaffolding" /> | `n/a` | |
| **RTX PRO Blackwell Workstation** (`6000`–`500`, Desktop & Laptop) | Blackwell 2 (`GB202`–`GB207`) | <img src="docs/assets/dial-25.svg" width="18" height="18" alt="25% offline" title="25% - GSP-RM 620/580 + MMU V3 wired offline" /> | <img src="docs/assets/dial-25.svg" width="18" height="18" alt="25% offline" title="25% - MMU V3 + compute/CE classes wired offline" /> | <img src="docs/assets/dial-25.svg" width="18" height="18" alt="25% offline" title="25% - DRM/NVKMS UAPI scaffolding" /> | <img src="docs/assets/dial-25.svg" width="18" height="18" alt="25% offline" title="25% - Display/DCB/KMS scaffolding" /> | |
| **GeForce RTX 50 Series** (`5090`–`5050`, Desktop & Laptop; `GB10`) | Blackwell 2 (`GB202`–`GB207`/`GB10B`) | <img src="docs/assets/dial-25.svg" width="18" height="18" alt="25% offline" title="25% - GSP-RM 620/580 + MMU V3 wired offline" /> | <img src="docs/assets/dial-25.svg" width="18" height="18" alt="25% offline" title="25% - MMU V3 + compute/CE classes wired offline" /> | <img src="docs/assets/dial-25.svg" width="18" height="18" alt="25% offline" title="25% - DRM/NVKMS UAPI scaffolding" /> | <img src="docs/assets/dial-50.svg" width="18" height="18" alt="50% bring-up" title="50% - Active VBIOS DCB connector bring-up on GB207 RTX 5050 (#189)" /> | |
| **Hopper Datacenter** (`GH200`, `H200`, `H100`, `H800`, `H20`) | Hop
```


### 2. f-ck_data_brokers

- **source:** github
- **source_id:** 1473500322
- **name:** gary23w/f-ck_data_brokers
- **title:** f-ck_data_brokers
#### Description

```
f*ck_data_brokers.py is a free, open-source Python script that sends opt-out and deletion requests to data brokers on your behalf.
```

- **url:** https://github.com/gary23w/f-ck_data_brokers
- **stars:** 4251
- **forks:** 409
- **language:** Python
- **topics:** ["ccpa", "cli", "data-brokers", "data-deletion", "gdpr", "lgpd", "mcp", "mcp-server", "opt-out", "personal-data", "pipeda", "privacy", "privacy-tools", "python"]
- **created_at:** 2026-11-26T17:53:07Z
- **updated_at:** 2026-12-03T14:19:09Z
- **pushed_at:** 2026-12-03T13:23:56Z
- **collected_at:** "2026-12-03 14:19:15.658681+00:00"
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


### 3. foxhound

- **source:** github
- **source_id:** 1473688332
- **name:** readmet3xt-lab/foxhound
- **title:** foxhound
#### Description

```
A compatibility layer that runs Xbox Series (GDK) executables on Windows: console Direct3D 12 and GPU shaders translated to PC Direct3D 12/DXIL, plus the console's memory, file, audio and input APIs. Developed and tested against one title so far; contains no game files.
```

- **url:** https://github.com/readmet3xt-lab/foxhound
- **stars:** 3355
- **forks:** 512
- **language:** Rust
- **topics:** []
- **created_at:** 2026-11-26T21:26:45Z
- **updated_at:** 2026-12-03T14:11:07Z
- **pushed_at:** 2026-12-03T14:18:33Z
- **collected_at:** "2026-12-03 14:19:15.658681+00:00"
#### Readme

```
# foxhound

foxhound is a compatibility layer that runs Xbox Series (GDK) executables on Windows PCs. It is a fork of an
open-source layer (see *Credits*). It does not emulate the console's processor: an x64 executable runs on the PC's
processor, and the layer stands in for the console platform around it:

- **Loader**: maps the executable and its DLLs, binds their imports to the layer's own implementations, and runs the
  few instructions of the console's processor (Zen 2) that a PC's processor may lack.
- **Graphics**: implements the console's Direct3D 12 variant on the PC's Direct3D 12, and translates the console GPU's
  native shader code (RDNA 2 instructions) into DXIL. Console memory the GPU reads is mirrored into host resources.
  Optional: NVIDIA DLSS and frame generation through Streamline, AMD FSR through FidelityFX.
- **Memory and system**: the console's memory APIs (physical pages, mappings, placeholders), files and storage
  (including DirectStorage requests), threads and timing, users, saves, packages.
- **Audio and input**: the console's audio decoding and output, and its gamepad API on XInput, HID pads or keyboard
  and mouse.

Status: the layer has been developed and tested against one program so far, on NVIDIA RTX cards first. Much of the
platform is implemented only as far as that program uses it. What the layer needs to know about one program (where
its patches go, which of its shaders play which role, the tables its texture format needs) lives in a **title
profile** kept outside this repository (see *Title profiles*). Without one the layer still runs, with the features
that need a profile off, and the log says so. Measurements and known faults: [docs/status.md](docs/status.md).

> **This repository contains no game files, code or assets**, and none are distributed with its releases. The layer
> runs only files you already have the right to use. foxhound is not affiliated with or endorsed by Microsoft/Xbox,
> NVIDIA, AMD or any game's developer or publisher. Official downloads come only from this repository's
> [Releases](https://github.com/readmet3xt-lab/foxhound/releases); bundles elsewhere that include game files are
> not ours. See [What is and is not here](#what-is-and-is-not-here) and [docs/asset-policy.md](docs/asset-policy.md).

## What you need

| | |
|---|---|
| Windows | **Windows 11**, or **Windows 10** 22H2 with Microsoft's newer Direct3D 12 runtime (the launcher offers to fetch it: see *Troubleshooting*). Linux with Proton or Wine: see *Troubleshooting*; not tested by us |
| Graphics card | Direct3D 12 with Shader Model 6.6 and mesh shaders. **NVIDIA GeForce RTX**: what it is developed and tested on (a 12 GB RTX card); DLSS needs an RTX card, DLSS frame generation RTX 40 or later. **AMD Radeon**: runs; the defaults are chosen for NVIDIA, so expect more faults; FSR takes DLSS's place. **Intel Arc**: not tested by us |
| Driver | a current one. The layer asks for no particular version; for DLSS, Streamline checks the driver and the log says what it needs (with hardware-accelerated GPU scheduling on for frame generation) |
| RAM | **32 GB recommended, 16 GB minimum** (the launcher then picks the lighter Series S profile). RAM and page file together at least **52 GB**, or a page file that Windows manages (the default): a run commits about 48 GB |
| CPU | x64 with AVX2. Both the processor and the card set the frame rate: the layer prepares each frame's work on the processor, and the card has to draw it |
| Disk | an SSD, and about **10 GB free** for the caches (translated shaders and compiled pipelines; the launcher's "Cache folder" row moves them) |

## Quick start

No tools and no build: about 10 minutes.

1. **Download** `foxhound-windows-x64.zip` from the [latest release](https://github.com/readmet3xt-lab/foxhound/releases)
   and unpack the **whole** zip into one folder. It holds `Foxhound.exe` (the launcher), `victory.exe` (the layer), a
   README and the licence. No game files and nothing of NVIDIA's or AMD's are in it.
2. **Start `Foxhound.exe`.** Windows may warn about an unknown publisher (the programs are not signed): "More info",
   then "Run anyway". The release notes give each file's SHA-256 (see *Troubleshooting* for antivirus warnings).
3. **Choose the program's folder.** The first start asks once for the folder that holds the program's `.exe` (a
   folder above it is found too), puts a "Foxhound" shortcut on the desktop and offers **Recommended settings**: it
   looks at your card, monitor, RAM and processor, shows what it would set, and sets it after a yes.
4. **For DLSS (NVIDIA RTX):** NVIDIA's licence does not let us ship Streamline, so download
   `streamline-sdk-v2.14.16.zip` from <https://github.com/NVIDIA-RTX/Streamline/releases>, unpack it anywhere, and in
   the launcher press the button in the **Streamline folder** row and choose the unpacked folder (or its `bin\x64`).
   A folder named `streamline` beside `Foxhound.exe` is found without asking. Until then DLSS is greyed out.
5. **For FSR (any card):** download AMD's [FidelityFX SDK](https://github.com/GPUOpen-LibrariesAndSDKs/FidelityFX-SDK/releases)
   (2.x), unpack it anywhere, and in the launcher press the button in the **FidelityFX folder** row and choose the
   unpacked SDK folder. A folder named `fidelityfx` beside `Foxhound.exe` is found without asking. The DLLs used are
   AMD's signed `amd_fidelityfx_upscaler_dx12.dll` (FSR upscaling), `amd_fidelityfx_loader_dx12.dll` and
   `amd_fidelityfx_framegeneration_dx12.dll` (FSR frame generation). Without the launcher, put them in a folder named
   `fidelityfx` beside `victory.exe`, or name their folder in `VICTORY_FIDELITYFX_DIR`.
6. **Load your title profile** (see *Title profiles*): press **Load title profile…** and choose its `profile.toml`.
7. **Choose your settings** (see *Recommended settings* and *Upscaling and frame generation*) and press **Play**.
   The **Ray tracing** row is Off by default; *Software* is experimental, costs frame rate, and re-prepares shaders
   once when changed.
8. **The "Getting ready" window** comes up before the first start and after updates: it translates the program's
   shaders (a few minutes, once per version of foxhound and set of switches) and compiles the pipelines earlier runs
   used (seconds; minutes after an update of foxhound or of the graphics driver). **Let it finish.** It has no close
   box; "Cancel" asks first and keeps what is done. During pipeline compiling, **"Skip: compile while playing"**
   starts at once, with a slow picture in new scenes at first.
9. **While playing, F1** opens the settings. Each one says whether it takes effect "at once" or "after restart";
   "Restart the game" and "Quit the game" are in the same menu. With "Statistics on screen" (off by default) the
   upper left corner shows the frame rate; F3 hides and shows it.

**The very first run is slow, once.** A scene shown for the first time on your PC compiles its pipelines while you
play: for about a minute the picture runs at a few frames a second and objects are missing. Every pipeline is
written down; from the next start on, the "Getting ready" window compiles them ahead.

## Recommended settings

What the launcher's **Recommended settings** button picks, by card memory and RAM (version 0.8.3). **Only one PC
was measured: a 12 GB NVIDIA RTX card with 32 GB of RAM.** Every other row follows the button's rules and how much
memory the program uses, not a test on that hardware; testers' reports are welcome (see *Reporting a problem*).

| Card memory | RAM | Console profile and output | Upscaler: NVIDIA RTX / AMD | Card memory limit | Frame generation | Tested | What to expect |
|---|---|---|---|---|---|---|---|
| 6 GB | 16 GB | Series S (1080p class) | DLSS Performance / FSR Performance | Auto | Off | No | **Under 30 fps** at any upscaler mode (see *Small cards*); page file of at least 40 GB on an SSD |
| 6 GB | 32 GB | Series S (1080p class) | DLSS Performance / FSR Performance | Auto | Off | No | **Under 30 fps** at any upscaler mode |
| 8 GB | 16 GB | Series S (1080p class) | DLSS Performance / FSR Performance | Auto | Off | No | Laptop cards: **under 30 fps** at any mode. Desktop cards: borderline, the low to mid 20s in busy scenes. Page file of at least 40 GB on an SSD |
| 8 GB | 32 GB | Series S (1080p class) | DLSS Performance / FSR Performance | Auto | Off | No | As above, without the page-file note |
| 12 GB | 16 GB | Series S: under 20 GB of RAM the button picks Series S whatever the card | DLSS Balanced / FSR Balanced | Auto | Off | No | Paging and stutter likely: the program holds 22 to 25 GB even as Series S. Page file of at least 40 GB on an SSD |
| 12 GB | 32 GB | **Series X, 2560x1440** | **DLSS Balanced** / FSR Balanced | Auto | Off unless 30 fps are rendered steadily without it | **Yes** | Short drives: about 25 fps median, the slowest tenth of seconds about 19; indoors about 31. A steady 30 is not reached in busy outdoor scenes |
| 16 GB | 16 GB | Series S | DLSS Balanced / FSR Balanced | Auto | Off | No | As 12 GB with 16 GB of RAM |
| 16 GB | 32 GB | Series X, 2560x1440; 4K output on a 4K monitor | DLSS Balanced (4K: Performance) / FSR the same | Auto | Off unless 30 fps are rendered steadily without it | No | At least the 12 GB figures; 4K is untested |
| 20 GB and more | 32 GB | as 16 GB | DLSS Quality (4K: Balanced) / FSR the same | Auto | as 16 GB | No | As 16 GB |

- **Frame rate:** 30 fps, the program's own, for everyone. The 40 fps, 60 fps and No limit settings are
  experimental: they ask the program to run faster, which the layer reaches only in light scenes.
- **Frame generation** is left off by the button. Turn it on only if the statistics panel ("Statistics on screen",
  F3) shows a steady 30 *rendered* fps in busy scenes: generated frames over fewer than 30 feel worse than they look.
  On the tested PC, 30 rendered frames show as 60.
- **Card memory limit ("VRAM limit"):** Auto uses what Windows reports for your card (less a share kept for frame
  generation when it is on). A lower limit leaves memory to other programs and keeps a small card from spilling
  into the PC's memory; lower it if you see "out of memory" (see *Troubleshooting*).

**Small cards (6 and 8 GB, laptop cards above all): no 30 fps at any upscaler mode.** At the Series S profile with
DLSS Performance, the program's own card work alone is about 22 to 23 ms a frame on the 12 GB test card, which is
roughly 45 to 70 ms on those cards. Ultra Performance renders far fewer pixels but saves under 1 ms of that work,
which does not depend on the render size, and it makes thin detail flicker, so the button does not pick it. An
optional memory saver for these cards, in the launcher's **Further switches**: `WINDOW_KB=1024`, `WINDOW_TAILS=1`,
`STREAM_BOUND=1`, `LOOSE_READ=1` (about 280 MB less card memory on the tested PC, the same frame rate; off by
default).

**AMD cards:** no DLSS. Choose FSR upscaling (FSR 4 where the driver offers it, else FSR 3.1); FSR 3 frame
generation follows the same rule as above and needs FSR upscaling on. Both need AMD's FidelityFX DLLs (see *Quick
start*, step 5). The same profile and memory rules apply. No AMD card has been tested by us.

**PCs with 16 GB of RAM:**

- The button picks the Series S profile, and the launcher makes the layer's copies of the program's memory smaller
  (`WINDOW_KB=1024`, `WINDOW_TAILS=1`).
- The program uses about 48 GB of memory in all (RAM plus page file), so the page file has to cover what RAM does
  not: **a page file of at least 40 GB on an SSD**, or one that Windows manages on a drive with that much room. A
  16 GB player reported that this cured out-of-memory crashes.
- Close other programs while playing.
- A source build started with `scripts/play-foxhound.ps1` does not get these two settings: add them with `-More`.

**New defaults in 0.8.3, and how to turn each back** (in **Further switches**, one per line):

| Default | What it does 
```


### 4. forma

- **source:** github
- **source_id:** 1481116531
- **name:** wrong-nebula/forma
- **title:** forma
#### Description

```
A 1.2 MB pure-Rust rewrite of headless Blender built for AI agents — 3D B-rep modeling engine, CLI, and MCP server
```

- **url:** https://github.com/wrong-nebula/forma
- **stars:** 3274
- **forks:** 258
- **language:** Rust
- **topics:** ["3d", "3mf", "ai-agents", "cad", "gltf", "mcp", "rust", "step"]
- **created_at:** 2026-12-02T18:09:07Z
- **updated_at:** 2026-12-03T14:19:16Z
- **pushed_at:** 2026-12-03T13:00:06Z
- **collected_at:** "2026-12-03 14:19:15.658681+00:00"
#### Readme

````
# Forma

**A ~1.7 MB native / ~0.8 MB WASM pure-Rust headless 3D polyhedral modeling engine built for AI agents — CLI, WASM, and MCP server.**

<p align="center">
  <img src="assets/readme_hero.png" alt="Forma — Pure-Rust Rewrite of Headless Blender for AI Agents" width="100%" />
</p>

Forma replaces headless Blender's 3D mesh modeling, boolean, and studio-preview workflow for AI agents with a single pure-Rust binary—trading the 953 MB desktop stack and brittle `bpy` scripting for a compact declarative pipe language (`Forma-Pipe`), semantic edge/face selectors, strict-by-default manifold CSG booleans, transactional snapshots, and a built-in zero-GPU studio renderer.

| Metric | Stock Headless Blender 5.3 (`bpy`) | **Forma** | Improvement |
|---|---:|---:|---:|
| **Cold-Start Eval + GLB Export** | 1,306.8 ms | **16.9 ms** (`5.4 ms` batch flange) | **~77×–89× faster** |
| **Completion Tokens (12-model avg)** | 294,661 total | **84,551 total** | **3.49× fewer** (up to **15.5×**) |
| **Pass Rate (12 models / 10 labs)** | 79.1% (`bpy`) | **95.5% – 100%** | **+16.4 pp** |
| **Binary / Install Footprint** | 953 MB | **~1.7–1.8 MB** native (**~0.8 MB** WASM) | **~530× smaller** |
| **Peak Memory RSS** | 223 MB | **~6–14 MB** (`6.1 MB` macOS / `13.5 MB` Linux) | **~16×–36× less RAM** |
| **MCP Tool Schema Budget** | — | **789 `o200k` tokens** (4 tools) | Strictly `< 800` |

---

## Features

- **Declarative `Forma-Pipe` Language:** Chain primitives and ops cleanly (`box | bevel | shell | cut`) with semantic selectors (`vertical`, `top_rim`, `bottom_rim`, `outer_rim`, `top`, `sides`)—zero fragile integer vertex indices.
- **Fast, Watertight Pure-Rust Kernel:** Double-precision polyhedral mesh kernel (watertight manifold polygons/triangles), BVH-localized booleans with automatic batch chunking & fallback for multi-hole patterns, Link-Condition coplanar mesh simplification, ring-preserving bevels, shell/solidify, crease-aware Catmull-Clark subsurf, `pipe`, `loft` (`segs` 8..128), helical `thread`, `sweep`, `text3d`, and `pattern_linear`/`pattern_radial`.
- **Spatial Constraints & Queries:** Relational placement (`| on(base)`, `| align(axis, min|center|max, val)`), exact 3D `clearance(a, b)`, 2D `section(part, z)` loop/area queries, and Euler genus (`g`) diagnostics.
- **Zero-GPU Rendering & Blueprints:** Built-in 4-view (`Front / Right / Top / Iso`) studio PNG renderer with SSAO-lite + depth silhouettes + pure-Rust Deflate compression (`~20–75 KB` PNG in ~4 ms), plus dimensioned 1200×900 vector SVG technical blueprints (`forma draw`).
- **Universal Import, Decimation & Export:** Pure-Rust `.glb` (glTF 2.0 Y-up), `.obj`, and `.stl` importers (`load("item.glb")`), topology-preserving QEM mesh decimation (`| decimate(0.5)`), native `.glb` (PBR + LSCM/triplanar UVs), faceted ISO 10303-21 `.step` (watertight planar-face solid; no analytic cylinders/NURBS), `.3mf`, `.stl`, `.obj`, `.svg`, `.png`, and `.blend` (via optional Blender bridge). Declare your model unit with `units("mm")` (or `forma eval --unit mm`; default metres) and `.3mf`/`.step` carry it, `.glb` is scaled to metres.
- **Optional Headless Server (`forma-server`):** Separate opt-in HTTP/1.1 worker crate (`cargo build --release -p forma-server`, compact static binary, `< 5 MB` scratch `Dockerfile`) with zero impact on the core `forma` CLI, `forma-mcp`, or `forma-3d` npm/WASM bundle.

---

## Quickstart

### Option 1 — Zero-Install via npm (Cross-Platform WASM)

```bash
npx -y forma-3d eval --strict --out flange.glb --render flange.png --draw flange.svg <<'EOF'
flange = box(4, 2, 0.4)
  | mat("brushed_steel", color=(0.55, 0.68, 0.85), metallic=0.9, roughness=0.25)
  | cut(cyl(0.5, 1))
  | cut(cyl(0.25, 1), at=[(-1.4,-0.5,0), (-1.4,0.5,0), (1.4,-0.5,0), (1.4,0.5,0)])
section(flange, 0.0)
EOF
```

### Option 2 — Build Native Rust Binary (~1.7–1.8 MB)

```bash
git clone https://github.com/wrong-nebula/forma.git
cd forma
cargo build --release
./target/release/forma eval --strict --out flange.glb --render flange.png --draw flange.svg script.forma
```

<p align="center">
  <img src="assets/readme_quad_views.png" alt="Built-In Pure-Rust 4-View Studio Renders" width="100%" />
</p>

---

## For AI Agents

Forma is designed for drop-in agent use via **MCP**, **CLI**, **Agent Skills**, or **GBNF constrained decoding**:

- **LLM Agent Skill:** [`SKILL.md`](SKILL.md)
- **Machine-readable index:** [`llms.txt`](llms.txt)
- **Full agent integration guide:** [`AGENTS.md`](AGENTS.md)
- **Constrained-decoding grammar:** [`grammar/forma_pipe.gbnf`](grammar/forma_pipe.gbnf) (`forma spec --gbnf`)

### MCP Server Setup (`forma-mcp` / `npx -p forma-3d forma-3d-mcp`)

Add Forma's MCP server (4 tools: `eval`, `inspect`, `tx`, `export` — **789 `o200k` tokens** total) to any MCP client:

```json
{
  "mcpServers": {
    "forma": {
      "command": "npx",
      "args": ["-y", "-p", "forma-3d", "forma-3d-mcp"]
    }
  }
}
```

Or invoke directly from any shell-capable agent:
```bash
forma spec                                       # ~355-token language reference
forma eval --strict --out out.glb script.forma   # transactional eval + ~100-tok spatial diff
forma render --out preview.png script.forma      # 4-view studio PNG (~4 ms, zero GPU)
forma draw --out blueprint.svg script.forma      # dimensioned vector engineering blueprint
```

---

## npm Package (`forma-3d`)

[![npm version](https://img.shields.io/npm/v/forma-3d?color=7ae08c&label=npm%20forma-3d)](https://www.npmjs.com/package/forma-3d)

Install or run Forma's zero-dependency WebAssembly engine directly from npm ([**npmjs.com/package/forma-3d**](https://www.npmjs.com/package/forma-3d)) on macOS, Linux, Windows, or in JavaScript/TypeScript:

```bash
npm install forma-3d          # JS/TS ESM + WASM library + CLI + MCP server
npx -y forma-3d eval --strict --out part.glb script.forma
npx -y -p forma-3d forma-3d-mcp  # stdio MCP server
```

```js
import { evalPipe, exportMesh, renderPng } from "forma-3d";

const obs = await evalPipe(`flange = box(4, 2, 0.4) | cut(cyl(0.5, 1))`, { strict: true });
const glb = await exportMesh(`flange = box(4, 2, 0.4) | cut(cyl(0.5, 1))`, "glb");
const png = await renderPng(`flange = box(4, 2, 0.4) | cut(cyl(0.5, 1))`, 512);
```

---

## Where Forma Runs (Edge, Cloud, Agent VMs & Air-Gapped Sandboxes)

Because `wasm/forma.wasm` is a **~0.8 MB zero-import WebAssembly module** (zero WASI, zero top-level `node:*` imports) and the static Linux builds are **~1.3 MB LTO `musl` binaries** (no GPU, ~6–14 MB RAM), Forma runs almost anywhere:

| Environment | Providers / Runtimes | How to Run |
|---|---|---|
| **Edge & Browsers** | Cloudflare Workers, Vercel Edge, Netlify Edge, Deno Deploy, Supabase Edge Functions, Fastly Compute, Chrome/Safari/Firefox | Zero-boilerplate on Cloudflare Workers (`workerd` auto-imports `forma.wasm`); `forma-3d/edge` + `forma-3d/forma.wasm` (or `fetch()`) everywhere else |
| **Serverless & Containers** | AWS Lambda (`x86_64` & Graviton `aarch64`), ECS/Fargate, App Runner, Cloudflare Containers, Google Cloud Run, Fly.io, Azure, Railway, Render | `npm install forma-3d` on Node runtimes, static `musl` binary, or the ~2 MB `FROM scratch` [`Dockerfile`](Dockerfile) (`forma-server`) |
| **Agent VMs & Notebooks** | `boat.dev`, Modal, E2B, Daytona, Google Colab, Kaggle, Codespaces, Gitpod | `npx -y forma-3d`, `cargo build --release`, or static Linux binary |
| **No-Network Sandboxes** | ChatGPT VM (Code Interpreter / Custom GPTs), air-gapped AWS Lambda & containers | Upload `forma-sandbox-linux-x86_64.zip` from GitHub Releases (static `forma` + zero-dep [`sandbox/forma.py`](sandbox/forma.py) + `SKILL.md`) |

### Cloudflare Workers / Edge / Browsers

`forma-3d` has zero top-level `node:*` imports. On Cloudflare Workers, the `workerd` export condition automatically selects [`lib/workerd.mjs`](lib/workerd.mjs) (which statically imports `../wasm/forma.wasm` for Wrangler's built-in `CompiledWasm` rule and auto-recovers the cached WASM instance if an isolate ever traps):

```js
// Cloudflare Worker (zero boilerplate, no nodejs_compat required)
import { exportMesh } from "forma-3d";

export default {
  async fetch(req) {
    const glb = await exportMesh(await req.text(), "glb", { strict: true });
    return new Response(glb, { headers: { "content-type": "model/gltf-binary" } });
  },
};
```

```js
// Vercel Edge / Netlify Edge / Fastly (import ends in .wasm to match bundler rules)
import formaWasm from "forma-3d/forma.wasm";
import { exportMesh } from "forma-3d";
const glb = await exportMesh("a = box(1, 1, 1)", "glb", { wasm: formaWasm });

// Browser / Web Worker
import { loadForma } from "forma-3d/edge";
const engine = await loadForma(fetch("/forma.wasm"));
```

### No-Network Sandboxes (ChatGPT VM & AWS Lambda Python)

GitHub Releases include static `x86_64-unknown-linux-musl` and `aarch64-unknown-linux-musl` binaries (`forma` CLI and `forma-server`) plus a single-file offline kit (`forma-sandbox-linux-x86_64.zip` containing `forma`, [`sandbox/forma.py`](sandbox/forma.py), and `SKILL.md`). `sandbox/forma.py` automatically copies the binary to `/tmp/forma` with `chmod +x` when mounted on a `noexec` volume (such as `/mnt/data` in ChatGPT's VM):

```python
import sys, zipfile
zipfile.ZipFile("/mnt/data/forma-sandbox-linux-x86_64.zip").extractall("/tmp/forma_kit")
sys.path.insert(0, "/tmp/forma_kit")
import forma

print(forma.eval_pipe(
    "flange = box(4, 2, 0.4) | cut(cyl(0.5, 1))",
    out="/mnt/data/flange.glb",
    render="/mnt/data/flange.png",
))
```

---

## Documentation

Start from the [**Documentation Hub (`docs/README.md`)**](docs/README.md) or jump straight to a guide:

| Goal | Guide |
|---|---|
| Build your first watertight 3D part step by step | [Tutorial: Build your first watertight 3D part](docs/tutorials/first-part.md) |
| Connect Claude Code, Cursor, Codex, ChatGPT VM, or local LLMs | [How to connect AI agents (MCP, CLI, GBNF & Sandboxes)](docs/how-to/connect-ai-agents.md) |
| Embed `forma-3d` in Node.js, Cloudflare Workers, Edge, or browsers | [How to embed forma-3d in JS, Edge, and Browsers](docs/how-to/embed-wasm-js.md) |
| Deploy `forma-server`, Docker, AWS Lambda, or offline sandboxes | [How to deploy Forma (HTTP, Docker, Cloud & Sandboxes)](docs/how-to/deploy-http-server.md) |
| Author in `mm`/`in` or heal & decimate existing meshes | [How to work with units and process existing meshes](docs/how-to/units-and-mesh-processing.md) |
| CLI flags, exit codes, and native vs WASM parity | [Reference: CLI (`forma` and `forma-3d`)](docs/reference/cli.md) |
| `Forma-Pipe`, `Forma-DSL`, units, and format matrix | [Reference: Language, units, and formats](docs/reference/language-and-formats.md) |
| MCP schemas, JS/TS/Edge API, and HTTP endpoints & limits | [Reference: MCP, JS/TS/Edge, and HTTP APIs](docs/reference/apis.md) |
| Design rationale, 6-crate workspace, and transactional kernel | [Why Forma exists](docs/explanation/why-forma.md) · [Architecture](docs/explanation/architecture.md) |

---

## Benchmarks

All models were evaluated head-to-head on stock headless **Blender 5.3.0 (`bpy`)** vs **Forma (`Forma-Pipe`)** across 6 cross-category exact-dimension tasks (`flange_plate`, `pipe_tee`, `beveled_enclosure`, `hex_nut`, `subdiv_mug`, `pedestal_bowl`), verified independently with `trimesh` + `scipy` (Chamfer distance, Hausdorff-99, Generalized Winding Number Volumetric IoU, watertight/0-non-manifold checks, and 16-layer planar sliceability).

<p align="center">
  <img src="assets/readme_benchmarks.png" alt="12-Model Benchmark Results: Forma vs Stock Blender 5.3" width="100%" />
</p>

### 1. Cross-Lab Results — 12 Models Across 10 Labs (`low` reasoning)

| Model | `bpy` Pass (P@1 / P@3) | **Forma Pass (P@1 / P@3)** | `bpy` Tokens (API / Comp) | **Forma Tokens (API / Comp)** | `bpy` Mean IoU | **Forma Mean IoU** | Comp Token Reduction |
|---|---:|---:|---:|---:|---:|---:|---:|
| `anthropic/claude-opus-5.5` | 4/6 · 6/6 | **6/6 · 6/6** | 15,139 / 9,333 
````


### 5. Reims-Go

- **source:** github
- **source_id:** 1475466497
- **name:** Nwflower/Reims-Go
- **title:** Reims-Go
#### Description

```
Portable GPU-accelerated macOS VM launcher for Windows. 在X86 Windows 平台上运行带图形加速的 macOS 虚拟机
```

- **url:** https://github.com/Nwflower/Reims-Go
- **stars:** 1970
- **forks:** 178
- **language:** Go
- **topics:** ["golang", "gpu-acceleration", "macos", "qemu", "reims-vgpu", "virtual-machine", "vulkan", "wails", "whpx", "windows"]
- **created_at:** 2026-11-28T10:38:22Z
- **updated_at:** 2026-12-03T14:15:45Z
- **pushed_at:** 2026-12-03T14:01:11Z
- **collected_at:** "2026-12-03 14:19:15.658681+00:00"
#### Readme

````
<p align="center">
  <strong>English</strong> · <a href="./README.zh-CN.md">简体中文</a>
</p>

<p align="center">
  <a href="https://reims.dev/en">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./.github/readme/banner-dark.svg" />
      <img src="./.github/readme/banner-light.svg" width="440" alt="Reims-Go" />
    </picture>
  </a>
</p>

<p align="center">
  <strong>A macOS virtual machine for Windows. GPU-accelerated, ready out of the box.</strong>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/macOS-Tahoe%2026-3b8cff?style=flat-square&logo=apple&logoColor=white&labelColor=1f2433" alt="macOS Tahoe 26" />
  <img src="https://img.shields.io/badge/Windows-10%20%7C%2011%20x64-3b8cff?style=flat-square&labelColor=1f2433" alt="Windows 10 | 11 x64" />
  <a href="https://github.com/Nwflower/Reims-Go/releases/latest"><img src="https://img.shields.io/github/v/release/Nwflower/Reims-Go?style=flat-square&label=release&color=3b8cff&labelColor=1f2433" alt="Latest release" /></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0-3b8cff?style=flat-square&labelColor=1f2433" alt="License Apache-2.0" /></a>
  <a href="https://discord.gg/Tj682rW5rS"><img src="https://img.shields.io/badge/Discord-Join-3b8cff?style=flat-square&logo=discord&logoColor=white&labelColor=1f2433" alt="Discord" /></a>
  <a href="https://qm.qq.com/q/TBmRJlVbSo"><img src="https://img.shields.io/badge/QQ%20Group-1136042744-3b8cff?style=flat-square&logo=qq&logoColor=white&labelColor=1f2433" alt="QQ Group 1136042744" /></a>
</p>

<p align="center">
  <a href="https://trendshift.io/repositories/385884?utm_source=trendshift-badge&amp;utm_medium=badge&amp;utm_campaign=badge-trendshift-385884" target="_blank" rel="noopener noreferrer"><img src="https://trendshift.io/api/badge/trendshift/repositories/385884/daily?language=Go" alt="Nwflower%2FReims-Go | Trendshift" width="250" height="55"/></a>
</p>

<p align="center">
  <a href="https://github.com/Nwflower/Reims-Go/releases/latest"><strong>Download</strong></a> ·
  <a href="https://reims.dev/en">Website</a> ·
  <a href="https://reims.dev/en/docs/quick-start">Docs</a> ·
  <a href="#quick-start">Quick Start</a> ·
  <a href="#faq">FAQ</a> ·
  <a href="./CHANGELOG.md">Changelog</a> ·
  <a href="#community">Community</a>
</p>

<br />

<p align="center">
  <img src="./.github/readme/hero.webp" width="100%" alt="Reims-Go main window showing the VM page in light mode and the Engine page in dark mode" />
</p>

<br />

Reims-Go is a community-built Windows desktop app for [reims-vgpu](https://github.com/steelbrain/reims-vgpu). Installing the runtime, downloading macOS, creating VMs and using them day to day all happen in one window.

> [!NOTE]
> Early development. Testing so far has focused on NVIDIA RTX GPUs and macOS Tahoe 26; please report other setups to the [community](#community).

<p align="center">
  <a href="https://github.com/Nwflower/Reims-Go/releases/latest"><img src="https://img.shields.io/badge/Download-Windows%20x64-3b8cff?style=for-the-badge&logo=github&logoColor=white&labelColor=1f2433" alt="Download from GitHub Releases" /></a>
</p>

## Features

### GPU acceleration

macOS Metal graphics run on your Windows discrete GPU through Vulkan.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./.github/readme/feature-gpu-en-dark.svg" />
    <img src="./.github/readme/feature-gpu-en-light.svg" width="100%" alt="GPU acceleration diagram: Metal apps, guest driver, virtual GPU, metal2vulkan, host GPU" />
  </picture>
</p>

### No typing during install

Installers come straight from Apple, and one click in Recovery starts the install.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./.github/readme/feature-install-en-dark.svg" />
    <img src="./.github/readme/feature-install-en-light.svg" width="100%" alt="Install flow diagram: download and setup are automatic, then three clicks" />
  </picture>
</p>

### Works with Windows

Clipboard, shared folders, drag-and-drop file transfer and Windows IMEs just work, plus SSH and VS Code Remote-SSH.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./.github/readme/feature-interop-en-dark.svg" />
    <img src="./.github/readme/feature-interop-en-light.svg" width="100%" alt="Interop diagram: clipboard, shared folder, drag-and-drop, IME and SSH" />
  </picture>
</p>

There are also one-click restore points, instant VM clones, a tray mode and a command line; see the [changelog](./CHANGELOG.md) for more.

## Quick Start

Reims-Go requires 64-bit Windows 10 or 11 with virtualization enabled in BIOS, a Vulkan-capable discrete GPU (NVIDIA RTX recommended), at least 16 GB of RAM, and at least 150 GB of free disk space outside the system drive.

Download the executable from [Releases](https://github.com/Nwflower/Reims-Go/releases/latest) and double-click it.

1. Pick a data folder, check your PC, and install the runtime on first launch; if Windows virtualization is off, turn it on in one click and restart Windows.
2. Click **+** in the sidebar and choose **Offline installer** as the source.
3. Start the VM, click the keyboard icon in Recovery Terminal to start installing, and click **Exit recovery mode** once Setup Assistant appears.
4. Click **Install…** on the Guest Tools row of the VM page, then run the displayed command in macOS Terminal.

<details>
<summary>Command line</summary>

```powershell
reims-go doctor | Out-Host                    # Check your PC
reims-go runtime fetch | Out-Host             # Install the runtime
reims-go installer download tahoe | Out-Host  # Download an installer
reims-go vm create macos-tahoe | Out-Host     # Create a VM
reims-go vm start macos-tahoe | Out-Host      # Start the VM
```

`| Out-Host` (or `| more` in cmd) makes the terminal wait for the command to finish; `reims-go help` lists every subcommand.

</details>

<details>
<summary>Build from source</summary>

With Go 1.26+, Node.js 22, pnpm 10 and the [Wails CLI](https://wails.io/docs/gettingstarted/installation) v2.17.1, run `wails build` in the repository root; the binary is written to `build\bin\reims-go.exe`. The runtime is built separately by the [Reims vGPU fork](https://github.com/yxc0915/reims-vgpu).

</details>

## FAQ

<details>
<summary><b>Is it legal to run macOS on a non-Apple PC?</b></summary>
<br>

The macOS license only permits virtualization on Apple hardware; do not use it beyond personal study and research. Reims-Go distributes no Apple files, and installers are downloaded directly from Apple by your own machine.

</details>

<details>
<summary><b>Does it work with AMD GPUs or integrated graphics?</b></summary>
<br>

Not yet verified. If acceleration fails, switch graphics to VMware SVGA in the VM settings to boot without GPU acceleration.

</details>

<details>
<summary><b>Windows blocked the exe. What now?</b></summary>
<br>

The exe isn't code-signed yet. Click **More info** → **Run anyway**, or verify it against `SHA256SUMS.txt` from Releases.

</details>

<details>
<summary><b>Does it need admin rights or upload my data?</b></summary>
<br>

Admin approval is only needed to turn on WHPX. The app only talks to Apple, GitHub and the plugin market, and collects no usage statistics.

</details>

<details>
<summary><b>How do I uninstall it?</b></summary>
<br>

Quit from the tray, then delete the exe and the data folder you chose.

</details>

## Plugins

Install themes, language packs, VM templates and more from the app's **Plugins** page, or browse them on the [website](https://reims.dev/en/plugins); if a plugin breaks startup, launch with `reims-go --safe-mode` to skip it. To write plugins, see [`docs/plugin-architecture.md`](./docs/plugin-architecture.md).

## Community

- Join the [Discord server](https://discord.gg/Tj682rW5rS) for English and Chinese discussion, troubleshooting, and hardware reports.
- Join QQ Group [1136042744](https://qm.qq.com/q/TBmRJlVbSo) for Chinese community chat.
- Browse the [`reims-go`](https://github.com/reims-go) GitHub organization for the official plugin market.

Report bugs in [Issues](https://github.com/Nwflower/Reims-Go/issues) with the output of `reims-go doctor`.

## License and Acknowledgements

Reims-Go is licensed under [Apache-2.0](./LICENSE) and provided "as is". Runtime component licenses are listed in [`NOTICE.md`](./NOTICE.md). Thanks to [reims-vgpu](https://github.com/steelbrain/reims-vgpu), [QEMU](https://www.qemu.org/), [OpenCore](https://github.com/acidanthera/OpenCorePkg), and [Wails](https://wails.io/).

Community link to [LINUX DO](https://linux.do/).

## Star History

<a href="https://www.star-history.com/#Nwflower/Reims-Go&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=Nwflower/Reims-Go&type=Date&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=Nwflower/Reims-Go&type=Date" />
    <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=Nwflower/Reims-Go&type=Date" />
  </picture>
</a>

<br />

<p align="center"><sub>Reims-Go is not affiliated with Apple Inc. or the upstream reims-vgpu project. macOS is a registered trademark of Apple Inc.</sub></p>

````


## Hacker News (5 items)

### 1. What to Make of the NSA Advisory

- **source:** Hacker News
- **source_id:** 50734452
- **title:** What to Make of the NSA Advisory
- **url:** https://words.filippo.io/nsa-advisory/
- **points:** 1024
- **comments:** 291
- **published_at:** 1796239481
- **collected_at:** "2026-12-03 14:19:19.210804+00:00"
#### Article Text

```
What to Make of the NSA Advisory
The NSA has just published an advisory recommending an “immediate transition to post-quantum cryptography.”
Frustratingly, the implications are somewhat hard to interpret, especially without background on what the NSA’s standing recommendations are.
In this (hastily drafted, sorry) post I will try to help decipher them, because the message is pretty clear reading between the lines, and it is important and urgent. The audience is mostly other cryptography engineers or security practitioners. For everyone else: as usual, make sure you can update things.
The summary is:
- 256-bit elliptic curves (P-256 and Curve25519/X25519/Ed25519) are likely broken or significantly weaker than we thought;
- RSA and P-384 might be fine as an interim solution, but attacks only get better and quantum computers are still coming, so they can only be a stopgap;
- ML-DSA and ML-KEM are doing fine and it’s what we need to move to ASAP, much quicker than we had planned.
Below, I will quote from the NSA press release, the ONCD, NSA, and CISA joint statement, and the NSA advisory.
NSA advises National Security Systems (NSS) owners, operators, and vendors to immediately accelerate the transition to post-quantum cryptography (PQC).
Organizations must prioritize the transition to PQC before outdated systems can be exploited.
This is the top-level bit: move to PQC, now, much faster than you planned.
When the NSA says PQC, they mean ML-DSA and ML-KEM. Their CNSA 2.0 guidelines allow only ML-KEM and ML-DSA as general-purpose algorithms.
CNSA 2.0 specifically requires the largest parameters, ML-DSA-87 and ML-KEM-1024, but that’s because it uniformly targets the 256-bit security level. I notice that their top-level message is “PQC,” not “CNSA 2.0.” In fact, they relegate
When noting PQC throughout, CNSA 2.0 is the guidance specific for NSS.
to a footnote. I take this to suggest there is no new concern about either ML-DSA or ML-KEM.
(It is unfortunate that just yesterday we got a result about lattices, but that result is completely theoretical and should not have gotten as much attention as it did. If anything, it should give us confidence that the labs are looking at ML-DSA and ML-KEM, and this is the best they found.)
Adversaries are already collecting encrypted information to decrypt once the capabilities become available.
This is a good warning about harvest-now-decrypt-later. Your priority should be getting to PQ confidentiality, but PQ auth also went from a later thing to a now thing.
Again, you should already be on post-quantum key exchange (ML-KEM) everywhere, but if you aren’t, start there. Non-PQ connections (by and large secured by P-256 and X25519) might be retroactively compromised much sooner than anticipated.
Frontier SI companies have engaged with the U.S. government to responsibly disclose recent discoveries that impact the security of some cryptographic systems currently in use. This threat, alongside the existing concerns about quantum computing, presents a significant threat to cryptographic systems protecting sensitive information.
The news is specifically something disclosed by AI companies. This, to me, says this is a classical attack, because no quantum algorithm would “present a significant threat to cryptographic systems” without also a big progress in CRQC development, which is not mentioned anywhere.
Record which algorithms each system uses for key establishment, signatures, and certificates, particularly checking for algorithms not approved in CNSA 2.0 or CNSA 1.0 (e.g., DSA, elliptic curves other than P-384 or P-521 for ECDH or ECDSA, EdDSA, deprecated Diffie-Hellman groups, pairing-based cryptography).
This is the most telling bit. It’s a list of bad things you need to inventory across key exchange and authentication.
They are explicitly calling out the P-256 elliptic curve (by exclusion), and Ed25519 (which is the only EdDSA in the NIST specifications). This implicates X25519/Curve25519/Ed25519 along with P-256.
They are not calling out RSA.
“DSA” and “deprecated Diffie-Hellman groups” mean finite field DSA and DH, which you already should not be doing and that are essentially gone from the TLS, WebPKI, and SSH ecosystems.
“Pairing-based cryptography” is preponderantly done over curves with ~256-bit prime subgroup order, so it’s another hint we lost 256-bit ECC specifically. (Don’t be confused by BLS12-381’s name, its group order is 255 bits.)
If needing a hybrid key exchange, configure according to IETF RFC 10024 specifications.
The NSA wants you to move to PQC in such a rush that it’s saying explicitly, against all its previous recommendations, that you can use the X25519MLKEM768 hybrid key exchange since it’s the most widely available solution.
(I think this is commendable policy, it lends credence to their previous anti-hybrid position being a simplicity expedient, and should probably lead to some retrospective about a lot of FUD from certain parties, but we don’t have time for that today.)
Verify the use of RSA 3K³ or P-384 as the base size for roots when updating infrastructure.
³ 2K may be required for legacy support in certain instances.
The NSA knows updating PKIs to ML-DSA will not always be possible in a couple of weeks. (We’re working on it, but it’s nowhere near as available as X25519MLKEM768.) So it’s telling us what the stopgaps are: P-384 and RSA.
You should not delay the rollout of PQC, and if you can go to ML-DSA you should go to ML-DSA, but if that’s not an option, go to RSA 3072 or P-384, or if that’s not an option go to RSA 2048.
Again, this is a “get off 256-bit elliptic curves” advisory.
Our current assessment, in consultation with these technology companies, is that recent SI advances do not present an immediate and widespread threat to that cryptography.
This is from a different press release, one that I think is not meant for “us” but for the general public. They are saying there is no need to panic buy ammo (correct), and one could interpret immediate and widespread as “the attack is barely practical, so it will take some time and few organizations have the money to run it.” That is, the threat might be immediate but not widespread (because it requires a lot of resources at the moment) but might become widespread in the future (if the attack improves).
Ok, so now what?
Everywhere I have the authority/responsibility, I am discussing how to
- drop 256-bit ECC key exchange ASAP (concretely, by moving to ML-KEM hybrids);
- prepare to require ML-DSA or RSA 3072/P-384 for auth (which is hard, because auth is secure only once you don’t have any vulnerable anchors);
- accelerate a full transition to ML-DSA and ML-KEM everywhere, prioritizing it over everything else in cryptography land (although RCEs might still matter more than cryptography);
- plan contingencies in case attacks against ECC and/or RSA get better or materialize over the next weeks and months.
I regret not having enough time to do a full “what should you do” post, maybe in the coming days. In short: get your TLS connections to X25519MLKEM768, get your private PKI to ML-DSA (or RSA 3072/P-384 if you really can’t do it), get ready to rotate your WebPKI certificates and update your TLS/ACME stack, update OpenSSH to 10.6 and rotate to ssh-mldsa44-ed25519 keys.
In bocca al lupo.
```


### 2. Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so forth

- **source:** Hacker News
- **source_id:** 50736464
- **title:** Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so forth
- **url:** https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html
- **points:** 899
- **comments:** 202
- **published_at:** 1796246760
- **collected_at:** "2026-12-03 14:19:18.670703+00:00"
#### Article Text

```
Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so forth
Jason A. Donenfeld 
    jason at zx2c4.com
       
Wed Dec  2 21:05:49 UTC 2026
    
    
Hey folks,
If you've been following the Internet lately, I'm sure you've noticed
the recent chatter [1] about mathematical advances via AI that might
impact cryptographic security. I wanted to email you all to let you
know that the WireGuard Project is aware of this, and is actively
charting a path forward.
Firstly, it seems this is as good of a time as any to mention that
WireGuard has a 256-bit pre-shared key option. If you have the ability
to use this, and you're worried about the implications of the various
advances being made, you might consider using it. If you can actually
pre-share a key over a secure offline means, the security of the
WireGuard protocol comes down to breaking that 256-bit ChaCha20 key,
which isn't going to happen, rather than any asymmetric primitive. If
you can't pre-share a key like that, you can run a variety of PQ key
exchanges (which I suppose now has come to implicitly stand in for,
"primitives that are not yet broken by AI"), or multiple of such key
exchanges combined, through an established WireGuard tunnel, and then
pop the result into the pre-shared key slot. I believe some VPN
providers are already doing this. These are both good solutions as
things stand now.
Moving forward, I've already begun investigating updating the protocol
for a WireGuard v2. This is not an invitation to "let's all design it
in a mailing list thread" or something. Rather, this is to inform you
that things are in the works. As you know, WireGuard is designed
around "versioned crypto." It seems like as things are broken, and we
need to roll out new primitives and new ideas, being able to increment
the version when needed is a good thing. When things are broken (well,
hopefully before things are broken), we'll roll out new software, just
like every other software issue that gets fixed.
I should be frank though - it is certainly challenging (though
hopefully not impossible) to come up with something really elegant
that preserves all the properties we know and love about WireGuard,
using the current crop of PQ crypto primitives. ECC was really in an
ergonomic sweet spot, which we'll have to move on from. But so it
goes. Cryptanalytic progress moves forward, and so will WireGuard.
Jason
[1] https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/
More information about the WireGuard
mailing list
```


### 3. The end of freelance web development

- **source:** Hacker News
- **source_id:** 50732864
- **title:** The end of freelance web development
- **url:** https://marcarea.com/weblog/2026/11/04/ai-and-me
- **points:** 566
- **comments:** 476
- **published_at:** 1796234441
- **collected_at:** "2026-12-03 14:19:18.989920+00:00"
#### Article Text

```
Trust me, this title sounds better with a French accent.
The end of freelance web development
I've been freelancing for 17 years, but I think I'm about to shut down my web development business.
Freelance web development has become a thing of the past in just a couple of months. There's no point in selling web development services anymore when a customer can get better results with just a couple of tokens at a fraction of the price.
As long as tokens remain this cheap, my business is no longer sustainable.
The job now is managing coding agents. But anyone who has ever been in a management position knows that this is actually micromanagement rather than management. You need to read absolutely everything LLMs produce to avoid mistakes.
The day managing coding agents stops being micromanagement and actually becomes management will be the day coding is solved.
Until then, knowing how to program is still an advantage when it comes to validating that what gets produced isn't bullshit.
This means that the development process nowadays sometimes feels like one endless code review.
So now, I need to pivot my career. That's a bit frightening.
But there are also crazy and exciting things I've been able to do with LLMs! A developer who was once limited to a specific set of tasks is now a one-man army.
Learning Japanese
I'm using LLMs to summarize, correct, polish, and enhance my writing.
But they're also incredibly useful for breaking down Japanese sentences and explaining grammatical nuances.
I use them almost daily for this purpose, and I feel like this speeds up my learning process.
And did I mention that they're excellent at translating?
Building a Japanese-French dictionary
I've used an LLM to build a Japanese-French dictionary for the macOS Dictionary app.
It takes the free Jibiki dictionary data and converts it into a native macOS .dictionary bundle.
I didn't have to look at the structure of the Jibiki XML source files or Apple's rather specific dictionary infrastructure even once.
I gave Claude Code an example of a built-in macOS dictionary along with the source files, and let it figure out the rest.
I then iterated on bug fixes and edge cases, asking it to add unit tests along the way.
It took me a couple of days. But this would have taken me weeks of work without an LLM.
Bringing Le Petit Robert back to macOS
I've used an LLM to bring the 2011 edition of the French dictionary Le Petit Robert back to my Mac.
Its original application no longer works on modern versions of macOS, and there's no standalone version available anymore.
The original data was stored in binary formats. I used Claude Code to reverse-engineer the .DAT files from the original PowerPC/i386 application:
- binary disassembly
- conversion into a native macOS .dictionary bundle
- styling modelled after Apple's built-in French dictionary
- fixes based on screenshots (spacing, duplicates, missing entries, etc.)
I also managed to get it to recover the audio pronunciations.
It took a couple of days to turn an obsolete application into a fully functional native macOS dictionary. Once again, without ever having to look at the structure of the source files.
Generating and translating Japanese subtitles
I've used WhisperX and Demucs to generate Japanese subtitles from a video.
Demucs reads the audio straight from the video and separates the voices from background music and sound effects.
WhisperX then uses the whisper-large-v3 model and silero to transcribe the voices track and generate a properly timed .srt file.
I then used Opus 5.5 to translate the subtitles into French. WhisperX misheard some words, but Opus was able to correct some of those transcription errors.
It also identified and removed lines that Whisper had hallucinated, and marked unintelligible dialogue rather than making up translations.
Some manual corrections were still necessary, but the result was more than good enough.
It took me a couple of hours to put together a fairly complex audio-processing and translation workflow.
An uncertain future
So, I don't really know what my professional future looks like anymore.
But I've rarely had so much fun experimenting with technology and building things.
```


### 4. Nvidia partners with SpaceX to launch datacenters into space

- **source:** Hacker News
- **source_id:** 50730556
- **title:** Nvidia partners with SpaceX to launch datacenters into space
- **url:** https://www.nextplatform.com/compute/2026/12/02/nvidia-partners-with-spacex-to-launch-datacenters-into-space/5313880
- **points:** 512
- **comments:** 1475
- **published_at:** 1796226111
- **collected_at:** "2026-12-03 14:19:18.963137+00:00"
#### Article Text

```
compute
Nvidia Partners With SpaceX To Launch Datacenters Into Space
It is going to be difficult for anyone in the greater Washington DC area this week to escape Nvidia’s gravity. Newly reinstalled chief executive officer Jensen Huang is in the nation’s capital for three highly anticipated hearings before Congressional committees to talk about possible Chinese spies, Nvidia’s most powerful GPUs getting into China, and the President’s role in returning him to his position leading the company that is foundational to the GenAI boom.
Meanwhile, not even two miles away from the Capitol building, Nvidia executives are at the company’s GTC DC 2026 conference for three days talking all things AI – or as some in the company are calling it, superintelligence, or SI, the preferred nomenclature of the White House – and the central role its technologies play from datacenters to the edge and beyond, including the push to place datacenters in outer space.
Tech industry leaders are increasingly turning their eyes to the skies as AI-driven demand for new datacenters – and local and state opposition to them – continues to grow. Revenues from AI infrastructure spending are continuing to climb, with global consultancy PwC predicting about $800 billion is being invested in AI infrastructure this year, with estimates of it reaching $1.8 trillion by 2050. At the same time, the demand for space, power, and other resources has communities pushing back at the rapid datacenter buildout, as seen in polls in the runup to the mid-term elections.
Space-based datacenters could solve many of those issues, according to Ian Buck, vice president and general manager of hyperscale and HPC at Nvidia.
“This industrial revolution is transforming every industry on Earth, and now we are taking accelerated computing to the next frontier, space,” Buck told journalists during a briefing before the show opened. “With unlimited solar power and unlimited room to scale, space is not constrained by the limits of terrestrial datacenters. New orbital datacenters will add inference capacity and help meet the demand here on Earth, and they can quickly compute right next to the satellites that are collecting massive data and using agents to accelerate geospatial use cases.”
With that in mind, Nvidia at GTC DC unveiled Kyber Galaxy, a smaller version of its Earth-bound Vera Rubin NVL72 rack system that was designed in conjunction with Elon Musk’s SpaceX. Kyber Galaxy is about a third of the size of the standard Vera Rubin NVL72 system, holding 72 Rubin GPUs and 32 Vera CPUs, though it will offer the same density as its full-size counterpart.
The GPUs and CPUs will be interconnected via Nvidia’s NVLink and NVSwitch technology to create an accelerated system.
The smaller size is better for the “launch economics” of space travel and makes for simpler integration with the space craft it will working with, Buck said, adding that the “thermals, the mechanicals, the electricals, all have been redesigned for compact space-qualified platform. It puts Vera Rubin-class agentic into orbital datacenters.”
Nvidia executives see Kyber Galaxy and the company’s collaboration with SpaceX as creating a reference architecture for designs by other companies that are looking to create space-qualified systems based on Nvidia’s technologies.
Kyber Galaxy is expected to launch into orbit next year with SpaceX.
The system is the infrastructure foundation for Nvidia’s new Space Computing Platform (below), which brings in the necessary developer tools and AI models that organizations will need as they begin to push their computing into space.
The full-stack platform “combines orbital infrastructure and CUDA-based tools to expand the compute capacity that inference workloads and geospatial agents can utilize in space,” Buck said. “The new NeMo toolkit and the new CUDA-X libraries simplify and speed workflows that span Nvidia orbital and peripheral systems. Accelerating satellite-to-ground pipelines means faster results that help preserve life and our environment on Earth, getting to insights in minutes instead of hours, and making a difference for time-critical missions like wildfire suppression, climate monitoring, and emergency response.”
The Nvidia GeoNeMo toolkit and the CuGeo and cuRF libraries will help process geospatial AI and satellite-generated data, according to the vendor.
This isn’t Nvidia’s first time getting its technology into space, he noted. The company’s low-power Jetson compute modules and developer kits, designed for edge AI and robotics use cases, have been used aboard space-bound systems for several years, and last year the company’s “Hopper” H100 GPU accelerator made its way into outer space aboard Starboard’s 60-kilogram Starcloud-1 satellite.
The work on Kyber Galaxy and the Space Computing Platform further tightens the relationship between Nvidia and SpaceX, which acquired another Musk-owned company, xAI, in February. SpaceX plans to put the Nvidia system into its solar-powered Starmind satellites, planned for launch next year.
Nvidia is part of a growing number of major tech vendors looking to move their AI datacenter operations into orbit. Google has its Project Suncatcher, which it describes as a “long-term, research moonshot exploring whether space could one day host scalable machine learning infrastructure.” The hyperscaler envisions solar-powered satellites equipped with its Tensor Processing Units running AI and machine learning workloads. Google launched a protoype satellite in October.
Other major companies looking at orbital infrastructure include Microsoft, Amazon, and the space company owned separately by Jeff Bezos, Blue Origin.
The US government is throwing its weight behind the datacenter-in-orbit push. Last month, the Federal Communications Commission approved Musk’s push to put a million AI datacenters in orbit, with the FCC giving SpaceX until 2033 to launch the first of the satellites and 2040 to have them all up and running. The US Government Accountability Office earlier this year said the benefits would be significant for reducing demand on terrestrial resources, but that there are various hurdles, from addressing the economics to finding ways to cool the space-based data centers – outer space doesn’t efficiently cool systems – to managing the huge number of satellites that will enter Earth’s orbit.
Analysts with the Boston Consulting Group wrote that datacenters in space is a nuanced issue. Technically, such space-based datacenters could be doable at scale within five to ten years, but that costs will be significantly higher than those built on Earth. The cost premiums could drop from as much as 3X down to 1.5X in the decade, but the premium will still be there. That said, some use cases, like latency-tolerant inferencing jobs or satellite-generated data processing, could be worth the extra money for infrastructure.
“The key is to think of orbital datacenters not as a replacement for terrestrial infrastructure but as a complementary layer,” they wrote.
```


### 5. Joint statement on transition to post-quantum cryptography

- **source:** Hacker News
- **source_id:** 50740554
- **title:** Joint statement on transition to post-quantum cryptography
- **url:** https://openai.com/index/joint-statement-post-quantum-cryptography/
- **points:** 415
- **comments:** 383
- **published_at:** 1796270280
- **collected_at:** "2026-12-03 14:19:18.739296+00:00"
#### Article Text

```
Joint statement on transition to post-quantum cryptography
We strongly support the guidance issued(opens in a new window) by the U.S. government urging organizations to move to the algorithms in the National Institute of Standards and Technology (NIST) Post-Quantum Cryptography (PQC) standards and to accelerate the migration as soon as possible. We are working to support organizations and governments in implementing this change across the internet.
Author
OpenAI
```


## Hugging Face daily papers (5 items)

### 1. EmbodiVerse: Benchmarking General Physical Intelligence for Open-World Embodiments

- **source:** hf_papers
- **title:** EmbodiVerse: Benchmarking General Physical Intelligence for Open-World Embodiments
- **url:** https://huggingface.co/papers/2612.04362
- **score:** 127
- **metrics:** {"upvotes": 127}
- **created_at:** 2026-12-02T00:00:00.000Z
- **description:** 
#### Content

```
Existing benchmarks for physical AI remain concentrated on a narrow range of robotic platforms and activities, limiting their ability to assess unfamiliar embodiment use in unexpected conditions. We introduce EmbodiVerse, the first large-scale benchmark focused on open-world embodiments and task scenarios. It comprises 1,000 tasks spanning 143 embodiments, derived from real-world scenarios and constructed through a comprehensive real-to-sim pipeline. Beyond ideal operating conditions, EmbodiVerse incorporates disruptions encountered in practical deployment, evaluating adaptation to missing configuration information, sensor faults, and actuator faults. Extensive experiments reveal emerging embodiment awareness and online identification as frontier foundation models perform manipulation and locomotion across diverse morphologies. Yet translating this understanding into reliable, safe action remains challenging for precise contact control and continuous dynamic stabilization. By open-sourcing EmbodiVerse, we provide a shared platform for advancing physical AI in the open world.
```


### 2. Beers: Unlocking Pixel-Space Generation in Pretrained Vision-Language Model

- **source:** hf_papers
- **title:** Beers: Unlocking Pixel-Space Generation in Pretrained Vision-Language Model
- **url:** https://huggingface.co/papers/2612.03216
- **score:** 83
- **metrics:** {"upvotes": 83}
- **created_at:** 2026-12-02T00:00:00.000Z
- **description:** 
#### Content

```
Pretrained Vision-Language Models (VLMs) have demonstrated remarkable capabilities in visual understanding, yet extending these established foundations to image generation within Unified Multimodal Models (UMMs) remains challenging. Rather than relying on independent diffusion backbones or auxiliary VAE representations, we introduce Beers, an end-to-end UMM that directly preserves the native visual encoder and language backbone of a pretrained VLM, fully sharing multimodal computation across understanding, generation, and editing. To address the challenges of direct RGB prediction, we introduce a Dimension Bottleneck into the gated detail-residual pathway and append three Transformer blocks in the pixel prediction head. Furthermore, we construct a progressive training paradigm by incorporating Masked Image Reconstruction during pretraining and continuously co-training on instruction-based editing, which mitigates task conflicts, enables a smooth transfer from understanding to generation, and unlocks zero-shot generalization to multi-turn image editing. Extensive experiments demonstrate that Beers achieves state-of-the-art generation performance among UMMs of comparable scale while nearly fully preserving the VLM's understanding capabilities.
```


### 3. DiffusionPOND: Scalable and Online Reinforcement Learning for Few-step Diffusion Models

- **source:** hf_papers
- **title:** DiffusionPOND: Scalable and Online Reinforcement Learning for Few-step Diffusion Models
- **url:** https://huggingface.co/papers/2612.03900
- **score:** 57
- **metrics:** {"upvotes": 57}
- **created_at:** 2026-12-02T00:00:00.000Z
- **description:** 
#### Content

```
Reinforcement learning (RL) directly on few-step generators reduces rollout cost and avoids the reward degradation incurred when multi-step RL is followed by distillation. However, existing few-step RL methods still rely on pretrained teachers, composite training objectives, reward gradients or learned proxies, or explicit policy likelihoods. To eliminate these dependencies, we introduce DiffusionPOND, an online RL framework for few-step generators based solely on distribution matching over rollouts from the evolving policy. Using black-box rewards, DiffusionPOND ranks rollouts into positive and negative distributions and matches a mixture of the online and negative distributions to the positive target, pulling the generator toward high-reward outputs while pushing it away from low-reward ones. In text-to-image RL at four function evaluations (NFE = 4) on SD3.5-M-Turbo, DiffusionPOND leads few-step baselines on six of seven metrics and ranks among the top two methods on five of seven metrics against 40-step RL baselines. In text-to-video RL at NFE = 4 on Wan2.1, DiffusionPOND outperforms both multi-step and few-step baselines at 1.3B with a VBench score of 84.25, and scales to 14B to improve Gemini-judged test-set video quality by 20.1% over the four-step initialization and 10.9% over the 50-step base model. Scaling further to 33B MiniMax-H3 for joint audio-video RL at NFE = 6, DiffusionPOND effectively reinforces the Pika initialization and achieves competitive performance among open-source few-step H3 models. Beyond bidirectional generators, DiffusionPOND also directly reinforces autoregressive video models, providing a simple and scalable RL framework across few-step generative paradigms. Project page: https://zhenglin-cheng.com/diffusion_pond
```


### 4. Seeing Motion from the Right Perspective: Improving MLLMs with Question-Aligned Relative Trajectories for 4D Understanding

- **source:** hf_papers
- **title:** Seeing Motion from the Right Perspective: Improving MLLMs with Question-Aligned Relative Trajectories for 4D Understanding
- **url:** https://huggingface.co/papers/2612.04349
- **score:** 55
- **metrics:** {"upvotes": 55}
- **created_at:** 2026-12-02T00:00:00.000Z
- **description:** 
#### Content

```
Understanding motion and evolving spatial relationships in 3D remains challenging for multimodal large language models (MLLMs). 3D trajectories provide explicit motion evidence for such 4D understanding, but from whose motion and which perspective should MLLMs see? Our controlled study shows that providing world coordinate trajectories yields only limited gains in 4D question answering (QA). Expressing the same motion from the perspective aligned with the question, however, substantially improves the performance. This finding motivates Quartet4D, a framework that constructs and learns to use question-aligned relative trajectories for 4D QA. Its grounding module identifies the target and required perspective for trajectory construction, while Trajectory-QA MLLM uses the resulting motion evidence to answer questions. Experiments on DSI-Bench and VLM4D demonstrate consistent improvements over geometry-enhanced models. These gains show that expressing motion directly from the question's perspective helps MLLMs learn to digest 3D trajectory evidence more effectively for 4D QA.
```


### 5. WAMderer: Spatially Grounded World-Action Model for Coherent Traversals

- **source:** hf_papers
- **title:** WAMderer: Spatially Grounded World-Action Model for Coherent Traversals
- **url:** https://huggingface.co/papers/2612.04359
- **score:** 39
- **metrics:** {"upvotes": 39}
- **created_at:** 2026-12-02T00:00:00.000Z
- **description:** 
#### Content

```
Imagining traversals from sparse egocentric observations and a goal image requires predicting where to move and what to see. Yet joint generation can produce camera trajectories that disagree with viewpoint changes in the video. We introduce WAMderer, a spatially grounded world-action generation framework that jointly models camera motion and visual observations using image-aligned camera-ray tokens and shared spatiotemporal positional encoding. To capture 3D scene structure, we further introduce an auxiliary depth branch predicting depth from shared features. We incorporate goal-relative supervision to encourage movement toward the destination, and develop a geometry-guided residual consistency loss to promote coherent visual predictions across viewpoints. We construct a CARLA traversal dataset with aligned RGB, depth, and camera poses, and evaluate video-action coherence by comparing predicted trajectories with motion recovered from generated videos. Experiments on synthetic and unseen real-world benchmarks demonstrate superior performance across most metrics. Our code will be publicly released.
```


## Hugging Face trending models (5 items)

### 1. Amazon-FMR/Ergo

- **source:** hf_models
- **title:** Amazon-FMR/Ergo
- **full_name:** Amazon-FMR/Ergo
- **url:** https://huggingface.co/Amazon-FMR/Ergo
- **score:** 1844
- **metrics:** {"likes": 1844, "downloads": 10312, "trending_score": 1582}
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
- **score:** 1491
- **metrics:** {"likes": 1491, "downloads": 20060, "trending_score": 1263}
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
- **score:** 3961
- **metrics:** {"likes": 3961, "downloads": 300528, "trending_score": 876}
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
- **score:** 1106
- **metrics:** {"likes": 1106, "downloads": 962541, "trending_score": 577}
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
- **score:** 591
- **metrics:** {"likes": 591, "downloads": 7870, "trending_score": 469}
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

### 1. NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security

- **source:** lobsters
- **title:** NSA Advises Immediate Transition to Post-Quantum Cryptography to Protect National Security
- **url:** https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/
- **score:** 144
- **metrics:** {"score": 144, "comments": 81}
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
Reference #18.e7c21160.1796307559.25f212cb
https://errors.edgesuite.net/18.e7c21160.1796307559.25f212cb
```


### 2. NixOS 26.11 released

- **source:** lobsters
- **title:** NixOS 26.11 released
- **url:** https://nixos.org/blog/announcements/2026/nixos-2611/
- **score:** 32
- **metrics:** {"score": 32, "comments": 0}
- **topics:** ["nix", "release"]
- **created_at:** 2026-12-03T04:40:52.680-06:00
#### Description

```
nix, release
```

#### Content

```
Hey everyone, we are Scrumplex and yayayayaka, the release managers of the newest release of NixOS. We are very proud to announce the public availability of NixOS 26.11 “Zokor”.
NixOS is a Linux distribution. Its underlying package repository Nixpkgs can also be used on other Linux systems and macOS with the Nix package manager.
This release will receive bugfixes and security updates for seven months (up until 2026-06-30). The old release 26.05 “Yarara” is now officially deprecated and will reach its end-of-life and stop receiving security updates after 2026-12-31.
The 26.11 release was made possible due to the efforts of 3348 contributors, who authored 73910 commits since the previous release.
Highlights
Our vast and routinely maintained set of packages has also been updated. This release of Nixpkgs
- Added 8486 new packages
- Updated 23965 existing packages
- Removed 3098 outdated packages, in an effort to keep the package set maintainable and secure.
In addition to packages from Nixpkgs, the NixOS Linux distribution also features composable configuration modules and integration tests for distributed systems. This release of NixOS
- Added 135 new modules and 2276 configuration options
- Removed 36 outdated modules and 759 configuration options.
GNOME 51
GNOME has been updated to version 51 “A Coruña”, improving graphics technologies and performance. Refer to the release notes for more details.
C compilers
GCC has been updated to version 16. LLVM remains at version 21.
Special Thanks
We want to personally thank
- raf and Ross George for editorializing the release notes
- Yohann Boniface for the release logo
- The NixOS infrastructure team for their dutiful tending to our build infrastructure
- The Nixpkgs staging team for supporting our staging cycles and the patient fixing of many build errors.
We also want to thank all contributors who made this release possible!
Reflections and closing
We are grateful for the opportunity to support the community as release managers and to learn about and participate in the release process. Seeing all the contributors working in their area of the project to improve it has been an exciting experience. We would like to thank everyone in the community for that. We are looking forward to the next release, NixOS 27.05 “Axolotl”.
```


### 3. Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so forth

- **source:** lobsters
- **title:** Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so forth
- **url:** https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html
- **score:** 63
- **metrics:** {"score": 63, "comments": 6}
- **topics:** ["cryptography", "security"]
- **created_at:** 2026-12-02T16:25:01.657-06:00
#### Description

```
cryptography, security
```

#### Content

```
Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries, and so forth
Jason A. Donenfeld 
    jason at zx2c4.com
       
Wed Dec  2 21:05:49 UTC 2026
    
    
Hey folks,
If you've been following the Internet lately, I'm sure you've noticed
the recent chatter [1] about mathematical advances via AI that might
impact cryptographic security. I wanted to email you all to let you
know that the WireGuard Project is aware of this, and is actively
charting a path forward.
Firstly, it seems this is as good of a time as any to mention that
WireGuard has a 256-bit pre-shared key option. If you have the ability
to use this, and you're worried about the implications of the various
advances being made, you might consider using it. If you can actually
pre-share a key over a secure offline means, the security of the
WireGuard protocol comes down to breaking that 256-bit ChaCha20 key,
which isn't going to happen, rather than any asymmetric primitive. If
you can't pre-share a key like that, you can run a variety of PQ key
exchanges (which I suppose now has come to implicitly stand in for,
"primitives that are not yet broken by AI"), or multiple of such key
exchanges combined, through an established WireGuard tunnel, and then
pop the result into the pre-shared key slot. I believe some VPN
providers are already doing this. These are both good solutions as
things stand now.
Moving forward, I've already begun investigating updating the protocol
for a WireGuard v2. This is not an invitation to "let's all design it
in a mailing list thread" or something. Rather, this is to inform you
that things are in the works. As you know, WireGuard is designed
around "versioned crypto." It seems like as things are broken, and we
need to roll out new primitives and new ideas, being able to increment
the version when needed is a good thing. When things are broken (well,
hopefully before things are broken), we'll roll out new software, just
like every other software issue that gets fixed.
I should be frank though - it is certainly challenging (though
hopefully not impossible) to come up with something really elegant
that preserves all the properties we know and love about WireGuard,
using the current crop of PQ crypto primitives. ECC was really in an
ergonomic sweet spot, which we'll have to move on from. But so it
goes. Cryptanalytic progress moves forward, and so will WireGuard.
Jason
[1] https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/
More information about the WireGuard
mailing list
```


### 4. Take care redacting WebP images

- **source:** lobsters
- **title:** Take care redacting WebP images
- **url:** https://octet-stream.net/b/scb/2026-11-29-take-care-redacting-webp-images.html
- **score:** 111
- **metrics:** {"score": 111, "comments": 14}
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


### 5. NixOS specialisations

- **source:** lobsters
- **title:** NixOS specialisations
- **url:** https://nobe4.fr/posts/nixos-specialisations/
- **score:** 22
- **metrics:** {"score": 22, "comments": 8}
- **topics:** ["nix"]
- **created_at:** 2026-12-02T16:38:34.633-06:00
#### Description

```
nix
```

#### Content

```
As I reinstalled one of my machines, I decided I would use it for dev work and media management. Those two roles have slightly different expectations in terms of available tools, services, settings, etc.
While looking for a solution that didn’t involve a dual boot, a different user,
or a full nixos-rebuild, I stumbled upon specialisations.
In this post, I’ll use local VPN configuration to show how specialisations work.
Goal ¶
I want to switch VPN configurations without editing my Nix config and deploying it every time. The machine stays mostly the same. Only a few settings and services change.
Mullvad is configured very simply with an optional service for a more rigorous locking down of the network’s permissions:
# default.nix
services.mullvad-vpn.enable = true;# service.nix
imports = [ ./default.nix ];
services.mullvad-vpn.enableEarlyBootBlocking = true;
The goal would be to reuse the configuration as much as possible, and keep the diff minimal.
One system, several configurations ¶
A specialisation is a block containing ordinary NixOS configuration. Its
inheritParentConfig option defaults to true, so it
inherits the parent configuration. Only the different values need to be
declared.
The variants are built alongside the parent configuration. They can appear in the boot menu, and they can be activated on the running machine, without rebuilding or rebooting.1
With inheritance enabled, variants inherit the parent configuration, not each other. Nested specialisations are ignored.
E.g.
parent
├── special
└── private <- doesn't inherit from 'special'
Let’s see a couple of things you could do with such a setup.
Updating a file ¶
Define the file in the parent configuration, then override its contents inside the specialisation:
environment.etc."run-on-both.conf".text = "parent";
specialisation.special.configuration = {
  environment.etc."run-on-both.conf".text = lib.mkForce "special";
};
Both configurations manage the same /etc/run-on-both.conf file. Activating
special changes its contents to special. Returning to the parent
configuration changes them back to parent.
lib.mkForce gives the specialisation’s value a higher priority than the
value in the parent configuration, avoiding a conflict.
Restarting a service ¶
If a service reads a config file, it may need to restart when switching configurations.
restartTriggers links the file to the service. When its store path changes
between configurations, restartIfChanged allows NixOS to restart the
service during activation. These options do not watch files for live changes.
E.g.
systemd.services.run-on-both = {
  wantedBy = [ "multi-user.target" ];
  restartIfChanged = true;
  restartTriggers = [
    config.environment.etc."run-on-both.conf".source
  ];
};
Running a service in only the parent configuration ¶
Because the parent configuration is inherited, putting a service outside
specialisation.special.configuration would not, by itself, make it exclusive
to the parent configuration.
For this, one can use config.isSpecialisation and enable/disable a service.
The services can run independently:
systemd.services.run-only-on-parent = {
  enable = !config.isSpecialisation;
  # ...
};
specialisation.special.configuration = {
  systemd.services.run-only-on-special = {
    # ...
  };
};
Identifying the configuration in Nix ¶
config.isSpecialisation tells a module whether the configuration being
evaluated is a specialisation, but not which one. To get the name of the
configuration being evaluated, one can declare a custom option:
options.specialisationName = lib.mkOption {
  type = lib.types.str;
  default = "parent";
};
config.specialisation = {
  special.configuration.specialisationName = "special";
  private.configuration.specialisationName = "private";
};
Other modules can read config.specialisationName.
Keeping data ¶
To keep a service’s data across switches, use a persistent state directory. For files that should disappear when the service stops, use a runtime directory.
A service can declare both:
serviceConfig = {
  RuntimeDirectory = "specialisation-test"; # temporary
  StateDirectory = "specialisation-test";   # permanent
};
Systemd’s directory options create them before
run-on-both starts:
- RuntimeDirectory creates /run/specialisation-test, available as $RUNTIME_DIRECTORY. By default, systemd removes it when the service stops.
- StateDirectory creates /var/lib/specialisation-test, available as $STATE_DIRECTORY. It survives service stops and reboots.
Switching configurations ¶
To switch to a specialisation, run its corresponding
switch-to-configuration. Like nixos-rebuild, it accepts actions such as
test, switch, and boot.
$ /nix/var/nix/profiles/system/specialisation/special/bin/switch-to-configuration test
stopping the following units: run-on-both.service, run-only-on-parent.service
# ...
starting the following units: run-on-both.service
the following new units were started: run-only-on-special.service
The active services and configuration now match special:
$ systemctl list-units 'run-on-both.service' 'run-only-on-*.service' --all --no-pager
UNIT                        LOAD   ACTIVE SUB
run-on-both.service         loaded active exited
run-only-on-special.service loaded active exited
$ cat /etc/run-on-both.conf
special
$ cat /run/specialisation-test/events
run-on-both special started
run-only-on-special started
Returning to the parent configuration ¶
Use the parent configuration’s activation script to switch back:
$ /nix/var/nix/profiles/system/bin/switch-to-configuration test
stopping the following units: run-on-both.service, run-only-on-special.service
# ...
starting the following units: run-on-both.service
the following new units were started: run-only-on-parent.service
The services and files return to the parent configuration:
$ systemctl list-units 'run-on-both.service' 'run-only-on-*.service' --all --no-pager
  UNIT                        LOAD   ACTIVE SUB
  run-on-both.service         loaded active exited
  run-only-on-parent.service  loaded active exited
$ cat /etc/run-on-both.conf
parent
$ cat /run/specialisation-test/events
run-on-both parent started
run-only-on-parent started
The persistent history, however, kept the whole round trip:
$ cat /var/lib/specialisation-test/history
run-on-both parent started
run-only-on-parent started
run-only-on-parent stopped   # <- switch to 'special'
run-on-both parent stopped
run-on-both special started
run-only-on-special started
run-only-on-special stopped  # <- switch to 'parent'
run-on-both special stopped
run-on-both parent started
run-only-on-parent started
Full example ¶
Here’s the complete example used above:
{ config, lib, ... }:
let
  runOnlyOn = name: {
    wantedBy = [ "run-on-both.service" ];
    after = [ "run-on-both.service" ];
    script = ''
      echo "run-only-on-${name} started" >> /run/specialisation-test/events
      echo "run-only-on-${name} started" >> /var/lib/specialisation-test/history
    '';
    preStop = ''
      echo "run-only-on-${name} stopped" >> /run/specialisation-test/events
      echo "run-only-on-${name} stopped" >> /var/lib/specialisation-test/history
    '';
    serviceConfig = {
      Type = "oneshot";
      RemainAfterExit = true;
    };
  };
in
{
  environment.etc."run-on-both.conf".text = "parent\n";
  systemd.services.run-on-both = {
    restartIfChanged = true;
    restartTriggers = [
      config.environment.etc."run-on-both.conf".source
    ];
    script = ''
      read -r mode < /etc/run-on-both.conf
      echo "$mode" > "$RUNTIME_DIRECTORY/mode"
      echo "run-on-both $mode started" >> "$RUNTIME_DIRECTORY/events"
      echo "run-on-both $mode started" >> "$STATE_DIRECTORY/history"
    '';
    preStop = ''
      read -r mode < "$RUNTIME_DIRECTORY/mode"
      echo "run-on-both $mode stopped" >> "$RUNTIME_DIRECTORY/events"
      echo "run-on-both $mode stopped" >> "$STATE_DIRECTORY/history"
    '';
    serviceConfig = {
      Type = "oneshot";
      RemainAfterExit = true;
      RuntimeDirectory = "specialisation-test";
      StateDirectory = "specialisation-test";
    };
  };
  systemd.services.run-only-on-parent = (runOnlyOn "parent") // {
    enable = !config.isSpecialisation;
  };
  specialisation.special.configuration = {
    environment.etc."run-on-both.conf".text = lib.mkForce "special\n";
    systemd.services.run-only-on-special = runOnlyOn "special";
  };
}
Applying this to the VPN ¶
My real configuration already enables Mullvad. The locked specialisation now
imports a lockdown module:
specialisation.locked.configuration = {
  imports = [ ./mullvad/lockdown.nix ];
};
This module changes the Mullvad settings to enable automatic connection and
lockdown mode, and enables early boot blocking. The shared Mullvad service
already has a restart trigger for its settings file, just like run-on-both.
For me, the useful part is keeping everything declared in Nix. I still rebuild when I change configuration, but choosing between the available modes is much faster just a command away.
- Some changes, such as a different kernel, still need a reboot. ↩︎
```


## RSS feeds (9 items)

### 1. The demand for frontier intelligence

- **source:** openai_news
- **title:** The demand for frontier intelligence
- **url:** https://openai.com/index/the-demand-for-frontier-intelligence
- **score:** 500
- **metrics:** {}
- **created_at:** Wed, 02 Dec 2026 20:00:00 GMT
- **description:** 
#### Content

```
OpenAI Economic Research examines how business use of frontier reasoning models is growing and how usage varies across roles and capabilities.
```


### 2. How Leave a Nest’s CIO caught an outdated slide with his dot

- **source:** openai_news
- **title:** How Leave a Nest’s CIO caught an outdated slide with his dot
- **url:** https://openai.com/business/customer-stories/leave-a-nest
- **score:** 500
- **metrics:** {}
- **created_at:** Wed, 02 Dec 2026 20:00:00 GMT
- **description:** 
#### Content

```
The day before a seminar, George Yoshida’s dot spotted an outdated slide. The CIO of Leave a Nest shares how his dot also helps him handle IT requests in Slack.
```


### 3. OpenAI and Salesforce expand partnership to bring Salesforce workflows to ChatGPT and dots

- **source:** openai_news
- **title:** OpenAI and Salesforce expand partnership to bring Salesforce workflows to ChatGPT and dots
- **url:** https://openai.com/index/expanding-our-salesforce-partnership
- **score:** 500
- **metrics:** {}
- **created_at:** Wed, 02 Dec 2026 01:05:00 GMT
- **description:** 
#### Content

```
OpenAI and Salesforce expand their partnership to bring sales, marketing, and revenue operations workflows to ChatGPT and dots through the updated plugin.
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


### 7. Google says its new Gemini 4 voice model is faster — and can speak before you do

- **source:** verge_ai
- **title:** Google says its new Gemini 4 voice model is faster — and can speak before you do
- **url:** https://www.theverge.com/tech/1048977/google-gemini-4-live-launch
- **score:** 500
- **metrics:** {}
- **created_at:** 2026-12-02T14:01:43-05:00
- **description:** 
#### Content

```
Google is launching Gemini 4 Live, the latest version of its voice AI model that the company says can respond three times faster than the previous generation. As part of this update, Google is rolling out a "proactive video" option to developers, which allows the AI chatbot to analyze a live camera feed or screen [&#8230;]
```


### 8. Instagram bans ‘unlabeled realistic AI content’ from recommendations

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


### 9. OpenAI just dropped the cost of Dots by $80 a month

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


## TechCrunch (5 items)

### 1. Ford rethinks hands-free driving from the chip up, starting with its Fathom electric truck

- **source:** TechCrunch
- **source_id:** https://techcrunch.com/?p=3194275
- **title:** Ford rethinks hands-free driving from the chip up, starting with its Fathom electric truck
- **url:** https://techcrunch.com/2026/12/03/ford-rethinks-hands-free-driving-from-the-chip-up-starting-with-its-fathom-electric-truck/
- **score:** 500
- **topics:** ["Transportation"]
- **published_at:** Thu, 03 Dec 2026 14:09:00 +0000
- **created_at:** Thu, 03 Dec 2026 14:09:00 +0000
- **collected_at:** 2026-12-03T14:19:15.477713+00:00
#### Description

```
Ford said Wednesday the advanced driving system is inexpensive enough to make the hardware standard on all Fathom vehicles, which are expected to go on sale in 2027 with a planned starting price of $28,350.
```

#### Article Text

```
Ford’s three-year effort to develop a more capable and cheaper hands-free driving system will come to the world in the Fathom, the automaker’s next-generation electric truck.
Ford said Wednesday the advanced driving system is inexpensive enough — about 30% cheaper to build than its predecessor — that the company is making it standard on all Fathom vehicles. Ford apparently met that goal while improving performance over the current version of its hands-free BlueCruise system, per a blog post and accompanying video released Wednesday. The Fathom is expected to go on sale in 2027 with a planned starting price of $28,350.
That combination of better performance and wide access to the technology could attract more buyers in a competitive environment. But there’s another less visible, yet highly valuable benefit to Ford’s decision to overhaul its hands-off driving system: The automaker now has greater control over the driving data generated by its vehicles.
“One key criteria for launching Fathom was to get the highest performing ADAS system possible that we can launch on 100% of Fathoms,” Sammy Omari, who heads Ford’s advanced driving assistance system efforts and is CEO of Latitude AI told TechCrunch in a recent interview.
How, and if, Ford will charge for this new, better-performing system is a looming question. Its current BlueCruise system is available for a one-time fee or through a subscription on several of its vehicle lines.
“I think what we are seeing in customer data is that having a hands-free driving system becomes a key differentiator for purchase decisions — going from a nice-to-have to a must-have,” Omari said. “As we are monitoring the markets in North America, in Europe, in China, we do see different market dynamics around whether this technology can be monetized through subscriptions or just baked into the purchase price.”
Ford expects to share its pricing strategy for the new BlueCruise system in 2027.
At launch, the Fathom will support hands-free driving from on-ramp to off-ramp on qualified highways, which would be an expansion of the BlueCruise system’s current capabilities. The hardware is expected to also support hands-free driving on certain surface streets through future software updates. However, expanding that capability to full point-to-point driving will require additional hardware such as cameras, according to Ford executives.
The company previously said it plans to introduce eyes-off driving in 2028, and it has confirmed that timeline remains unchanged. The company declined to share further details.
Controlling the driving data
Ford first teased this plan in January, stating at the time that the system would be 30% cheaper to build than the current version of BlueCruise, which launched in 2021.
To get there, Ford said it brought development in-house and turned it over to Latitude AI, a wholly owned subsidiary with about 600 employees. Many of Latitude’s engineers came from Argo AI, an autonomous vehicle startup that shuttered unexpectedly in 2022 after which its employees and technology were absorbed by its two main backers, Ford and VW.
“We’re able to do that because we’re able to design the system from the ground up, optimizing hardware and software together,” Omari said.
That meant co-developing custom silicon alongside Ford’s large driving model (an AI model designed to understand and respond to real-world driving conditions) to boost power efficiency and performance while also working with its vast network of suppliers to optimize on cost. The large driving model was trained primarily using data from a test fleet of the upcoming Fathom vehicles.
While data from the more than 1 billion miles of hands-free driving handled by its current BlueCruise system has helped guide development of the large driving model, Ford’s web of suppliers — each with its own walled gardens — has limited the automaker’s access to that data. This is perhaps the most valuable piece of this new, ground-up system: Ford finally has control of the data it needs to continually improve its technology.
“Our current generation system, right? As we talk, it’s largely a supply-led system, so it’s actually a relatively limited amount of data that we actually get back from the system,” Omari said. “So to us, beyond offering the customer our most advanced [ADAS] system at a very aggressive price point, a large part of the value is also for us to launch it to get and have full control of that data ourselves.”
In many ways, the approach is similar to how Rivian has developed its own “Universal Hands Free” driving system, which uses a custom processor, autonomy computer, and a large driving model trained on reams of data from its thousands of vehicles.
Improving perception
Omari said Ford’s focus on making its processors more power efficient is a key differentiator from other advanced driver-assistance systems.
Computationally demanding automated driving systems generate considerable heat. If the processor requires liquid cooling, automakers may have to modify existing vehicle architectures to accommodate additional pumps, coolant lines, heat exchangers, and other components. Tesla, for example, relies on liquid cooling for its onboard computing system, and GM also plans to use a liquid-cooled central computing unit in its next-generation architecture.
“So because of liquid cooling, they need to do a pretty big tear up of the vehicle, or to add those additional cooling loops,” Omari said. “Whereas for us, it’s more or less like a plug-in replacement into the existing vehicle lineup. So both the cost and the fact that it’s air-cooled allows us to scale the system very aggressively.”
Omari said Ford’s approach has also led to a better performing system. Notably, the team focused on improving the system’s perception: the ability to see its environment. That matters for Ford, given that vehicles equipped with the current version of BlueCruise have struck stationary vehicles.
The National Transportation Safety Board (NTSB) and the National Highway Safety Administration have opened investigations into BlueCruise after two fatal crashes. Safety regulator NHTSA determined BlueCruise has limitations in the “detection of stationary vehicles in certain conditions” and upgraded the probe, which is still active.
Omari said the company increased the resolution of its cameras “fairly dramatically to see further out,” and added a second front-facing camera to detect smaller objects at further ranges. That second camera can also be used to detect traffic lights — a hint of how this next-generation hands-off system could be used on surface streets.
More capabilities will come in the future, Omari promised, but for now the company is focused on building a system that is inexpensive enough to offer across its entire lineup, including electric, hybrid, and gas-powered vehicles.
“We’re really focused on democratization of the technology, meaning getting more and more advanced ADAS systems in the hands of millions, and really aiming for that affordable price point,” he said.
```


### 2. Flo expands into telehealth with Flo Clinic, acquisition of Elektra Health

- **source:** TechCrunch
- **source_id:** https://techcrunch.com/?p=3194414
- **title:** Flo expands into telehealth with Flo Clinic, acquisition of Elektra Health
- **url:** https://techcrunch.com/2026/12/03/flo-expands-into-telehealth-with-flo-clinic-acquisition-of-elektra-health/
- **score:** 500
- **topics:** ["Biotech & Health", "Apps", "FLO"]
- **published_at:** Thu, 03 Dec 2026 14:00:00 +0000
- **created_at:** Thu, 03 Dec 2026 14:00:00 +0000
- **collected_at:** 2026-12-03T14:19:15.692697+00:00
#### Description

```
Flo Clinic will initially offer care for perimenopause, with plans to expand into other areas of reproductive, hormonal, and overall health in the coming months.
```

#### Article Text

```
Menstrual cycle and fertility tracking app Flo is expanding into telemedicine with the launch of Flo Clinic, the company announced on Thursday. As part of its expansion into virtual healthcare, Flo is acquiring Elektra Health, a digital healthcare and wellness platform focused on perimenopause and menopause. The terms of the deal were not disclosed.
Flo Clinic will initially offer care for perimenopause, with plans to expand into other areas of reproductive, hormonal, and overall health in the coming months. Flo Clinic is expected to launch in early 2027, and will be available to US-based users over age 18. The company told TechCrunch that it plans to offer several pricing options to meet individual needs, from ongoing subscriptions to one-time visit fees.
The move marks a notable shift for Flo, which initially built its business around the simple goal of helping women track their periods and ovulation. The company is now looking to turn that relationship into a broader healthcare offering that extends beyond basic cycle tracking and adds a new revenue stream.
Elektra’s clinical team and services will be integrated into Flo’s existing in-app perimenopause offerings, which include personalized information and guidance. The integration will allow eligible Flo users to access clinical care, including diagnosis and treatment, the company says.
Flo also announced that it’s piloting a partnership with Hello Alpha, an online women’s healthcare platform that connects patients with doctors for message-based care. Under the pilot program, Flo users will be able to receive personalized perimenopause treatment plans within 24 hours.
“Over the past decade, Flo has become a trusted partner for more than half a billion users worldwide, who log their cycles and symptoms, and then rely on us for personalized insights about what they are experiencing,” said Flo CEO Dmitry Gurski in a press release. “But up until now, we weren’t able to let them take the direct next step to actually discuss these experiences with a medical expert, and then receive timely treatment options. Our expansion into virtual care is a milestone moment for Flo, because for the first time we are able to close the circle on the care gap that exists in women’s health – especially for women in midlife.”
Founded in 2015, Flo raised $200 million in a Series C round led by General Atlantic in 2024, valuing the company at more than $1 billion.
```


### 3. Inertia Enterprises needs 100M laser diodes for a single fusion power plant. Here’s how it will build one.

- **source:** TechCrunch
- **source_id:** https://techcrunch.com/?p=3194590
- **title:** Inertia Enterprises needs 100M laser diodes for a single fusion power plant. Here’s how it will build one.
- **url:** https://techcrunch.com/2026/12/03/inertia-enterprises-needs-100m-laser-diodes-for-a-single-fusion-power-plant-heres-how-it-will-build-one/
- **score:** 500
- **topics:** ["Climate", "lasers", "Exclusive", "fusion power", "Inertia Enterprises"]
- **published_at:** Thu, 03 Dec 2026 13:00:00 +0000
- **created_at:** Thu, 03 Dec 2026 13:00:00 +0000
- **collected_at:** 2026-12-03T14:19:15.698680+00:00
#### Description

```
Inertia Enterprises wants to build a power plant with 1,000 lasers, but first it needs to build one. Here's how that will happen.
```

#### Article Text

```
Fusion startup Inertia Enterprises will need 1,000 lasers to build just one of its power plants, so it needs a design that will work from day one.
The company told TechCrunch that it, in partnership with the Lawrence Livermore National Laboratory, has designed a new laser system using off-the-shelf components that’s suitable for power plant duty.
Inertia is exploring a few different laser technologies, “but there’s at least one that looks like it’s fit for purpose and ready to move to the next stage,” Mike Dunne, co-founder and chief technology officer at Inertia, told TechCrunch.
The startup has raised $450 million from investors including Bessemer Venture Partners and Google’s GV, placing it among the top-funded fusion startups.
Inertia’s approach to fusion builds on the work done at the national lab’s National Ignition Facility (NIF), which was the first and is so far only place to have produced fusion reactions that release more power than required to ignite them. Annie Kritcher, who led the physics design of the successful experiment, is an Inertia co-founder. So it is not surprising that the startup would team up with the lab on the project.
But the NIF’s laser system is built on decades-old technology. It occupies a ten-story building that spans the equivalent of three football fields, and it can only convert 1% of the input power into laser energy. It fires at most once every eight hours.
Inertia’s new laser design, called Thunderwall, is 10% efficient and capable of firing 10 times per second. It will deliver 10 kilojoules of energy at a wavelength of 351 nanometers, the same as ultraviolet light. Firing a laser of that power that quickly will generate a lot of heat, and this design will use gas to cool the diodes. Dunne said the entire system could fit inside a semi-trailer — helpful when constructing a power plant — though the first example would be a bit bigger to accommodate diagnostic equipment.
It’ll take Inertia a few years to build the first laser of this design. Part of the challenge is the supply chain. Laser diodes of the kind used in Thunderwall are available, but not in the quantities Inertia needs. “A factor of a thousand more than are produced today,” Dunne said.
A future Inertia power plant will need individual laser beamlines capable of delivering 100 megawatts of peak power. Each diode produces up to about 1,000 watts, Dunne said, so a single laser will need 100,000 diodes. The full power plant, with 1,000 lasers, will need 100 million diodes. He compared the scale-up to what the smartphone industry has experienced over the last couple of decades.
For now, Inertia will work with partners to use diodes available in catalogs, but the startup is also working on its own diode technology.
“Our job is to get it to work and then optimize from there,” Dunne said. “This approach fits with that thesis. Let’s build the first piece, the beamline using today’s technology, just scale up in volume, and then make it better over time.”
```


### 4. This geothermal startup is betting lasers can slash drilling costs 95%

- **source:** TechCrunch
- **source_id:** https://techcrunch.com/?p=3194513
- **title:** This geothermal startup is betting lasers can slash drilling costs 95%
- **url:** https://techcrunch.com/2026/12/03/this-geothermal-startup-is-betting-lasers-can-slash-drilling-costs-95/
- **score:** 500
- **topics:** ["Climate", "Fundraising", "lasers", "Exclusive", "geothermal energy"]
- **published_at:** Thu, 03 Dec 2026 11:00:00 +0000
- **created_at:** Thu, 03 Dec 2026 11:00:00 +0000
- **collected_at:** 2026-12-03T14:19:15.681680+00:00
#### Description

```
Superhot rock geothermal could end debates about data center power, and TerraWave says its lasers could cut drilling costs by 20x.
```

#### Article Text

```
For geothermal energy developers, drilling time is money. The faster a well can be drilled, the quicker it can start generating electricity.
A new startup, TerraWave Energy, says its laser-powered drill rig can more than double drilling speed while also accessing deep, superhot rock. If it can translate a recent lab demo into field-validated results, that could mean generating up to 36 megawatts of power from a single well.
Tapping into superhot rock is crucial for geothermal to deliver on its promise. Across the U.S., heat from the Earth could generate as much as 57 terawatts of electricity, an order of magnitude more than the country consumes today. Accessing that amount of energy could quickly end debates about how to power data centers.
“One of the main barriers is the drilling technology, capabilities, and cost,” Hagay Carmi, co-founder and CEO of TerraWave, told TechCrunch. “We think that reducing drilling cost by a factor of 20 is going to change that.”
Miles below the surface, the temperature of the Earth’s crust rises above 752˚ F (400˚ C). At this point, water turns into a supercritical fluid capable of carrying significantly more energy, allowing each well to generate about 10 times as much power as a typical shallow well produces today.
To hit those depths and temperatures, TerraWave has developed a specialized laser that vaporizes rock ahead of the first drill bit. The team recently tested a smaller version of the drill bit in a lab, using a laser with tens of kilowatts of power. Though it went through only one meter of hard rock, it did so at a rate of 47.5 meters per hour, or about one kilometer (3,280 feet) per day.
Even if the speed drops by half in real-world testing, “it is phenomenal,” Carmi said.
Carmi said that TerraWave considered using gyrotrons, which produce millimeter-wave beams, to pulverize the rock, similar to what Quaise uses. But ultimately, they decided against it, instead favoring surface-mounted lasers directed through custom fiber optic cables.
“We feel that the risk of taking that to the field is is very high compared to doing this with fiber optic, which is much more mature,” Carmi said.
Typical geothermal wells are drilled at a rate of about 150 to 200 feet (46 to 61 meters) per day. More advanced companies, like Fervo, can drill about 1,000 feet (304 meters) per day. Tripling the speed could help bring geothermal costs down dramatically, potentially displacing natural gas as a cheap source of baseload power.
To start field trials with the laser next year, TerraWave has raised $22 million, the startup told TechCrunch exclusively. The round was led by Square One Labs with participation from Doral Energy-Tech Ventures, Trust Ventures, UP Ventures, and Ormat New Ventures, the venture arm of geothermal developer Ormat Technologies.
Should TerraWave succeed in bringing its superhot rock drilling technology to market, it could expand geothermal energy production to regions beyond the reach of existing drilling equipment. “We want to cover more than 50% of the world,” Carmi said.
```


### 5. Tiger Global in talks to back India’s BharatPe at a steep valuation cut

- **source:** TechCrunch
- **source_id:** https://techcrunch.com/?p=3194547
- **title:** Tiger Global in talks to back India’s BharatPe at a steep valuation cut
- **url:** https://techcrunch.com/2026/12/02/tiger-global-in-talks-to-back-indias-bharatpe-at-a-steep-valuation-cut/
- **score:** 500
- **topics:** ["Fintech", "Startups", "BharatPe", "Exclusive", "Mirae Asset Venture Investments", "tiger global", "Tiger Global Management"]
- **published_at:** Thu, 03 Dec 2026 05:00:00 +0000
- **created_at:** Thu, 03 Dec 2026 05:00:00 +0000
- **collected_at:** 2026-12-03T14:19:15.652679+00:00
#### Description

```
BharatPe is seeking around $100 million in fresh funding at different valuations for existing and new investors.
```

#### Article Text

```
Tiger Global is in talks to lead a new funding round for fintech BharatPe at a steep discount to its peak valuation, TechCrunch has learned. This would mark a rare investment by the New York-based firm into an Indian startup.
BharatPe is looking to raise around $100 million in a round that would value the New Delhi-based startup at over $900 million for existing investors, including Tiger Global, and around $1.5 billion for new investors, four people familiar with the matter said. Mirae Asset Venture Investments is likely to be among the new investors, two of the people said.
The final size of the round could be smaller, the four people told TechCrunch, cautioning that talks are still at an early stage and the terms of the deal could change. Tiger Global recently presented BharatPe with a term sheet that was discussed at a board meeting, one of the sources said.
BharatPe and Tiger Global declined to comment. Mirae Asset Venture Investments did not respond to requests for comment.
The proposed valuations represent a steep markdown from the $2.85 billion BharatPe commanded in August 2021, at the height of the pandemic-era funding boom. Even at the higher valuation being discussed with new investors, the startup would be valued at roughly half its peak.
Founded in 2018, BharatPe built its business by helping small merchants across India accept digital payments without transaction fees and has since expanded into lending. The startup has a registered network of more than 17 million merchants across over 450 cities and has facilitated more than $2 billion in loans through partnerships with non-bank lenders, per a company description accompanying a press release last month.
BharatPe’s fortunes took a turn in 2022 when a bitter public dispute involving co-founder Ashneer Grover culminated in his departure amid allegations of financial irregularities, which he contested. The two sides, however, reached a settlement in 2024. Fellow co-founder Bhavik Koladiya also left the startup later in 2022, while its third co-founder, Shashvat Nakrani, stepped down as chief operating officer in May this year but remains on its board.
In April 2024, BharatPe named its former chief financial officer Nalin Negi as CEO after he had served as interim chief for more than a year.
Over the past three years, BharatPe’s management and board members have worked to rebuild the business, including cleaning up its merchant base by addressing gaps in customer verification and removing dormant accounts, according to a person familiar with the startup’s operations. Those efforts have been accompanied by improvements in revenue and lending activity per merchant, the person said.
In October, BharatPe reported that its operating revenue grew 11% year-over-year to ₹18.62 billion (about $200 million) for the financial year ended March 2026, while its adjusted EBITDA rose 20% to ₹1.46 billion (around $15.7 million). The startup’s merchant loan disbursements increased 23% during the year.
The proposed investment comes at a time when Tiger Global, once among the most prolific backers of Indian startups, has largely pulled back from making deals in the country. The firm participated in at least 55 deals in India in 2021, compared with just one in the first 11 months of this year.
BharatPe competes with Paytm and Walmart-backed PhonePe. Paytm’s parent, One97 Communications, has posted six consecutive quarters of net profit following a regulatory setback in 2024, and PhonePe is reportedly looking to go public in Q1 2027 after putting off its listing this year.
Tiger Global is also an investor in PhonePe and had sought to sell its entire stake in the company through the IPO, per PhonePe’s earlier draft prospectus released in January this year. The investment firm has been paring its holdings in other Indian companies, too, including online stockbroker Groww, in which it has sold about 60% of its pre-IPO stake since the company went public last November, including shares sold during the IPO.
In January, Tiger Global also suffered a setback in India when the country’s Supreme Court ruled that gains from its $1.6 billion stake sale in e-commerce giant Flipkart to Walmart in 2018 were taxable in India, rejecting the firm’s claim to an exemption under India’s tax treaty with Mauritius.
```


## The Hacker News (5 items)

### 1. How Hackers Exploit MFA: Webinar Reveals Lessons From 6,000 Real-World Attacks

- **source:** The Hacker News (Security)
- **source_id:** https://thehackernews.com/2026/12/how-hackers-exploit-mfa-webinar-reveals.html
- **title:** How Hackers Exploit MFA: Webinar Reveals Lessons From 6,000 Real-World Attacks
- **url:** https://thehackernews.com/2026/12/how-hackers-exploit-mfa-webinar-reveals.html
- **score:** 500
- **topics:** []
- **published_at:** Thu, 03 Dec 2026 18:04:55 +0530
- **created_at:** Thu, 03 Dec 2026 18:04:55 +0530
- **collected_at:** 2026-12-03T14:19:16.866870+00:00
#### Description

```
Having multi-factor authentication (MFA) in place doesn't mean your organization is safe from account takeover.

Attackers are using AI to create phishing kits, carry out voice phishing attacks, and trick users into giving up access to their accounts. These aren't necessarily new techniques. AI is simply making them faster and easier to scale.

Even organizations using phishing-resistant MFA can
```

#### Article Text

```
Having multi-factor authentication (MFA) in place doesn't mean your organization is safe from account takeover.
Attackers are using AI to create phishing kits, carry out voice phishing attacks, and trick users into giving up access to their accounts. These aren't necessarily new techniques. AI is simply making them faster and easier to scale.
Even organizations using phishing-resistant MFA can be vulnerable if weaker authentication methods are still available. Attackers can trick users into switching to a less secure method to gain access.
So, how can security teams close these gaps?
In an upcoming webinar, Katie Nickels, Director of Okta Threat Intelligence, will share findings from 6,000 real-world social engineering attacks, showing how attackers operate and which security controls can stop them.
Here's what you'll learn:
- How attackers are using AI to scale phishing and social engineering attacks.
- How MFA downgrade attacks exploit weak authentication settings.
- How to enforce phishing-resistant authentication across sign-in and account recovery.
- How to implement machine-enforceable security policies without adding unnecessary friction for users.
📅 Save Your Spot: Learn How Hackers Exploit MFA Weaknesses
You'll also see examples of the phishing lures attackers are using and learn why small changes to authentication policies can make a big difference.
If your organization already uses MFA, this webinar will help you understand where your defenses may still fall short and what you can do about it.
Register for the webinar to learn how to close the authentication gaps attackers exploit.
```


### 2. Patches Take Weeks, Here's What to Do Until Then

- **source:** The Hacker News (Security)
- **source_id:** https://thehackernews.com/2026/12/patches-take-weeks-heres-what-to-do.html
- **title:** Patches Take Weeks, Here's What to Do Until Then
- **url:** https://thehackernews.com/2026/12/patches-take-weeks-heres-what-to-do.html
- **score:** 500
- **topics:** []
- **published_at:** Thu, 03 Dec 2026 17:33:32 +0530
- **created_at:** Thu, 03 Dec 2026 17:33:32 +0530
- **collected_at:** 2026-12-03T14:19:16.965211+00:00
#### Description

```
When a new vulnerability comes out, most teams wait for the patch. The problem is that’s usually still weeks away, and exposure starts long before then.

Today, that waiting time matters more and more, because attackers are increasingly breaking in through vulnerabilities. Verizon's 2026 Data Breach Investigations Report found that exploiting a vulnerability is now the most common entry point
```

#### Article Text

```
When a new vulnerability comes out, most teams wait for the patch. The problem is that’s usually still weeks away, and exposure starts long before then.
Today, that waiting time matters more and more, because attackers are increasingly breaking in through vulnerabilities. Verizon's 2026 Data Breach Investigations Report found that exploiting a vulnerability is now the most common entry point into an organization and is utilized in 31% of breaches. And, alarmingly, the number of vulnerabilities attackers are actually using is also growing. Google’s Threat Intelligence Group counted 141 vulnerabilities exploited in the wild from January to August 2026, already more than the 127 used in all of 2025.
Meanwhile, patching is still slow, even for well-resourced teams. In finance and insurance, organizations take an average of 62 days to remediate high and critical vulnerabilities, according to EdgeScan. And Bain's 2026 Technology Report found that a typical attack which used to take four weeks now takes about 18 hours. That leaves the attacker a 62-day window. Even an accelerated seven-day SLA on critical findings means seven days of exposure.
Some vulnerabilities take even longer to patch, if they ever get patched at all. Anthropic reported that of 37,966 candidate vulnerabilities found by AI models, only 629 had been patched upstream.
A serious part of the delay is the patch window, and unfortunately, your security teams can rarely manage it. Generally, they can only control the time period before the patch is created. Our guide Before Remediation Lands is an excellent resource on how best to use that time.
Mitigation and Remediation are Two Different Jobs
Most security teams merge these two objectives into one job, but it’s important to keep them separate.
- Mitigation reduces your risk, which means the weakness is still present.
- Remediation removes the weakness from your environment.
Keeping these differences in mind is important for two reasons:
- First, a validated mitigation buys you time and lowers your risk until the permanent fix arrives, but it should never be confused with a closed finding. Remember that its sole function is to reduce risk.
- Second, mitigating your problem first doesn’t mean skipping the patch. Eventually, you’ll need to remove the weakness for good.
Most Mitigations are Never Tested
Yes, mitigation reduces your risk, but remember, minimizing a risk isn’t the same as getting rid of it. The weakness is still there. Changing a firewall rule in a config file doesn’t close the attack path.
Rules can fail for many reasons. Maybe the new rule sits under a broader allow rule written two years ago, or the signature covers one variant of the exploit and the attacker has used another.
Validation tells you which is happening in your environment. The test has two outcomes. Either the rule works, and you disrupt the attacker’s opportunity window effectively, or it doesn’t, and your security team finds out before an attacker does.
The aim here is to shorten the attacker's window of opportunity. Once the mitigation is validated, the attack path is covered, and the days until the patch lands are no longer nearly as risky because you know your measures are working.
A Penetration Test Does Not Close the Window
A pentest answers one question. Can this vulnerability be exploited in my environment? The answer is useful the first time you ask it. Then you learn the answer. But the attack path stays open.
A pentest produces a report, but it doesn’t change a rule on your firewall, a policy on your identity platform, or a setting on your endpoint agent. In short, a pentest finds the problem, but doesn't fix it. Knowing you’re exploitable doesn’t make you less exploitable. You still need to fix what’s broken for that to happen.
Think of a penetration test as a check-up. It tells you what’s wrong, which, in and of itself, is inherently valuable, but a hundred check-ups don't mean anything if you don’t fix the issues those tests are uncovering in between.
Your pentest won’t close the exposure. Only the patch will, and you can only patch when the vendor and your change window will allow it. But a validated mitigation will at least close the window in the days you control.
So again, until the patch is implemented, the goal is risk reduction. A mitigate-first approach is the only way to achieve this, because a validated rule is the one thing standing in the attacker’s path while you wait.
Remember to run a pentest after the mitigation. This is where it does its real job: independently checking from the attacker's perspective that your hardening efforts have worked. Your goal should be to harden your controls first, because a report on its own changes nothing.
A test that confirms your rule has held is definitely useful, but a pentest in an environment where you haven’t changed anything won't tell you anything you don’t already know.
The Decision System Behind a Mitigate-First Response
The mitigate-first approach we developed in our Before Remediation Lands: How CISOs Can Close the Window of Exposure paper has several steps:
- Start by describing the exposure: the affected assets and services, the attack path, what an attacker eventually gets, and the rules and policies already on that path. The description part is vital because if you can’t see the full picture, it's hard to operate. If those rules and policies already stop the attack, accept the exposure with evidence and keep re-validating.
- Then pick the mitigation. Is it a rule or policy that blocks that attack path? The right choice will depend on the asset.
- If a mitigation exists, test it, and make sure the rule works.
- Sometimes there is no mitigation. In cases like these, monitoring gives you a better chance of seeing the attack, and the patch priority moves up the queue.
- In the end, both routes end in the same place. Whether you validate the mitigation or have no mitigation at all. You’ll still need the patch.
| Figure 1. Mitigate-first decision logic | 
Each step here does a different job. Mitigation lowers the risk in the days you control, remediation removes the weakness later, and validation tells you whether the mitigation is working.
A rule nobody has tested proves nothing, and a penetration test run before hardening only repeats the same findings. One without the other doesn’t cover the whole picture.
The Picus Autonomous Exposure Validation Platform validates whether an exposure is actually exploitable in your environment, gives you prevention signatures and detection rules for the controls you already own, deploys low-risk fixes inside the guardrails you set, and re-validates to confirm the gap is closed. You reduce the exposure today, the permanent fix stays on track, and every decision remains defensible as the environment changes.
| Figure 2. Before Remediation Lands: How CISOs Can Close the Window of Exposure, a whitepaper by Picus Security | 
The mitigate-first approach we developed at Picus has far more depth and detail than we have the space to properly cover. Read the paper here to see how you can better minimize your risk.
There will be another patch cycle. To see whether your controls hold during the next one, book a free demo and let Picus validate your environment.
Note: This article was written by Mert Obek, Associate Security Research Engineer at Picus Security.
```


### 3. Critical vBulletin Flaw Gets Public Exploit for Unauthenticated Remote Code Execution

- **source:** The Hacker News (Security)
- **source_id:** https://thehackernews.com/2026/12/critical-vbulletin-flaw-gets-public.html
- **title:** Critical vBulletin Flaw Gets Public Exploit for Unauthenticated Remote Code Execution
- **url:** https://thehackernews.com/2026/12/critical-vbulletin-flaw-gets-public.html
- **score:** 500
- **topics:** []
- **published_at:** Thu, 03 Dec 2026 15:03:45 +0530
- **created_at:** Thu, 03 Dec 2026 15:03:45 +0530
- **collected_at:** 2026-12-03T14:19:16.856863+00:00
#### Description

```
A proof-of-concept exploit is now public for a critical flaw in vBulletin that allows anyone without an account to run operating system commands on a self-hosted forum server.

The flaw, tracked as CVE-2026-137330 and named vBulletin2Shell, was fixed in a November 19 update, and security researcher Duarte Santos published his full analysis on Tuesday. No confirmed attacks using the flaw have
```

#### Article Text

```
A proof-of-concept exploit is now public for a critical flaw in vBulletin that allows anyone without an account to run operating system commands on a self-hosted forum server.
The flaw, tracked as CVE-2026-137330 and named vBulletin2Shell, was fixed in a November 19 update, and security researcher Duarte Santos published his full analysis on Tuesday. No confirmed attacks using the flaw have been reported.
The fix shipped as Patch Level 1 updates for the three supported branches. Install the build that matches the branch you run.
| Affected | Fixed in | 
|---|---|
| Versions before 6.2.2 Patch Level 1 | 6.2.2 Patch Level 1 | 
| 6.2.3 before its Patch Level 1 | 6.2.3 Patch Level 1 | 
| 6.2.4 before its Patch Level 1 | 6.2.4 Patch Level 1 | 
vBulletin, the company that makes the software, told administrators on older releases to upgrade to 6.2.4 Patch Level 1. The records list every version before 6.2.2 Patch Level 1, along with the unpatched 6.2.3 and 6.2.4 branches, as affected, but do not state the oldest version actually tested. A higher version number on an unpatched branch is not proof of safety.
Administrators who cannot patch at once have no official workaround. The vendor's notice offers none, and the researcher suggests a temporary WAF rule to block the attack, which has not been independently tested. The hosted service, vBulletin Cloud, is patched automatically and needs no action.
The proof-of-concept has been public since Tuesday, when the researcher posted it. VulnCheck, the body that assigned the identifier, rates the flaw 9.8 of 10 under CVSS version 3.1 and 9.3 under the newer version 4.0, both critical. It published the record yesterday.
The U.S. National Vulnerability Database shows VulnCheck's scores rather than its own. The flaw is not in the Known Exploited Vulnerabilities catalog kept by the U.S. Cybersecurity and Infrastructure Security Agency (CISA) as of today, and The Hacker News found no confirmed attacks using it.
The flaw is a PHP object injection bug in the way vBulletin processes BBCode attachment settings, a weakness in which untrusted input reaches the code that rebuilds saved objects and can be turned into system commands.
According to the researcher, a single request from an unauthenticated visitor is sufficient, and the command runs as the web server user, who can read the forum's configuration file and access its database.
The researcher has not shown attacks against live sites, and the interactive demo on his site is simulated. His technical analysis and the VulnCheck advisory set out the flaw in full.
vBulletin's November 19 notice described the release as fixing problems in the search and private-messaging APIs that could expose user information, and did not mention code execution. The CVE records also tie the same security patch to this flaw.
This is not the first public exploit for an already patched vBulletin flaw. In July, researchers released one for a separate vBulletin flaw, and The Hacker News partially reproduced it. No attacks were reported at the time.
The same update fixed two flaws that expose private data without a login. CVE-2026-137328 could allow anyone to read private messages, including their contents, recipients, and attachment details. CVE-2026-137329 could allow anyone to read other users' saved searches and any private messages those searches matched, though it requires some user action.
Neither privacy flaw depends on the code-execution flaw, and no one has shown the three used together. Santos says he reported six more issues to the vendor and is holding four back until they are fixed.
```


### 4. Autonomous AI Hacker Targets Perplexity, Reportedly Breaches Two Other Companies

- **source:** The Hacker News (Security)
- **source_id:** https://thehackernews.com/2026/12/perplexity-uncovers-autonomous-ai.html
- **title:** Autonomous AI Hacker Targets Perplexity, Reportedly Breaches Two Other Companies
- **url:** https://thehackernews.com/2026/12/perplexity-uncovers-autonomous-ai.html
- **score:** 500
- **topics:** []
- **published_at:** Thu, 03 Dec 2026 14:26:46 +0530
- **created_at:** Thu, 03 Dec 2026 14:26:46 +0530
- **collected_at:** 2026-12-03T14:19:16.543182+00:00
#### Description

```
Artificial intelligence (AI) company Perplexity has disclosed that its infrastructure was the target of an unsuccessful attack conducted by an autonomous large language model (LLM)-driven agent in late October and early November 2026 with an aim to harvest cloud and AI-service credentials.

"In attempting to breach our systems, the malicious agent rotated through disposable accounts and proxies,
```

#### Article Text

```
Artificial intelligence (AI) company Perplexity has disclosed that its infrastructure was the target of an unsuccessful attack conducted by an autonomous large language model (LLM)-driven agent in late October and early November 2026 with an aim to harvest cloud and AI-service credentials.
"In attempting to breach our systems, the malicious agent rotated through disposable accounts and proxies, tested server-side URL fetching endpoints for SSRF, swept object storage and API paths, and attempted privilege escalation," Perplexity said.
The intrusion was ultimately unsuccessful, with the attacker failing to gain access to internal services, private customer data, or platform secrets despite two weeks of activity. The incident was first flagged by Perplexity Computer, its agent platform, on November 2, 2026.
The suspicious activity involved a "wave of brand-new accounts" that engaged in systematic sweeping of its APIs, sending about 48,000 requests in 13 minutes and over 200 requests per second at its peak.
It also switched to a fresh signup every time per-account rate limits kicked in. In all, the operator cycled through over 40 disposable accounts and roughly 290 residential and cloud proxies. The campaign was orchestrated such that no single account showed the full extent of the probing. The initial set of accounts was created some time between October 24 and 28, 2026.
According to its CEO Aravind Srinivas, these requests spanned 28,000 guessed API routes, tried 3,681 Amazon S3 lookups hunting for files like .env.production and .aws/credentials, and tested its link-fetching features for server-side request forgery (SSRF) flaws that could trick the server into fetching an internal address, such as the Amazon Web Services metadata endpoint (169.254.169[.]254) that hands out cloud credentials.
"When direct internal IPs were blocked, it tried hex and decimal IP encodings, redirect chains, and DNS rebinding (using a domain that resolves to a safe public IP during the initial check, then flips to an internal IP right when the actual request happens)," Srinivas said. "Because our outbound validator resolves and checks the IP at connection time, every attempt failed."
The attacker has also been observed searching object storage to guess common secrets and configuration files, and probing organization and administrative permission endpoints.
Further investigation has uncovered an exposed server ("185.87.121[.]140)") holding live campaign workspaces designed to obtain Amazon Bedrock access to frontier models and target two other companies, whose names were not disclosed. The workspaces held more than 10,000 files, including probing scripts, receiver logs, and extracted assets.
The entire operation was powered by CAIRN, an open-source agent harness and penetration testing tool, allowing the agent to run almost entirely on its own and work toward the objective of gaining AWS credentials or service tokens capable of invoking two latest-generation frontier models through Amazon Bedrock.
Notably, the agent conducted host and web asset discovery; scanned public repositories, Gists, commit history, and unreachable git objects; unpacked published npm and PyPI releases; and searched connectors, MCP interfaces, secret stores, and compute workloads for cloud credentials.
Some of the specific actions taken by the agent are listed below -
- When curl commands were blocked, the agent switched to Playwright/Chromium to fetch JavaScript bundles and OpenAPI schemas and used mitmproxy to inspect client runtime traffic.
- After some tasks were marked as a "dead end" (e.g., a GitHub code search that required authentication), the agent opened three parallel tasks within 25 minutes, one to find a token and two to mine alternative public sources, and looped back to the original search once it found a token.
"None of the campaigns reached that goal," Srinivas said. "Against Perplexity, the agent came away with nothing. At the other two companies, it did get deeper footholds via a live customer OAuth credential left in deleted git history at one, and an exposed management API on a demo environment at the other."
Against one of the companies, the attacker found a live customer OAuth credential in deleted git history, took administrative control of that customer's workspace, and ran code on managed compute.
"From there, it reached internal endpoints behind IP allowlists, captured a stored Git token, and obtained short-lived AWS workload credentials that lacked permissions to invoke Bedrock," Perplexity said.
In the campaign targeting the second company, the agent logged into an exposed management API on a demo environment and deployed a persistent command runner, ultimately leveraging the foothold to collect local password stores, Kubernetes secrets, and EC2 instance-role credentials. Attempts to invoke models through the company's Bedrock proxy were rejected.
The findings once again demonstrate how agentic attacks can be resilient, tireless, and adaptive in the face of failures in their single-minded pursuit of the end goals.
"One prompt can turn into hundreds of parallel tasks that route around failed checks on their own," Srinivas said. "Strong baseline security is still what decides day-one outcomes: connection-time URL validation, strict authorization, and cleaning up deleted git history or exposed demo environments."
```


### 5. NSA Urges Immediate Post-Quantum Migration After Undisclosed AI Cryptography Discoveries

- **source:** The Hacker News (Security)
- **source_id:** https://thehackernews.com/2026/12/nsa-urges-immediate-post-quantum.html
- **title:** NSA Urges Immediate Post-Quantum Migration After Undisclosed AI Cryptography Discoveries
- **url:** https://thehackernews.com/2026/12/nsa-urges-immediate-post-quantum.html
- **score:** 500
- **topics:** []
- **published_at:** Thu, 03 Dec 2026 12:33:36 +0530
- **created_at:** Thu, 03 Dec 2026 12:33:36 +0530
- **collected_at:** 2026-12-03T14:19:16.772072+00:00
#### Description

```
The U.S. National Security Agency yesterday told the owners, operators, and vendors of National Security Systems (NSS) to accelerate their transition to post-quantum cryptography immediately.

Frontier AI companies have privately disclosed discoveries that affect the security of some cryptographic systems in use today, the agency said, calling the development "a significant threat to
```

#### Article Text

```
The U.S. National Security Agency yesterday told the owners, operators, and vendors of National Security Systems (NSS) to accelerate their transition to post-quantum cryptography immediately.
Frontier AI companies have privately disclosed discoveries that affect the security of some cryptographic systems in use today, the agency said, calling the development "a significant threat to cryptographic systems protecting sensitive information."
In a separate statement the same day, the agency, the Office of the National Cyber Director and the Cybersecurity and Infrastructure Security Agency said the recent advances "do not present an immediate and widespread threat to that cryptography."
Late on Wednesday, eight companies, Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle, backed the government's guidance, urging organizations to adopt the algorithms in NIST's post-quantum cryptography standards and to "accelerate the migration as soon as possible."
The two statements do not say which algorithms are affected, which companies disclosed, or what was found. They say frontier AI models from U.S. companies have solved previously unsolved math problems, with implications for the cryptography that protects communications and digital infrastructure.
"Yes, we were briefed on something. Yes, it’s a big deal," Cloudflare co-founder and chief executive Matthew Prince wrote in a post on X, according to a Reuters report.
He added that details cannot be shared yet, and that it is urgent to move encrypted systems to standards he suggested might better be called post-AI than post-quantum.
Asked by one user on X today whether the company had cracked RSA-2048, Prince replied, "There are things worse than that."
The companies' joint industry statement does not say which of the eight were briefed or whether each made its own disclosures.
Anthropic, one of the signatories, on Monday released four papers describing a new quantum algorithm for certain module-lattice problems, a class of mathematics that underpins ML-KEM and ML-DSA, the NIST post-quantum standards for key establishment and digital signatures. Whether those papers are what the warning refers to is something the statements do not say.
The Cryptography Incident Review Group, a newly formed panel of independent cryptographers that received the results on November 16, concluded in its initial assessment that the practical impact on the two standards is currently small.
The attack needs a large-scale quantum computer and vastly more computation than earlier attacks that were already far out of reach, at a scale the group called "galactic."
The lab itself says the results have no practical effect on the systems in use today. What changes is the long run: scaled up in one particular way, the standards' security against quantum attack would grow more slowly than previously believed, and ML-KEM and ML-DSA do not scale that way.
AI models finding cryptographic weaknesses is not new. In July, an earlier model from the lab found an attack on HAWK, a candidate post-quantum signature scheme, and a faster attack on a reduced-round version of AES.
Cloudflare's cryptography team reached the same conclusion on Tuesday, writing in a technical analysis that the published research "does not impact the security of deployed cryptosystems." The company, which began its migration in 2019, said 73% of human traffic to its network was post-quantum encrypted as of the post.
The UK's National Cyber Security Centre said the same on Tuesday in an earlier statement: the work poses no threat to the deployed lattice-based standards, and the resources needed to make it practical are enormous. "Our advice to organizations remains unchanged," chief technology officer Ollie Whitehouse said.
The reason to speed up anyway is data that must stay secret for years. Adversaries are already collecting encrypted information to decrypt later, the NSA says. A switch made later cannot protect copies already taken.
In their joint statement, the three agencies committed to speeding up the cryptographic upgrade across government, working with AI developers, cloud providers, chip makers and critical infrastructure operators, building on a June executive order.
The review group's advice points in the same direction: delaying the transition prolongs reliance on algorithms that require far fewer quantum resources to break than the new attack would.
For national security systems, the immediate work is spelled out in the agency's press statement: make CNSA 2.0, its approved quantum-resistant algorithm suite, the priority now and a requirement in every new purchase; inventory where public-key encryption, digital signatures, and firmware validation are relied on, plan upgrades or replacement for equipment that cannot make the switch, design systems so algorithms can be changed again later, and track and report the systems that remain quantum-vulnerable.
Firmware signatures and hardware roots of trust are hard to update once fielded, it says, so quantum-resistant protection should be built in at purchase.
A linked technical advisory adds interim steps for systems that cannot move yet: upgrade TLS services to TLS 1.3 and turn on post-quantum settings where available, stand up certificate authorities and trust roots that can handle the new algorithms and reissue certificates that rely on deprecated ones, apply the vendor updates that unlock the new cryptography, and isolate what cannot be upgraded while watching live traffic for weak cryptography still in use. For systems that cannot yet run the new suite, it names a move to the older CNSA 1.0 algorithms as an interim option.
That immediate order covers the US government's National Security Systems category, not organizations generally. For everyone else, the schedule is the one already on the books, built on the NIST standards finalized in August 2024: ML-KEM for key establishment, and ML-DSA and SLH-DSA for digital signatures.
| Scope | Deadline | 
|---|---|
| US National Security Systems | New commercial systems must support quantum-resistant algorithms starting in 2027, and legacy systems that cannot are to be phased out by 2030, per the October acquisition milestones . | 
| US federal high-value and high-impact systems (NSS follow the separate track above) | Post-quantum key establishment by December 31, 2030, and digital signatures by December 31, 2031, under a June executive order . | 
| NIST standards, all users | Quantum-vulnerable algorithms deprecated and removed from NIST standards by 2035, with high-risk systems moving much earlier, per its transition road map . | 
| United Kingdom | Discovery and planning by 2028, highest-priority migration by 2031, and full migration by 2035, per the UK's migration timelines . | 
The UK reinforced that timetable yesterday in migration advice responding to the US advisory. Organizations with high-value data, critical systems or complex technical dependencies should focus on completing the highest-priority actions by January 1, 2031, adopt the recommended post-quantum TLS profiles and understand their cloud providers' migration plans, NCSC chief executive Richard Horne said, adding that migration should be measured for most users.
The Australian Signals Directorate issued its own Australian guidance yesterday: continue the transition, speed it up for high-risk use cases where possible, and build the ability to change algorithms quickly as standards evolve.
In Washington, two House Homeland Security Committee members have asked the panel's chairman this week to arrange a classified briefing from Anthropic and OpenAI on the recent advances, a committee spokesperson confirmed in a Nextgov report.
```


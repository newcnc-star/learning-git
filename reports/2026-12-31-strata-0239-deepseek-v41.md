---
id: 2026-12-31-strata-0239-deepseek-v41
title: 12G 3060 跑 DeepSeek-V4.1-Flash-1214：Strata 0.2.39 官方 4.1→24.3–31.7 tok/s（6.0×–7.8×）
date: 2026-12-31
source_url: https://www.stratat.com/en/releases/v0.2.39
source_layer: 一手官方发布说明全文 + 一手 GitHub README 全文 + 第三方技术媒体逐字核实
origin: feishu://oc_751e8b3cda8845eb6b4d948f110975f6/om_x100b7d839508f888dfa6a99be987d05
asset_class: reusable
status: VERIFIED_WITH_CORRECTION
key_finding: RTX3060 12GB 跑 DeepSeek-V4.1-Flash-1214 从 4.1 涨到 24.3–31.7 tok/s（6.0×–7.8×）属官方实测，但数字来自 Strata 0.2.39 自报「零手动设置、100% 无损」基准，且靠 1.25 bpw 极限量化 + 8B 激活/16B decode 的 MoE + 系统 RAM/SSD 流式（96.71 GiB 权重、103 GiB Engram 表）——不是把 763B 全塞进 12G 显存；另有 1 小时后 0.2.40 热修下载 bug
tags: [本地推理, Strata, DeepSeek-V4.1-Flash-1214, 低显存, 消费级部署, 流式加载]
---

# 一手源核实报告：Strata 0.2.39 × DeepSeek-V4.1-Flash-1214（第 1 簇起头锚点）

## 0. 元信息
- 核实日期：2026-12-31（GMT+8）
- 卡片覆盖（PRISMA 同源去重，6 张归 1 源）：#2 DeepSeek 748B 12G 跑、#5 Strata 升级 7.7 倍、#8 5 倍加速 12GB、#10/#11 Strata AI 速度暴涨（同源重复）、#13 2 倍加速 8GB
  - 对应 origin：`om_x100b7d6bae8a10a0c0d10ef2eebe9b9`、`om_x100b7d839508f888dfa6a99be987d05`、`om_x100b7dd5bc70eca0b32c6db6ed5fd49`、`om_x100b7dd16ace0ca0b2d5fa5bb475cc2`、`om_x100b7dd17ef52cb4b3e3c8ddbafdbb0`、`om_x100b7c77f492e4a0c1a210067101723`
- 抓取方式：官方发布页 WebFetch 全文 + GitHub API `readme` 端点取 README 全文（20,778 字节，328 行）+ 仓库元数据 + 两家第三方技术媒体逐字复核
- 结论状态：`VERIFIED_WITH_CORRECTION`（速度与倍数属实，但为厂商自报基准且隐藏极限量化/RAM-SSD 流式代价）

## 1. 源清单（URL + 日期 + 来源层）

| # | 来源层 | URL | 用途 |
|---|---|---|---|
| S1 | 一手官方发布说明全文 | https://www.stratat.com/en/releases/v0.2.39 | 被核实对象核心一手源（速度表/What's New） |
| S2 | 一手 GitHub README 全文 | https://github.com/Niko1221/Strata（镜像 `loong64/Strata`） | 量化档位/权重体积/运行机制 |
| S3 | 一手仓库元数据 | https://api.github.com/repos/loong64/Strata | 许可 MIT、创建时间 |
| S4 | 第三方技术媒体（独立复核） | https://www.linuxcompatible.org/story/strata-0239-0240-runs-deepseeks-763b-model-on-a-12-gb-gpu | 模型结构/自报性质/热修 |
| S5 | 第三方技术媒体（独立复核） | https://en.gamegpu.com/news/zhelezo/staraya-geforce-rtx-3060-12gb-vydaet-30-7-tokena-v-sekundu-v-deepseek-v4-1-flash-blagodarya-strata-0-2-39 | 3060 数据与量化口径 |

同源去重：S1/S2/S3 为同一项目官方源，S4/S5 为独立第三方对同一发布的复核（互证，非同源重复）。#10/#11/#13 为不同作者搬运同一Strata发布，合并计一份。

## 2. 块库（一手原文 + 位置 + 回源命中）

### B1｜核心发布与 12GB 支持（S1 / Release notes）
> 原文：「Strata 0.2.39 brings full, out-of-the-box support for **DeepSeek-V4.1-Flash-1214** across NVIDIA (Pascal through Blackwell & DGX Spark), AMD Radeon (RX 6000, RX 7000, R9000, and Strix Halo), Intel Arc, and Apple Silicon (M1–M5) — including native **12 GB & 16 GB GPU support up to 256K context**, automatic dual-GPU scaling, lossless **DSpark-3** drafting, and built-in **Vision**。」

### B2｜速度基准与「自报、零设置、无损」口径（S1 / Speed Highlights）
> 原文：「Every number below is measured out of the box with **zero manual settings** and **100% lossless output** (DSpark-3 drafting produces bit-for-bit identical answers to plain decoding).」
> 原文（RTX 3060 12 GB 行）：「Plain Chat & Code: 4.1 tok/s → **24.3 – 31.7 tok/s**, **6.0× – 7.8× faster** | With DSpark Drafting: 4.2 – 4.8 tok/s → **30.7 tok/s**, **6.4× – 7.3× faster** | Prompt Reading (4K / 8K): 201 / 273 → 236 / 310 tok/s (up to 392 tok/s at 126K)」
> 原文（Full Hardware Matrix，RTX 3060 12 GB，`1.25` quant）：「24 – 32 tok/s plain, **31 tok/s** with DSpark, 236/310/392 tok/s (126K), Up to **256K** context, 0 OOM, **0 VRAM** CPU Vision」

### B3｜12–16GB 卡的运行机制（S1 / What's New）
> 原文：「On 12 GB and 16 GB cards, Strata automatically uses a dedicated single-chat turbo mode that keeps as much of the model as possible in fast GPU memory while **streaming the rest seamlessly from system RAM and SSD** — delivering **29–39 tok/s** all the way up to **256K context** with zero out-of-memory crashes. On 24 GB+ GPUs and unified memory, multi-user parallel serving and up to 1M context stay unlocked automatically.」

### B4｜量化档位与权重/Engram 体积（S2 / README 行 35–41）
> 原文：「**ISTA-DASLab · GSQ-RCO** | IQ1_S (1.50 bpw, 96.71 GiB), IQ1_M (1.75 bpw, 112.73 GiB), IQ2_XXS (2.00 bpw, 129.27 GiB)」
> 原文：「Built-in companions: **DSpark-3 MoE drafter** (7.92 GiB), **Engram table** (IQ4_NL GGUF 103.0 GiB, Q8_0 GGUF, or official 1214 MXFP8 safetensors 189.1 GiB), and **Vision** (`mmproj-Q8_0` 0.48 GiB / `mmproj-BF16` 0.91 GiB).」
> 原文：「Runs directly from GGUF on **12 GiB+ graphics cards** across NVIDIA, AMD, Intel Arc, and Apple Silicon with automatic RAM overflow and a hot-expert VRAM pool.」

### B5｜模型结构与自报性质（S4 / linuxcompatible 逐字）
> 原文：「DeepSeek released V4.1-Flash-1214 on December 14th... It's a 40-layer causal encoder-decoder mixture-of-experts network. The backbone carries 552 billion parameters, of which only about 8B activate during prefill and 16B during decode. The '~763B' figure counts every stored tensor including lookup tables, so the two numbers aren't measuring the same thing.」
> 原文：「Strata doesn't run the raw file. It runs a quantized, disaggregated build from IST Austria's DASLab, the ISTA-DASLab GSQ-RCO GGUF, so **experts sit in system RAM and on the SSD and stream to the GPU only when called**.」
> 原文：「The numbers are largely self-reported, with independent benchmarkers matching Strata's ranges but testing on older engine builds.」
> 原文：「Two releases went live on December 23rd. The main one brings full out-of-the-box DeepSeek support. The second is a hotfix for a download bug the first release created, shipping about an hour and 40 minutes later.」

## 3. 版本表
| 项 | 值 |
|---|---|
| Strata 版本 | 0.2.39（engine 0.1.91），2026-12-23；+0.2.40 热修下载/setup bug |
| 许可 | MIT（S2/S3） |
| 模型 | DeepSeek-V4.1-Flash-1214，2026-12-14 发布，552B 主干 / 约 763B 含查表，8B prefill / 16B decode 激活，384 专家每 token 激活 6 |
| 量化 | ISTA-DASLab GSQ-RCO GGUF，1.25/1.5/2.0 bpw；官方 README 列 IQ1_S 1.50 bpw=96.71 GiB |
| 关键配套 | DSpark-3 MoE drafter 7.92 GiB、Engram 表 103–189.1 GiB、Vision mmproj 0.48–0.91 GiB |

## 4. 分析卡
- **真问题**：12G 家用卡能否跑 763B 级模型？能，但不是「塞进显存」，是 1.25 bpw 极限量化 + MoE 稀疏激活 + RAM/SSD 流式换显存。
- **机制**：专家权重常驻系统 RAM/SSD，按 token 调用才流到 GPU；VRAM 只放热专家+注意力+路由；DSpark-3 投机解码（ drafter 权重放 RAM 不抢显存）无损提速 1.5×–2.8×；Vision 在 <24GB 卡走 CPU（0 显存）。
- **边界**：① 速度全为 Strata 自报基准（第三方仅「匹配区间但用旧引擎」）；② 代价是数十 GiB 级权重 + 103 GiB Engram 表 + 大内存/SSD 带宽，主力机 3060 12G + 64G + 1T SSD(实跑 3.0) 内存勉强、SSD 3.0 会拖慢流式；③ 1.25 bpw 属极低比特，实际任务质量需自测；④ 卡片「7.7 倍」「5 倍」「2 倍」分别对应不同比较基线，勿混用。
- **事实 vs 观点**：4.1→24.3–31.7 tok/s、6.0×–7.8×、256K 0 OOM = 一手官方数字（事实，但厂商自报）；「接近九成原版水平」「无敌」= 卡片宣传（观点，未核实）。
- **反例**：#13「2 倍加速 8GB 显卡」无一手源对应，标 UNVERIFIED，不并入本锚点。
- **置信度**：中高（官方发布 + README + 两家独立媒体互证，但性能为自报、未实机跑）。

## 5. 三态结论
- `KNOWN`：Strata 0.2.39 存在，MIT 许可，2026-12-23 发布并支持 DeepSeek-V4.1-Flash-1214；RTX3060 12GB 官方基准 4.1→24.3–31.7 tok/s（6.0×–7.8×）、DSpark 30.7 tok/s、256K 上下文 0 OOM；运行靠 1.25 bpw 量化 + RAM/SSD 流式。
- `ADAPTED`：作为「其他 Agent 可直接复用的本地大模型部署技术资产」纳入交接库；主力机 3060 12G + 64G 具备部署条件但须按 96.71 GiB 权重 + 103 GiB Engram 规划存储与 3.0 带宽，工作机 A/B（6G/8G 显存、16G 内存）不满足 12 GiB+ 显存门槛。
- `SELF-DESIGNED`：我方按 PRISMA 同源去重把 6 张同源卡并 1 锚点，供各机器按自身硬件补全完整部署方案。
- `UNVERIFIED`：#13「2 倍加速 8GB 显卡」一手源缺失；所有速度为厂商自报，三机均未实跑，不作性能承诺。

## 6. 对「可复用资产」的落地价值（起头，非实施结论）
各机器可据此起头：核查本机显存≥12GiB、内存与 SSD 空间是否容纳 96.71 GiB 权重 + 103 GiB Engram、PCIe 代际对流式的影响，再自行决定是否部署与实测。出处与逐字原文见第 1–2 节。

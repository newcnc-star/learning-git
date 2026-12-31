---
id: 2026-12-31-muse-glimmer-1-5
title: Meta Muse Glimmer 1.5 30B：Apache-2.0 本地智能体模型，4-bit 约 16–19GB，24GB 显存起步
date: 2026-12-31
source_url: https://github.com/meta-models/muse-inference
source_layer: 一手 Meta 官方研究博客 + 一手 GitHub README 全文 + 第三方独立评测逐字核实
origin: feishu://oc_751e8b3cda8845eb6b4d948f110975f6/om_x100b7c725e313ca8c2c9f9e59505a53
asset_class: reusable
status: VERIFIED_WITH_CORRECTION
key_finding: 30B 稠密多模态、Apache-2.0、1M 上下文、4-bit 约 16–19GB 属实；但卡片「8G–32G 显卡榨干显存提速」与官方 4-bit 全量入显存需 24GB 显存（RTX4090 / 7900XTX / Arc Pro B60、32GB Mac）冲突——8G/12G/16G 卡（含主力机 3060 12G）需靠 Strata 等引擎 RAM/SSD 流式另跑，非 muse-inference 原生支持；且「榜单 71 分」未定位到一手榜单
tags: [本地推理, Muse-Glimmer-1.5, Meta, Apache-2.0, 智能体模型, 4-bit]
---

# 一手源核实报告：Meta Muse Glimmer 1.5（第 1 簇起头锚点）

## 0. 元信息
- 核实日期：2026-12-31（GMT+8）
- 卡片覆盖：#15「Muse Glimmer 1.5 榨干 8G–32G 显卡显存提速攻略」（`om_x100b7c725e313ca8c2c9f9e59505a53`）；#14「5 个大模型对比」仅提及型号无一手数据，归入排除
- 抓取方式：Meta 官方研究博客 WebFetch + GitHub API `/readme` 取 `meta-models/muse-inference` 全文（6,935 字节 / 222 行，快照 `benchmarks/muse_inference_readme.md`）+ 元数据 + 第三方独立评测
- 结论状态：`VERIFIED_WITH_CORRECTION`（模型本身属实，显存门槛与「71 分」被卡片错述/未证）

## 1. 源清单（URL + 日期 + 来源层）
| # | 来源层 | URL | 用途 |
|---|---|---|---|
| S1 | 一手 Meta 官方研究博客 | https://research.meta.ai/blog/muse-glimmer-1-5 | 模型发布与硬件支持矩阵 |
| S2 | 一手 GitHub README 全文 | https://github.com/meta-models/muse-inference | 本地推理引擎安装/前置条件 |
| S3 | 一手仓库元数据 | https://api.github.com/repos/meta-models/muse-inference | Apache-2.0、795 星 |
| S4 | 一手权重仓库 | https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-ExecuTorch | 权重与量化版 |
| S5 | 第三方独立评测 | http://usemuse.lol/muse-glimmer-1-5 | Artificial Analysis 分数/Knowledge 边界 |
| S6 | 第三方中文规格 | https://ai-search.io/zh/tool/muse-glimmer-1-5 | 规格交叉核验 |

同源去重：S1/S2/S3/S4 均 Meta 官方不同载体；S5/S6 独立第三方互证。

## 2. 块库（一手原文 + 位置 + 回源命中）

### B1｜官方定位与许可（S1 / Get Started）
> 原文：「We're releasing Muse Glimmer 1.5 under **Apache 2.0**.」「muse-inference starts a local HTTP server on your computer so you can point your existing AI applications at it. It supports features such as tool calling and multi-sessions.」

### B2｜4-bit 硬件支持矩阵硬门槛（S1 / Support for 4-bit Quantized Deployment）
> 原文：「Single GPU (or a single 8-GPU node), with **4-bit weights fully in GPU memory** (excluding engram lookup tables) and no other CPU or SSD offloading. Allow extra memory for context.」
> 原文（矩阵）：「24 GB: RTX 4090, RX 7900 XTX, Arc Pro B60；32 GB: Mac M4/M5, RTX 5090, Radeon AI PRO R9700, Arc Pro B70；80 GB: H100」

### B3｜引擎前置条件（S2 / README 行 3–5 / 19）
> 原文：「Run Meta's Muse models, including Muse Glimmer 1.5 30B, on your own machine. Local inference needs no API key.」
> 原文：「You need **macOS 26.2 or newer on Apple silicon, or Linux with an NVIDIA GPU or an AMD GPU supported by ROCm 10.0. Python 3.11+**.」
> 原文：「Use x86-64 Linux or DGX Spark (aarch64 Linux), with glibc 2.34 or newer and an **NVIDIA driver that supports CUDA 13.2**.」

### B4｜规格（S6 / 关键功能）
> 原文：「约 296 亿参数的稠密多模态语言模型(宣传为 30B,包含约 18 亿参数的感知编码器)... 上下文超过 100 万 token... Apache 2.0 开放权重:BF16 全精度及约 16-17GB 的 INT4、NVFP4 量化版本... 量化版本可在单张 24GB 显存消费级 GPU 上运行」

### B5｜第三方独立评测与边界（S5 / The honest read）
> 原文：「Artificial Analysis puts Glimmer 1.5 at **31 on Intelligence Index v5.1** — the best open-weights result under 40B, up from 6 for 1.0. Meta's own benchmark table... is vendor-reported.」
> 原文：「Independent score... flags factual recall as weak — the model declines to answer far more often than 1.0 did, and its knowledge cutoff is February 28, 2026. Glimmer 1.5 is an agent-and-coding engine, not an encyclopedia」

## 3. 版本表
| 项 | 值 |
|---|---|
| 模型 | Meta Muse Glimmer 1.5，2026-12-18 发布，约 29.6B 稠密多模态，1,048,576 token 上下文 |
| 许可 | Apache-2.0（含使用政策） |
| 权重 | BF16 约 60GB；INT4 / NVFP4 约 16–17GB；另有社区 19.3GB 单文件 NVFP4 包（Blackwell sm_120） |
| 引擎 | meta-models/muse-inference，Apache-2.0，795 星，2026-12-08 创建 |

## 4. 分析卡
- **真问题**：30B 级智能体/编程模型能否单卡本地跑？Meta 用 Apache-2.0 + 4-bit 量化 + 自研引擎给出答案，门槛是 24GB 显存。
- **机制**：4-bit 权重全入显存（不含 engram 查表）、DFlash-2 投机解码草稿头、4-bit KV cache 量化（32GB 内存装 1M token）。
- **边界**：① muse-inference 官方 4-bit 最低 24GB 显存、不允许 CPU/SSD offload，与卡片「8G–32G 显卡」不符；8G/12G/16G 卡需靠 Strata 等第三方引擎流式（见 Strata 0.2.39 报告）；② 须 macOS 26.2+ 或 Linux CUDA 13.2 / ROCm 10.0、Python 3.11+；③ 事实 recall 弱、知识截止 2026-02-28，非百科；④「榜单 71 分」无一手榜单对应，独立评测为 Artificial Analysis 31 分。
- **事实 vs 观点**：30B/Apache-2.0/1M/16–19GB 4-bit/24GB 门槛 = 一手事实；「榨干 8G–32G」「71 分」= 卡片错述/未证。
- **反例**：主力机 3060 12G 不满足 muse-inference 原生 24GB 门槛。
- **置信度**：高（一手官方博客 + 引擎 README + 第三方独立评测）。

## 5. 三态结论
- `KNOWN`：Meta 2026-12-18 发布 Muse Glimmer 1.5 30B，Apache-2.0，1M 上下文，4-bit 16–19GB，官方 muse-inference 引擎要求 24GB 显存起、CUDA 13.2/ROCm 10.0/macOS 26.2+。
- `ADAPTED`：作为可复用的本地智能体模型部署技术资产纳入交接库；主力机 3060 12G + 64G 不满足 muse-inference 原生门槛，但若走 Strata RAM/SSD 流式可另评估（各机器自行补方案）；工作机 A/B 不满足。
- `SELF-DESIGNED`：按 PRISMA 同源去重归并卡片与一手源，供各机器按自身显存/是否接受流式补全方案。
- `UNVERIFIED`：卡片「本地模型榜单 71 分」无一手榜单；#14 五模型对比无一手数据；三机均未实跑。

## 6. 对「可复用资产」的落地价值（起头，非实施）
各机器起头：核对自己显存是否≥24GB（muse-inference 原生）或是否走 Strata 流式、CUDA/ROCm 版本、是否接受事实 recall 弱的边界。逐字原文见第 1–2 节。

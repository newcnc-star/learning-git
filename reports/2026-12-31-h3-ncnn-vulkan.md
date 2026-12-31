---
id: 2026-12-31-h3-ncnn-vulkan
title: 离谱！4GB 内存 + 6GB 显存本机跑非量化 MiniMax H3（nihui/h3-ncnn-vulkan）
date: 2026-12-31
source_url: https://github.com/nihui/h3-ncnn-vulkan
source_layer: 一手项目 README 全文 + GitHub API 元数据 + 官方模型发布页逐字核实
origin: feishu://oc_751e8b3cda8845eb6b4d948f110975f6/om_x100b7c510d22a0a4b2bb9229ef1948b
asset_class: reusable
status: VERIFIED_WITH_CORRECTION
key_finding: 「4GB 内存 + 6GB 显存跑非量化 BF16 MiniMax H3」在最低档位属实；README 官方基准正是在 RTX3060 + 14GiB 内存预算下实测，主力机 3060 12G + 64G 可覆盖除 1920×1088/243帧(17408 MiB)外全部档位、含官方基准配置，故对主力机具备部署条件（非「本机跑不了」）。真正共同硬门槛是 128GB(T2VA)/206GB(全套) 权重 + 几十 GiB 固态分页目录，以及默认 50 步的速度代价；权重为 MiniMax H3 Community License 而非 Apache-2.0
tags: [本地推理, ncnn, Vulkan, MiniMax-H3, 音视频同生成, 部署技术帖]
---

# 一手源核实报告：nihui/h3-ncnn-vulkan（MiniMax-H3 本地推理）

## 0. 元信息
- 核实日期：2026-12-31（GMT+8）
- 任务入口（飞书轻量引用）：2026-12-31 21:10 飞书群「山东瑞吉建筑装饰设计有限公司」(`oc_751e8b3cda8845eb6b4d948f110975f6`) 转发的 Hong~分享微头条卡片，message_id `om_x100b7c510d22a0a4b2bb9229ef1948b`
- 卡片主张：「只要 4GB 内存、6GB 显存，本机就能跑起非量化版 MiniMax H3，画面连同立体声音频一起输出；国内开源大佬 nihui 把 MiniMax H3 的 ncnn Vulkan 推理版本公开；不搞量化、不做蒸馏，纯粹靠本机运算；英伟达显卡并非唯一选择，AMD、Intel 这类支持 Vulkan 的显卡同样」
- 抓取方式：GitHub API 取 README 全文（28,656 字节，master 分支）+ 仓库元数据 + MiniMax 官方开源发布页逐字核实；raw.githubusercontent.com 偶发超时（exit 28），改走 API `contents`/`readme` 端点成功
- 快照哈希：未做本地哈希存档（不编造）；所有 URL 为可复算一手源，见第 1 节
- 结论状态：`VERIFIED_WITH_CORRECTION`（项目与核心能力属实，关键门槛与许可被卡片省略）

## 1. 源清单（URL + 日期 + 来源层）

| # | 来源层 | URL | 核实日期 | 用途 |
|---|---|---|---|---|
| S1 | 一手项目 README 全文 | https://github.com/nihui/h3-ncnn-vulkan | 2026-12-31 | 被核实对象核心一手源 |
| S2 | 一手仓库元数据 API | https://api.github.com/repos/nihui/h3-ncnn-vulkan | 2026-12-31 | 许可/星标/创建与推送时间 |
| S3 | 一手官方模型发布页 | https://www.minimax.cn/news/minimax-h3-open-source | 2026-12-31 | H3 原生规格与开源范围 |
| S4 | 一手官方英文发布页 | https://minimax.io/news/minimax-h3-open-source | 2026-12-31 | 规格复核（4–15s / 24fps / 32kHz 立体声） |
| S5 | 一手模型权重仓库 | https://huggingface.co/MiniMaxAI/MiniMax-H3 | 2026-12-31 | H3 Community License 指向 |

同源去重：S3/S4 为同一官方发布的中英两版（互证，非独立第三方）；S1 与 S2 为同一仓库的 README 与元数据；无同源重复计数。搜索命中的自媒体/公众号/头条文仅作线索，不作事实依据。

## 2. 块库（一手原文要点 + 位置 + 回源命中）

### B1｜项目定位与许可（S1 / S2）
- 原文（S1 标题与首段）：「ncnn implementation of MiniMax-H3 for video and stereo audio generation from text, keyframes or multimodal references. h3-ncnn-vulkan uses ncnn project as the universal neural network inference framework.」
- 元数据（S2）：`Apache-2.0`、`created_at 2026-11-19`、`pushed_at 2026-12-30`、`stargazers_count 3169`、`forks_count 351`、`open_issues_count 45`、topics 含 `amd / apple / intel / nvidia / vulkan / windows / linux / macos`
- 许可原文（S1 License）：「Source code is licensed under Apache-2.0. The checkpoint and converted weights are subject to the terms for access, use and redistribution in the MiniMax H3 Community License.」
- 回源命中：S1「License」；S2 `license.spdx_id` / `stargazers_count`

### B2｜核心特性（S1 Features）
- 原文逐条：「**BF16** text encoder and DiT, FP32 vision and VAEs」「**Vulkan** GPU acceleration」「**Portable** standalone executable」「**No** CUDA, PyTorch, Python or FFmpeg dependency for inference」「Automatic weight streaming and tiled video VAE inference」「Text, first and last frames, or multimodal references」「**Dynamic** resolution and frame count」「**Stereo audio** generation」「Intermediate keyframes for longer videos」「**LoRA** adapters, portable modulation banks and optional rough modes」「Lossy **WebM** and lossless **Matroska** output」
- 回源命中：S1「Features」双列表

### B3｜内存预算表与硬前提（S1 requirements）
- 原文（RAM/VRAM 预算表，磁盘权重流式加载，24fps / 默认 50 步 / rough mode 0 / WebM）：
  - `640 × 352, 56 帧, 2.33 s → RAM 1408 MiB, VRAM 1280 MiB`（最低档）
  - `640 × 352, 124 帧, 5.17 s → RAM 1408 MiB, VRAM 1792 MiB`
  - `832 × 480, 124 帧, 5.17 s → RAM 1408 MiB, VRAM 2944 MiB`
  - `1920 × 1088, 243 帧, 10.13 s → RAM 3200 MiB, VRAM 17408 MiB`
- 原文硬前提：「Additional disk space for streamed weights. Set `H3_WEIGHT_TMPDIR` to a disk-backed directory with tens of GiB free when paging.」「The OS and Vulkan driver need additional capacity. With the bundled ncnn revision, mapped weight pages can stay resident during disk paging, so process RAM can exceed the planning budget.」
- 原文驱动预留：「At runtime, H3 leaves 5% of currently available VRAM for the driver, up to 500 MiB.」
- 回源命中：S1「requirements」表与表后三段说明

### B4｜权重体积（S1 prepare model files）
- 原文：「The default 50-point schedule uses the prepared BF16 modulation bank. This set takes about 128 GB.」
- 原文：「For FL2VA with one or two image keyframes … adds about 2.9 GB」「For the Ref2VA example … adds about 70 GB」「The complete model folder takes about 206 GB.」
- 原文下载命令：`hf download nihui-szyl/h3-ncnn --local-dir models --include ...`（另有 ModelScope 镜像 `nihuisyzl/h3-ncnn`）
- 回源命中：S1「prepare model files」及 `<details>` 展开块

### B5｜速度实测（S1 基准表，20261222 版，14 GiB RAM budget，禁用 swap，50 点调度）
- 原文（minimax-h3 text-to-video 832×480, 124 frames）：`h3-ncnn-vulkan` 每步耗时 RX9060XT `16.52 s/it`、RTX3060 `40.40 s/it`（对照 ComfyUI 23.02 / 41.32、stable-diffusion.cpp 19.12 / 41.49）
- 原文（FL2VA 832×480, 56 frames）：`h3-ncnn-vulkan rough-mode 0` RX9060XT `8.62 s/it`、RTX3060 `21.68 s/it`
- 原文调度语义：「`-l` counts scheduler points including the final zero. The default 50 points run 49 DiT forwards, and 17 points run 16.」
- 加速路径（S1 LoRA / rough mode / modulation cache）：pi-H3 2-step / 4-step VAE adapters、Pika H3 Flex Turbo、Larry H3 Turbo、`--rough-mode 0|1|2|3`
- 回源命中：S1 两张基准表、「Full Usages」`-l` 说明、「LoRA」表

### B6｜官方 H3 原生规格（S3 / S4）
- 原文（S4）：「up to 2K and durations of up to 15 seconds」「Output frame rate 24 FPS」「Output audio 32 kHz stereo」；`H3-Base-Ref2VA`「Images: ≤ 9 images; Videos: ≤ 3 clips; Audio: ≤ 3 clips; Mixed inputs: Maximum number of files across all input types is 12」
- 关键边界（S4）：「**H3-Context-IR** … is not included in this open-source release. We provide an API that enables users to reproduce the behavior of the official workflow.」
- 回源命中：S3/S4「Model Variants and Input Specifications」「Model Architecture」

## 3. 版本表

| 项 | 值 | 来源 |
|---|---|---|
| 项目创建 | 2026-11-19 | S2 `created_at` |
| 最近推送 | 2026-12-30 | S2 `pushed_at` |
| 基准表版本 | 20261222 | S1 两张基准表 |
| 默认权重调度 | 50 点（49 次 DiT forward），BF16 modulation bank | S1「prepare model files」「Full Usages」 |
| 源码许可 | Apache-2.0 | S1「License」/ S2 |
| 权重许可 | MiniMax H3 Community License（非 Apache） | S1「License」/ S5 |
| 星标 / Fork | 3169 / 351（2026-12-31 实查） | S2 |

## 4. 分析卡

- **真问题**：能否真的把「音画同出的全精度视频大模型」从 4090/A100 下放到消费级 hardware？代价是什么？
- **机制**：不是算力魔法，是「硬盘空间 + 时间」换「显存」——自动权重流式加载（`H3_WEIGHT_TMPDIR` 分页）+ 分块视频 VAE + Vulkan 跨厂商后端 + BF16/FP32 混合精度；ncnn 单可执行文件免 CUDA/PyTorch/Python/FFmpeg。
- **边界**：
  1. 权重 128GB（T2VA）/ 206GB（全套）+ 几十 GiB 固态分页缓存；机械盘会卡死。
  2. 速度：默认 50 点在 RTX3060 832×480/124 帧約 40.4 s/步 × 49 ≈ 33 分钟；需 pi-H3 2/4 步或 rough mode 才能分钟级出片。
  3. 内存：README 明确 mapped weight pages 常驻，进程 RAM 可超规划预算，16GB 内存更稳；「4G RAM」仅是最低档预算表数字，非宽裕运行线。
  4. 许可：源码 Apache-2.0，但权重是 MiniMax H3 Community License，商用/再分发须读原许可，不能当 Apache 直接用。
  5. H3-Context-IR 未开源，官方 2K 与完整多模态编排仍依赖 API。
  6. **工作机矩阵适配（引用团队硬件档案；硬件事实见用户级「团队硬件档案」，本项目只做适配结论，不改写硬件档）**：README 官方基准即 RTX3060 + 14 GiB 内存预算实测，主力机（3060 12G + 64G）可吃下除 `1920×1088/243帧`（17408 MiB）外的全部档位，且正好覆盖官方基准配置（请求 11776 MiB / 规划 11328 MiB）——**主力机具备本地部署条件**，报告里「本机跑不了」仅指当前 4GB/无 GPU 的轻量编排机，不代表团队算力上限。工作机 A（华硕 3060 6G = 6144 MiB）可跑 VRAM ≤ 6144 MiB 档（最大 `1024×1024/124帧` 5120 MiB、`1920×1088/56帧` 4736 MiB）；工作机 B（雷神 4060 8G = 8192 MiB）可跑 VRAM ≤ 8192 MiB 档（最大 `1280×736/489 joined` 6784 MiB），`1280×736/243帧` 8320 MiB 与 `1920×1088/124帧` 9344 MiB 略超。三机内存均足（规划预算最大 3200 MiB，README 实测「16GB 内存更稳」，主力机 64G 宽裕、A/B 各 16G 达底线）。**硬盘适配**（T2VA 128GB / 全套 206GB 权重 + 几十 GiB `H3_WEIGHT_TMPDIR` 固态分页目录，须 SSD）：
     - 主力机：1T SSD（PCIe 4.0 规格但实际跑 3.0）128GB 与 206GB 全套 + 分页均放得下，是主力机首选盘；另 256G SSD 放不下 128GB+分页；1T 机械盘不宜作流式分页盘（机械盘拖垮流式加载）。实际跑 3.0 拉长出片时间。
     - 工作机 B（1T SSD / PCIe 4.0）：权重+分页全放得下且 4.0 流式最快，两台工作机里最合适。
     - 工作机 A（512G SSD / PCIe 3.0）：放得下 T2VA 128GB + 分页、放不下 206GB 全套，3.0 更慢。
     - 带宽只影响「能跑/慢」，不构成「跑不了」。
- **事实 vs 观点**：卡片「不量化、不蒸馏、4GB+6GB 能跑、非 N 卡、音画同出」= 一手 README 可证事实；「这道难关总算被踏平了」「离谱」= 自媒体情绪观点，且隐去硬盘/速度/许可成本，属选择性表述。
- **反例**：今日头条实测文（二手，仅作反例线索）称「16G 卡吃到 14.9G」——高分辨率档位显存需求（1920×1088/243 帧 17,408 MiB）确实远超 6GB，证明「6GB 显存」只在最低分辨率/帧数档成立，非全档通用。
- **置信度**：高（项目与 README 逐字一手核实，元数据实时可复算）；卡片「4G RAM & 6G VRAM」的具体表述在 README 正文未逐字出现，仅预算表最低档可支撑，故标 `VERIFIED_WITH_CORRECTION`。

## 5. 三态结论

- `KNOWN`：项目 `github.com/nihui/h3-ncnn-vulkan` 真实存在（Apache-2.0，3169 stars，2026-11-19 创建）；BF16 文本编码器与 DiT、FP32 vision/VAE、不量化不蒸馏、Vulkan 跨 N/A/I 卡、免 CUDA/PyTorch/Python/FFmpeg、文生视频+立体声、首尾帧、多模态参考、LoRA、WebM/MKV 输出——均一手 README 逐字证实。
- `ADAPTED`：按我方 reusable 判据判定为「其他 Agent 可直接复用的本地大模型部署技术资产」，纳入交接库；引用团队硬件档案（独立层），主力机 3060 12G + 64G + 1T SSD 具备本地部署条件，两台工作机按 VRAM/硬盘分档可用，当前 4GB 编排机仅作方案评估节点。
- `SELF-DESIGNED`：无（未改动项目、未做实机推理，未声称实测结果）。
- `UNVERIFIED`：卡片中「4G RAM & 6G VRAM works」为 nihui 社媒短句（二手转述），README 正文未逐字出现，仅最低档预算表（1408/1280 MiB）可支撑；三机均未实跑，不作性能承诺（硬件配置已由老大确认，见用户级「团队硬件档案」）。

## 6. 对「可复用资产」的落地价值（给其他 Agent）
- 可直接复用的工程点：ncnn + Vulkan 磁盘权重流式加载 + 分块 VAE 把全精度大模型显存门槛压到消费级的实现范式；`--estimate-memory` 预算探测写法；BF16 modulation bank 预计算与跨机缓存。
- 复用的硬前提清单：≥128GB 模型权重存储 + 几十 GiB 固态分页目录 + 16GB 内存更稳 + 接受默认 50 步慢速或挂 pi-H3 加速 + 商用前核 MiniMax H3 Community License。

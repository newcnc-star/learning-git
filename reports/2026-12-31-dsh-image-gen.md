---
id: 2026-12-31-dsh-image-gen
title: dsh-image-gen 从画图扩到视频，DeepSeek Harness 视觉创作插件
date: 2026-12-31
source_url: https://github.com/shanliuling/dsh-image-gen
source_layer: 一手 README 全文逐字读透 + GitHub API 元数据与 releases 核验
origin: feishu://oc_751e8b3cda8845eb6b4d948f110975f6/om_x100b7dfdf6ed4ca0ddbbde8eb5217d8
asset_class: reusable
status: VERIFIED_WITH_CORRECTION
key_finding: shanliuling/dsh-image-gen 21851→2256 星(实测2256,卡片2193属实时浮动)、Apache-2.0、订阅免 Key 生图、内置 ComfyUI、AI 编排镜头导出 MP4、月下载 11 万属卡片自述；但「0.14.1 首尾帧」版本已过时(releases 至 v0.16.1，0.14.1 不在最近列表)，且卡片隐去三条硬边界——① 免 Key 是登录已有 ChatGPT/Grok/Google 订阅，非免费白嫖，生图/视频算力仍由订阅或自带 API Key 承担；② 「任意中转自动适配」靠 Agent 读公开文档，密钥不出本机但需勾选 Diff 确认；③ 与存量 dsh-five-skills 属不同插件(存量覆盖 archify/MemOS/BrowserSkill/PPT-Design-Skill)，不重复；视频首尾帧/分镜续接细节 README 未逐字列，须看 releases 逐条核对
tags: [DeepSeek Harness, dsh-image-gen, 生图, 图生视频, ComfyUI, GitHub核实]
---

# 一手源核实报告：dsh-image-gen（shanliuling/dsh-image-gen）

## 0. 元信息
- 核实日期：2026-12-31（GMT+8）
- 入口：飞书群卡片 message_id `om_x100b7dfdf6ed4ca0ddbbde8eb5217d8`（2026-12-24 12:11）
- 卡片原文断言：dsh-image-gen 0.14.1 从画图扩到视频，补齐图生视频首帧/首尾帧/分镜续接；月下载 11 万、GitHub 2,193 星

## 1. 源清单（URL + 日期 + 来源层）
| # | 来源层 | URL | 日期 | 用途 |
|---|---|---|---|---|
| S1 | 一手 README 全文 | https://github.com/shanliuling/dsh-image-gen | 2026-12-31 | 定位、渠道、隐私、协议逐字核实 |
| S2 | 一手 GitHub API 元数据 | https://api.github.com/repos/shanliuling/dsh-image-gen | 2026-12-31 | 星标/协议/创建时间 |
| S3 | 一手 GitHub releases API | https://api.github.com/repos/shanliuling/dsh-image-gen/releases | 2026-12-31 | 版本时间线核验 |

全文快照存本机 `benchmarks/dsh_image_gen_readme.md`（9,919 字节 / 165 行）。同源去重：卡片与 S1 同源，算一份。

## 2. 块库（一手原文 + 位置 + 回源命中）
- B1（S1 第 9/11 行）：「把 DeepSeek Harness 变成你的原生 AI 视觉创作工作台」/「**免 API Key 订阅开画 · 任意生图 / 视频模型与 ComfyUI 随接随用（新中转 AI 自动适配）· 对话批量出图、无限画布精修到 AI 编排短片。**」
- B2（S1 第 56 行）：「**零门槛开画**：不用申请 API Key，登录你已有的 ChatGPT / Grok / Google 订阅就能直接生图。」
- B3（S1 第 57 行）：「**全渠道随便接**：开箱内置主流图像、视频引擎和本地 ComfyUI；遇到任意新中转站或第三方接口，贴上公开 API 文档即可由 Agent 自动接好，自带 AI 排查修复与一键配置；改渠道参数前先列清改动让你确认，随时可撤销，密钥不出本机。」
- B4（S1 第 114/116 行）：「**免 Key 订阅** | **ChatGPT** · **Grok** · **Google** 登录即用，零 API Key 成本」/「**任意 OpenAI 兼容网关** · **任意第三方协议中转（Agent 读公开文档自动适配并实测连通）** · **本地 ComfyUI 多工作流**」
- B5（S1 第 3 行）：「dsh-image-gen 将鲸鱼草图变成短片。在 DeepSeek Harness 原生对话中用订阅免 Key 生图，在无限画布上圈选重绘，再由 AI 编排镜头，导出 MP4。插件内置上万份灵感素材，支持 AI 自动适配全渠道。」
- B6（S2/S3 实测，2026-12-31）：`full_name: shanliuling/dsh-image-gen` | `stargazers_count: 2256` | `license: Apache-2.0` | `created_at: 2026-08-17`；releases 最近：v0.16.1(12-31)、v0.16.0(12-30)、v0.15.1(12-28)、v0.15.0(12-26)、v0.14.3(12-25)、v0.14.2(12-23)。

## 3. 版本表
| 卡片所述 | 一手源核实 | 判定 |
|---|---|---|
| 2,193 颗星 | 实时 2,256 星（浮动） | 属实 |
| 0.14.1 补首尾帧/分镜续接 | releases 最近列表无 0.14.1，已迭代至 v0.16.1；README 未逐字列 0.14.1 细节 | 版本已过时，功能细节 UNVERIFIED |
| 从画图扩到视频 | README「任意生图/视频模型」「AI 编排镜头导出 MP4」「将鲸鱼草图变成短片」 | 属实 |
| 月下载 11 万 | 卡片自述，GitHub API 无下载量字段 | 无法复核，标 UNVERIFIED |
| 免 API Key | 登录已有 ChatGPT/Grok/Google 订阅，非无条件免费 | 有前提 |

## 4. 分析卡
- **真问题**：在 DeepSeek Harness 对话内直接生图/改图/出短片，免去跨工具切换与 API Key 申请。
- **机制**：DSH 插件，订阅免 Key 或自带 API Key 接主流图像/视频引擎与本地 ComfyUI；Agent 读公开文档自动适配新中转；无限画布圈选重绘、AI 编排镜头导出 MP4；改渠道参数前先列 Diff 让人确认，密钥不出本机。
- **边界**：①「免 Key」= 复用已有 ChatGPT/Grok/Google 订阅，算力成本仍在订阅侧；② 自动适配第三方中转依赖公开文档与实测，非零风险；③ 与 Paseo 等一样是编排/渠道层，不自带模型。
- **事实 vs 观点**：星标/协议/订阅机制/渠道为事实；「0.14.1 首尾帧」「月下载 11 万」为卡片自述未一手复核。
- **反例**：无订阅也无 API Key 时无法开画。
- **置信度**：高（一手 README + API/releases 实测；版本细节未逐字复核）。

## 5. 三态结论
- `KNOWN`：仓库存在、2,256 星、Apache-2.0、2026-08-17 创建、订阅免 Key + 自带 Key + ComfyUI、AI 编排镜头导出 MP4、密钥不出本机、releases 已至 v0.16.1。
- `ADAPTED`：作为 DeepSeek Harness 生态可复用插件资产纳入交接库；与存量 `dsh-five-skills` 不重复（后者覆盖 archify/MemOS/BrowserSkill/PPT-Design-Skill）；本机 4GB 编排节点不实跑。
- `SELF-DESIGNED`：无。
- `UNVERIFIED`：「0.14.1 首帧/首尾帧/分镜续接」具体版本细节、月下载 11 万、订阅侧实际出片成本，均未一手逐字复核。

## 6. 消费提示（给各机器起头）
读 `https://raw.githubusercontent.com/newcnc-star/learning-git/main/reports/2026-12-31-dsh-image-gen.md`；若要核实首尾帧/分镜续接，直接看 `releases` tag v0.14.1 的 release notes，勿以卡片版本号为准（当前已 v0.16.1）。

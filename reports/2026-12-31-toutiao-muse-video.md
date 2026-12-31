---
id: 2026-12-31-toutiao-muse-video
title: 给你的 Muse 装上这 3 个视频创作神器，豆包和workbuddy也适用
date: 2026-12-31
source_url: https://www.toutiao.com/article/7725006141985423922/
source_layer: 一手文章全文 + 三个一手 GitHub 源逐字核实
origin: feishu://oc_751e8b3cda8845eb6b4d948f110975f6/om_x100b7c62a653b4a0c2a5b398aa87add
asset_class: reusable
status: VERIFIED_WITH_CORRECTION
key_finding: 文中「单段10秒硬上限」已过时；Muse Video 2 单条最长30秒，须在提示词写明时长，否则默认10秒并压缩节拍
tags: [AI视频, Agent-Skills, Muse-Video, Remotion, 去AI味]
---

# 一手源核实报告：Muse 3 个视频创作 Skill 流水线

## 0. 元信息
- 核实日期：2026-12-31（GMT+8）
- 任务入口（飞书轻量引用）：2026-12-31 04:50 老大在飞书群「山东瑞吉建筑装饰设计有限公司」(`oc_751e8b3cda8845eb6b4d948f110975f6`) 转发的文章卡片，message_id `om_x100b7c62a653b4a0c2a5b398aa87add`
- 文章来源：今日头条，2026-12-30 16:24，作者「看遍大好河山」
- 抓取方式：全文逐字提取 + 三个项目 GitHub README / SKILL.md / references 全文核实
- 快照哈希：未做本地哈希存档（不编造）；所有 URL 均为可复算的一手源，见第 1 节
- 结论状态：`VERIFIED_WITH_CORRECTION`（骨架成立，一处关键参数过时）

## 1. 源清单（URL + 日期 + 来源层）

| # | 来源层 | URL | 核实日期 | 用途 |
|---|---|---|---|---|
| S1 | 一手文章全文 | https://www.toutiao.com/article/7725006141985423922/ | 2026-12-31 | 被核实对象 |
| S2 | 一手项目 README | https://github.com/larashero3-dotcom/lieflat-less-ai-tone | 2026-12-31 | 编剧 Skill 核实 |
| S3 | 一手 SKILL.md | https://raw.githubusercontent.com/larashero3-dotcom/lieflat-less-ai-tone/main/SKILL.md | 2026-12-31 | 工作流与改写规则 |
| S4 | 一手项目 README | https://github.com/masonmosen/muse-video-prompt-skill | 2026-12-31 | 导演 Skill 核实 |
| S5 | 一手 SKILL.md | https://raw.githubusercontent.com/masonmosen/muse-video-prompt-skill/master/SKILL.md | 2026-12-31 | 闭环工作流 |
| S6 | 一手能力边界 | https://raw.githubusercontent.com/masonmosen/muse-video-prompt-skill/master/references/model-notes.md | 2026-12-31 | 30s/锁脸/403 实测口径 |
| S7 | 一手官方仓库 | https://github.com/remotion-dev/skills | 2026-12-31 | 剪辑师 Skill 核实 |

同源去重：S1 为文章层；S2–S7 为三个独立项目的一手源，无同源重复。

## 2. 块库（一手原文要点 + 位置 + 回源命中）

### B1｜编剧 lieflat-less-ai-tone（S2/S3）
- 原文：「一个基于两轮实测语料（共 1,169 篇、约 520 万汉字、100+ 项指标、约 50 万次模型语义判断）的去 AI 味 skill：先交付有指标、研究参照、原文例句和改法的检测报告，用户回复后再改写和复测。」
- 工作流（S3）：脚本检测(`detect.py --json`) → 语义层候选判读(`--candidates`) → 交付改前报告并**等待用户回复** → 改写 → 复测 + 前后对比报告
- 分级：A 机械改 / B 建议改 / C 只报告 / H 人审区 / X 已否决(永不改) / F 单模型指纹
- 安装：`npx skills add larashero3-dotcom/lieflat-less-ai-tone`
- 许可：CC BY-NC 4.0，商用须在 lieflat.work 购买授权
- 回源命中：S2 README「1 研究问题」「2 两轮实验」「4 工作流」「8 安装与使用」；S3「工作流（必须按顺序）」

### B2｜导演 muse-video-prompt-skill（S4/S5/S6）
- 原文（S4 v2.0.0）：「Muse Video 2 raised the single-generation cap from 10s to 30s. The catch: state the target duration in the prompt, or the model defaults to 10s and compresses your beats.」
- 原文（S6）：「单条最长 30 秒（Muse Video 2，2026-12-25 实测单条 20 秒整、时间轴按真实时长展开）。提示词必须写明目标时长，不写默认 10 秒、节拍会被压缩。超过 30 秒才分段生成再拼接。成片后用 ffprobe 核实际时长再下结论。」
- 其他硬边界（S6）：不接受音频输入；自带合成音效；参考图文件名必须 ASCII（中文名上游 400 拒绝）；`resume_from_snapshot_id` 接续上下文；内置视频锁脸弱，需锁脸走 Seedance；403 `video_not_available` 是账号/地区不可用（勿重试），`model_overloaded` 是暂时繁忙
- 闭环（S5）：镜头设计(可选) → 六段式提示词 → 生成 → 超 30s 分段拼接 → 抽帧自查(`bin/extract_frames.py`) → 案例沉淀
- 安装：`git clone https://github.com/masonmosen/muse-video-prompt-skill.git`，放入 agent skills 目录
- 许可：MIT
- 回源命中：S4「What's new in v2.0.0」；S5「Workflow」「Operating Rules」；S6「硬限制」

### B3｜剪辑师 Remotion 官方 Skills（S7）
- 原文：「The official Remotion Agent Skills.」`/remotion-best-practices` 为总入口，另有 `/remotion-create`、`/remotion-markup`、`/remotion-captions`、`/remotion-render`、`/remotion-studio` 等 14 个
- 安装：`npx remotion skills add` 或 `npx skills add remotion-dev/skills` 或 `npx create-video@latest --skills`
- 依赖：本地 Node.js + Chromium 逐帧渲染环境
- 回源命中：S7「Get started」「Available skills」

## 3. 版本表

| 项目 | 文章所述 | 一手源实测 | 判定 |
|---|---|---|---|
| lieflat-less-ai-tone | 520 万字语料、先检测报告后改写复测 | 一致（v2，两轮 629 篇 + 270 对配对） | KNOWN |
| muse-video-prompt-skill | 单段 10 秒硬上限 | v2.0.0 已升至 30 秒（须写明时长）；不写才默认 10 秒 | **纠错** |
| Remotion Skills | remotion-best-practices、本地 Node.js | 一致（官方 14 个 Skill） | KNOWN |

## 4. 分析卡

- **真问题**：文章把「AI 视频难」定位为一人兼三职 + 长对话硬传信息，主张角色拆分 + 固定交接格式。这个真问题与机制成立。
- **机制**：三段式流水线（剧本去 AI 味 → 分镜生成与抽帧质检 → 代码化剪辑），每段的输出契约是结构化清单/素材路径，而非自然语言长对话。
- **边界**：① 时长上限已变；② 内置视频不承诺锁脸；③ Remotion 依赖本地 Node.js/Chromium 逐帧渲染，低配机器（如 4GB RAM / CPU 长期 92–96°C）不可本地渲染，须外包云端；④ 去 AI 味 Skill 是 CC BY-NC 4.0，商用需授权。
- **事实 vs 观点**：三个项目存在、参数、安装命令 = 事实（已核实）；「适配度中高/分版本看」「质检前置/模板沉淀 = 更稳」= 作者观点（合理但未量化）。
- **反例**：麻将 30s 案例（S4 Gallery）证明快照不锁脸、三段用了不同人，直接反证「提示词强锁脸」。
- **置信度**：项目存在与参数 = 高（一手 README/SKILL.md 逐字核实）；本机不可本地渲染 = 高（硬件约束已知）；文章其余定性建议 = 中。

## 5. 三态结论

- `KNOWN`：三个项目真实存在且分工如文章所述；lieflat 先检测后改写的门控流程；Remotion 官方 Skill 列表与安装命令；Muse Video 2 的 30 秒上限、须写明时长、不锁脸、ASCII 文件名、403/model_overloaded 区分。
- `ADAPTED`：把「角色拆分 + 固定交接格式」迁移到 WorkBuddy 等 Agent 平台；前半段（去 AI 味、分镜提示词、结构化清单）可在本机零成本跑，后半段渲染外包云端。
- `SELF-DESIGNED`：本机落地判据——低配机不做本地 Remotion 渲染；跨机器交接用 GitHub 公开仓库 + 机器可读索引，事件驱动自动同步。
- `UNVERIFIED`：文章配图（流水线图）具体内容未逐帧核对；豆包工作/AI 同事上传 `.skill` 包的实际兼容表现未实测；Muse Video 2 账号地区可用性未在本机实测。

## 6. 下次可直接调用的验收判据

1. 任何机器 Agent 读 `index.json` 即可知本库全部报告与关键结论，无需依赖对话上下文。
2. 若再遇「Muse 单段 10 秒」说法，直接回源 S6 核对，以 30 秒 + 写明时长为准。
3. 新增报告只放 `reports/*.md` 并带 frontmatter，GitHub Actions 自动重建 `index.json`。

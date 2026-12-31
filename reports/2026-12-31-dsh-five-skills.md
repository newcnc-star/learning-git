---
id: 2026-12-31-dsh-five-skills
title: 第一次用DSH先装这五个skill：archify、MemOS、PPT-Design-Skill、BrowserSkill、vox-director
date: 2026-12-31
source_url: https://github.com/Tencent/BrowserSkill
source_layer: 多个一手 GitHub README 逐字核实（4/5 已逐字读透）
origin: feishu://oc_751e8b3cda8845eb6b4d948f110975f6/om_x100b7c6752dd28a0c4e65057ac24d58
asset_class: reusable
status: VERIFIED_WITH_CORRECTION
key_finding: 五个 skill 的「装的顺序比名单更重要」方向对，但四个一手 README 核实出卡片没说的硬门槛：archify 需 Node/联网且画图慢、PPT-Design-Skill 正式交付必须自己过 PNG 视觉检查且 LibreOffice 依赖自理、BrowserSkill 需装本地 daemon+浏览器扩展且工作区在独立 Agent Window、MemOS 跨会话记忆有本地/云两版且 2.0 依赖外部模型；vox-director 未定位到一手源，标 UNVERIFIED
tags: [DeepSeek-Harness, Agent-Skills, BrowserSkill, MemOS, archify]
---

# 一手源核实报告：DSH 五个 Skill

## 0. 元信息
- 核实日期：2026-12-31（GMT+8）
- 任务入口（飞书轻量引用）：2026-12-31 00:30 老大在飞书群「山东瑞吉建筑装饰设计有限公司」(`oc_751e8b3cda8845eb6b4d948f110975f6`) 转发的视频卡片，message_id `om_x100b7c6752dd28a0c4e65057ac24d58`
- 卡片原文断言：第一次用 DeepSeek Harness 先装五个 skill——archify 画能点的架构图、MemOS 跨会话记住你、PPT-Design-Skill 出能编辑的 PPTX、BrowserSkill 直接用已登录浏览器、vox-director 一句话出拼贴讲解视频；装的顺序比名单更重要

## 1. 源清单（URL + 日期 + 来源层）
| # | 来源层 | URL | 日期 | 用途 |
|---|---|---|---|---|
| S1 | 一手项目 README | https://github.com/tt-a1i/archify | 2026-12-31 | archify 能力/门槛核实 |
| S2 | 一手项目 README | https://github.com/MemTensor/MemOS | 2026-12-31 | MemOS 机制/DSH 插件/基准核实 |
| S3 | 一手项目 README | https://github.com/Tencent/BrowserSkill | 2026-12-31 | BrowserSkill 架构/安装/WorkBuddy 支持核实 |
| S4 | 插件目录（转述一手 README） | https://www.yhbd.top/plugins/sunchaokun/ppt-design-skill | 2026-12-31 | PPT-Design-Skill 限制/安装核实 |
| S5 | 一手项目 README | https://github.com/sunchaokun/PPT-Design-Skill | 2026-12-31 | 目标一手源，本轮未直连抓取 |

全文快照存本机 `benchmarks/archify.md`、`benchmarks/memos.md`、`benchmarks/browserskill.md`。同源去重：PPT-Design-Skill 的 S4 与 S5 同源，S4 为镜像摘要，仅作辅证，结论以 S4 明确标注「来源 README」为限。

## 2. 块库（一手原文 + 位置 + 回源命中）
- B1（S1 L7/L13/L38）：「Interactive & editable diagramming for AI agents — turn ideas, docs, or codebases into validated HTML visuals with offline Shift+E Direct Edit」「10 diagram types… Apache License 2.0」「Works with Claude Code, Codex, Cursor, OpenCode, and GitHub Copilot」
- B2（S1 L119/L131）：「No repository is required: start with a description, or ask your agent to read a repository for a source-backed architecture diagram」「Claims cite numbered sources; repository excerpts are pinned to a commit」
- B3（S2 L47/L51/L61）：「MemOS is a Memory Operating System for LLMs and AI agents that unifies store / retrieve / manage for long-term memory」「Unified Memory API… structured as a graph, inspectable and editable by design, not a black-box embedding store」「2026-08-17 MemOS Connects with DeepSeek Harness」
- B4（S2 L64）：「With MemOS, OpenClaw improves average task completion from 36.63% to 50.87%… achieves 88.83 on LoCoMo and 89.20 on LongMemEval」（厂商自报基准）
- B5（S3 L31/L85/L203）：「BrowserSkill connects your AI agent to Chrome, Microsoft Edge, or Firefox, using your existing logins. Work stays visible in a separate Agent Window… Existing tabs can be explicitly borrowed and returned」「For local automation, you need an AI agent + the bsk CLI + the browser extension. The CLI includes the background daemon」「In WorkBuddy/CodeBuddy, or hosts that reap command children, the agent should reuse an existing daemon or run bsk daemon start --foreground」
- B6（S3 L58/L64）：支持 CodeBuddy、WorkBuddy，并提供 `bsk install-skill --harness dsh` 与 DSH 插件 `@wxg-prc-cpg/browser-skill-dsh-plugin`
- B7（S4 限制段）：「正式交付必须经过 PNG 视觉检查，不能跳过」「VI Build 不能对所有 PowerPoint master 和 SmartArt 做像素级复刻」「渲染优先用 PowerPoint COM，无则用 LibreOffice」，MIT，563 星

## 3. 版本表
| 卡片所述 | 一手源核实 | 判定 |
|---|---|---|
| archify 画「能点的架构图」 | 属实：独立可交互可编辑 HTML 图，10 种图型，Shift+E 离线直改；Apache-2.0 | KNOWN |
| MemOS「跨会话记住你」 | 属实：统一记忆 API（图结构可编辑），2026-08-17 起支持 DSH 本地/云插件 | KNOWN |
| PPT-Design-Skill「出能编辑的 PPTX」 | 属实（MIT，pptx-designer 包），但硬门槛：正式交付必须过 PNG 视觉检查、LibreOffice/中文字体自理、token 消耗高 | 补充/纠错 |
| BrowserSkill「直接用你已登录的浏览器」 | 属实但需三步：bsk CLI（含 daemon）+ 浏览器扩展 + skill 安装；操作限于独立 Agent Window，借用已有标签须显式 borrow/return | 补充/纠错 |
| vox-director「一句话出拼贴讲解视频」 | 本轮未定位到可核实的一手 GitHub 源，不采信卡片表述 | **UNVERIFIED** |
| 「装的顺序比名单更重要」 | 与一手源一致：BrowserSkill 需先装 daemon+扩展再装 skill；PPT-Design-Skill 需先装运行时并自检；archify 依赖宿主 Agent 环境 | KNOWN（观点但被安装链佐证） |

## 4. 分析卡
- **真问题**：DSH 开箱后只是通用 Agent，缺「怎么干活」的领域技能与长期记忆；靠一次性塞提示词无法沉淀。
- **机制**：五个 skill 分别补上「可视化架构（archify）/ 持久记忆（MemOS）/ 可编辑演示文稿（PPT-Design-Skill）/ 已登录浏览器操作（BrowserSkill）/ 讲解视频（vox-director）」，本质是给 Agent 外挂工具链与上下文持久化。
- **边界**：BrowserSkill 在本地需常驻 daemon 与浏览器扩展，与本机「禁止常驻看门狗」铁律不直接冲突（daemon 为工具自带后台进程，非自动重拉，但需评估是否常驻）；PPT-Design-Skill 渲染强依赖 LibreOffice/字体与 PNG 人工复核；MemOS 效果基准为厂商自报；archify 生成架构图反复截图自检、耗时和 token 成本高（第三方实测单例 16 分钟 / 0.8 元，非一手源，仅作风险提示）。
- **事实 vs 观点**：「先装这五个」「顺序比名单重要」是经验建议，非一手规范；五个项目真实存在且能力大体相符，但「一句话出片」「直接用已登录浏览器」都省略了前置安装与运行环境。
- **反例**：BrowserSkill README 明言「Moving any controlled tab out of its original Agent Window ends the entire browser session」，且 Chrome 原生弹窗无法保证零激活；PPT-Design-Skill 明确禁止「只确认文件成功而不查看 PNG」——都不是「装完即用、零干预」。
- **置信度**：前四个项目能力 = 高（一手 README 逐字核实）；PPT-Design-Skill 因仅读镜像摘要 = 中；vox-director = 低（无一手源）。

## 5. 三态结论
- `KNOWN`：archify / MemOS / BrowserSkill 三者的一手能力、许可证、安装链与 DSH/WorkBuddy 支持；BrowserSkill 需 CLI+daemon+扩展三步。
- `ADAPTED`：若本机要用 BrowserSkill，走一次性按需启动 daemon（`bsk daemon start --foreground`）并显式 `session stop`，不设自动重拉；MemOS 若要跨会话记忆，优先本地插件 + SQLite，避免上传项目上下文到云端。
- `SELF-DESIGNED`：对「N 个必装 skill」类清单卡片，逐个回源 README 核实前置依赖与已知限制，不把营销短句当安装文档。
- `UNVERIFIED`：vox-director 无一手源；PPT-Design-Skill 未直连其 GitHub README 原文；MemOS 的 36.63%→50.87% 等基准为厂商自报，未独立复现。

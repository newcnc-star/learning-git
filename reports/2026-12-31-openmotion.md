---
id: 2026-12-31-openmotion
title: OpenMotion 把参考视频重建成可编辑动效，支持接 WorkBuddy / Claude Code / Codex
date: 2026-12-31
source_url: https://github.com/nexu-io/openmotion
source_layer: 一手 README 全文逐字读透 + GitHub API 实时元数据核验
origin: feishu://oc_751e8b3cda8845eb6b4d948f110975f6/om_x100b7df82dfc9cacddbd4296380d556
asset_class: reusable
status: VERIFIED_WITH_CORRECTION
key_finding: nexu-io/openmotion 21851 星、Apache-2.0、把参考视频重建成可编辑 HTML 动效并导出 MP4、支持接 WorkBuddy/Claude Code/Codex 属实；但卡片「一句话剪视频」隐去三条硬边界——① 默认连接路径是云端 OpenDesign Cloud MCP + OAuth 2.1（BYOK 自带 API key），非纯本地；② 本地自托管需 Node.js 22.18+/26.11.1 + Git LFS + 自定义部署，纯源码 clone 体积含媒体；③ 机制是把参考视频「重建成」HTML/CSS/JS 场景再渲染 MP4，不是对原视频直接剪辑；另 README 明确 WorkBuddy 是受支持 agent 之一，卡片「接到 WorkBuddy」属实
tags: [视频动效, OpenMotion, WorkBuddy, MCP, Agent Skill, GitHub核实]
---

# 一手源核实报告：OpenMotion（nexu-io/openmotion）

## 0. 元信息
- 核实日期：2026-12-31（GMT+8）
- 入口：飞书群卡片 message_id `om_x100b7df82dfc9cacddbd4296380d556`（2026-12-24 15:13，视频卡标题「workbuddy接上openmotion，一句话剪视频！」）
- 卡片原文断言：OpenMotion 是 GitHub 开源项目，可接到 WorkBuddy，用一条参考视频做出可编辑动效，个人使用经验仅供学习参考

## 1. 源清单（URL + 日期 + 来源层）
| # | 来源层 | URL | 日期 | 用途 |
|---|---|---|---|---|
| S1 | 一手 README 全文 | https://github.com/nexu-io/openmotion | 2026-12-31 | 定位、安装、agent 支持、边界逐字核实 |
| S2 | 一手 GitHub API 元数据 | https://api.github.com/repos/nexu-io/openmotion | 2026-12-31 | 星标/协议/描述 |

全文快照存本机 `benchmarks/openmotion_readme.md`（64,683 字节 / 828 行）。同源去重：卡片与 S1 同源，算一份。

## 2. 块库（一手原文 + 位置 + 回源命中）
- B1（S1 第 44 行）：「OpenMotion is a **full-stack agentic video** studio and an **open-source alternative to Claude Motion and CapCut**. Upload a reference video or paste a social video link to **recreate it with your own brand kit and copy**.」
- B2（S1 第 47 行）：「**BYOA — Bring Your Own Agent. BYOK — Bring Your Own Keys.** OpenMotion is free and open source. Recreate videos in your local agent with your own API keys. Supported agents include Claude Code, Codex, and WorkBuddy.」
- B3（S1 第 94 行）：「Then ask your agent: **Use OpenMotion to connect Cloud MCP, then help me make a video.** The Skill connects directly to the hosted Streamable HTTP `/mcp` endpoint via OAuth 2.1 without installing a local runtime, and reuses an existing working connection. Installing the Skill alone copies instructions; it does not yet connect MCP.」
- B4（S1 第 116 行）：「Use Git, npm and Node.js 26.11.1: `git -c filter.lfs.process= ... clone --depth 1 --single-branch --branch main https://github.com/nexu-io/openmotion.git`」
- B5（S1 第 379 行）：「**Rebuild the shots.** Your agent rebuilds the HTML scenes using your brand kit, copy and visuals, then arranges them on an editable timeline in Studio.」/ 第 368 行：「**Export and source** | Render a fixed version to MP4 and retain the HTML, CSS, JavaScript and media」
- B6（S2 GitHub API 实测，2026-12-31）：`full_name: nexu-io/openmotion` | `stargazers_count: 21851` | `license: Apache-2.0` | `description: The open-source Claude Motion & CapCut alternative. Turn a reference video into editable motion grap...`

## 3. 版本表
| 卡片所述 | 一手源核实 | 判定 |
|---|---|---|
| GitHub 开源项目 | 21851 星、Apache-2.0 | 属实 |
| 接到 WorkBuddy | README 明确列 WorkBuddy 为受支持 agent（与 Claude Code、Codex 并列） | 属实 |
| 一条参考视频做出可编辑动效 | 上传参考视频/链接 → agent 重建 HTML 场景 + 可编辑时间线 → 导出 MP4 并保留 HTML/CSS/JS 源码 | 属实（机制是「重建」非「剪辑」） |
| 「一句话剪视频」 | 一句 prompt 触发 agent 重建/改镜头，但需先连 MCP 且 BYOK | 概括表述，有前提 |

## 4. 分析卡
- **真问题**：参考视频想改成自己的品牌与文案，人工剪辑/动效成本高。
- **机制**：agentic video studio，把参考视频重建成 HTML/CSS/JS 场景 + Studio 可编辑时间线；默认走云端 Streamable HTTP `/mcp` + OAuth 2.1，BYOA/BYOK；支持 WorkBuddy/Claude Code/Codex 等十余种 agent；可导入 HyperFrames 项目 ZIP。
- **边界**：① 默认云端 MCP 依赖 `open-design.ai` 托管服务与自带 API key，非纯本地离线；② 本地自托管需 Node.js 22.18+/26.11.1 + Git LFS + 自定义 deploy；③ 是「按参考重建」而非「直接剪辑原片」，原片素材不保留为可编辑轨；④ 云端路径涉及把提示词/参考发往第三方，敏感内容须评估。
- **事实 vs 观点**：星标/协议/agent 支持/机制为事实；「一句话剪视频」为营销概括。
- **反例**：只装 Skill 不连 MCP 时无法工作（README 明说「Installing the Skill alone copies instructions; it does not yet connect MCP」）。
- **置信度**：高（一手 README 全文 + API 实时元数据）。

## 5. 三态结论
- `KNOWN`：仓库存在、21,851 星、Apache-2.0、agentic video studio、BYOA/BYOK、明确支持 WorkBuddy/Claude Code/Codex、默认云端 MCP + OAuth 2.1、本地自托管需 Node.js + Git LFS、机制为重建 HTML 场景导出 MP4。
- `ADAPTED`：作为「视频动效 + Agent Skill/MCP 集成」可复用资产纳入交接库；团队若用于施工/汇报动效可作起头锚点，但须先决策走云端还是自托管、并评估敏感素材外发风险；本机 4GB 编排节点不实跑。
- `SELF-DESIGNED`：无。
- `UNVERIFIED`：视频卡「个人使用经验」的具体出片速度/效果无一手可核；未在本机实跑。

## 6. 消费提示（给各机器起头）
读 `https://raw.githubusercontent.com/newcnc-star/learning-git/main/reports/2026-12-31-openmotion.md` 即可；落地前先定云端 MCP vs 自托管，并核 API key 与素材外发边界。

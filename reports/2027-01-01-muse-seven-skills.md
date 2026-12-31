---
id: 2027-01-01-muse-seven-skills
title: 给 Muse 装 7 个开源外挂：Agent-Reach 13.2 万星、Baoyu Skills 2.9 万星、Remotion Skills、muse-xkit 等 7 仓库逐字核实
date: 2027-01-01
source_url: https://github.com/Panniantong/Agent-Reach
source_layer: 一手 GitHub README 全文（7 份）+ 仓库元数据 API 逐字核实
origin: feishu://oc_751e8b3cda8845eb6b4d948f110975f6/om_x100b7c70240064a4c0d223c226bac6d
asset_class: reusable
status: VERIFIED_WITH_CORRECTION
key_finding: 卡片只给标题、7 个项目清单在图片里，取出图片并从原帖（X @Tanghulu188）拿到 7 个仓库：Agent-Reach(131722★ MIT)、muse-xkit(902★ MIT)、lieflat-less-ai-tone(11780★ NOASSERTION)、baoyu-skills(28877★ MIT)、muse-video-prompt-skill(1309★ MIT)、remotion-dev/skills(10699★ NOASSERTION)、muse-active-learning(908★ MIT)；7 个仓库全部真实可访问，其中 2 个未声明标准许可（NOASSERTION）不能当 MIT 用，baoyu-skills 官方明说「只装需要的，全装会给 Agent 加 context 负担」
tags: [Agent-Skills, Muse, 自媒体, Agent-Reach, baoyu-skills, Remotion, 去AI味]
---

# 一手源核实报告：Muse 7 个开源外挂（Agent Reach / muse-xkit / lieflat / baoyu-skills / muse-video-prompt / remotion-skills / muse-active-learning）

## 0. 元信息
- 核实日期：2027-01-01（GMT+8）
- 入口：飞书群 `oc_751e8b3cda8845eb6b4d948f110975f6` 2026-12-30 07:47 卡片（message_id `om_x100b7c70240064a4c0d223c226bac6d`，标题「顶级的 Muse，硬是被很多人用成了一个低配版的豆包」）
- 卡片只写「下面这 7 个 GitHub 项目」后配图，正文无链接；按「原文必须到手」把图片从飞书下载（`inbox/img/img_v3_0218s_...png`）分辨率过低，转由原帖全文（X @Tanghulu188 转述收录于公众号/论坛）拿到完整 7 个仓库 URL，再逐个抓一手 README + API 核实。

## 1. 源清单（URL + 日期 + 来源层）
| # | 来源层 | URL | 日期 | 用途 |
|---|---|---|---|---|
| S1 | 一手 README 全文（277 行） | https://github.com/Panniantong/Agent-Reach | 2027-01-01 | 能力/许可/安装 |
| S2 | 一手 README 全文（238 行） | https://github.com/Jonnyhlkw/muse-xkit | 2027-01-01 | 15 命令/回退链 |
| S3 | 一手 README 全文（214 行） | https://github.com/larashero3-dotcom/lieflat-less-ai-tone | 2027-01-01 | 520 万字研究/许可 |
| S4 | 一手 README 全文（1441 行） | https://github.com/JimLiu/baoyu-skills | 2027-01-01 | 20+ skills/安装告警 |
| S5 | 一手 README 全文（108 行） | https://github.com/masonmosen/muse-video-prompt-skill | 2027-01-01 | Muse Video 2 30s/局限 |
| S6 | 一手 README 全文（159 行） | https://github.com/remotion-dev/skills | 2027-01-01 | 程序化视频/安装 |
| S7 | 一手 README 全文（39 行） | https://github.com/shuo4476-ship-it/muse-active-learning | 2027-01-01 | 主动学习 skill |
| S8 | 原帖全文转载（7 链接来源） | https://bbs1.org/topic/5420 | 2026-12-30 | 7 个仓库 URL 清单 |
| S9 | 一手仓库元数据 API ×7 | https://api.github.com/repos/<owner>/<repo> | 2027-01-01 | 星标/许可/时间 |

全文快照存本机 `benchmarks/*_readme.md`（agent_reach / muse_xkit / lieflat / baoyu_skills / muse_video_prompt / remotion_skills / muse_active_learning）。

## 2. 块库（一手原文 + 位置 + 回源命中）
- B1（S1 头部）：「免费开源，本地一键装进 Claude Code、Codex、Cursor、OpenClaw、WorkBuddy 等常用 Agent」；S9：`stargazers_count: 131722`、`license: MIT`、`created_at: 2026-02-24`
- B2（S2 开头）：「xkit gives an AI agent free, read-only access to X (Twitter) without an X API key and without account cookies... every capability sits on a fallback chain of public channels (FxEmbed, public Nitter instances, local SearXNG, Exa semantic index, RSSHub), so when one channel dies the next one takes over.」；S9：`stargazers_count: 902`、`license: MIT`
- B3（S3 开头）：「一个基于两轮实测语料（共 1,169 篇、约 520 万汉字、100+ 项指标、约 50 万次模型语义判断）的去 AI 味 skill」；S9：`stargazers_count: 11780`、`license: NOASSERTION`
- B4（S4 开头）：「**Tip**: This repository contains 20+ skills. Install only the ones you actually need — bulk-installing every skill adds unnecessary context overhead for your AI agent on every run.」；S9：`stargazers_count: 28877`、`license: MIT`
- B5（S5 开头）：「**Muse Video 2: up to 30s in a single generation — if you state the duration.** This skill teaches the prompt structure that makes the full 30 seconds land.」/「Honesty line unchanged: built-in video does not promise face lock.」；S9：`stargazers_count: 1309`、`license: MIT`
- B6（S6 开头）：「The official Remotion Agent Skills.」/「In a Remotion project, install them by running: `npx remotion skills add`」；S9：`stargazers_count: 10699`、`license: NOASSERTION`
- B7（S7 开头）：「Muse 遇到卡点时先查记忆，没有适用方法就按需搜索。它会说明推荐理由和限制，经你确认后试用。你满意的方法会记进 `memory/方法.md`。同一方法用满 5 次、改进过 2 次后，Muse 会提议升级为独立 skill，等你批准再处理。」；S9：`stargazers_count: 908`、`license: MIT`

## 3. 版本表
| 卡片/原帖所述 | 一手源核实 | 判定 |
|---|---|---|
| Agent Reach：全网情报系统 | README 一致，支持装进 WorkBuddy | 属实（131,722★ MIT） |
| Muse XKit：免 API Key 免 Cookie 读 X | README 逐字一致，但走公开回退链（Nitter/SearXNG 等），read-only | 属实，但依赖第三方公共通道，会失效 |
| Lieflat：520 万字语料去 AI 味 | README 称两轮 1,169 篇/约 520 万汉字/100+ 指标 | 属实（自述研究） |
| Baoyu Skills：自媒体图文工具箱 | 属实；README 警告「只装需要的」，需 Node.js | 属实 + 有安装边界 |
| Muse Video Prompt：AI 视频导演 | README 与「Muse Video 2 单次可达 30s 须写明时长」一致（与既有 `2026-12-31-toutiao-muse-video` 互相印证） | 属实；官方声明不保证人脸锁定 |
| Remotion Skills：程序化视频 | 属实（官方 Remotion Agent Skills），需 Remotion 项目 + Node | 属实；许可 NOASSERTION |
| Muse Active Learning：主动找方法 | README 一致，需手动拷 `skills/` 目录 + 改全局 `AGENTS.md` | 属实，安装不自动化 |

## 4. 分析卡
- **真问题**：把「选题→文案→配图→视频→运营」串成 Agent 可执行的 Skill 工作流，而不是单点问模型。
- **机制**：7 个都是 GitHub 上的 Skill/CLI/MCP 形态资产；多数以 `npx skills add` 或拷目录进 skills/ 安装；Agent-Reach 由 CLI 读多平台、muse-xkit 用公开通道回退链读 X、lieflat 用指标检测改写文案、baoyu-skills 出图文卡片、muse-video-prompt 给视频分镜提示词、remotion 写代码渲视频、muse-active-learning 做元学习。
- **边界**：① lieflat 与 remotion-dev/skills 两个仓库 API 许可为 `NOASSERTION`（未声明标准开源协议），不能当 MIT 自由商用；② muse-xkit 依赖 Nitter/SearXNG 等公共通道，通道挂了会降级；③ baoyu-skills 装多了每次都会吃 Agent 上下文；④ muse-video-prompt 只针对 Muse Video 2，且明确不保证人脸锁定；⑤ muse-active-learning 要手工拷贝 + 改 `AGENTS.md`。
- **事实 vs 观点**：「7 个仓库存在、星标、许可、能力」是事实；卡片「一个人就是一个自媒体团队」「最后一个优先装」是观点。
- **反例**：不是「装上就自动变自媒体团队」——7 个仍需各自配置与权限评估（Agent Reach 要访问外站、xkit 要走公共通道）。
- **置信度**：高（7 份一手 README 全文 + API 元数据）。

## 5. 三态结论
- `KNOWN`：7 个仓库名、星标、许可、安装方式、各自边界均已逐字核实（见版本表）。
- `ADAPTED`：判定 reusable——7 个均为带 GitHub 链接、其他 Agent 可直接复用的 Skill/工具；进交接库。
- `SELF-DESIGNED`：起头问题——「若装，只挑 1–2 个最高性价比的先小范围试（如 lieflat 去 AI 味 + baoyu-skills 图文），代价是安装前须看许可与权限；不建议一次全装」。
- `UNVERIFIED`：卡片图片内文案未逐字可读（分辨率不足），7 个链接来自原帖转载全文（S8）而非从图直读；「一人一团队」效果未实测。

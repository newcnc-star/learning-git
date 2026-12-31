---
id: 2026-12-31-humanizer-skill
title: Humanizer 用 26 种写作模式去掉英文稿的 AI 腔
date: 2026-12-31
source_url: https://github.com/blader/humanizer
source_layer: 一手 README 全文逐字读透 + GitHub API 实时元数据核验
origin: feishu://oc_751e8b3cda8845eb6b4d948f110975f6/om_x100b7c154eecb8acc17564b5863fce5
asset_class: reusable
status: VERIFIED_WITH_CORRECTION
key_finding: blader/humanizer 约8.47万星(实测86250)、MIT、26 种 AI 写作模式、以 agent skill 形式安装属实；但卡片隐去三条硬边界——① 只针对「AI-sounding English prose」英文散文，中文不适用；② 官方明确警告「can add specific facts that weren't in your draft」，会补原文没有的事实，须人工核对，严格 copyedit 要显式限定只用所供事实；③ Claude Code 插件需 2.1.142+，其余走 npx skills add / gh skill / SKILL.md 复制；「今天涨 3281 星」为单日浮动值，无法从一手源逐字复核
tags: [Agent Skill, 写作去AI腔, humanizer, 英文, GitHub核实]
---

# 一手源核实报告：Humanizer（blader/humanizer）

## 0. 元信息
- 核实日期：2026-12-31（GMT+8）
- 入口：飞书群卡片 message_id `om_x100b7c154eecb8acc17564b5863fce5`（2026-12-28 15:30）
- 卡片断言：GitHub 上 humanizer 开源技能今天涨 3281 星、总星数约 8.47 万，把英文稿里的 AI 腔改掉，官方列 26 种典型毛病，改完意思不变

## 1. 源清单（URL + 日期 + 来源层）
| # | 来源层 | URL | 日期 | 用途 |
|---|---|---|---|---|
| S1 | 一手 README 全文 | https://github.com/blader/humanizer | 2026-12-31 | 定位、26 模式、安装、边界逐字核实 |
| S2 | 一手 GitHub API 元数据 | https://api.github.com/repos/blader/humanizer | 2026-12-31 | 星标/协议 |
| S3 | 一手 Wikipedia 词条（README 引用） | https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing | — | 26 模式来源 |

全文快照存本机 `benchmarks/humanizer_readme.md`（13,664 字节 / 259 行）。同源去重：卡片与 S1 同源，算一份。

## 2. 块库（一手原文 + 位置 + 回源命中）
- B1（S1 第 3 行）：「An agent skill that rewrites AI-sounding English prose so it reads like you wrote it.」
- B2（S1 第 46 行）：「Humanizer checks [26 writing patterns] drawn from Wikipedia's [Signs of AI writing] and edits to real drafts.」
- B3（S1 第 87 行，关键边界）：「Humanizer can add specific facts that weren't in your draft, so check new details before you publish. For a strict copyedit, ask it to use only the facts you supplied.」
- B4（S1 第 160 行）：「Humanizer reads the full draft before changing anything, keeping specific details that sound like the writer and rewriting passages that feel generic or stiff. Before returning the edit, it checks the rewrite against the original so quotes, numbers, and conclusions stay intact.」
- B5（S1 第 95/98/12 行）：「The plugin requires Claude Code 2.1.142 or newer. On older versions, run `npx skills add blader/humanizer --global --agent claude-code`.」/ `npx skills add blader/humanizer`
- B6（S2 GitHub API 实测，2026-12-31）：`full_name: blader/humanizer` | `stargazers_count: 86250` | `license: MIT` | `description: Agent skill that removes signs of AI-generated writing from text`

## 3. 版本表
| 卡片所述 | 一手源核实 | 判定 |
|---|---|---|
| 总星数约 8.47 万 | 实时 86,250 星（浮动增长） | 属实 |
| 今天又涨 3281 星 | 单日增量，GitHub README/API 无逐字记录 | 无法复核，标 UNVERIFIED |
| 26 种典型毛病 | 26 writing patterns，源自 Wikipedia「Signs of AI writing」 | 属实 |
| 把英文稿 AI 腔改掉 | 明确「AI-sounding English prose」，仅英文 | 属实但仅英文 |
| 改完意思不变 | 官方称核对 quotes/numbers/conclusions 保持完整，但同时警告会补原文没有的新事实 | 有前提，须人工核对 |

## 4. 分析卡
- **真问题**：AI 生成的英文稿有套话、整齐句式等可识别痕迹，一眼假。
- **机制**：以 agent skill（SKILL.md）形式注入，按 26 种模式（按强度排序，弱模式需邻近其他痕迹共现才触发）逐条改写真实草稿，改前读全文、改后对照原文保引文/数字/结论。
- **边界**：① 仅英文散文；② 可能新增原文没有的事实，发布前必须人工核对；③ Claude Code 插件需 2.1.142+，其余路径 npx skills add / gh skill install / pi install / 下载 ZIP 上传为 skill。
- **事实 vs 观点**：星标/协议/26 模式/安装命令为事实；「读着更像真人写的」为主观主张。
- **反例**：官方自举的「可以补原文没有的具体事实」——若直接发布，可能引入臆造细节。
- **置信度**：高（一手 README 全文 + API 实时元数据）。

## 5. 三态结论
- `KNOWN`：仓库存在、86,250 星、MIT、26 模式源自 Wikipedia Signs of AI writing、仅英文散文、会补新事实须人工核对、Claude Code 插件需 2.1.142+。
- `ADAPTED`：作为可复用 Agent Skill 资产纳入交接库；团队若要用于英文对外稿/文档，须在 prompt 显式限定「只用所供事实」并人工复核新增细节；中文稿不适用。
- `SELF-DESIGNED`：无。
- `UNVERIFIED`：「今天涨 3281 星」单日增量无一手源可逐字复核；未在本机实跑改写效果。

## 6. 消费提示（给各机器起头）
读 `https://raw.githubusercontent.com/newcnc-star/learning-git/main/reports/2026-12-31-humanizer-skill.md` 即可；安装前对照本机 agent 版本，英文稿使用务必加「只用所供事实」约束并人工核对新增事实。

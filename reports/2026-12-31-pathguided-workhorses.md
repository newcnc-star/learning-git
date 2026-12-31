---
id: 2026-12-31-pathguided-workhorses
title: 挂个插件，DeepSeek V4.1 Flash反杀Opus，77.4%飙到97.6%
date: 2026-12-31
source_url: https://pathguided.com/reports/workhorses
source_layer: 一手研究报告全文 + 一手 GitHub README 逐字核实
origin: feishu://oc_751e8b3cda8845eb6b4d948f110975f6/om_x100b7c675171a4b0dc350c4ca259ebf
asset_class: reusable
status: VERIFIED_WITH_CORRECTION
key_finding: 77.4%→97.6% 与 $0.62 vs $3.77 属实，但「反杀 Opus」是选择性表述：未同行评审预印本、私有 28 任务小样本、前四名路线全部落在 Opus 置信区间内，且 Opus 是未挂引导层的裸跑对照，另有 14/503 组引导反而把原本通过的代码改坏
tags: [PathGuided, Modulator, Workhorses, Agent-Gate, 评测]
---

# 一手源核实报告：PathGuided / Workhorses

## 0. 元信息
- 核实日期：2026-12-31（GMT+8）
- 任务入口（飞书轻量引用）：2026-12-31 00:31 老大在飞书群「山东瑞吉建筑装饰设计有限公司」(`oc_751e8b3cda8845eb6b4d948f110975f6`) 转发的微头条卡片，message_id `om_x100b7c675171a4b0dc350c4ca259ebf`
- 卡片原文断言：DeepSeek V4.1 Flash 挂 PathGuided 插件，在 28 个真实编码任务（每个跑 3 次）通过率从 77.4% 飙到 97.6%，反杀 Opus 5.5 默认配置，由此「模型能力和工具能力边界彻底糊了」

## 1. 源清单（URL + 日期 + 来源层）
| # | 来源层 | URL | 日期 | 用途 |
|---|---|---|---|---|
| S1 | 一手研究报告全文 | https://pathguided.com/reports/workhorses | 2026-12-31 | 数据/置信区间/样本/回归审计核实 |
| S2 | 一手项目 README | https://github.com/PathGuided/modulator | 2026-12-31 | 机制/适配器/许可证/安装核实 |

全文快照存本机 `benchmarks/workhorses.txt`、`benchmarks/pathguided_modulator.md`。同源去重：S1 与 S2 为同一机构（PathGuided）的结果侧与代码侧，两个独立来源层。

## 2. 块库（一手原文 + 位置 + 回源命中）
- B1（S1 L28–34）：「Preprint (not peer reviewed)」「Coding benchmark (28 tasks, 1,258 runs)」「top 4 routes are within the 28-task confidence interval of Opus」
- B2（S1 L44–47 / L66）：DeepSeek V4.1 Flash 77.4% (65/84) → 引导后 97.6% (82/84)，单次成本 $0.62†；Claude Opus 5.5 裸跑 92.9% (78/84)，$3.77
- B3（S1 L174）：「Across all seven coding routes, pass rates rose +18.5 pp on average (95% CI 12.4 to 25.0)… Spec Gym 2 grades 26 tasks from seven private repositories… plus two UI tasks」
- B4（S1 L244）：「Fourteen of the 503 paired runs failed under guidance after passing unguided.」
- B5（S1 L279）：Ryan Mahoney, PathGuided AI Research Institute, December 21, 2026；42 页预印本 PDF + Zenodo DOI 10.5281/zenodo.25509557
- B6（S2 L5 / L11 / L172）：「Event-driven runtime rules, completion gates, and isolated review for coding agents… published openly under Apache-2.0」「adds zero mid-session tokens on healthy turns」「Every rule you ask for fails closed: if a team rule or a stack you name requires a capability the host lacks, activation stops before any model call」
- B7（S2 L23 / L177）：支持 12 个 coding agent，DeepSeek Harness (`dsh`) 适配器已核验版本 `0.4.0-rc.1`，23 条通用规则中开启 18 条；Node.js >= 22.19.0

## 3. 版本表
| 卡片所述 | 一手源核实 | 判定 |
|---|---|---|
| 28 个真实世界编码任务、每任务 3 次 | 属实：Spec Gym 2 共 28 任务（26 私有仓库任务 + 2 UI），每任务取最近 3 次，共 1,258 runs | KNOWN |
| 77.4% → 97.6% | 属实：65/84 → 82/84 | KNOWN |
| 对比 Opus 5.5 默认配置、反杀 | **需修正**：Opus 92.9% 是**未挂引导层**裸跑；且报告明言前四条路线「全部落在 Opus 的 28 任务置信区间内」，统计上不显著 | **纠错** |
| 「数据有点离谱」「模型与工具能力边界糊了」 | 属观点推断；作者自评评级为 B（Useful, limited）：私有小样本、基准与规则均出自同一作者、预印本未同行评审 | **纠错（事实vs观点）** |
| 未提成本 | 补：引导 Flash $0.62 vs 裸 Opus $3.77（†Flash 成本来自另一次单轮计时跑，非同一批） | 补充 |
| 未提回归风险 | 补：503 组配对中有 14 组引导后把原本通过的代码改坏 | 补充 |

## 4. 分析卡
- **真问题**：AGENTS.md 这类 Turn-0 静态指令管不住长会话里的行为漂移（用 bash 直接改源码、跳过 typecheck、带回归收尾）；把多页检查清单塞进开头提示词又烧上下文、易让小模型陷入工具调用循环。
- **机制**：Modulator 挂在 agent 循环上，事件驱动（start / tool_call / tool_result / finish），只在 watched failure states 触发；零健康轮次 token；完成门槛（completion gate）要求每条需求映射到通过的测试；工作区干净副本上的隔离同模型自审（fresh-self-review，仅跑在 workhorse 模型，前沿模型自动跳过）；7 能力适配器契约，缺能力直接 fail-closed 而非降级成文字建议。
- **边界**：28 任务私有基准不公开（防未来模型刷榜），结论不能外推到通用编码；Opus 未挂同款引导层，属「引导廉价模型 vs 未引导旗舰」的非对称对比；Node.js >= 22.19.0 与 DSH 0.4.0-rc.1 适配门槛；本机 4GB RAM 无 GPU 下不建议本地跑重型 harness。
- **事实 vs 观点**：97.6% 与 $0.62 是报告内实测数字（事实）；「反杀」「边界糊了」是卡片作者的营销化解读，与报告自身「差距在置信区间内」的限定冲突。
- **反例**：14/503 引导引入回归（如遗留传输通道未关闭、重复完成回执）；代码评审 420 组预注册实验中，模型专属规则包并未优于互换包或通用包（70.7% / 75.0% / 73.6%），说明「量身定制规则」未必更好。
- **置信度**：数字与机制 = 高（一手报告 + README 逐字核实）；「反杀」判定 = 高（报告自述置信区间推翻）；泛化到真实生产 = 低（私有小样本、未同行评审）。

## 5. 三态结论
- `KNOWN`：77.4%→97.6%、Opus 92.9%、$0.62 vs $3.77、28 任务 1,258 runs、14/503 回归、Apache-2.0、7 能力适配器与 fail-closed 机制、12 宿主支持。
- `ADAPTED`：咱自己的交接库 `verify.py` 走的正是同一条「程序化完成门槛 + fail-closed」思路（缺字段/缺一手源/三态不足一律 exit 1，不降级成人工提醒），可继续借鉴其 `silent` 模式与隔离审查做规则 A/B 验证。
- `SELF-DESIGNED`：对任何「反杀/碾压」类评测卡片，一律回源查置信区间、对照组是否对称、样本是否公开、有无回归审计，不采信标题数字。
- `UNVERIFIED`：未在真实项目上复现 97.6%（缺对应私有基准与算力）；未实测 Modulator 在 DSH 0.4.0-rc.1 上的表现。

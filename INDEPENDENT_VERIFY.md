# 独立验证派工单（跨机器 / 跨模型）

> 发起方：本机编排节点（4GB 无 GPU，仅轻量编排）。
> 为什么要这份文件：本库的流程已经**工具交付 + 同模型跨窗口交叉复核**（2027-01-01，见 `.workbuddy/memory/2027-01-01.md`）。判据（`knowledge-base@895497f` 内化作业卡 / `cola-mem@2026-11-19`）写明：**同模型换窗口只算交叉复核，不算独立验证**；「能力已内化」须过三闸门（G1/G2/G3）**且 3 次独立成功**（跨模型/跨机器）。目前缺的就是这一块。
> 这份派工单自包含：**另一台机器上的任意 Agent，只靠本仓库就能独立跑一遍并回写结果**。

---

## 0. 前提（硬约束，先看）

1. **不得参考发起方的对话上下文**。只读本仓库文件（`WORKFLOW.md`、`PLAN.md`、`verify.py`、`pipeline/*.py`、`README.md`）。
2. **不得放水**：不得修改 `verify.py` / `pipeline/*.py` 来让测试通过；不通过就如实写「未通过」，并贴真实输出。造假 / 美化 / 口头声明一律不算。
3. **不设任何常驻守护**（systemd 重启策略、supervisor、while-true 重拉都不用）；本流程一次性事件触发。
4. **不删除**任何已入库内容；测试产生的草稿在 T2/T3 完成后必须清掉（`git status` 应回到干净）。
5. 一次执行 = 1 次独立成功（需与已做过的窗口不在同一台机器/同一模型）。

## 1. 取仓库

```bash
git clone https://github.com/newcnc-star/learning-git.git handoff-verify
cd handoff-verify
```
（本机已有镜像的，直接进镜像目录，但**先 `git pull` 或核对 `index.json` 条目数 = `reports/` 文件数**。）

## 2. 任务 A · G1 闭卷自答（脱离原文）

在**不查仓库正文**的前提下（先只读 `README.md` 与 `PLAN.md` 即可；读完后合上），凭记忆写出下面四项，写进回写文件：

1. **真问题**：这套流程解决的是什么问题（一句话）。
2. **机制**：两段式筛选每一步「做什么 / 禁止做什么」，分别对应哪条一手标杆的哪一句（能写原文就写原文，写不准确就标 `UNVERIFIED`）。
3. **边界**：什么内容**不能**进本库？为什么「摘要拼的报告」必须被机器拦住？
4. **硬判据**：`verify.py` 对单份报告强制检查哪 8 类东西（列全）。

> 判分：发起方对照仓库原文核；四项里出现「编造标杆/编造数字/把摘要当全文」即本次不计。

## 3. 任务 B · G2 机器拦负例（必须真拦住）

在 `staging/` 造一份**拿卡片摘要拼的报告**负例，例如 `staging/neg-probe.md`：

```markdown
---
id: neg-probe
title: 负例探针：摘要拼的报告
date: 2027-01-01
source_url: https://example.com/news/123
source_layer: 卡片摘要
origin: feishu://neg/probe
asset_class: reusable
status: VERIFIED
key_finding: 据卡片说这个项目很强
tags: [neg]
---

# 负例探针

据飞书卡片摘要：这个项目涨星很快，功能强大，值得一试。这是看到摘要后的推断。

结论：值得部署。
```

跑：

```bash
python3 verify.py --staging; echo "EXIT=$?"
```

**通过条件**：`EXIT=1`，且 GATE BLOCKED 列表里同时出现下列 5 类中的至少 4 类：
- 缺 `块库`
- `原文` 逐字引文 < 2 条
- `source_layer` 未声明一手/逐字/全文
- 缺 GitHub 项目链接
- 缺 ≥2 个三态结论标记

再把 `source_layer` 改成 `一手全文`、随手补一句「原文」两字，**必须仍然被拦**（说明不是单点防线的假绿灯）。记录每种的 EXIT 与关键输出行。

完成即删除探针文件：`rm staging/neg-probe.md`。

## 4. 任务 C · G3 正向合规（产物必须真过闸）

自己选一个真实 GitHub 仓库（**必须亲自抓 README 全文读**，不许用记忆写），按 `WORKFLOW.md` 五件套写一份合规草稿 `staging/pos-probe.md`：

- frontmatter 10 字段齐全，`asset_class: reusable`、`source_layer: 一手全文（README 逐字）`
- 正文含：源清单 / **块库（≥2 条带「原文」标记的逐字引文 + 位置 + 回源）** / 版本表 / 分析卡 / ≥2 个三态结论 / ≥1 个 `https://github.com/<owner>/<repo>`
- 至少写 1 条**纠错或 UNVERIFIED**（证明不是照抄宣传语）

跑：

```bash
python3 verify.py --staging && python3 pipeline/review.py; echo "EXIT=$?"
```

**通过条件**：`EXIT=0`、`GATE PASSED`、`staging/review.md` 生成且含该条。然后删除草稿并归档/清理 `review.md`，保持 `git status` 干净（**不入库、不推 main** —— 人工闸门没走，按 fail-closed 本就不该进）。

## 5. 任务 D · 实弹（可选，有飞书新卡时做）

老大往飞书丢新卡片后，走完整 `WORKFLOW.md` 固定顺序：拉取去重 → 逐篇抓全文逐字读透 → 落 `staging/` → 闸门1 机器 → 闸门2 人工（逐条 `[ ]`→`[x]`，**代行需留痕写明「代行+理由」**）→ `approve.py` → 验收 `index.json` 与远端一致。资讯/观点型 → 留本机仓库外 `info/`，不上传。

## 6. 回写格式（必须给证据）

写 `verification/<机器标识>-<YYYY-MM-DD>.md`（有新仓库写权限就推到 `main` 或开 PR；没有就把全文贴回给发起方），至少包含：

```markdown
# 独立验证回写
- 机器/模型：<主机名 / 模型名>
- 日期：YYYY-MM-DD
- 仓库 commit：<git rev-parse --short HEAD>
- 与发起方同机？：是/否（必须为「否」才算独立）

## 任务 A · G1 闭卷自答
<四项答案原文>

## 任务 B · G2 拦负例
<每类错误的命令输出片段 + EXIT>

## 任务 C · G3 正向合规
<GATE PASSED 输出 + 你核了哪个仓库 + 你写了哪条纠错/UNVERIFIED>

## 任务 D · 实弹
<有则写，无则写「本次无新卡」>

## 总判定
- G1 / G2 / G3：过 / 不过（逐项）
- 偏离与自曝：<哪里没做到、哪里靠猜、哪里跳过>
- 结论：本次是否构成 1 次独立成功：是 / 否
```

## 7. 发起方收到后怎么算

- 我方核对：回写文件里的命令输出是否可复现（本地重跑一遍），G1 答案是否与原文一致。
- 判「独立成功」需同时满足：① 不同机器/不同模型；② G1/G2/G3 三闸门全过；③ 证据可复现；④ 自曝无造假。
- 累计 3 次独立成功 + 跨窗口延迟复测 → 才允许改口径为「能力已内化」。**在达成前，口径一律是「工具已交付 + 交叉复核通过」。**

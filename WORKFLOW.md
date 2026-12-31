# WORKFLOW：飞书丢一篇 → 自动核实入库过闸

固化于 2026-12-31，对齐 PRISMA 2020（systematic review 筛选金标准）、Anthropic《Building effective agents》《How we built our multi-agent research system》与 Manus《Context Engineering》。**一次性事件触发，无常驻守护、无轮询重拉**（遵守本机铁律）。

## 两段式筛选铁律（批量多张卡片，对齐 PRISMA 2020）
> 一手源：PRISMA 2020 详解（PMC8005925）item 8「Study selection is typically a multi-stage process in which potentially eligible studies are first identified from screening titles and abstracts, then assessed through full text review」；item 16b「Cite studies that might appear to meet the inclusion criteria, but which were excluded, and explain why they were excluded」；item 23c 引 Gartlehner 2020「single abstract screening misses up to 13% of relevant studies」。Manus《Context Engineering》：「overly aggressive compression inevitably leads to information loss… any irreversible compression carries risk」，压缩须可恢复（URL/路径保留）。

- **阶段1 · 摘要初筛（纲举目张，仅分类排序，禁止判定）**：按标题/卡片摘要去重、分簇、排优先级，产出 `inbox/_triage.json` + `inbox/history_triage.md`。**绝不据此排除、判 reusable/info 或写分析结论**；分类标签 ≠ 资格判定。
- **阶段2 · 全文逐篇资格评估**：逐篇抓一手全文逐字读透 → 落块库（≥2 条「原文」逐字引文 + 位置 + 回源命中）→ **全文到手后才做分析与判定**、记录排除理由。禁止拿摘要/上下文提要展开推理。
- **留痕**：PRISMA flow 账本 `identified → abstract-screened → fulltext-retrieved → excluded(逐条理由) → included`。

## 分工定位（起头 vs 补全实施，老大 2026-12-31 定，详见 PLAN.md）
本库/编排节点只做**分析、调研方案、思路、起头**：纲举目张的分类、已逐字核实的一手锚点、可复用方法与闸门；**不替各机器逐篇跑完、不塞最终结论**。各机器按自身硬件/场景/权限，在 `PLAN.md` 起头上补全成自己的完整方案，各自实施、各自真机验收。已入库 reusable 报告是「起头锚点」，消费协议见 `PLAN.md` 第 4 节；若产出新的可复用资产，按本文件两层闸门回写。

## 触发条件
老大在飞书群「山东瑞吉建筑装饰设计有限公司」转发卡片，或直接说「把飞书这篇核实入库」。

## 入口约定（2026-12-31 老大定）
老大投喂飞书的内容默认已筛选、均有价值，不再判「是不是噪音/值不值得核实」；每张逐字核实、给可复用结论，唯一决策是「传不传 GitHub」的分流。分流判据与两层闸门不变，不因「不上传」轻视内容价值。

## 入库范围（硬判据，2026-12-31 老大明确）
**只收「其他 Agent 可直接复用的技术资产」**：带 GitHub 仓库链接 / 具体项目的工具、应用、Agent Skills、工作流、本地大模型部署方案等。
- 资讯、观点、长文、新闻、纯学习帖：**不上传 GitHub**，核实后只存仓库外本机 `../info/` 自己看，不进 `staging/`、不进 `index.json`。
- 机器闸门 `verify.py` 强制 `asset_class: reusable` + 正文至少一个 `https://github.com/<owner>/<repo>` 项目链接；资讯帖无法混入。

## 两层独立闸门（Swiss Cheese / GitHub required checks + required reviews）
Align Anthropic《Demystifying evals for AI agents》：code-based grader（机器全量）+ human grader（人工过目）叠加，缺一不可；「do not take eval scores at face value until someone reads the transcripts」= `[PASS]` 不等于可入库。

## 固定顺序（不可跳步）
1. **拉取去重**：`python3 pipeline/feishu_pull.py`
   - 调 `lark-cli im +chat-messages-list --as user --chat-id oc_751e8b3cda8845eb6b4d948f110975f6 --format json`
   - 解析 `<card title>`，用 `origin = feishu://<chat_id>/<message_id>` 对比 `index.json` 去重
   - 输出 `inbox/pending.json`（轻量引用：origin/title/snippet/create_time）
2. **逐字核实 → 落草稿区**（Agent LLM 判断，不可脚本替代）：
   - 从卡片标题/摘要定位一手源（GitHub README、arXiv 论文、官方文档）
   - **亲自抓全文逐字读透**，严禁拿搜索摘要/印象推理
   - 按五件套写 `staging/<YYYY-MM-DD>-<slug>.md`（**不进 `reports/`、不推 main**）：源清单(URL+日期+来源层) / 块库(一手原文+位置) / 版本表 / 分析卡(真问题·机制·边界·事实vs观点·反例·置信度) / 三态结论(KNOWN·ADAPTED·SELF-DESIGNED·UNVERIFIED)
   - frontmatter 必填：`id,title,date,source_url,source_layer,origin,asset_class,status,key_finding,tags`；`asset_class: reusable`
   - 正文须含 ≥1 个 `https://github.com/<owner>/<repo>` 项目链接；`status` ∈ `VERIFIED | VERIFIED_WITH_CORRECTION | UNVERIFIED`；编造来源一律禁止，未核实写 `UNVERIFIED`
   - **分流**：若核实后判定为资讯/观点/无具体项目 → 移到仓库外 `../info/`，不写进本库
3. **闸门 1 · 机器（code-based）**：`python3 verify.py --staging` + `python3 pipeline/review.py`
   - 对 `staging/` 全量批过，fail-closed，挡空壳/缺一手源/缺三态
   - `review.py` 生成 `staging/review.md` 一页待审清单（每条：id / 一句话结论 / 纠错或UNVERIFIED / 一手源）
4. **闸门 2 · 人工（required review）**：老大过目 `staging/review.md`
   - 按 research-agent 三项检查：groundedness（结论可溯源）、source quality（一手源非营销标题）、coverage（未漏代价/边界/反例）
   - 逐条把 `[ ]` 改 `[x]` 表示 Approve；`[ ]` 不勾选即不入库，可逐条过也可批量过
5. **确认入库**：`python3 pipeline/approve.py`
   - 内部顺序：`verify.py --staging` → 解析 `[x]` → 只把 `[x]` 草稿移入 `reports/` → `review.md` 归档 `staging/history/`（留痕不删）→ `rebuild_index.py` → `verify.py`（全库）→ commit → push（3 次重试，失败走 Contents API fallback）→ raw 验收
   - 无 `[x]` 或任一草稿机器闸门不过 → fail-closed，绝不进 main
6. **消费**：其他机器 Agent 读 `https://raw.githubusercontent.com/newcnc-star/learning-git/main/index.json`

## 闸门判据（两层独立，非人工清单）
- 机器层 `verify.py --staging`：frontmatter 10 字段齐全（含 `asset_class: reusable`）、status 合法、date 格式、正文含一手源 http(s) URL 与源清单、≥1 个 GitHub 项目链接、≥2 个三态结论标记（防空壳/资讯帖）；**全文硬闸：含「块库」+ ≥2 条「原文」逐字引文 + `source_layer` 含「一手/逐字/全文」**（防拿摘要/上下文提要拼报告，对齐 PRISMA item 8）
- 机器层 `verify.py`（全库）：index.json 与 reports/*.md 条目数、路径、raw_url 一致
- 人工层 `approve.py`：必须有 `staging/review.md` 且至少一条 `[x]`；无 `[x]` / `[x]` 指向不存在草稿 / 草稿机器闸门不过 → fail-closed exit 1
- 负例实测：空壳报告 BLOCK（3 条）、index 不同步 BLOCK（2 条）、未勾 `[x]` 零入库，均 exit 1

## 失败留痕（不删证据）
- GitHub Actions 自动触发：PAT 与 GitHub 集成无 `workflow` scope（403），降级为一次性脚本触发；workflow 模板备份于工作区 `rebuild-index.yml.backup`
- 本机 git 走代理偶发 502 / TLS -110：push 带 3 次重试；若持续失败改用 GitHub Contents API 直推文件（`api.github.com` 恒定 200，从 `~/.git-credentials` 读 PAT，逐文件 PUT `contents/<path>` 带 sha），绕开 git 通道与代理。2026-12-31 批量入库实测：git 通道全程 TLS -110 / CONNECT 502，Contents API 4 文件全部 201/200 成功，API 读回 index 与本地完全一致；raw 对个别文件偶发超时，验收用 API 读回兜底
- Agent Mail：未开通（`not_bound`），邮箱通道待开通

## 端到端实测记录（2026-12-31）
- 样本：飞书卡片「GitHub优秀开源项目LightRAG：查资料不用翻全库」
- `feishu_pull.py`：19 张新卡片入队，已入库的 Muse 卡片被 origin 去重过滤
- 核实：抓 HKUDS/LightRAG README + arXiv:2410.05779 逐字读透，纠错「数据智能实验室→数据科学实验室」、补成本关键项
- `ship.py`：闸门 PASS（2 份报告 + index），commit `282105c`，推送时遇代理 502 改用 GitHub MCP 通道

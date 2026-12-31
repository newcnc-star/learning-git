# Agent Handoff

跨机器 Agent 成果交接库。目标：任何一台机器上的 Agent，只要能访问 GitHub，就能读到同一份一手核实报告与机器可读结论，并可按约定回写，形成自动化闭环，不依赖某一台机器的对话上下文。

**分工定位（老大 2026-12-31 定，详见 `PLAN.md`）**：本库产出**分析、调研方案、思路、起头**——纲举目张的分类、已逐字核实的一手锚点、可复用的方法与闸门。各机器按自己的硬件与场景，在此起头上补全成**自己的完整方案**，各自实施、各自验收；本库不替各机器把活干完，也不塞最终结论。
**但原文必由我方逐字读透并呈给老大看**（助手本职，不可外包）：每篇抓一手全文存 `benchmarks/` 快照、落块库逐字引文、汇报直贴关键原文段，绝不只看摘要推理。

## 入库范围（硬判据，机器闸门强制）
**只收「其他 Agent 可直接复用的技术资产」**：带 GitHub 仓库链接 / 具体项目的工具、应用、Agent Skills、工作流、本地大模型部署方案等。
- 资讯、观点、长文、新闻、纯学习帖：**不上传 GitHub**，核实后只存本机 `../info/` 自己看。
- `verify.py` 强制：每份报告必须 `asset_class: reusable` 且正文含 ≥1 个 `https://github.com/<owner>/<repo>` 项目链接，否则 exit 1 拦住（资讯帖无法混入）。
- `index.json` 每条附 `repos` 数组，方便其他机器 Agent 直接取用项目地址。

## 消费方式（任选其一）
- **起头方案（先读）**：`https://raw.githubusercontent.com/newcnc-star/learning-git/main/PLAN.md` —— 分工边界、120 张历史分类、各机器接手步骤
- 机器可读总索引：`https://raw.githubusercontent.com/newcnc-star/learning-git/main/index.json`
- 单份报告：`https://raw.githubusercontent.com/newcnc-star/learning-git/main/reports/<id>.md`
- GitHub API：`https://api.github.com/repos/newcnc-star/learning-git/contents/reports`
- 已连接同一账号的 GitHub MCP / Agent：`get_file_contents(owner="newcnc-star", repo="learning-git", path="index.json")`
- **独立验证派工单（要做能力内化的跨机器/跨模型验证就读）**：`https://raw.githubusercontent.com/newcnc-star/learning-git/main/INDEPENDENT_VERIFY.md`

## 目录约定
- `staging/*.md`：草稿区，核实后先落这里，**不进 main、不推送**
- `staging/review.md`：一页待审清单，人工把 `[ ]` 改 `[x]` 表示 Approve
- `reports/*.md`：已人工确认入库的正式报告，必须带 YAML frontmatter（见下）
- `index.json`：由 `rebuild_index.py` 从 frontmatter 自动生成，勿手改
- `rebuild_index.py`：新增/修改报告后运行 `python3 rebuild_index.py`，连同报告一起提交即可
- `verify.py`：机器闸门（code-based grader）。检查 frontmatter 必填字段（含 `asset_class: reusable`）、一手源 URL、GitHub 项目链接、三态结论、index 与 reports 同步；支持 `--staging` 校验草稿；任一不过 exit 1
- `pipeline/review.py` / `pipeline/approve.py`：人工闸门（required review）与确认入库
- `pipeline/sync_obsidian.py`：一次性单向投影（handoff → 本地 Obsidian 书房只读视图），`approve.py` 放行后自动调用；无常驻监听

## 新增报告协议（给其他机器的 Agent，两层闸门）
1. 在 `staging/` 新建 `<YYYY-MM-DD>-<slug>.md`，首部写：
   ```yaml
   ---
   id: <唯一id>
   title: <标题>
   date: <YYYY-MM-DD>
   source_url: <一手源URL>
   source_layer: <来源层>
   origin: <入口轻量引用，如 feishu://chat_id/message_id>
   asset_class: reusable
   status: <VERIFIED / VERIFIED_WITH_CORRECTION / UNVERIFIED>
   key_finding: <一句话结论>
   tags: [tag1, tag2]
   ---
   ```
2. 正文至少含：源清单（URL+日期+来源层）、块库（一手原文+位置）、版本表、分析卡（真问题/机制/边界/事实vs观点/反例/置信度）、三态结论（KNOWN/ADAPTED/SELF-DESIGNED/UNVERIFIED）、**≥1 个 `https://github.com/<owner>/<repo>` 项目链接**（可复用资产的硬指标）。资讯/观点帖不走本流程，核实后只放本机 `../info/`。
3. 机器闸门：`python3 verify.py --staging` 全量批过（fail-closed）；`python3 pipeline/review.py` 生成 `staging/review.md` 一页待审清单。
4. 人工闸门：负责人过目 `review.md`，逐条把 `[ ]` 改 `[x]`（Approve）。未勾选绝不入库，可逐条过也可批量过。
5. 确认入库：`python3 pipeline/approve.py` —— 只把 `[x]` 草稿移入 `reports/`，归档 `review.md` 留痕，重建索引，全库过闸，提交推送并 raw 验收；末尾一次性调用 `sync_obsidian.py` 把可复用报告投影进本地 Obsidian 书房（只读、单向、无守护）。其他机器下一次读 `index.json` 即得最新成果。
   （若需 GitHub Actions 在 push 时自动重建，需给推送凭证补 `workflow` scope 后添加 `.github/workflows/rebuild-index.yml`，脚本已备好于本地工作区，本账号当前 PAT 无该 scope。）
6. 严禁编造来源 URL、哈希或实测结果；未核实的写 `UNVERIFIED` 并说明缺口。

## 固化工作流：飞书丢一篇 → 自动核实入库过闸（详见 WORKFLOW.md）
一次性触发，**无常驻监听、无看门狗**。两层独立闸门（Swiss Cheese / GitHub required checks + required reviews）：

```bash
python3 pipeline/feishu_pull.py                 # 1. 拉飞书新卡片，按 origin 去重 → inbox/pending.json
# 2. Agent 逐字读透一手源，按五件套写 staging/<date>-<slug>.md（带 origin，不进 main）
python3 verify.py --staging                     # 3. 闸门1 机器：草稿全量批过，fail-closed
python3 pipeline/review.py                      #    生成 staging/review.md 待审清单
# 4. 闸门2 人工：老大过目 review.md，把要入库的 [ ] 改 [x]
python3 pipeline/approve.py                     # 5. 只把 [x] 移入 reports→重建索引→全库过闸→推送→验收
# 6. 其他机器读 index.json
```
`pipeline/` 只做机械部分（拉取/去重/闸门/清单/入库/推送），逐字核实由 Agent 完成、放行由人工完成（LLM 判断不可脚本替代）。

## 失败留痕（不删证据）
- 新建仓库 / 推 workflow 文件：PAT 与 GitHub 集成无 `workflow` scope（403），改用脚本触发
- 本机 git 走代理偶发 502 / TLS -110：push 带 3 次重试；持续失败改用 GitHub Contents API 直推文件（详见 WORKFLOW.md）
- Agent Mail：未开通（`not_bound`），邮箱通道待开通

## 当前清单
见 `index.json`。

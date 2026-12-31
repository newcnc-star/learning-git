# 对齐标杆源清单（2026-12-31 逐字读透）

本库协议与闸门对齐以下三个一手源。全文快照存于本机 `benchmarks/*.txt`，仓库只保留可回源 URL（可恢复外化，不塞全文）。

| 一手源 | URL | 日期 | 抽出的可执行动作 |
|---|---|---|---|
| Anthropic《Building effective agents》 | https://www.anthropic.com/engineering/building-effective-agents | 2024-12（官网注 2026 更新） | ① prompt chaining 中间步加 programmatic gate → `verify.py`；② 保持简单、显式展示计划、精心设计工具/接口（ACI）→ `README.md` 契约；③ 只在更简单方案不够时才加复杂度 |
| Anthropic《How we built our multi-agent research system》 | https://www.anthropic.com/research/multi-agent-research-system | 2025 | ① 附录「Subagent output to a filesystem… pass lightweight references back」→ 报告落库、只回传 `index.json`；② CitationAgent + rubric「primary sources」→ 源清单/块库/一手核实/三态结论；③「summarize completed work phases and store essential information in external memory… careful handoffs」→ `origin` 字段 + 标准链路 |
| Manus《Context Engineering for AI Agents》 | https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus | 2025-07-18 | ①「file system as the ultimate context… restorable… as long as the URL is preserved」→ 存 `raw_url`/`report_path`；②「Manipulate Attention Through Recitation」→ README 固定契约；③「Keep the Wrong Stuff In：Erasing failure removes evidence」→ 失败留痕不删（403 / not_bound） |

## 自曝偏离与修正（对齐时查出的差）
1. 原交接库只有 `rebuild_index.py`，无程序化闸门 → 补 `verify.py`，正例通过、两类负例（空壳报告 / index 不同步）机器拦截 exit 1。
2. 飞书卡片入口未在库里登记来源 → 报告加 `origin: feishu://<chat_id>/<message_id>`，索引同步带出。
3. 自动化因 PAT 无 `workflow` scope 降为脚本触发（失败留痕，不藏）。

# WORKFLOW：飞书丢一篇 → 自动核实入库过闸

固化于 2026-12-31，对齐 Anthropic《Building effective agents》《How we built our multi-agent research system》与 Manus《Context Engineering》。**一次性事件触发，无常驻守护、无轮询重拉**（遵守本机铁律）。

## 触发条件
老大在飞书群「山东瑞吉建筑装饰设计有限公司」转发卡片，或直接说「把飞书这篇核实入库」。

## 固定顺序（不可跳步）
1. **拉取去重**：`python3 pipeline/feishu_pull.py`
   - 调 `lark-cli im +chat-messages-list --as user --chat-id oc_751e8b3cda8845eb6b4d948f110975f6 --format json`
   - 解析 `<card title>`，用 `origin = feishu://<chat_id>/<message_id>` 对比 `index.json` 去重
   - 输出 `inbox/pending.json`（轻量引用：origin/title/snippet/create_time）
2. **逐字核实**（Agent LLM 判断，不可脚本替代）：
   - 从卡片标题/摘要定位一手源（GitHub README、arXiv 论文、官方文档）
   - **亲自抓全文逐字读透**，严禁拿搜索摘要/印象推理
   - 按五件套写 `reports/<YYYY-MM-DD>-<slug>.md`：源清单(URL+日期+来源层) / 块库(一手原文+位置) / 版本表 / 分析卡(真问题·机制·边界·事实vs观点·反例·置信度) / 三态结论(KNOWN·ADAPTED·SELF-DESIGNED·UNVERIFIED)
   - frontmatter 必填：`id,title,date,source_url,source_layer,origin,status,key_finding,tags`
   - `status` ∈ `VERIFIED | VERIFIED_WITH_CORRECTION | UNVERIFIED`；编造来源一律禁止，未核实写 `UNVERIFIED`
3. **过闸入库**：`python3 pipeline/ship.py reports/<file>.md`
   - 内部顺序：`verify.py <file>` → `rebuild_index.py` → `verify.py`（全库）→ git commit → push（3 次重试）→ raw 200 验收
   - 任一闸门失败立即 fail-closed 停止，不提交
4. **消费**：其他机器 Agent 读 `https://raw.githubusercontent.com/newcnc-star/learning-git/main/index.json`

## 闸门判据（verify.py 机器拦截，非人工清单）
- frontmatter 8 个必填字段齐全、status 合法、date 格式 YYYY-MM-DD
- 正文含一手源 http(s) URL 与源清单
- ≥2 个三态结论标记（防空壳报告）
- index.json 与 reports/*.md 条目数、路径、raw_url 一致
- 负例实测：空壳报告 BLOCK（3 条）、index 不同步 BLOCK（2 条），均 exit 1

## 失败留痕（不删证据）
- GitHub Actions 自动触发：PAT 与 GitHub 集成无 `workflow` scope（403），降级为一次性脚本触发；workflow 模板备份于工作区 `rebuild-index.yml.backup`
- 本机 git 走代理偶发 502 / TLS -110：push 带 3 次重试；若持续失败改用 GitHub Contents API 直推文件（`api.github.com` 恒定 200，从 `~/.git-credentials` 读 PAT，逐文件 PUT `contents/<path>` 带 sha），绕开 git 通道与代理。2026-12-31 批量入库实测：git 通道全程 TLS -110 / CONNECT 502，Contents API 4 文件全部 201/200 成功，API 读回 index 与本地完全一致；raw 对个别文件偶发超时，验收用 API 读回兜底
- Agent Mail：未开通（`not_bound`），邮箱通道待开通

## 端到端实测记录（2026-12-31）
- 样本：飞书卡片「GitHub优秀开源项目LightRAG：查资料不用翻全库」
- `feishu_pull.py`：19 张新卡片入队，已入库的 Muse 卡片被 origin 去重过滤
- 核实：抓 HKUDS/LightRAG README + arXiv:2410.05779 逐字读透，纠错「数据智能实验室→数据科学实验室」、补成本关键项
- `ship.py`：闸门 PASS（2 份报告 + index），commit `282105c`，推送时遇代理 502 改用 GitHub MCP 通道

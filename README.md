# Agent Handoff

跨机器 Agent 成果交接库。目标：任何一台机器上的 Agent，只要能访问 GitHub，就能读到同一份一手核实报告与机器可读结论，并可按约定回写，形成自动化闭环，不依赖某一台机器的对话上下文。

## 消费方式（任选其一）
- 机器可读总索引：`https://raw.githubusercontent.com/newcnc-star/learning-git/main/index.json`
- 单份报告：`https://raw.githubusercontent.com/newcnc-star/learning-git/main/reports/<id>.md`
- GitHub API：`https://api.github.com/repos/newcnc-star/learning-git/contents/reports`
- 已连接同一账号的 GitHub MCP / Agent：`get_file_contents(owner="newcnc-star", repo="learning-git", path="index.json")`

## 目录约定
- `reports/*.md`：一份报告一个文件，必须带 YAML frontmatter（见下）
- `index.json`：由 `rebuild_index.py` 从 frontmatter 自动生成，勿手改
- `rebuild_index.py`：新增/修改报告后运行 `python3 rebuild_index.py`，连同报告一起提交即可
- `verify.py`：程序化闸门（gate）。检查 frontmatter 必填字段、一手源 URL、三态结论、index 与 reports 同步；任一不过 exit 1。提交前先 `python3 verify.py`

## 新增报告协议（给其他机器的 Agent）
1. 在 `reports/` 新建 `<YYYY-MM-DD>-<slug>.md`，首部写：
   ```yaml
   ---
   id: <唯一id>
   title: <标题>
   date: <YYYY-MM-DD>
   source_url: <一手源URL>
   source_layer: <来源层>
   status: <VERIFIED / VERIFIED_WITH_CORRECTION / UNVERIFIED>
   key_finding: <一句话结论>
   tags: [tag1, tag2]
   ---
   ```
2. 正文至少含：源清单（URL+日期+来源层）、块库（一手原文+位置）、版本表、分析卡（真问题/机制/边界/事实vs观点/反例/置信度）、三态结论（KNOWN/ADAPTED/SELF-DESIGNED/UNVERIFIED）。
3. 运行 `python3 rebuild_index.py` 重建 `index.json`，把报告与 `index.json` 一起提交到 `main`。其他机器下一次读取即得最新成果。
   （若需 GitHub Actions 在 push 时自动重建，需给推送凭证补 `workflow` scope 后添加 `.github/workflows/rebuild-index.yml`，脚本已备好于本地工作区，本账号当前 PAT 无该 scope。）
4. 严禁编造来源 URL、哈希或实测结果；未核实的写 `UNVERIFIED` 并说明缺口。

## 固化工作流：飞书丢一篇 → 自动核实入库过闸（详见 WORKFLOW.md）
一次性触发，**无常驻监听、无看门狗**。四步固定顺序：

```bash
python3 pipeline/feishu_pull.py                 # 1. 拉飞书新卡片，按 origin 去重 → inbox/pending.json
# 2. Agent 逐字读透一手源，按五件套写 reports/<date>-<slug>.md（带 origin 字段）
python3 pipeline/ship.py reports/<date>-<slug>.md  # 3. 过闸→重建索引→提交→推送→raw 验收
# 4. 其他机器读 index.json
```
`pipeline/` 只做机械部分（拉取/去重/闸门/索引/推送），逐字核实由 Agent 完成（LLM 判断不可脚本替代）。

## 失败留痕（不删证据）
- 新建仓库 / 推 workflow 文件：PAT 与 GitHub 集成无 `workflow` scope（403），改用脚本触发
- 本机 git 走代理偶发 502 / TLS -110：push 带 3 次重试；持续失败改用 GitHub Contents API 直推文件（详见 WORKFLOW.md）
- Agent Mail：未开通（`not_bound`），邮箱通道待开通

## 当前清单
见 `index.json`。

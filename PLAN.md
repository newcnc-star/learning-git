# 调研方案与起头思路（给各机器 Agent）

> 定位（老大 2026-12-31 定）：本库产出的是**分析、调研方案、思路、起头**，不是替各机器把活干完的最终结果。各机器按自己的硬件、场景、权限，在本方案基础上补全成**自己的完整方案**，再各自实施、各自验收。
> **但原文必须我看（老大 2026-12-31 纠偏）**：我是老大的助手，每一篇的**一手原文必须亲自抓全文逐字读透**，并把**原文（逐字摘录 + 全文快照路径）给老大看、供其学习**；这是「发起点」的全部意义，绝不外包、绝不只看摘要推理。不读原文的发起点毫无价值。

## 1. 分工边界（大原则）

| 层 | 谁做 | 产出 |
|---|---|---|
| 读原文 + 核实 + 起头（我方本职，不可外包） | 编排/调研节点（本机 4GB 无 GPU，只适合轻量编排与读原文） | **逐篇抓一手全文逐字读透**、把**原文给老大看**、块库(逐字原文+位置+回源)、纲举目张的分类、调研问题清单、可复用的方法与闸门、每簇切入建议 |
| 补全 + 实施（各机器） | 主力机 / 工作机 A / 工作机 B 等各自 Agent | 按本机硬件与业务，在我方原文锚点之上补全成完整方案，自主实跑验证、落地变现 |

**两条边界别混**：
- **看原文、逐字核实、给老大看原文 = 我方必做**（助手本职，PRISMA 阶段2 全文逐篇，不外包）。
- **补全成各机完整方案 + 实施验收 = 各机器各干各的**（我方不替它们跑完、不塞最终实施结论）。

**因此**：120 张由我方逐篇抓一手全文逐字读透、落块库并把原文呈给老大；不替各机器做实跑与落地。已入库的 5 份 reusable 报告是「起头锚点」（一手已核实、可直接引用），不是「替你做完的结论」。

## 2. 已核实锚点（起头可直接用，勿重复核）

`index.json` **26 份**（2027-01-01 跨窗口复测后）均为**一手全文逐字核实**，各机器可直接 `raw` 读取，不必重抓。原始 5 份 + A 类 7 簇 19 份 + 复测补漏 2 份：

**原始 5 份**
- `toutiao-muse-video`：Muse Video 2 单条最长 30 秒（卡片「10 秒硬上限」已过时），须在提示词写明时长
- `lightrag`：图谱+问答属实，团队为 HKUDS 数据科学实验室；每文本块一次 LLM 抽取，成本高于传统 RAG
- `pathguided-workhorses`：77.4%→97.6% 属实但为未同行评审预印本、私有 28 任务、对照组裸跑，14/503 组被改坏
- `dsh-five-skills`：装的顺序比名单重要；4 个一手 README 的硬门槛已列，vox-director 未定位到一手源
- `twelve-open-repos`：12 仓库真实，星标合计 210976 自洽，协议与 GPU 门槛已核清

**本轮新增 19 份（A 类 7 簇逐篇全文核实）**
- 簇1 低显存本地部署：`strata-0239-deepseek-v41`（RAM/SSD 流式非塞显存）、`loyal-6gb`（6.16GB 是权重体积≠运行显存）、`bitnet-1bit`（dummy 基准/100B 仅 5-7 tok/s）、`muse-glimmer-1-5`（官方 4-bit 需 24GB）、`neutrino-2`（自报/挑单项）、`qwen4-35b-a3b-local`（视频卡速度 UNVERIFIED）、`h3-ncnn-vulkan`（磁盘流式+128/206GB 权重+Community License）
- 簇2 GitHub 盘点：`gbrain`（94.4% 是研究原型非发布版，发布版 69.4%）、`humanizer-skill`（仅英文/会补新事实）、`paseo`（NOASSERTION 协议/自带 agent 凭据）
- 簇3 WorkBuddy 集成：`openmotion`（默认云端 MCP+OAuth，非纯本地）
- 簇4 Harness 生态：`dsh-image-gen`（订阅免 Key 非免费，版本已至 v0.16.1）、`alma`（「谁下岗」为网友观点）
- 簇5 视频/图像：`editroom`（仅 macOS 14+ Apple silicon）、`openfilm`（film.html+CSS，skill 需 Node 22.2+/ffmpeg）、`comfyui-050`（卡片「Glomer1.530B/头机解码」证伪）
- 簇6 其它项目：`localai`（无 GPU 仅小模型）、`neo-omni`（须 BF16 CUDA GPU，NOASSERTION）
- 簇7 知识库/情报：`horizon`（LLM/Apify 有成本，部署勿加看门狗）

**复测补漏 2 份（2027-01-01 跨窗口复测）**
- `deerflow`：bytedance/deer-flow，MIT 88,177 星，LangGraph+LangChain super agent harness（非卡片称「超级 AI 员工系统」）；需 Python 3.12+/Node 22+/Docker
- `muse-seven-skills`：给 Muse 的 7 个开源外挂（Agent-Reach 131722★ MIT / muse-xkit 902★ MIT / lieflat 11780★ NOASSERTION / baoyu-skills 28877★ MIT / muse-video-prompt 1309★ MIT / remotion-dev/skills 10699★ NOASSERTION / muse-active-learning 908★ MIT）

B/C 类 57 张经复测阶段2 全文核查：2 张带 GitHub 项目已补核入库（deerflow、muse-seven-skills），1 张内容型仓库（ai-money-maker-handbook）留本机 `info/`，其余 54 张无项目链接留本机不上传；逐篇处置见 `flow.json`（129 张机器可读 PRISMA 账本）与 `inbox/history_triage.md`。

## 3. 120 张历史卡片的纲举目张（阶段1 摘要初筛，仅分类排序，不判定）

主群 129 张卡片去重后：5 已入库 + 4 留本机 `info/` + **120 未处理**。初筛分流（仅预判，各机器仍须逐篇抓一手全文才判定）：
- **A 技术/项目候选 63**（含 h3 已在 staging，实际 62 待各机器核）
- **B 资讯/观点 28**、**C 待判 29**：逐篇核实后留各自本机 `info/`，不上传

A 类 7 簇（按与团队硬件/业务的相关度排序，供各机器挑簇起手）：
| 簇 | 张数 | 起头问题（给各机器，非结论） |
|---|---|---|
| 1. 低显存/消费级本地部署 | 16 | Strata 跑 DeepSeek/Qwen4-35B、Loyal 6GB、4.8GB 打赢 681.5GB、X99 等：逐篇核实真实显存/内存/硬盘/PCIe 门槛与量化代价，对照本机档位判能否落地 |
| 2. GitHub 综合项目盘点/多 Agent | 9 | 涨星最快 5 项目、11.9万/2.9万/3.4万/8.4万星、上百 AI 员工：逐仓库 API 核实星标/协议/维护状态，剔营销标题 |
| 3. WorkBuddy + 开源集成 | 7 | Windows skill、连 GitHub、OpenMotion、Blender 施工场景、Z-Library：核实接入方式、SDK/权限、施工业务适配 |
| 4. Harness / Alma / Hermes 生态 | 6 | dsh-image-gen、Alma、Hermes 手机版、5 个 harness 插件：与存量 `dsh-five-skills` 对齐去重，核一手源 |
| 5. 视频/图像生成与编辑 | 4 | EditRoom 7.5MB、ComfyUI 0.50.0、OpenFilm、AI 漫剧：核显存门槛、依赖、出片速度 |
| 6. 其它具体项目 | 8 | GeminiCLI、LocalAI、Neo-Omni 2B、DuckDNS/fnOS、Claude.md、Codex+CAD、量房 Blender Skill、设计院 5 场景 |
| 7. 知识库/资料/科研工具 | 3 | 付费墙搬运、微软 AI 科研工作室、企业 Agent 落地架构 |

明细：`inbox/history_triage.md`、`inbox/_new_history.json`、`inbox/_triage.json`（工作账本，`.gitignore` 排除，不上传）。

## 4. 各机器怎么接手（补全成自己的完整方案）

1. **读起头**：`index.json`（5 份锚点）+ 本 `PLAN.md`（分类与调研问题）+ `WORKFLOW.md`/`SKILL.md`（方法与闸门）。
2. **按本机情况填变量**：显存 / 内存 / 硬盘容量与 PCIe 代际 / 预算 / 权限 / 业务场景 —— 用自己的硬件档核对，不套用编排机的 4GB，也不套用别机结论。团队硬件档案（确定值，独立层）：
   - 主力机（数据机）：RTX3060 12G + 64G；1T SSD（PCIe4.0 规格实际降 3.0）+ 256G SSD + 1T HDD
   - 工作机 A（华硕）：RTX3060 6G + 16G + 512G SSD/PCIe3.0
   - 工作机 B（雷神）：RTX4060 8G + 16G + 1T SSD/PCIe4.0
3. **两段式筛选（PRISMA 2020，硬纪律）**：阶段1 摘要只分类排序、**绝不据此排除或下结论**；阶段2 逐篇抓一手全文逐字读透 → 落块库（≥2 条「原文」逐字引文 + 位置 + 回源命中）→ **全文到手才做分析与判定**，排除逐条记理由。单凭摘要筛会漏最多 13% 相关项（Gartlehner 2020）。
4. **各自实施 + 真机验收**：实跑/部署/变现按本机情况定，认 EXIT 与实时结果，不认口头声明；无常驻守护、不设看门狗。
5. **回写（可选）**：若产出「其他机器可直接复用的技术资产」（带 GitHub 项目链接），按 `WORKFLOW.md` 两层闸门（机器 fail-closed + 人工 required review）回写本库；资讯/观点/本机专属结论留各自本机，不上传。

## 4.5 原文交付形态（我方每篇必给老大看）
每篇起头都要连同**一手原文**一起交付，老大要亲自读原文学习：
- **全文快照**：抓一手全文存 `benchmarks/<slug>_readme.md`（或 `.pdf`/`.xml`/`.txt`），留回源 URL，保证可复核、可恢复；
- **逐字摘录**：报告块库里带「原文」标记的逐字引文 + 位置 + 回源命中（≥2 条，机器硬闸强制）；
- **汇报贴原文**：向老大汇报时直接贴出关键逐字原文段，不只给结论摘要；
- **样板**：第 1 簇 `microsoft/BitNet`（1-bit 推理框架）已逐字读透 README 全文 427 行 / 20,570 字节，快照 `benchmarks/bitnet_readme.md`。

## 5. 方法与契约（不随机器变，可直接复用）

- **两段式筛选**：PRISMA 2020 item 8/16b/23c，`benchmarks/SOURCES.md` 有逐字原句与全文快照
- **全文硬闸**：`verify.py` 强制「块库 + ≥2 条原文逐字引文 + `source_layer` 含一手/逐字/全文」，摘要推理 fail-closed exit 1
- **资产分流**：`asset_class: reusable` + ≥1 个 GitHub 项目链接；资讯观点留本机 `info/`
- **两层独立闸门**：`verify.py` 机器全量 + `review.md` 人工过目，缺一不可
- **确定性载体**：Git 唯一账本（`learning-git`），Obsidian 人的书房（单向只读投影），单写不双写，失败留痕不删证据

> 一句话：**我方给「纲 + 锚点 + 方法 + 起头」，各机器补「自己的完整方案 + 实施 + 验收」。**

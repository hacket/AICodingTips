# 调研报告：支持多 agent 的个人 AI skill 仓库（Claude Code 为主，兼存 AI 文档）

- 数据日期：2026-10-29（深度调研，22 个 items 全部通过 25/25 字段验证）
- 结果目录：`results/`（22 个 JSON） | 不确定字段总计：57 处

## 目录

1. [Agent Skills 开放标准（agentskills.io）](#agent-skills-开放标准agentskillsio) — 规范仓库 agentskills/agentskills：26.8k stars、1.98k forks（2026-1… | 规范本体极小：6 个 frontmatter 字段 + 一份约 260 行规范…
2. [Claude Code Skills 实现](#claude-code-skills-实现) — Claude Code 高频迭代，当前版本 v2.1.312（2026-10）；skills 相关条目几乎每个 min… | frontmatter 支持 20 个字段（6 规范 + 14 扩展）；ski…
3. [AGENTS.md 标准（给编码 agent 的项目指导文件格式）](#agentsmd-标准给编码-agent-的项目指导文件格式) — 官网仓库 25206 stars / 1931 forks / 185 open issues（2026-10-29 … | 60000+ GitHub 开源项目采用（agents.md 首页口径）；嵌套…
4. [.agents/skills/ 互操作路径约定（项目级 .agents/skills/ 与全局 ~…](#agentsskills-互操作路径约定项目级-agentsskills-与全局-agentsskills-的跨客户端-skill-共享目录) — 生态极活跃（2026-10-29 数据）：vercel-labs/skills 37101 stars（创建 2026… | 项目级 .agents/skills/ 被 24 个 agent 采用（ver…
5. [Cursor Rules 与 Skills（/migrate-to-skills 收敛路径）](#cursor-rules-与-skillsmigrate-to-skills-收敛路径) — 官方文档与 release notes 持续高频更新（2026 年 8-10 月的 release notes 中 s… | Rules 四类（Project .mdc / User / Team / A…
6. [多端 Skill 触发机制差异（Claude / Gemini / Cursor）](#多端-skill-触发机制差异claude-gemini-cursor) — 三端 2026 年均高频迭代：Claude Code skills 文档与 plugin eval 持续更新；Gemi… | 本文覆盖 3 个重点端（Claude Code、Gemini CLI、Curs…
7. [skills.sh + vercel-labs/skills（npx skills）](#skillssh-vercel-labsskillsnpx-skills) — 仓库 vercel-labs/skills 2026-01-14 创建，2026-10-29 查证：37,101 st… | CLI 支持 79 个 coding agent（README 表述为 Ope…
8. [Claude Code Plugins & Marketplace](#claude-code-plugins-marketplace) — 官方功能随 Claude Code 高频迭代：plugins 与 marketplace 于 2025-10 前后引入… | 一个 plugin 可打包的组件：skills、agents（subagent…
9. [claude.ai Skills 同步 + Skills API（云端三条分发通道）](#claudeai-skills-同步-skills-api云端三条分发通道) — 官方功能持续高频迭代：Skills API 于 2025-10-02 以 beta 头 skills-2025-10-… | 三条云端通道各自的容量与限制：1) claude.ai 网页上传——个人级 s…
10. [第三方 skill 目录站与 awesome 集合（发现渠道）](#第三方-skill-目录站与-awesome-集合发现渠道) — 2026-10-29 经 GitHub API 查证：anthropics/skills 184,683 stars、… | skills.sh：页面内嵌数据显示 totalSkills 9,911、全站…
11. [anthropics/skills（Anthropic 官方 Agent Skills 示例库）](#anthropicsskillsanthropic-官方-agent-skills-示例库) — 184,683 stars、21,841 forks、1,445 个 open issues（2026-10-29 G… | 19 个 skill 目录 + spec/（1 个规范指针文件）+ templ…
12. [obra/superpowers（多端 agentic skills 框架与软件开发方法论）](#obrasuperpowers多端-agentic-skills-框架与软件开发方法论) — 308,089 stars（2026-10-29 查询，与任务描述 307k 吻合）、27,401 forks、369… | skills/ 源目录 15 个 skill；全仓 231 个文件：tests…
13. [addyosmani/agent-skills：生产级工程 skill 包（25 个覆盖软件生命周…](#addyosmaniagent-skills生产级工程-skill-包25-个覆盖软件生命周期全流程的-skill-命令personashooksevals-多-harness-适配目录个人维护仓库的工程化上限样板) — GitHub 第一梯队的个人 skill 仓库：111,641 stars / 11,673 forks / 143 … | 重工程量级，全仓 323 文件：skills/ 25 个（24 个生命周期 s…
14. [kepano/obsidian-skills：Obsidian 官方格式的 Agent Skill…](#kepanoobsidian-skillsobsidian-官方格式的-agent-skills-集合docs-as-skill-轻量标杆6-个-skill26-个文件约-44kb仓库零厂商适配) — 50,381 stars / 3,559 forks / 74 个 open issues / 242 watcher… | 极轻量：全仓 26 个文件、约 44KB、无代码依赖（GitHub langu…
15. [vercel-labs/agent-skills（Vercel 官方 Agent Skills 库）](#vercel-labsagent-skillsvercel-官方-agent-skills-库) — 2026-10-29 查证：33,200 stars、2,906 forks、190 个 open issues；20… | 9 个 skill 目录（skills/ 下 328 个文件）：vercel-…
16. [垂直领域 skill 库模式（领域聚焦型 Agent Skills 库）](#垂直领域-skill-库模式领域聚焦型-agent-skills-库) — 2026-10-29 查证三家标杆：K-Dense-AI/scientific-agent-skills 55,242… | K-Dense：177 个 skill，仓库 3,497 个文件（skills…
17. [sickn33/agentic-awesome-skills（AAS / AAS Core）：2,…](#sickn33agentic-awesome-skillsaas-aas-core2877-个-skill-的多端直装大库-catalog-发现-agent-自选-skill控制平面本地-mcp-目录aas-stackjson-期望状态清单plan-预览三件套487k-stars) — 48,722 stars / 7,075 forks / 5 个 open issues（2026-10-29 gh … | 超大：2,877 个 skill（全部为 skills/<id>/SKILL.…
18. [中文 skill 生态现状（2026-10 全景）：'翻译项目 + 垂直单点爆发'为主流，'持续维…](#中文-skill-生态现状2026-10-全景翻译项目-垂直单点爆发为主流持续维护的中文原创通用-skill-库仍是空白国产-agentqwen-codekimi-codeopenclaw已原生接入-skills-生态与-aicodingtips-的中文定位是真互补而非红海) — 头部中文仓库 star 量级已可观但普遍'爆发后停更'（2026-10-29 gh api 数据）：vinvcn/ma… | 翻译类：mattpocock 27 个 skill 全量中文、everythi…
19. [vercel-labs/skills 兼容矩阵（skills CLI 的 agent 能力分层表，…](#vercel-labsskills-兼容矩阵skills-cli-的-agent-能力分层表docsagentsmd) — 2026-10-29 查证：承载矩阵的 vercel-labs/skills 仓库 37,101 stars、3,19… | 安装路径表现列 84 个 agent 条目（含 Qoder CN、Trae C…
20. [openai/codex external-agent-migration（Codex 内置外部 …](#openaicodex-external-agent-migrationcodex-内置外部-agent-配置导入用户入口-import) — 2026-10-29 查证：openai/codex 仓库 131,544 stars、20,780 forks、25… | crate 本体 35+ 个 Rust 源文件（detect/、session…
21. [skill-creator 评测体系 + claude plugin eval：Anthropic…](#skill-creator-评测体系-claude-plugin-evalanthropic-官方两条互补的-skill-质量评测路径前者是-anthropicsskills-内-skill-creator-的交互式人机回环评测evalsjson-闭环双版本盲测description-触发率调优后者是-claude-code-cli-内置的声明式评测套件命令case-目录-graders-评分-非零退出码-ci-门禁) — anthropics/skills 仓库 184,690 stars、最近 push 2026-10-28（2026-… | skill-creator 为单个 skill 但体积可观：SKILL.md …
22. [/skill-doctor + /doctor prompt-audit：Claude Code …](#skill-doctor-doctor-prompt-auditclaude-code-内置的-skill-常驻-context-成本体检与指令文件审计工具组前者报告每个已加载-skill-的-context-占用与实际使用率供裁剪后者审计-claudemdskillscommands-等指令面里为旧模型写的过时提示模式供清理) — Claude Code CLI 高频迭代中（本机 2.1.310，2026-10）：2.1.221 claude-ap… | 两个命令级工具，无独立目录；知识层仅 claude-api/shared/pr…

## 1. Agent Skills 开放标准（agentskills.io）

### 基本信息

**name**: Agent Skills 开放标准（agentskills.io）

**owner**: 最初由 Anthropic 开发（2025-10-16 随 Claude 功能发布，2025-12-18 正式发布为开放标准并上线 agentskills.io），现存放于独立 GitHub 组织 agentskills（agentskills/agentskills 仓库），日常治理仍由 Anthropic 团队主导（Client Showcase 收录与 logo 请求由 Anthropic 审核），未移交基金会；社区通过 GitHub Discussions、Issues 与官方 Discord 参与贡献

**activity**: 规范仓库 agentskills/agentskills：26.8k stars、1.98k forks（2026-10-29 查询），建仓 2025-12-16，最近代码 push 2026-08-09，issue 活跃（106 open）；文档站 agentskills.io 与官方 Discord 持续运营（2026-10 新开官方 Discord，公告见 discussions/273）；关联官方示例库 anthropics/skills 184.7k stars、21.8k forks、更新至 2026-10-28；第三方生态 vercel-labs/skills 37.1k stars、更新至 2026-10-29

**scale**: 规范本体极小：6 个 frontmatter 字段 + 一份约 260 行规范文档 + skills-ref 参考库；官方 Client Showcase 收录 46 个兼容客户端；第三方 CLI vercel-labs/skills（npx skills）支持安装到 80 个 agent；官方示例库 anthropics/skills 含 19 个 skill 目录

### 格式规范

**dir_structure**: skill 即一个目录，SKILL.md 必需（YAML frontmatter + Markdown 正文）；约定可选目录：scripts/（自包含可执行代码）、references/（按需加载的参考文档，如 REFERENCE.md、领域文件）、assets/（模板/图片/查表数据）；允许任意附加文件与目录；name 字段必须与父目录名一致；文件引用用相对路径且保持一层深度、避免深层引用链

**frontmatter_fields**: 共 6 个字段（2 必填 + 4 可选）：
【必填】
1. name：1-64 字符；仅小写字母数字与连字符；不得以连字符开头/结尾、不得连续连字符；必须与父目录名一致（如 pdf-processing）
2. description：1-1024 字符；需同时说明做什么与何时使用，并包含帮助 agent 识别相关任务的关键词；这是触发的唯一依据
【可选】
3. license：许可证名或指向内嵌许可文件的引用（如 'Proprietary. LICENSE.txt has complete terms'）
4. compatibility：1-500 字符；环境要求（目标产品、系统包、网络访问等）；官方注明大多数 skill 不需要此字段
5. metadata：string→string 自由键值映射，供客户端存放规范外属性；官方建议键名加前缀避免冲突（示例即放 author 与 version）
6. allowed-tools：空格分隔的预批准工具串（如 'Bash(git:*) Bash(jq:*) Read'）；标注为实验性，各端支持程度不一
规范哲学：刻意极简，CONTRIBUTING 明言'往规范里加东西远比删容易'，新增字段门槛极高；扩展需求引导进 metadata 而非新字段

**description_style**: description 是唯一跨端通用触发依据，启动时仅加载 name+description（官方实现指南给出每 skill 约 50-100 tokens 的常驻预算）；官方优化指南要点：用祈使句开头（'Use this skill when...'）；描述用户意图而非内部实现；宁可'过分主动'——显式列出适用场景，包括用户没点名领域的情形（'even if they don't explicitly mention CSV'）；几句话到一小段即可，硬上限 1024 字符；反例 'Helps with PDFs.'；关键洞察：agent 通常只为超出自身能力边界的任务（陌生 API、领域流程、罕见格式）查 skill，单步简单请求即使描述匹配也不触发

**spec_conformance**: 只用 6 规范字段的 skill 可原样分发到所有渠道：Claude Code 任意层级（全部接受 6 字段无需修改）、claude.ai 网页上传、Anthropic Skills API、package_skill.py 打包（anthropics/skills）、以及全部 46 个 showcase 客户端与 npx skills 覆盖的 80 个 agent；反向不成立：在第 7 个字段（如 argument-hint）出现在 claude.ai 上传/API/package_skill 路径时直接硬报错（'Unexpected key(s) in SKILL.md frontmatter ... Allowed properties are: allowed-tools, compatibility, description, license, metadata, name'），而非忽略；其它客户端实现普遍宽松解析（警告不阻断，见 feature_degradation），但跨端分发最稳做法是 frontmatter 只写 6 字段

### 兼容性

**agent_support_matrix**: 参照 vercel-labs/skills 兼容矩阵（docs/agents.md，2026-10 版），四层能力分层：
第 1 层 basic（SKILL.md + 渐进披露）：全部 18 个被测 agent 支持——OpenCode、OpenHands、Claude Code、Cline、CodeBuddy、Codex、Command Code、Kiro CLI、Cursor、Antigravity、Roo Code、GitHub Copilot、Amp、OpenClaw、Neovate、Pi、Qoder、Zencoder 全 Yes
第 2 层 allowed-tools：多数支持（Claude Code、Codex、Cursor、Cline、Gemini CLI、Copilot、Amp 等均 Yes；Kiro CLI、Zencoder 为 No）
第 3 层 context: fork：仅 Claude Code 支持（其余全 No）
第 4 层 hooks：仅 Claude Code、Cline、Command Code、Kiro CLI 支持
广度上，官方 Client Showcase 另收录 46 端（ChatGPT & Codex、Gemini CLI、VS Code、GitHub Copilot、Cursor、Junie、Goose、OpenCode、Databricks、Tabnine、TRAE、Spring AI 等）；结论：basic 层是可移植底线，fork/hooks 属 Claude Code 专属设计依据

**install_path_mapping**: 官方实现指南（adding-skills-support）推荐双路径扫描：自有序目录 + 跨端约定目录。跨端约定：项目级 .agents/skills/、全局 ~/.agents/skills/——Amp/Replit/Universal、Cline、Codex、Cursor、Gemini CLI、GitHub Copilot、OpenCode、Kilo Code、Droid 等均采用；规范本身不约束 skill 目录位置，只定义目录内部内容，但明确承认 .agents/skills/ 已成为广泛采用的事实约定，且建议部分实现同时扫描 .claude/skills/ 以兼容存量；各端自有序目录举例：Claude Code .claude/skills/ 与 ~/.claude/skills/、Windsurf .windsurf/skills/、Goose .goose/skills/、Copilot 全局 ~/.copilot/skills/、Gemini CLI 全局 ~/.gemini/skills/、OpenCode 全局 ~/.config/opencode/skills/、Codex 全局 ~/.agents/skills/

**feature_degradation**: allowed-tools 是规范内唯一的实验性字段，各端支持不一（vercel 矩阵中 Kiro CLI、Zencoder 不支持）；Claude Code 专属能力（when_to_use、model、effort、context:fork、hooks、disable-model-invocation、user-invocable、paths、${CLAUDE_SKILL_DIR}、正文 ! 动态注入与 @ 文件引用）在纯规范端被忽略或按字面文本处理；官方宽松校验建议（实现端 fallback 行为）：name 与目录名不一致或超 64 字符仅告警仍加载；description 缺失/为空则跳过该 skill（披露必需）；YAML 完全不可解析跳过并记日志；对含冒号等'技术性无效'YAML 建议加引号重试以提高跨端兼容；宽容哲学：外观问题不阻断加载，诊断记录后呈现给用户

**trigger_mechanism**: 规范定义两级触发：模型驱动激活（主流实现不做 harness 侧关键词匹配，靠模型读 catalog 自行判断；两种落地模式——文件读取激活：模型用现有 file-read 工具读 catalog 中列出的 SKILL.md 路径，最简最通用；专用工具激活：注册 activate_skill 工具，可做权限、consent 确认、埋点、防幻觉枚举约束）与用户显式激活（斜杠 /skill-name 或 $mention，由 harness 拦截注入）；过滤规则：被禁用/无权限/设置 disable-model-invocation 的 skill 应从 catalog 整体隐藏而非加载时拦截；无 skill 时完全省略 catalog 不留空块；各端差异：Claude Code 自动+/斜杠、Gemini CLI 需 consent 确认、Cursor 走 Custom Mode；description 是唯一跨端通用触发依据（详见 description_style）

### 分发与安装

**install_methods**: npx skills add <owner/repo>（vercel-labs/skills CLI，交互选择 skill 与目标 agent，装进 80 agent，-g 装全局，--skill 与 -a 可指定）；skills.sh 目录站发现（npx skills find）；git clone 到目标目录；symlink（Claude Code 明确支持 skill 目录为符号链接）；package_skill.py 打包（anthropics/skills）走 claude.ai 网页上传或 Skills API；claude.ai 账号启用后自动同步到终端

**update_mechanism**: npx skills check 检查更新、npx skills update 更新，skills-lock.json 记录已装来源、experimental_install 可恢复；claude.ai 账号 skill 云端改动会话内自动同步到终端（v2.1.273+）；手动 git pull 或重装

### 内容组织

**taxonomy**: 规范不规定分类方式；anthropics/skills 官方示例库按用途平铺 19 个 skill 目录（文档处理 docx/pptx/xlsx/pdf、创作 canvas-design/algorithmic-art/theme-factory、开发 mcp-builder/claude-api/webapp-testing、沟通 internal-comms/slack-gif-creator、元技能 skill-creator 等）；社区仓库多按领域或 harness 分目录；对本仓库的启示：领域聚焦的平铺 + 少量子类即可，无需深层级

**docs_vs_skills**: 边界判据（依据规范与官方最佳实践）：
【适合做 skill】需要 agent 在恰当时刻自动加载并影响执行的过程性知识——规范定位即'把程序性知识与公司/团队/用户上下文打包成可移植、版本化、按需加载的目录'：领域专长（法务流程、数据分析管线、品牌规范）、可重复工作流（多步任务变一致可审计的流程）、跨产品复用的指令；切分依据是渐进披露三级预算：metadata 约 100 tokens（常驻）→ SKILL.md 正文建议 <5000 tokens 且 <500 行（激活时）→ scripts/references/assets 按需（执行时），超预算内容下放到 references/
【保持文档形态】一次性参考、以人类阅读为主、无需 agent 主动执行的内容；或作为 skill 的 references/ 供按需读取；obsidian-skills 等 docs-as-skill 轻量案例证明整本文档也可做成 skill，但代价是常驻 metadata + 触发质量依赖 description
【实操判别】问两个问题：这段内容是否需要在正确时机自动进入 agent 上下文？是否值得为它维护触发描述与评测？两者皆否则留在 docs

**readme_index**: 规范无 README 要求；skill 目录树的扫描规则是'含 SKILL.md 的子目录才算 skill'，README.md 等非 skill 文件被忽略；发现渠道靠外部目录站（skills.sh）、Client Showcase、awesome 集合，而非仓库内索引

### 质量与维护

**validation**: 官方提供 skills-ref 参考库（Python，随 agentskills/agentskills 发布，明确标注'仅供演示、勿用于生产'）：skills-ref validate ./my-skill 校验 SKILL.md frontmatter 与全部命名约定；skills-ref read-properties 输出 skill 属性 JSON；skills-ref to-prompt 生成 <available_skills> catalog XML；实现端应配合宽松校验策略（warn 但加载，见 feature_degradation）；Claude 生态另有 claude plugin validate 可校验裸 skills 目录（见 claude-code-skills 条目）

**evals**: 官方评测方法论（agentskills.io/evaluating-skills + skill-creator 插件）：
1. 用例设计：evals/evals.json 存测试用例（prompt + expected_output + 可选 files），2-3 例起步；提示词要多样化——正式/口语/带错别字、点名领域/只描述需求不点名、简短/带路径上下文、单步/多步，必含边界用例
2. 双版本对照：每用例跑 with_skill 与 without_skill 各一次（干净上下文隔离，支持 subagent 的环境天然隔离），工作区按 iteration-N/eval-名/{with_skill,without_skill}/{outputs,timing.json,grading.json} 组织，benchmark.json 汇总；这即'双版本盲测'的标准做法
3. 触发率专项（optimizing-descriptions）：约 20 条标注 should_trigger 的查询（8-10 正 + 8-10 负），负例重点做'近误'——共享关键词但实际需要不同能力的请求（如 CSV 分析 skill 的负例'写脚本把 csv 逐行导入 postgres'），逐条实测 skill 是否被调用后迭代 description
4. Claude 生态另有 claude plugin eval（独立格式，与 skill-creator 的 evals.json 互不读取）

**health_check**: 标准层面无官方体检工具；各端自带：Claude Code /skill-doctor（v2.1.252+，报告每个 skill 常驻 context 成本与实际使用频率、给出关闭建议）与 /skills 菜单（按 t 排序 token 数）；常驻成本的根本控制靠三级披露设计——catalog 每条 50-100 tokens，几十个 skill 也不至于撑爆基础上下文；skill 内容在上下文压缩时应豁免剪枝（实现指南第 5 步）

**versioning**: 规范文档本身无版本号，随 agentskills/agentskills 仓库 main 分支演进；许可：代码 Apache-2.0、文档 CC-BY-4.0；skill 自身版本放 metadata.version（规范示例即此用法，需字符串形式）；无 semver 承诺——CONTRIBUTING 明言仍在迭代核心规范，暂不接受大规模架构改动提案；skills-ref 尚未定方向、暂不接受代码贡献

### 迁移方案

**commands_to_skills**: 规范本身没有 commands 概念（只有 skill 一种形态，无斜杠命令层）；commands 并入 skills 是 Claude Code 的实现行为（.claude/commands/*.md 与同名 skill 等价生效），规范侧无需关心，详见 claude-code-skills 条目

### 自动化

**toolchain**: npx skills init <name> 官方推荐脚手架（生成 SKILL.md 模板）；skills-ref（validate/read-properties/to-prompt 三命令 + Python API）；anthropics/skills 的 skill-creator 插件（创建-评测-迭代闭环，见 evals）与仓库根 template/ 模板目录；其它端脚手架（Cursor /create-skill、Codex external-agent-migration 互转工具）见相关条目

**ci_gate**: 规范官方库无 CI 方案；实践做法：skills-ref validate 进 CI 校验 frontmatter 合规；Claude 生态用 claude plugin eval 以非零退出码 gate（--threshold 阈值、--trust-plugin、--json 落盘，退出码 0 过/1 失败/2 部分运行），详见 claude-code-skills 条目

**不确定字段**（deep 阶段如实标注，未编造）:
- migration_path

---

## 2. Claude Code Skills 实现

### 基本信息

**name**: Claude Code Skills 实现

**owner**: Anthropic（Claude Code 内置功能；遵循 Agent Skills 开放标准并在其上做私有扩展）

**activity**: Claude Code 高频迭代，当前版本 v2.1.312（2026-10）；skills 相关条目几乎每个 minor 版本都有增强（changelog 中数百条 skill 相关记录）；官方文档 code.claude.com/docs/en/skills 约 12 万字符且持续更新；skills 功能自 2025 年 v2.0.20 引入以来已发展一年

**scale**: frontmatter 支持 20 个字段（6 规范 + 14 扩展）；skill 安装位置 7 层（企业/个人/项目/嵌套/附加目录/插件/claude.ai 同步）；内置 bundled skills 一批（/doctor、/code-review、/batch、/debug、/loop、/claude-api、/verify、/simplify、/run-skill-generator、dataviz、plugin-authoring、artifact-capabilities 等，命令参考中以 Skill 标注）；一条消息可链用至多 6 个 skill

### 格式规范

**dir_structure**: 目录内部遵循开放标准：SKILL.md 必需 + scripts/references/assets 约定目录，支持 symlink（多位置指向同一目标只加载一次）。安装位置层级：Enterprise（managed settings 目录内 .claude/skills/，全组织生效）、Personal（~/.claude/skills/，本机全部项目）、Project（.claude/skills/，提交进仓库团队共享）、Nested（子目录 .claude/skills/，monorepo 中 Claude 接触该目录文件时加载，父目录向上搜索至仓库根）、--add-dir 附加目录（连同其 .claude/commands 与 .claude/agents）、Plugin（插件内 skills/，命名空间 /plugin-name:skill-name）、claude.ai 账号（同步至 ~/.claude/skills/synced/）。保留名：synced（claude.ai 下载专用）、anthropic-skills（同步 skill 全名命名空间）。同名优先级：enterprise > personal > project；skill 胜过 .claude/commands 同名文件；本地 skill 覆盖 bundled/built-in 命令但不覆盖其别名；插件 skill 与本地共存（带前缀）；同步 skill 短名冲突时让位仅以 /anthropic-skills:name 运行

**frontmatter_fields**: 共 20 个字段（全部可选，仅 description 为推荐项）。字段名一律小写连字符，唯一例外 when_to_use 用下划线；无法识别的字段静默忽略不报错；YAML 解析失败时 skill 仍加载但字段全空；frontmatter 起始 --- 必须是文件首行。
【6 规范字段】name（/菜单命令名，默认取目录名）、description（推荐；省略则取正文第一个非空行；Claude 依据它决定何时自动应用）、license（接受但不生效）、compatibility（≤500 字符，接受但不生效）、metadata（自由键值映射，工具自读，Claude Code 不动作；非 map 值被丢弃）、allowed-tools（技能激活的当回合免权限确认工具授权，下一回合清除；空格/逗号分隔或 YAML 列表）
【14 个 Claude Code 扩展字段】when_to_use（附加触发语境：触发短语、示例请求；与 description 合并在 skill 列表截断于 1536 字符）、argument-hint（补全时的参数提示，如 [issue-number]）、arguments（命名位置参数，$name 在正文中替换）、disable-model-invocation（true=禁止 Claude 自动加载，仅 /name 手动触发；同时阻止 subagent 预载与定时任务触发）、user-invocable（false=仅 Claude 可调，从 / 菜单隐藏，适合背景知识类）、disallowed-tools（技能活跃期从工具池移除的工具，如自治循环禁 AskUserQuestion；v2.1.152+）、model（技能活跃期模型覆盖，回合结束恢复；接受 /model 取值或 inherit；配合 context:fork 则设 fork subagent 模型）、effort（覆盖会话 effort 级别：low/medium/high/xhigh/max，v2.1.80+）、context（fork=在独立子代理上下文运行，v2.1.0+）、agent（fork 时指定 subagent 类型）、background（fork 时是否后台运行，默认 true）、hooks（调用时注册、余下会话持续生效的钩子；每源上限 1024 个钩子/16384 matcher 字符；支持 once 选项）、paths（glob 限定：仅当工作文件匹配时才自动激活）、shell（bash 或 powershell，控制正文内联命令解释器）。
.claude/commands/ 旧命令文件接受除 name 与 paths 外的同一套字段

**description_style**: 与 when_to_use 合计在 skill 列表中截断于 1536 字符，关键用例必须放最前；描述'做什么+何时用'供 Claude 决策，触发词与示例请求类内容放 when_to_use；正文中角括号会显示为 &lt;/&gt；与开放标准的 description 写法兼容（祈使句、自含关键词、场景显式列出），跨端分发时把 when_to_use 内容并回 description 即可保持等价触发

**spec_conformance**: Claude Code 是标准的超集实现：接受全部 20 字段，仅用 6 规范字段的 skill 无需修改即可加载；反向受限——含任何扩展字段的 skill 走 claude.ai 上传、Skills API、package_skill.py 打包时直接硬报错（允许属性仅 allowed-tools/compatibility/description/license/metadata/name 六个）；正文专属能力（! 动态注入、@ 文件引用）在 claude.ai 会话与 API 中不生效；其它 agent（Codex/Cursor 等读 .agents/skills 或 .claude/skills）对扩展字段忽略不报错；结论：跨端分发的 skill frontmatter 只写 6 字段，Claude Code 专属增强按需取舍

### 兼容性

**agent_support_matrix**: 在 vercel-labs/skills 四层兼容矩阵中，Claude Code 是唯一全层支持的 agent：basic（SKILL.md+渐进披露）Yes、allowed-tools Yes、context: fork Yes（矩阵中唯一）、hooks Yes（与 Cline、Command Code、Kiro CLI 并列少数）；对照：Codex/Cursor/Copilot/Gemini CLI 等支持 basic+allowed-tools，不支持 fork 与 hooks；OpenCode/OpenHands 等多数端仅 basic；这决定了跨端 skill 的能力分层设计——基础指令全端可用，fork/hooks 类增强只对 Claude Code 生效

**install_path_mapping**: Claude Code：项目 .claude/skills/、全局 ~/.claude/skills/、企业 managed-settings 内 .claude/skills/、插件内 skills/、同步 ~/.claude/skills/synced/；跨端约定：项目 .agents/skills/、全局 ~/.agents/skills/（Codex、Cursor、Cline、Gemini CLI、GitHub Copilot、OpenCode、Amp、Kilo、Droid 等共用）；其它端自有路径：Windsurf .windsurf/skills/、Goose .goose/skills/、Copilot 全局 ~/.copilot/skills/、Gemini CLI 全局 ~/.gemini/skills/；npx skills add 一次装多端（-a 多选），单源多端最省事

**feature_degradation**: Claude Code 专属能力在他端的行为：when_to_use/model/effort/argument-hint/arguments/paths/shell/user-invocable/disable-model-invocation 等扩展字段被其它端忽略（宽松解析不报错）；allowed-tools 为规范实验字段，各端支持不一（Kiro CLI、Zencoder 不支持）；context:fork、hooks、${CLAUDE_SKILL_DIR} 变量、正文 ! 动态上下文注入与 @ 文件引用是 Claude Code 专属；同步 skill 在非本机会话中 ! 命令行与 ${CLAUDE_PROJECT_DIR}/${CLAUDE_SESSION_ID} 以字面文本到达模型（v2.1.228+ 规则）；claude.ai 渠道正文注入功能不生效

**trigger_mechanism**: 双通道：自动触发（Claude 依据 description+when_to_use 判断任务相关性后加载，paths 字段可限定文件范围）与手动触发（/name 斜杠菜单，支持参数补全与一条消息链用至多 6 个 skill）。控制开关三件套：disable-model-invocation: true（仅人工）、user-invocable: false（仅模型）、skillOverrides 设置（off 双藏、user-invocable-only 藏模型、name-only 折叠描述），/skills 菜单内 Space 即可切换可见性。本地同名 skill 覆盖 bundled 命令（不覆盖别名）。跨端通用写法：自动触发完全依赖 description（Gemini CLI 需 consent 确认、Cursor 走 Custom Mode），故触发关键信息应写在 description 内而非 when_to_use

### 分发与安装

**install_methods**: 手动创建目录（mkdir + SKILL.md）；npx skills add <repo> -a claude-code；插件市场（/plugin install，skill 随插件命名空间 /plugin:skill）；git clone 或 symlink；claude.ai 账号启用 skill 后自动同步到终端（单向下载：云端→本地，本地改动会被下次同步覆盖，关闭用 syncClaudeAiSkills: false）；skill 目录加 .claude-plugin/plugin.json 可直接被当插件加载（<name>@skills-dir）；/run-skill-generator 与 /verify 会把构建配方自动写为项目 skill

**update_mechanism**: 插件 autoupdate（FORCE_AUTOUPDATE_PLUGINS 环境变量可强开）；npx skills check/update（skills-lock.json 记录）；claude.ai 同步 skill 会话内热更新（发现云端增改删自动应用，v2.1.273+；CLAUDE_CODE_SYNC_SKILLS=1 让非交互跑也等待下载）；本地 skill 热重载（v2.1.0+ watch .claude/skills，新建顶层目录需 /reload-skills）；无内置版本更新通道，靠 git/包管理器

### 内容组织

**taxonomy**: 官方实现无目录分类层，bundled skills 按功能平铺；内容采用二分法组织：Reference content（知识型：规范、模式、风格指南、领域知识，inline 运行于当前上下文）与 Task content（任务型：部署/提交/代码生成等步骤化指令，常配 disable-model-invocation: true + context: fork 手动直呼）；对本仓库的映射：Prompt Engineering/ 各类别天然对应 task skill，ClaudeCode/ 指南类内容偏 reference skill

**docs_vs_skills**: 官方二分判据（Types of skill content）：
【Reference skill】给 Claude 补充应用到当前工作的知识——规范、模式、风格指南、领域知识；inline 运行以便与对话上下文并行使用；可加 user-invocable: false 隐藏 / 菜单（如 legacy-system-context 解释旧系统，Claude 该知道但 /legacy-system-context 不是有意义的用户动作）
【Task skill】给 Claude 特定动作的分步指令——部署、提交、代码生成；通常希望 /skill-name 直呼而非让 Claude 自行决定，配 disable-model-invocation: true，复杂流程加 context: fork 隔离上下文
【保持文档/CLAUDE.md 的内容】项目约定与一次性参考；CLAUDE.md 过大时 /doctor prompt-audit 会审计并建议把过程性内容迁入 skills；纯静态人类文档不强行 skill 化
判别口诀：要'被自动知道'做 reference，要'被精确执行'做 task，两者都不要就留文档

**readme_index**: 无 README 索引机制；运行时发现靠 / 菜单（name+description+参数提示）与 /skills 列表（可过滤、按 t 排 token 数、Space 切换可见性、标注来源分组如 claude.ai sync）；/context 显示 skills 分组与常驻 token 成本；仓库层面靠 README/目录站（skills.sh）做静态索引

### 质量与维护

**validation**: claude plugin validate：v2.1.233 起可直接校验裸 .claude/skills 目录，报告 frontmatter 解析失败等语法/模式错误；skill-creator 插件（anthropics/skills 官方）引导式创建与改进；/doctor 诊断安装与配置问题；标准侧另有 skills-ref validate；frontmatter 常见坑：起始 --- 不在首行则整文件当正文、YAML 解析失败静默丢字段、description 含未加引号冒号会解析失败

**evals**: 两套评测体系：
1. skill-creator 插件（面向会话内单 skill 迭代）：evals/evals.json 用例（prompt+expected_output）→ 干净上下文并行跑 with_skill/without_skill 双版本对照（subagent 天然隔离，即双版本盲测）→ eval-viewer/generate_review.py 生成可视化评审 + 定量指标 → 按反馈重写 skill 再迭代（工作区 iteration-N 组织，timing.json/grading.json/benchmark.json 由过程产出）；description 触发率调优：写约 20 条 should_trigger 标注查询（8-10 正例 + 8-10 近误负例）实测是否触发后改写
2. claude plugin eval（面向插件/skill 的 CI 化评测）：cases×runs 双臂跑（with 插件 vs 无插件基线），六类 grader——regex/tool_used/tool_order/file_exists 免费走 transcript，llm/baseline 调判官模型（--judge-model 可指定）；报告 with-减-without 的 delta 但不影响退出码；两套工具用例文件互不兼容

**health_check**: /skill-doctor（v2.1.252+）：报告每个 skill 常驻 context 成本与实际使用频率，找出该关的 skill；/skills：列表 + 按 t 排 token + 切换可见性；/context：skills 分类 token 可视化；/doctor prompt-audit（v2.1.283+）：审计 CLAUDE.md 指令、建议把过程性内容迁入 skills；claude.ai 同步 skill 可在云端开关或 syncClaudeAiSkills: false 整体停用；成本控制本质仍是渐进披露：常驻只有 description（1536 字符截断）

**versioning**: skill 本身无内置版本机制（可自放 metadata.version）；能力随 Claude Code 版本演进，关键节点：v2.0.20 引入 skills（2025-10）、v2.0.43 subagent 可预载 skills、v2.1.0 热重载 + context:fork + agent 字段 + frontmatter hooks、v2.1.69 ${CLAUDE_SKILL_DIR}、v2.1.80 effort 字段、v2.1.152 disallowed-tools、v2.1.228 同步 skill frontmatter 规则、v2.1.252 /skill-doctor、v2.1.273 终端同步 claude.ai skill；插件有自身版本与 autoupdate

### 迁移方案

**migration_path**: commands 迁移零成本：.claude/commands/ 老格式永久有效，不必迁移；官方建议新写一律用 skill（多出资源目录、调用方控制、自动加载三样能力）。升级路径：为命令建同名 skill 目录迁入正文 → 补 description/when_to_use → 按需加 allowed-tools（免确认）与 arguments（参数化）；同名时 skill 优先于命令文件，平滑切换。对本仓库：Prompt Engineering/ 的可执行 prompt 模板适合转 task skill（加 disable-model-invocation: true 保手动直呼），ClaudeCode/ 指南类内容拆 reference skill 供自动加载，长文放 references/ 控制激活预算（SKILL.md 建议 <500 行）

**commands_to_skills**: 官方文档开篇即声明：'Custom commands have been merged into skills'——.claude/commands/deploy.md 与 .claude/skills/deploy/SKILL.md 都产生 /deploy 且行为一致，同名等价生效。等价关系细节：命令文件支持同一套 frontmatter 但不含 name（命令名来自文件名）与 paths（无目录概念）；子目录命令 frontend/component.md → /frontend:component 的旧规则保留；skill 相对命令的增量能力：支持文件目录（scripts/references）、frontmatter 控制调用方（谁能触发）、Claude 自动按相关性加载；冲突时 skill 胜出；bundled /verify 被项目同名 skill 替换属预期行为

### 自动化

**toolchain**: skill-creator 插件（anthropics/skills 官方，创建/评测/description 优化闭环）；/run-skill-generator 与 /verify：自动把'如何跑起本项目'的配方记录为项目 skill；npx skills init 脚手架；claude plugin validate / claude plugin eval CLI；Codex 的 external-agent-migration 可反向导入 Claude skills；migrate 类工具（Cursor /migrate-to-skills 等）见相关条目

**ci_gate**: claude plugin eval 以退出码做 CI 门禁：0=全部用例达到 --threshold 阈值且无其它失败；1=有用例低于阈值/用例文件加载失败/未找到用例/运行未能启动/目录未信任且未传 --trust-plugin/选项非法；2=部分运行（--max-cost-usd 成本上限或凭证问题，results.json 仍写出 partial: true）。官方 CI 配方：claude plugin eval . --trust-plugin --json（结果落盘）--threshold 阈值 --max-cost-usd 上限，pin 两个模型保证分数跨次可比；with-减-without delta 只报告不改变退出码

---

## 3. AGENTS.md 标准（给编码 agent 的项目指导文件格式）

### 基本信息

**name**: AGENTS.md 标准（给编码 agent 的项目指导文件格式）

**owner**: 由 OpenAI 联合 Amp、Google Jules、Cursor、Factory 等共同发起（2025-08 开源，仓库 github.com/agentsmd/agents.md，原名 openagentsinc）；2025-12-09 作为 OpenAI 的创始贡献项目捐入 Linux Foundation 旗下的 Agentic AI Foundation（AAIF）治理，AAIF 白金成员包括 AWS、Anthropic、Block、Bloomberg、Cloudflare、Google、Microsoft、OpenAI

**activity**: 官网仓库 25206 stars / 1931 forks / 185 open issues（2026-10-29 GitHub API），创建于 2025-08-19，最近 push 2026-09-10；采用规模：官网称 over 60k 开源项目使用；治理动态：AAIF 2025-12-09 成立（与 MCP、goose 同批入驻），2026-08 Google 又将 A2A 协议捐入 AAIF，生态持续扩张

**scale**: 60000+ GitHub 开源项目采用（agents.md 首页口径）；嵌套规模上不封顶，OpenAI 主仓库单仓 88 个 AGENTS.md 文件；格式本身只有一个约定：文件名 AGENTS.md

### 格式规范

**dir_structure**: 不适用（AGENTS.md 是单文件约定，无 SKILL.md/scripts/references/assets 这类目录结构要求）。约定为：仓库根目录放一个 AGENTS.md；monorepo 在各子项目目录再各放一个，agent 自动读取目录树上最近的文件，就近者优先。SKILL.md 目录结构属于 Agent Skills 规范（agentskills.io），与 AGENTS.md 是两个互补标准

**frontmatter_fields**: 不适用：AGENTS.md 无 YAML frontmatter、无任何必填字段，官方 FAQ 明确 'AGENTS.md is just standard Markdown. Use any headings you like; the agent simply parses the text you provide'。对照：Agent Skills 规范定义 6 个 frontmatter 字段（name/description 必填，license/compatibility/metadata/allowed-tools 可选），Claude Code 再扩展 when_to_use/disable-model-invocation/model/effort/hooks/context: fork 等——这些字段体系全部属于 skills 侧，AGENTS.md 不涉及

**description_style**: 不适用（无 description 字段）。官方推荐的小节写法：项目概述、构建与测试命令（'agent 会自动执行列出的测试命令并在失败时修复'）、代码风格、测试说明、安全注意事项、commit/PR 规范；原则是'任何你会告诉新同事的内容'。无 token 预算要求，但因为它每会话常驻加载，实践中应保持精简

**spec_conformance**: 格式零门槛：纯 Markdown、无 schema、无校验器，任何能读文本的 agent 都可直接消费，因此不存在'扩展字段在某些端被忽略或报错'的问题——这也是它 60k+ 采用率远超带 schema 格式的核心原因。代价是无结构化元数据、无按需加载机制，全文常驻 context

### 兼容性

**agent_support_matrix**: AGENTS.md 不适用 skills 的四层能力分层（basic/allowed-tools/context-fork/hooks），改为按读取方式分三层：1) 原生默认读取（开箱即用）：OpenAI Codex、Google Jules、Factory、goose、opencode、Zed、Warp、VS Code、Devin、UiPath、JetBrains Junie、Amp、Cursor、RooCode、Gemini CLI、Kilo Code、Phoenix、Semgrep、GitHub Copilot coding agent、Ona、Windsurf、Augment Code 等 20+（agents.md 官网列表）；2) 需配置后读取：Aider（.aider.conf.yml 里 read: AGENTS.md）、Gemini CLI（.gemini/settings.json 的 context 配置）；3) 间接支持：Claude Code v2.1.277+ 在仓库无 CLAUDE.md 时默认读取 AGENTS.md，或在 CLAUDE.md 中 @import；两文件并存时 CLAUDE.md 优先

**install_path_mapping**: AGENTS.md 的路径约定本身是全局统一的（根目录 AGENTS.md + 子目录嵌套），不存在各家安装目录分裂问题——这正是它与 skills 目录矩阵的本质差异。与 Claude Code 的互通：CLAUDE.md 缺省时 AGENTS.md 直接生效；或 CLAUDE.md 里写 @AGENTS.md import 共享单文件。skills 侧各 agent 的目录矩阵（.claude/skills、.agents/skills 等 60+ 条目）见 vercel-labs/skills 的 docs/agents.md 清单

**feature_degradation**: 不适用（无 frontmatter 字段，无字段降级问题）。行为差异在于各 agent 对内容的处理深度：多数全文注入 system prompt；部分按小节检索。冲突解决规则由官方 FAQ 定义：'离被编辑文件最近的 AGENTS.md 胜出；用户聊天中的显式指令覆盖一切'

**trigger_mechanism**: 无触发机制——AGENTS.md 在每次会话启动时自动加载，常驻 context，与 skills 的'按 description 匹配任务再加载'（progressive disclosure）完全相反。这个差异是两者分工的技术根源：常驻的内容放 AGENTS.md，按需的内容做成 skill

### 分发与安装

**install_methods**: 手动创建 Markdown 文件即可；官方提示'多数编码 agent 可以直接帮你脚手架生成'（让 agent 写一个即可）；从旧文件迁移的官方做法：mv AGENT.md AGENTS.md && ln -s AGENTS.md AGENT.md（重命名+符号链接保兼容）

**update_mechanism**: 作为 living documentation 随仓库 git 提交演进，无锁文件、无专用更新工具（FAQ: 'Treat AGENTS.md as living documentation'）

### 内容组织

**taxonomy**: 无官方分类学。社区常见小节结构（agents.md 示例）：Setup commands / Code style / Testing instructions / PR instructions / Dev environment tips / Security considerations；monorepo 场景的'分类'靠目录嵌套实现（每个子项目一个文件，就近生效）

**docs_vs_skills**: 与 skills 的分工（官方两份文档综合）：AGENTS.md = 'README for agents'，回答'在这个仓库怎么干活'——构建命令、代码风格、测试入口、安全红线，声明性、全项目共享、每会话常驻；skill（SKILL.md）= '教 agent 干某类活'——程序性知识、带触发条件、按 description 匹配才加载（省 context）、可跨项目跨工具复用、可带 scripts/references/assets。判断口诀：要每次会话都在场的约束放 AGENTS.md；要在特定任务出现的工作流做成 skill。两个标准现已同属 AAIF：AGENTS.md（2025-12-09，OpenAI 捐赠）与 Agent Skills（2026-10-22，Anthropic 捐赠），生态规模分别为 60k+ 项目采用与 100 万 skills 发布/2.8 亿次安装

### 质量与维护

**health_check**: Claude Code /doctor prompt-audit 可审计 AGENTS.md 内容（默认覆盖 CLAUDE.md、CLAUDE.local.md、AGENTS.md 及 .claude/ 下规则）；成本模型：AGENTS.md 全文每会话常驻，无 metadata 级别的低成本摘要层，故唯一成本控制手段是控制文件长度

**versioning**: 格式无版本号、无 CHANGELOG 机制；因格式极简（纯 Markdown + 就近优先规则）自 2025-08 发布以来约定层面基本未变；治理变更走 AAIF 流程，仓库内有 Technical_Charter.pdf 技术章程

### 迁移方案

**migration_path**: 对本仓库（AICodingTips）的建议：1) ClaudeCode/01-Core 与 03-Best-Practices 中的行为规范类内容、docs/CLAUDE.md/ 开发准则、07-Android编码规范 → 适合收敛为各目标项目的根 AGENTS.md（声明性、每会话需在场），知识库根目录可放一个导航性 AGENTS.md；2) Prompt Engineering/ 各 prompt → 适合改造为 skills（有触发场景、按需加载）；3) 优先级：先做 Prompt Engineering → skills（复用价值最高），AGENTS.md 随实际开发项目落地时再写，避免知识库里空转

**commands_to_skills**: 不适用（AGENTS.md 无命令概念）。Claude Code 侧的官方等价关系：.claude/commands/deploy.md 与 .claude/skills/deploy/SKILL.md 都生成 /deploy 且行为一致，commands 文件继续兼容，新工作建议用 skill（多目录资源+frontmatter 控制调用方式+可自动加载）

### 其他信息

**standards_governance**: 治理链路已核实：2025-08-19 agentsmd/agents.md 仓库创建（OpenAI + Amp/Jules/Cursor/Factory 共创）；2025-12-09 Linux Foundation 宣布成立 Agentic AI Foundation（AAIF），AGENTS.md 作为 OpenAI 创始贡献入驻（同批：Anthropic 的 MCP、Block 的 goose），白金成员 AWS/Anthropic/Block/Bloomberg/Cloudflare/Google/Microsoft/OpenAI；官网现标注 'AGENTS.md is now stewarded by the Agentic AI Foundation under the Linux Foundation'；2026-08 Google 将 A2A 也捐入 AAIF；2026-10-22 Anthropic 将 Agent Skills 捐入 AAIF（AGENTS.md 与 Agent Skills 成为同一基金会下的姊妹标准）

**sources_full_list**:
- https://agents.md/ （官网：60k+ 采用、就近优先 FAQ、20+ 支持工具列表、AAIF 治理声明）
- https://github.com/agentsmd/agents.md （官方仓库：25206 stars，含 Technical_Charter.pdf）
- https://aaif.io/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation-aaif-anchored-by-new-project-contributions-including-model-context-protocol-mcp-goose-and-agents-md/ （2025-12-09 AAIF 成立公告：创始贡献与白金成员名单）
- https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation （2026-10-22 Agent Skills 捐入 AAIF，含两标准生态数据）
- https://code.claude.com/docs/en/memory.md （Claude Code 读取 AGENTS.md 的优先级规则 v2.1.277+、/doctor prompt-audit 覆盖范围）
- https://code.claude.com/docs/en/skills.md （commands 并入 skills 的官方等价说明、Agent Skills 6 规范字段与 Claude 扩展字段边界）
- https://raw.githubusercontent.com/vercel-labs/skills/main/docs/agents.md （60+ agent 的 skill 目录矩阵与四层能力兼容表）
- https://raw.githubusercontent.com/agentskills/agentskills/main/docs/specification.mdx （Agent Skills 规范 6 字段定义，用于对照）
- https://hn.algolia.com/api/v1/search?query=%22agentic%20ai%20foundation%22 （AAIF 时间线交叉验证：2025-12-09 成立、2026-08 A2A、2026-10-22 Agent Skills）

**不确定字段**（deep 阶段如实标注，未编造）:
- ci_gate
- evals
- readme_index
- toolchain
- validation

---

## 4. .agents/skills/ 互操作路径约定（项目级 .agents/skills/ 与全局 ~/.agents/skills/ 的跨客户端 skill 共享目录）

### 基本信息

**name**: .agents/skills/ 互操作路径约定（项目级 .agents/skills/ 与全局 ~/.agents/skills/ 的跨客户端 skill 共享目录）

**owner**: 社区事实标准，非任何单一厂商所有：Agent Skills 官方实现指南（agentskills.io 'Adding skills support'）正式承认'.agents/skills/ paths have emerged as a widely-adopted convention'并建议所有客户端双扫描；规范本身（2025-12 由 Anthropic 发布、2026-10-22 捐入 Linux Foundation 旗下 AAIF，Lead Maintainers 为 David Soria Parra 与 Mahesh Murag）刻意不强制路径；工程侧由 vercel-labs/skills 的 npx skills CLI 维护 80 个 agent 的路径映射与安装实现

**activity**: 生态极活跃（2026-10-29 数据）：vercel-labs/skills 37101 stars（创建 2026-01-14，当天仍在 push）；agentskills/agentskills 规范仓库 26767 stars（创建 2025-12-16，最近 push 2026-08-09[以 GitHub API 为准]）；Anthropic 2026-10-22 披露：70+ agent 平台集成 Agent Skills、100 万 skills 发布、约 2.8 亿次安装；AAIF 治理下已开官方 Discord

**scale**: 项目级 .agents/skills/ 被 24 个 agent 采用（vercel-labs 映射表）：Amp、Replit、Universal、Antigravity、Antigravity CLI、Cline、Codex、Dexto、fx、Kimi Code CLI、Loaf、Pi、Sarvam Code、Warp、Zed、Cursor、Deep Agents、Droid、Firebender、Gemini CLI、GitHub Copilot、Kilo Code、OpenCode、PromptScript；全局 ~/.agents/skills/ 被 10 个 agent 采用：Cline、Codex、Dexto、fx、Kimi Code CLI、Loaf、Pi、Sarvam Code、Warp、Zed。skills.sh 目录汇总生态总量 100 万 skills

### 格式规范

**dir_structure**: 两层：1) 约定层（本条目）：项目级 <project>/.agents/skills/、全局 ~/.agents/skills/，内放各 skill 目录；README.md 等非 skill 文件被扫描忽略；2) skill 内部（Agent Skills 规范）：<skill-name>/SKILL.md（必需）+ scripts/（可执行代码）+ references/（按需文档）+ assets/（模板资源），name 必须与目录同名

**frontmatter_fields**: SKILL.md 为 YAML frontmatter + Markdown。规范 6 字段（跨端分发的最大公约数）：name（必填，≤64 字符，小写字母数字连字符，不得开头结尾连字符或连续连字符，须与目录同名）、description（必填，≤1024 字符，写明做什么+何时用）、license（可选）、compatibility（可选，≤500 字符，环境要求）、metadata（可选，任意 string:string map，客户端自定义信息的官方收纳位）、allowed-tools（可选，空格分隔的预批准工具，实验性，各端支持度不一）。Claude Code 扩展字段（仅 Claude 生态生效）：when_to_use（触发上下文，追加到 description，合计 1536 字符截断）、disable-model-invocation（禁自动调用，true 时仅 /命令 手动）、disallowed-tools、model（本 skill 激活期间换模型）、effort（low/medium/high/xhigh/max）、hooks（会话级注册钩子）、context: fork（子代理上下文运行）、paths、agent

**description_style**: 规范要求：1-1024 字符；必须同时写'做什么'和'何时用'，并内嵌触发关键词（官方好例：'Extracts text and tables from PDF files... Use when working with PDF documents or when the user mentions PDFs, forms, or document extraction'；官方坏例：'Helps with PDFs.'）；原因：description 在目录层常驻（每 skill 约 50-100 tokens），是唯一触发依据，关键词不自含则永远不会被激活；多端通用写法 = 只依赖规范语义、不引用特定产品功能，Claude 专属触发信息放 when_to_use（其他端忽略）或收敛进 description

**spec_conformance**: 仅用 6 规范字段的 skill 可无损分发到：全部 70+ Agent Skills 兼容平台、claude.ai 网页 skill 上传、Anthropic Skills API、anthropics/skills 的 package_skill.py 打包（这四条路径只认 6 字段，出现 Claude 扩展键直接报错，如 'Unexpected key(s) in SKILL.md frontmatter: argument-hint. Allowed properties are: allowed-tools, compatibility, description, license, metadata, name'）；Claude Code 本身兼容全部 6 规范字段；扩展字段在多数非 Claude 端被静默忽略（不报错但不生效），最安全的跨端策略是扩展信息全部塞进 metadata map

### 兼容性

**agent_support_matrix**: vercel-labs 兼容清单的四层能力矩阵（18 个代表端）：1) Basic skills：全部 Yes（OpenCode、OpenHands、Claude Code、Cline、CodeBuddy、Codex、Command Code、Kiro CLI、Cursor、Antigravity、Roo Code、GitHub Copilot、Amp、OpenClaw、Neovate、Pi、Qoder、Zencoder）；2) allowed-tools：除 Kiro CLI、Zencoder 为 No 外其余 Yes；3) context: fork：仅 Claude Code 支持；4) hooks：仅 Claude Code、Cline、Kiro CLI 支持。结论：basic 层已完全互操作，能力越专属越锁定 Claude

**install_path_mapping**: vercel-labs/skills 维护的完整映射（60+ agent，代表性条目）：走 .agents/skills/ 项目级——Amp/Replit/Universal（全局 ~/.config/agents/skills/）、Cline/Codex/Dexto/fx/Kimi Code CLI/Loaf/Pi/Sarvam Code/Warp/Zed（全局 ~/.agents/skills/）、Cursor（全局 ~/.cursor/skills/）、Gemini CLI（全局 ~/.gemini/skills/）、GitHub Copilot（全局 ~/.copilot/skills/）、OpenCode（全局 ~/.config/opencode/skills/）、Droid（全局 ~/.factory/skills/）、Kilo Code（全局 ~/.kilo/skills/）、Antigravity（全局 ~/.gemini/antigravity/skills/）、Deep Agents、Firebender、PromptScript（仅项目级）；走专有目录——Claude Code（.claude/skills/ + ~/.claude/skills/，文档确认不扫 .agents/skills/）、Windsurf（.windsurf/skills/ + ~/.codeium/windsurf/skills/）、Goose（.goose/skills/）、Roo（.roo/skills/）、Qwen Code（.qwen/skills/）、Trae（.trae/skills/）、Kiro CLI（.kiro/skills/）、Augment（.augment/skills/）、Junie（.junie/skills/）、Continue（.continue/skills/）、AiderDesk、IBM Bob、CodeBuddy、Codemaker 等其余专有路径。官方实现指南建议客户端同时扫描自有目录与 .agents/skills/ 两个位置（项目级+用户级各两份）

### 分发与安装

**install_methods**: 1) npx skills add <repo>（vercel-labs/skills CLI，需 Node 22.20+）：默认装项目级，-g 装全局，--skill 选技能 -a 选 agent，自动探测本机已装 agent；支持 git 源/私有仓库/npm 包；2) plugin marketplace：Claude Code 插件机制（skill 目录加 .claude-plugin/plugin.json 可整体作为插件加载，含 agents/hooks/MCP）；3) git clone 手动放置；4) symlink 单源多端：skills CLI 默认用链接把同一份 .agents/skills/ 内容分发到各 agent 专有目录（sync --copy 可改复制），实现单源多端；5) claude.ai 云端：网页上传与 Skills API（仅 6 规范字段）

**update_mechanism**: npx skills check 检查可用更新、npx skills update 更新；skills-lock.json 是核心：记录来源与内容哈希，npx skills experimental_install 从锁文件恢复到 .agents/skills/（已存在不覆盖，--force 重装）；npx skills experimental_sync 把 npm 依赖内嵌 skills 链接进项目；CI 下默认 --frozen-lockfile（内容不一致即退出码 1，不改动锁文件）

### 内容组织

**docs_vs_skills**: 官方判据（agentskills.io + Claude Code 文档综合）：适合做 skill 的——有明确触发条件的程序性工作流、需要捆绑 scripts/references/assets 的可复用能力、想跨项目/跨工具分发的知识包；保持文档形态的——每会话都要在场的项目约束与事实（放 AGENTS.md/CLAUDE.md，常驻加载）、人类阅读的教程说明（README/docs，agent 不会自动加载）、无触发场景的一次性背景知识。技术分界：skill 走 progressive disclosure（不触发零成本），文档走全量常驻或纯人类消费；内容超 500 行的 SKILL.md 官方明确要求拆分到 references/

**readme_index**: .agents/skills/ 根下的 README.md 被扫描器忽略（非 skill 目录），正好可用作人类导航索引；已装清单用 npx skills list 查看；生态发现用 skills.sh 搜索（npx skills find）；规范无索引要求

### 质量与维护

**health_check**: Claude Code 专属：/skill-doctor（v2.1.252+）报告每个 skill 的 context 成本与实际使用频率，交互模式开在 /plugin 管理器 Stats 标签页，-p 模式输出文本——据此停用零使用的 skill；/doctor 估算 skill listing 总 context 成本，超预算写 debug log（--debug 可见）；通用成本模型：目录层每 skill 约 50-100 tokens 常驻，与数量线性相关，20 个 skill 仅目录层约 1000-2000 tokens

**versioning**: 规范层：目前无版本化发布（无 semver 标注），AAIF 捐赠公告（2026-10-22）已把 versioned releases、正式提案流程、安全指引列入 roadmap——版本化在即但尚未落地；skill 层：无内建版本字段，官方示例用 metadata.version（如 '1.0'）约定式管理；安装层：skills-lock.json 以内容哈希锁定版本，CI frozen-lockfile 检测漂移

### 迁移方案

**migration_path**: 对本仓库（AICodingTips）单源多端最省事方案的落地路径：1) 建 ai-skill-repo/.agents/skills/（或独立 skills 仓库）作为唯一源，每个 skill 一个目录；2) Prompt Engineering/ 30 个 prompt 逐个改造：frontmatter 只用 6 规范字段保跨端分发，触发词写进 description（'当用户提到XX时使用'）；优先迁移高频复用项（开发类 7 个 > 学习类 > 其余）；3) ClaudeCode/01-Core 命令文档 → skills（Claude Code 侧 commands 已官方并入 skills，等价迁移）；03-Best-Practices 与 Android 规范保留文档/AGENTS.md 形态（常驻约束类）；4) 各端消费：Claude Code 用 npx skills add -a claude-code 装到 .claude/skills/（它不扫 .agents/skills/），Codex/Cursor/Gemini CLI 等直接读 .agents/skills/；5) 锁 skills-lock.json 进 CI

**commands_to_skills**: Claude Code 已官方完成合并：.claude/commands/deploy.md 与 .claude/skills/deploy/SKILL.md 生成同一个 /deploy、行为一致；旧 commands 文件继续可用，支持相同 frontmatter（除 name/paths）；skill 额外获得：支持文件目录、frontmatter 控制调用方式（disable-model-invocation）、按 description 自动加载。通用端无 commands 概念，SKILL.md 即唯一入口

### 自动化

**ci_gate**: 1) claude plugin eval：非零退出码 gate（评分低于阈值即 fail，官方定位就是 CI 门禁）；2) npx skills experimental_sync --frozen-lockfile 与 experimental_install --frozen-lockfile：CI 环境默认开启，内容哈希不一致/缺失即退出码 1，等价 npm ci 语义；3) skills-ref validate 校验 frontmatter 可挂 CI；组合建议：validate（格式）+ frozen-lockfile（分发一致性）+ plugin eval（效果）三层

### 其他信息

**standards_governance**: 治理链路：Agent Skills 由 Anthropic 开发（2025-10 随 Claude Code 上线，数周内社区出现数千 skills 与 Codex/Cursor/OpenCode 加载器），2025-12 发布为独立开放标准（独立 GitHub org + agentskills.io 域名），2026-10-22 捐入 Linux Foundation 旗下 AAIF（Anthropic 与 Block、OpenAI 共同创立的基金会，MCP 同批捐赠）；捐赠物含名称商标、GitHub org、agentskills.io 域名；Anthropic/Google/OpenAI 工程师以个人身份维护，Lead Maintainers 为 David Soria Parra 与 Mahesh Murag；不加入 AAIF 也可继续使用与贡献；roadmap：版本化发布、正式提案流程、skill 安全指引。.agents/skills/ 路径约定本身由社区事实标准 + agentskills.io 实现指南推荐 + vercel-labs/skills 工程实现三方固化，与 AGENTS.md（同属 AAIF）构成'常驻指导文件 + 按需技能目录'的姊妹标准体系

**sources_full_list**:
- https://raw.githubusercontent.com/vercel-labs/skills/main/docs/agents.md （60+ agent 安装路径矩阵 + 四层能力兼容表，本条目 install_path_mapping/agent_support_matrix 主数据源）
- https://raw.githubusercontent.com/agentskills/agentskills/main/docs/client-implementation/adding-skills-support.mdx （官方实现指南：.agents/skills/ 约定承认、双扫描建议、项目级覆盖用户级、信任门控、扫描规则）
- https://raw.githubusercontent.com/agentskills/agentskills/main/docs/specification.mdx （规范 6 字段定义、目录结构、progressive disclosure、500 行拆分建议、skills-ref 校验）
- https://github.com/vercel-labs/skills （npx skills CLI，37101 stars；README：80 agent 支持、命令总览）
- https://raw.githubusercontent.com/vercel-labs/skills/main/docs/commands.md （skills-lock.json 机制、frozen-lockfile CI 语义、experimental_sync/install）
- https://www.anthropic.com/news/donating-agent-skills-to-the-agentic-ai-foundation （2026-10-22 捐赠 AAIF：70+ 平台、100 万 skills、2.8 亿安装、Lead Maintainers、roadmap）
- https://code.claude.com/docs/en/skills.md （Claude Code 扩展字段全集、6 规范字段跨端边界与报错示例、commands 并入 skills、/skill-doctor、/doctor、claude plugin eval、tool_used: Skill grader、package_skill.py）
- https://agentskills.io/ （规范官网：三阶段加载、Anthropic 出身、开放标准声明）
- https://code.claude.com/docs/en/memory.md （Claude Code 不经由 .agents/skills/ 的旁证：skill 路径与 AGENTS.md 读取规则）
- https://aaif.io/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation-aaif-anchored-by-new-project-contributions-including-model-context-protocol-mcp-goose-and-agents-md/ （AAIF 成立公告，治理链路上游）

**不确定字段**（deep 阶段如实标注，未编造）:
- evals
- feature_degradation
- taxonomy
- toolchain
- trigger_mechanism
- validation

---

## 5. Cursor Rules 与 Skills（/migrate-to-skills 收敛路径）

### 基本信息

**name**: Cursor Rules 与 Skills（/migrate-to-skills 收敛路径）

**owner**: Anysphere（Cursor 官方）。Rules/Skills 体系遵循 Anthropic 发起的 Agent Skills 开放标准（agentskills.io，GitHub 组织 agentskills/agentskills 开放治理）

**scale**: Rules 四类（Project .mdc / User / Team / AGENTS.md）；内置 skills 约 18 个（/automate、/autopilot、/canvas、/create-hook、/create-rule、/create-skill、/create-subagent、/migrate-to-skills、/review、/loop 等）；用户可装 skills 数量无上限，多个目录递归发现

### 格式规范

**dir_structure**: Rules：.cursor/rules/ 下 .mdc 文件（纯 .md 被忽略，因无 frontmatter），可用子文件夹组织。Skills：.cursor/skills/ 或 .agents/skills/ 下每个 skill 一个文件夹，必含 SKILL.md，可选 scripts/、references/、assets/；支持嵌套分类目录（如 .cursor/skills/shipping/land-it/SKILL.md，skill 身份取自含 SKILL.md 的文件夹名，分类夹纯组织用）；monorepo 中任意嵌套的 .cursor/skills/ 自动 scope 到所在目录

**description_style**: 上限 1024 字符（超限在 /skills 中显示黄色警告）；须同时写'做什么'与'何时用'，含可匹配的用户意图关键词；无 description 的 skill 几乎不会被自动选中（官方明示'agent is unlikely to pick the skill on its own'，但可按名调用）；Agent Skills 官方写法原则：祈使句式（Use when...）、描述用户意图而非实现、宁可显式列出适用场景（pushy）、保持精简

### 兼容性

**agent_support_matrix**: vercel-labs/skills 四层能力矩阵（2026-10）：Cursor = basic Yes / allowed-tools Yes / context:fork No / hooks No；Claude Code = 四项全 Yes；Gemini CLI 未列入该 18 端矩阵（但在安装路径表中）；矩阵内多数端（OpenCode、Cline、Codex、Amp、Copilot 等）支持 basic + allowed-tools，context:fork 仅 Claude Code，hooks 仅 Claude Code、Cline、Kiro CLI、Command Code。含义：跨端分发时 hooks 与 context:fork 专属 Claude，不可依赖

**install_path_mapping**: Cursor 项目级：.cursor/skills/ 与 .agents/skills/；用户级：~/.cursor/skills/ 与 ~/.agents/skills/；兼容读取 Claude/Codex 目录：.claude/skills/、.codex/skills/、~/.claude/skills/、~/.codex/skills/。vercel npx skills 表中 Cursor 行：项目 .agents/skills/，全局 ~/.cursor/skills/。对照：Claude Code 项目 .claude/skills/ 全局 ~/.claude/skills/；Gemini CLI 项目 .gemini/skills/ 或 .agents/skills/，全局 ~/.gemini/skills/ 或 ~/.agents/skills/；Windsurf .windsurf/skills/；Codex .agents/skills/（全局 ~/.agents/skills/）

**feature_degradation**: Cursor 专属字段离开 Cursor 后：icon/color 徽章样式丢失（无副作用）；paths 在 Claude 端无对应（Claude 用 metadata 或忽略）；Claude 专属（when_to_use/model/effort/hooks/context:fork、${CLAUDE_SKILL_DIR}）进 Cursor 后被忽略；Gemini 端任何自动触发都要过 consent 确认，没有字段能绕过

**trigger_mechanism**: Rules 四种触发：1) alwaysApply:true 恒注入每个会话；2) globs 匹配文件时自动附加；3) 仅 description 时 Agent 按相关度自选（即'Apply Intelligently'，与 skill 自动触发同源）；4) 三字段皆空仅 @rule 名手动调用。Skills 触发：1) 自动——Agent 依据 description 相关度决定（Customize 面板中与动态 rules 同列'Agent Decides'区）；2) /skill-name 显式调用，附着于单条消息；3) @skill 附为上下文；4) Custom Mode——Option+Enter（Win Alt+Enter）把 mode-backed skill 常驻整个会话（sticky，显示徽章，可退出）；disable-model-invocation:true 可关闭自动触发退化为纯斜杠命令

### 分发与安装

**install_methods**: 1) 直接提交 .cursor/skills/ 到仓库（版本控制，团队经 git 共享）；2) plugin + marketplace：仓库含 .cursor-plugin/marketplace.json，经 Customize → From GitHub Repository 导入或加为 team marketplace 再安装；3) 团队发布：Customize → Skills → Publish 推到团队 Default marketplace；4) 个人云端同步：Settings → Agents 开 Sync Skills for Cloud Agents，仅同步 ~/.cursor/skills/（私有，不共享给团队，Automation 运行不加载）；5) 跨端通用 npx skills add <repo>（vercel-labs CLI，自动检测已装 agent）

**update_mechanism**: marketplace 更新（/plugin marketplace update 类机制）；个人 skill 保存后自动上传同步到 Cloud Agents；vercel skills-lock.json 实验性锁定（experimental_install 恢复）；Cursor 自身无官方 lock 文件

### 内容组织

**taxonomy**: 官方建议按 category/team/domain 子目录分组（如 shipping/、debugging/、workflow/），分类夹纯组织用、skill 身份来自含 SKILL.md 的文件夹；monorepo 按包就近放置（apps/web/.cursor/skills/ 自动限定作用域），官方文档示例即按领域分组

**docs_vs_skills**: 官方对照表：Rules 用于短编码约束（几行到几百行，作为上下文恒定或按文件注入）；Skills 用于多步骤工作流与程序性过程（较长、含分步指令、按需调用 /skill-name 或 @skill-name）；AGENTS.md 是纯 markdown 项目说明（无元数据、适合简单场景、支持嵌套）；CLAUDE.md/AGENTS.md 类事实性内容保持文档形态，长 reference 移入 skill 的 references/ 按需加载；官方原则：rule 讲约束，skill 讲过程

**readme_index**: Customize 侧边栏 → Rules / Skills 面板查看全部已发现项及状态（skills 与动态 rules 同列 Agent Decides 区）；/ 命令菜单可搜索调用；无仓库级 README 索引约定

### 质量与维护

**validation**: 内置 /skills 命令列出 skill 并对超规范限度的项显示黄色警告计数：name 超 64 字符或非小写连字符形式、frontmatter name 与文件夹不匹配、description 超 1024 字符、body 超约 5000 tokens；Cloud Agent 运行中 SKILL.md 不可读、frontmatter 不解析或无 description 时具名警告；skill-creator 的 validate/package 工具为 Claude 端流程，Cursor 端以 /skills 内置检查为主

**health_check**: /skills 的黄色警告计数即体检入口；会话 context ring（上下文环）点击展开按 System prompt/Tools/Rules/Skills/MCP/Subagents 分类显示 token 占用，其中 Skills 类为注入的 skill descriptions 常驻成本，可据此监控 description 冗长带来的常驻开销；Claude 端 /skill-doctor 可作参照

**versioning**: 无内置版本机制：个人与项目 skill 靠 git；团队分发靠 plugin marketplace 版本管理；metadata.version 自定义键值（规范推荐 metadata: {version: "1.0"}）；变更管理依赖 marketplace 更新提示

### 迁移方案

**migration_path**: 官方收敛方向：动态 rules 与 slash commands → skills。/migrate-to-skills（Cursor 2.4+ 内置）自动转换：1) 动态规则（alwaysApply: false 或未定义且无 globs 的'Apply Intelligently'规则）→ 标准 skill；2) 用户级与工作区级 slash commands → disable-model-invocation: true 的 skill（保留显式调用语义）。不迁移项：alwaysApply:true 规则（恒注入语义与 skill 按需加载不同）、带 globs 的规则（有明确文件触发条件）、User Rules（不在文件系统）。迁移后产物落 .cursor/skills/ 供审查。手工路径：/create-skill 并说'turn @my-rule into a skill'，审查后删原规则。对本仓库的启示：ClaudeCode/ 指南类'恒定约束'留 rules/AGENTS.md/CLAUDE.md，操作过程类（如 Android 规范应用流程、prompt 模板使用法）做 skill，优先迁移'Apply Intelligently'型内容

**commands_to_skills**: 等价关系：Cursor 斜杠命令（user/workspace 级）→ skill + disable-model-invocation: true，行为完全等价（仅显式调用）；与 Claude Code 官方'commands 并入 skills'一致——.claude/commands/deploy.md 与 .claude/skills/deploy/SKILL.md 都产生 /deploy，commands 文件继续可用，skills 额外获得目录资源、frontmatter 调用控制与自动加载能力；迁移做法：/migrate-to-skills 自动做（Cursor 端），Claude 端直接把 command md 移入 skill 目录加 frontmatter

**不确定字段**（deep 阶段如实标注，未编造）:
- activity
- ci_gate
- evals
- frontmatter_fields
- spec_conformance
- toolchain

---

## 6. 多端 Skill 触发机制差异（Claude / Gemini / Cursor）

### 基本信息

**name**: 多端 Skill 触发机制差异（Claude / Gemini / Cursor）

**owner**: 三端各自官方维护：Claude Code（Anthropic，code.claude.com/docs）、Gemini CLI（Google，google-gemini/gemini-cli 开源仓库）、Cursor（Anysphere，cursor.com/docs）；共同底层为 Agent Skills 开放标准（agentskills.io，Anthropic 发起、agentskills/agentskills 开放治理）

**activity**: 三端 2026 年均高频迭代：Claude Code skills 文档与 plugin eval 持续更新；Gemini CLI 仓库含 behavioral-evals 与多个官方 skill（2026-10 活跃）；Cursor release notes 2026-08~10 密集出现 skills 触发相关修复（sticky custom modes、/ 菜单加载修复、skill 超限警告）；agentskills.io 标准站持续维护并新开官方 Discord（2026-10）

**scale**: 本文覆盖 3 个重点端（Claude Code、Gemini CLI、Cursor）；Agent Skills 生态整体：vercel-labs/skills CLI 支持约 79 个 agent 安装路径，其兼容矩阵详列 18 端，skills.sh 为公共目录

### 格式规范

**dir_structure**: 三端一致遵循标准结构：skill 为含 SKILL.md 的文件夹，可选 scripts/（可执行）、references/（按需文档）、assets/（模板静态资源）；触发机制只消费 SKILL.md 的 name+description 与正文的按需加载，结构本身对触发无贡献

**frontmatter_fields**: 触发相关字段三端对比——Agent Skills 规范 6 字段（name、description 必填；license、compatibility、metadata、allowed-tools 可选）为公约数。Claude Code 扩展：disable-model-invocation（禁自动触发）、user-invocable: false（禁手动调用）等；Cursor 扩展：disable-model-invocation（同义）、paths（文件作用域）、icon/color（Custom Mode 徽章）；Gemini CLI 无触发控制字段，一律经 activate_skill 工具 + consent 确认。仅规范 6 字段写的 skill 三端通用；扩展字段在其他端被忽略（Claude 与 Cursor 的 disable-model-invocation 恰好同名同义，为唯一的跨端触发开关公约数）

**description_style**: 官方论断：'the description carries the entire burden of triggering'（agentskills.io）——三端 discovery 阶段都只把 name+description 注入上下文（Claude：skill descriptions 常驻 context；Gemini：name+description 注入 system prompt；Cursor：skill descriptions 注入 system context，context ring 的 Skills 段可见其成本）。写法四原则（官方）：祈使句式（'Use this skill when...'）、写用户意图不写内部实现、宁可 pushy 显式列出适用场景（含用户未点名领域的场合）、精简（规范硬上限 1024 字符；多 skill 常驻下每条 description 都是固定开销）。多端通用要点：触发关键词自含、覆盖口语/正式/错拼等变体、避免过宽导致误触发

**spec_conformance**: 规范只定义格式（SKILL.md+6 字段）与渐进式披露三阶段（Discovery→Activation→Execution），不强制 Activation 的交互方式，故各端触发实现自由：Claude 直接读入、Cursor 直接读入、Gemini 经工具调用+人工确认；仅用 6 规范字段可分发全部端，扩展字段（disable-model-invocation/paths/icon/color 等）仅原生端生效、他端静默忽略

### 兼容性

**agent_support_matrix**: vercel-labs/skills 四层能力矩阵（2026-10）：basic skills 18 端全部 Yes；allowed-tools 多数 Yes（Kiro CLI、Qoder/Zencoder 为 No）；context:fork 仅 Claude Code；hooks 仅 Claude Code、Cline、Kiro CLI、Command Code。触发维度补充：Gemini CLI 是唯一要求人工 consent 的主流端，任何依赖'无感自动触发'的 skill 设计在 Gemini 端会降级为'确认后触发'

**install_path_mapping**: Claude Code：项目 .claude/skills/、全局 ~/.claude/skills/；Cursor：项目 .cursor/skills/ 或 .agents/skills/、全局 ~/.cursor/skills/ 或 ~/.agents/skills/（兼容读 .claude/skills 与 .codex/skills）；Gemini CLI：项目 .gemini/skills/ 或 .agents/skills/、全局 ~/.gemini/skills/ 或 ~/.agents/skills/。公约数路径为 .agents/skills/（项目）与 ~/.agents/skills/（全局），标准文档明确其为跨客户端互操作的通用约定（不属规范强制，但各端事实支持）；同名冲突规则通用：项目级覆盖用户级

**feature_degradation**: Claude 专属触发能力出端后：context:fork、hooks、${CLAUDE_SKILL_DIR}、model/effort 全部仅 Claude 端生效；disable-model-invocation 在 Cursor 保留同义、在 Gemini 无对应（Gemini 全部走 consent，无'禁止自动'概念）；Cursor 的 paths 文件作用域在 Claude 端无原生对应（Claude 靠 description 写明文件范围）；Gemini 的 consent 闸门是其他端没有的额外确认层，云端/headless 场景需注意（其 gemini skills install 的 --consent 仅跳过安装确认，非运行时触发确认）

**trigger_mechanism**: 核心差异——1) Claude Code（自动+斜杠双通道，默认无确认）：description 常驻上下文，Claude 判定相关即静默读入全文执行；用户可 /skill-name 直调。两开关：disable-model-invocation:true 禁自动（Claude 试图自动调会被 harness 拦截并提示用户手动跑）、user-invocable:false 禁手动；description 不在 context 仅当禁自动时。2) Gemini CLI（工具调用+consent 强确认，五步生命周期）：Discovery 注入 name+description → 模型判定匹配后调用 activate_skill 工具（用户不能手动调该工具）→ UI 弹确认（展示 skill 名、用途、将获得访问权的目录路径）→ 用户批准后才注入 SKILL.md 正文并把 skill 目录加入 allowed file paths → 执行；未批准不触发。3) Cursor（自动+/命令+@引用+Custom Mode 四通道）：Agent 按 description 自动应用；/skill-name 附着单条消息；@skill 附为上下文；Option+Enter 以 Custom Mode 常驻全会话（sticky 徽章）；disable-model-invocation:true 退化为纯命令。通用公约数：三端的自动判定都只看 description，写好 description 是唯一跨端可控的触发手段；显式斜杠调用三端均支持

### 分发与安装

**install_methods**: 通用：npx skills add <github-repo>（vercel-labs CLI，跨端装到所选 agent 目录，-g 全局，--skill 选单个）；git clone/commit 到各自 skills 目录；Claude 端 plugin marketplace（/plugin marketplace add）；Cursor 端 plugin + .cursor-plugin/marketplace.json 与团队 Publish；Gemini 端 gemini skills install <repo> [--path 子目录] [--consent] 与 /skills link <path>；Claude claude.ai 云端同步（Settings 同步 skills）

**update_mechanism**: vercel npx skills update / check（配合实验性 skills-lock.json 锁定与 experimental_install 恢复）；marketplace 端 /plugin marketplace update 类刷新；git 提交的目录随仓库更新；Gemini /skills reload 会话内刷新

### 内容组织

**taxonomy**: 触发视角下的分类：按触发意图分三类组织——知识型（被动，靠 description 被选中，可设 user-invocable:false）、流程型（主动，/命令显式触发，宜设 disable-model-invocation:true）、上下文型（Cursor Custom Mode 常驻，描述'如何工作'而非一次性任务）。目录分类（领域/团队）对触发无影响，三端均递归扫描 SKILL.md

**docs_vs_skills**: 边界由触发需求决定：恒定注入的约束与项目事实（编码规范、架构说明）留在 rules/AGENTS.md/CLAUDE.md/GEMINI.md（每会话必在，无触发问题）；需要'被识别后才该出现'的按需专长（多步流程、领域操作手册）做成 skill——skill 正文只在触发后进入上下文，常驻成本仅 description 一条。官方原则（Cursor 表格）：rule 讲短约束（每会话注入），skill 讲多步流程（按需调用）；（Gemini 文档）：GEMINI.md 提供持久背景，skill 是 on-demand expertise

**readme_index**: 三端各自的发现入口：Claude Code 斜杠菜单与 /help 列表；Gemini /skills list（nodesc 隐藏描述、all 含内置）；Cursor Customize → Skills 面板（含警告图标）与 / 菜单；仓库级 README 索引为社区做法非端要求，skills.sh 提供公共目录检索

### 质量与维护

**validation**: 触发前静态校验：Cursor /skills 检查 name 超 64 字符/非小写连字符/name 与文件夹不匹配/description 超 1024/body 超 5000 tokens 并黄色警告；Gemini 无 description 的 skill 几乎不可自动触发（文档明示）；通用 lint 可按规范约束（name 正则、description 1-1024、frontmatter 可解析）在 CI 跑

**evals**: 触发率测试（官方方法，agentskills.io optimizing-descriptions）：构造约 20 条真实 query——8-10 条应触发 + 8-10 条不应触发；正例在措辞（正式/口语/错拼）、显式度（点名领域 vs 只描述需求）、详略、复杂度四轴变化，最有价值的是'该用但 query 看不出关联'的；负例取 near-miss（共享关键词但目标不同，如 CSV 分析 skill 对'写脚本把 csv 上传 postgres'应不触发），显然无关的负例无测试价值。输出质量评测（官方 evaluating-skills + Claude）：evals/evals.json（prompt + expected_output + 可选 files），with_skill 与 without_skill 双跑对照、迭代目录 benchmark.json 汇总；Claude plugin eval 自动化同一循环并打分，双版本盲测为推荐基线

**health_check**: 触发相关体检：Cursor 会话 context ring 按 Skills 段显示注入 description 的常驻 token 成本（直接监控 description 冗长开销）；/skills 警告计数查格式问题；Gemini /skills list 查发现结果与禁用状态；Claude 端 /skill-doctor 与 /doctor prompt-audit 为对应工具（本机可用，其他端无对应）

**versioning**: 触发机制无版本概念；skill 版本靠 metadata.version（规范推荐）+ git；分发更新靠 marketplace/vercel skills update；标准本身（agentskills.io spec）开放演进，扩展字段各端随版本增减（如 Cursor paths 取代 globs 属渐进演化），跨端 skill 应避免依赖新近扩展字段以保触发行为稳定

### 迁移方案

**migration_path**: 将现有内容改造为多端可触发 skill 的路径：1) 从 ClaudeCode/ 指南与 Prompt Engineering/ 模板中筛出'多步流程型'内容（有明确何时用的）做 skill；2) description 按三端公约写法重写（祈使句+意图+场景关键词，≤1024 字符）——这是迁移中唯一影响三端触发的动作；3) 不依赖任何单端扩展字段先跑通三端触发，再按端加增强（Cursor 加 paths/icon、Claude 加 hooks）；4) 恒定约束类内容保留 rules/CLAUDE.md/AGENTS.md/GEMINI.md 不迁；5) 有副作用的工作流（部署、发消息）设 disable-model-invocation:true（Claude/Cursor 生效，Gemini 天然有 consent 兜底）

**commands_to_skills**: 三端等价关系：显式命令统一收敛为 skill——Claude：.claude/commands/x.md 与 .claude/skills/x/SKILL.md 都产生 /x，commands 继续可用；Cursor：/migrate-to-skills 把 user/workspace 级 slash commands 转为 disable-model-invocation:true 的 skill 保留显式语义；Gemini：无传统 commands 目录，skill 即命令单元（/skills 管理）。迁移做法通用：command md 加 name/description frontmatter 移入 skills 目录；显式命令型 skill 一律设 disable-model-invocation:true 保持'只能手动触发'

### 自动化

**toolchain**: 触发测试与脚手架：agentskills.io 官方触发评测法（20 query 法）+ evaluating-skills 工作区结构；Claude skill-creator（含 evaluate 循环与 evals/evals.json）、claude plugin eval；Cursor /create-skill（脚手架）、/migrate-to-skills（2.4+ 迁移）、/skills（检查警告）；Gemini /skills list|enable|disable|reload 与 gemini skills install；vercel npx skills init/add/find/use（跨端）

**不确定字段**（deep 阶段如实标注，未编造）:
- ci_gate

---

## 7. skills.sh + vercel-labs/skills（npx skills）

### 基本信息

**name**: skills.sh + vercel-labs/skills（npx skills）

**owner**: Vercel（Vercel Labs 出品，MIT 协议开源，npm 包名 skills，当前版本 1.7.4）

**activity**: 仓库 vercel-labs/skills 2026-01-14 创建，2026-10-29 查证：37,101 stars、3,192 forks、1,206 个 open issues，当天仍有 push，极活跃；npm 包 skills 近 30 天（2026-09-28 至 10-27）下载 1,633 万次；配套目录站 skills.sh 排行榜按遥测持续更新，官方称事实标准的开放 skill 生态入口。

### 格式规范

**dir_structure**: skill = 一个目录 + SKILL.md（YAML frontmatter + 正文指令），可选 scripts/（可执行代码）、references/（参考文档）、assets/（模板资源），遵循 agentskills.io 规范示例。CLI 发现 skill 的容器目录：仓库根 SKILL.md、skills/、skills/.curated/、skills/.experimental/、skills/.system/、.agents/skills/、.claude/skills/ 等约 60 个约定路径，每个容器目录最多下探 3 层，覆盖扁平布局（skills/<name>/SKILL.md）与一二级分类布局（skills/<category>/<name>/SKILL.md）；仓库根放 skills.sh.json 可声明自定义 paths。

**frontmatter_fields**: CLI 视角的字段要求：必填仅 name（小写连字符标识）与 description（做什么+何时用）；可选 metadata.internal: true（默认从发现列表隐藏，需 INSTALL_INTERNAL_SKILLS=1 才可见，适合内部工具 skill）。兼容 Agent Skills 开放规范（agentskills.io）的 6 个规范字段：name、description、license、allowed-tools、metadata、version——只用这 6 个字段即可分发到全部 79 个端。Claude Code 的扩展字段（when_to_use、model、effort、hooks 等）CLI 不校验、原样写入文件，只在 Claude Code 端生效，其他端静默忽略。若仓库带 .claude-plugin/marketplace.json 或 plugin.json，其中 skills 数组声明的路径也会被发现（与 Claude Code plugin 生态互通）。

**description_style**: 官方模板对 description 的写法指引是 "What this skill does and when to use it"（做什么 + 何时触发），触发关键词需自含在 description 内；因为自动触发、skills.sh 搜索排行、各端斜杠命令都依赖 description 匹配，跨端分发时 description 是唯一通用触发依据，写法上要避免只写领域名词而缺少动作场景。

**spec_conformance**: CLI 明确声明 skills 遵循共享的 Agent Skills specification（agentskills.io）。仅用 6 规范字段的 skill 可无损安装到全部 79 个端；扩展字段分层生效：allowed-tools 在绝大多数端支持（Kiro CLI、Zencoder 不支持），context: fork 仅 Claude Code 支持，hooks 仅少数端执行（见兼容矩阵）；其余 Claude Code 专属字段在其他端被忽略但不报错。

### 兼容性

**agent_support_matrix**: 官方兼容矩阵（docs/agents.md，抽取 18 个代表端）按四层能力划分：1) Basic skills（基础 SKILL.md 加载）——全部端支持，含 OpenCode、OpenHands、Claude Code、Cline、CodeBuddy、Codex、Command Code、Kiro CLI、Cursor、Antigravity、Roo Code、GitHub Copilot、Amp、OpenClaw、Neovate、Pi、Qoder、Zencoder；2) allowed-tools（限制工具清单）——上述多数端支持，Kiro CLI 与 Zencoder 为 No；3) context: fork（fork 独立上下文）——仅 Claude Code 支持；4) Hooks（生命周期钩子）——仅 Claude Code、Cline、Kiro CLI 支持。结论：写跨端 skill 应只依赖 basic 层 + 谨慎使用 allowed-tools，context: fork 与 hooks 视为 Claude Code 专属增强。

**install_path_mapping**: 每个 agent 有项目级/全局两级路径，CLI 全表维护在 docs/agents.md，代表性映射：Claude Code 为 .claude/skills/ 与 ~/.claude/skills/；Codex、Cline、Cursor、OpenCode、Gemini CLI、GitHub Copilot、Kilo Code、Warp、Zed 等 20+ 端共用 .agents/skills/ 项目级（全局路径各异：~/.agents/skills/、~/.gemini/skills/、~/.copilot/skills/ 等）；Windsurf 为 .windsurf/skills/ 与 ~/.codeium/windsurf/skills/；Qwen Code 为 .qwen/skills/；Kiro CLI 为 .kiro/skills/；Amp/Replit/Universal 为 .agents/skills/ 与 ~/.config/agents/skills/。CLI 自动探测本机已装 agent 并让用户勾选安装目标。

**trigger_mechanism**: 各端触发机制不同：Claude Code 为自动触发（description 匹配用户请求）+ 斜杠命令 /skill-name；Gemini CLI 需要 consent 确认后才载入；Cursor 走 Custom Mode 交互确认；其余端各有自动/手动差异。description 是唯一通用触发依据，写好触发关键词即可在多数端获得自动触发。CLI 另提供 `npx skills use <source>@<skill> --agent <x>`：不安装、直接生成 prompt 或拉起指定 agent 使用单个 skill，绕开各端触发差异，适合一次性使用与测试。

### 分发与安装

**install_methods**: 主命令 `npx skills add <source>`（需 Node.js 22.20+），source 支持：GitHub owner/repo 简写、完整 GitHub URL、仓库内 skill 子路径 URL（/tree/main/skills/xxx）、GitLab URL、Azure Repos URL、任意 git URL、本地路径、SKILL.md/压缩包直链。默认装到当前项目，-g 装全局；-a 指定 agent（可多个），-s 指定 skill（'*' 全装），-y 免交互（CI 友好）。默认以 symlink 把各 agent 目录链到一份 canonical 副本（单一真源、好更新），--copy 改为独立复制（symlink 不可用时）。私有仓库复用已有 git/gh 凭证（不复制 token 进 Node 进程），GITHUB_TOKEN/GH_TOKEN 可显式提供。另兼容 Claude Code plugin marketplace 布局（读 .claude-plugin/ 清单），git clone 手动安装也始终可行。

**update_mechanism**: skills-lock.json 记录已装 skill 的来源与内容哈希；`npx skills check` 检查更新不重装（有更新时退出码 1，可直接 gate CI）；`npx skills update [names...]` 更新；experimental_install 按 lock 恢复到 .agents/skills/；CI 环境默认 --frozen-lockfile（内容不匹配即失败）。skill 本身无版本号语义，更新即跟进源仓库最新状态。

### 内容组织

**taxonomy**: 两类分类方式：仓库内靠 catalog 目录布局（一至两级 category 子目录）与 skills.sh.json 自定义容器；skills.sh 站点层面分 Skills（单 skill 排行）、Packs（把公开+私有 skill 捆成一条安装命令）、Topics（主题）、Official（官方）、Audits（安全审计）五个板块，另支持 Badge 徽章（skills.sh/b/owner/repo 显示安装数）。

**docs_vs_skills**: skill 与文档的边界：skill 是可被 agent 按需加载的程序性知识——有明确触发条件（description 写清 when to use）、可执行步骤、可附 scripts/references/assets，价值在于触发时才进上下文（progressive disclosure 三级：启动只读 name+description，命中才载入 SKILL.md 正文，再按需读附属文件）。保持文档形态的内容：人类阅读的导航/索引（README）、系统性学习材料（长教程、手册 PDF）、无触发语义的背景知识——它们做成 skill 只会膨胀常驻索引却很少被命中。灰色地带的 docs-as-skill 模式（如 obsidian-skills）适合高频被引用的操作参考；对本仓库：Prompt Engineering/ 的操作型 prompt（开发类、翻译类）适合 skill 化，ClaudeCode/ 学习指南与 docs/Android 长规范应保持文档，其中高频查阅的操作规程可抽成 skill 并把 PDF 放 references/。

**readme_index**: 仓库 README 提供命令速查表 + docs/ 四篇文档（commands/agents/creating-skills/troubleshooting）链接；对外索引入口是 skills.sh/owner/repo 仓库页与 README 安装数徽章（[![skills.sh](https://skills.sh/b/owner/repo)] 形式，anthropics/skills 等官方仓库也在用）。

### 质量与维护

**evals**: skills CLI 本身不含质量评测功能，生态分三条线：1) 流行度信号——skills.sh 排行榜基于匿名安装遥测排名（官方声明只统计安装了哪些 skill，不收集个人信息与使用模式），是分发效果而非质量评测；2) 安全评测——skills.sh/audits 页聚合 Gen Agent Trust Hub、Socket、Snyk 三方扫描结果，每个 skill 给 Safe/Med Risk/High Risk 分级与 alert 计数，官方同时声明不保证每个 skill 的质量与安全，鼓励自行审查；3) 质量评测——沿用 Anthropic skill-creator 的 evals.json 闭环（测试 prompt 批跑、双版本盲测、variance 分析）与 improve_description.py 触发率调优（详见 skill-creator 评测条目），对本仓库的 skill 同样适用。

**health_check**: `npx skills check` 检测已装 skill 是否落后于源（可做更新体检）；`npx skills list` 盘点已装清单；安全体检看 skills.sh/audits 三方扫描页；常驻 context 成本监控依赖各端工具（Claude Code 的 /skill-doctor，另条目），CLI 不提供 token 成本报告。

**versioning**: skill 文件无强制版本字段（spec 的 version 为可选），版本管理实际靠源仓库 commit——lock 记录内容哈希，update 跟进最新；CLI 自身走 npm semver（1.7.4）；experimental_sync 支持从 npm 依赖版本联动更新 skill；无跨 skill 依赖解析机制。

### 迁移方案

**migration_path**: 现有 ClaudeCode/ 与 Prompt Engineering/ 内容经本工具多端分发的路径与优先级：1) 筛选：操作型、高频、有明确触发场景的内容先行（Prompt Engineering/开发 7 个、翻译 2 个、ClaudeCode 命令技巧），指南型长文保持 docs；2) 改造：每个条目整理为 skills/<name>/SKILL.md，frontmatter 只用 name+description（可选 license/allowed-tools），长参考（Android PDF 等）放同目录 references/，保证 79 端兼容；3) 布局：采用 skills/<分类>/<name>/ 一级 catalog 目录，中文分类名可用（路径即分类）；4) 分发：本地先 `npx skills add ./AICodingTips --list` 验证发现，推 GitHub 后 `npx skills add hacket/AICodingTips -a claude-code -a codex ...` 一条命令装齐多端，团队可再发 Pack；5) 迭代：改动推仓库后各端 `npx skills update` 跟进。相比其他方案，此路径改动量最小：无需逐端建目录，单一 skills/ 源 + symlink 覆盖全部 agent。

**commands_to_skills**: skills CLI 体系里没有独立 commands 概念，一切皆 skill；Claude Code 端的 commands 正并入 skills（同名等价生效，详见 Claude Code Skills 条目）。迁移做法：把旧 command 的 Markdown 内容直接改写为 SKILL.md（frontmatter 的 description 沿用 command 描述并补 when-to-use 触发语），经本 CLI 即可分发到 Claude Code 之外的端复用；plugin 形态中 commands/ 是旧格式，新内容官方建议写成 skill。

### 自动化

**toolchain**: `npx skills init my-skill` 生成标准模板（SKILL.md + when-to-use/steps 骨架）；`npx skills find` 交互搜索 skills.sh；`npx skills use` 免安装试用；配合 Anthropic skill-creator 做创建-评测-调优闭环，配合 Codex external-agent-migration 做反向导入；experimental_sync 把 npm 依赖自带的 skill 链入项目。

**ci_gate**: `npx skills check` 有可用更新时退出码 1，天然可作 CI 更新门禁；experimental_sync/experimental_install 在 CI（检测 CI/GITHUB_ACTIONS 环境变量）默认 --frozen-lockfile：锁内 skill 缺失、内容哈希或包版本不符即退出码 1 且不改动，保证 CI 环境安装可复现；传入 --no-frozen-lockfile 才允许 CI 中刷新 lock。

**不确定字段**（deep 阶段如实标注，未编造）:
- feature_degradation
- scale
- validation

---

## 8. Claude Code Plugins & Marketplace

### 基本信息

**name**: Claude Code Plugins & Marketplace

**owner**: Anthropic（Claude Code 官方功能；官方插件市场仓库为 anthropics/claude-plugins-official，文档 code.claude.com/docs/en/plugins）

### 格式规范

**dir_structure**: plugin = 一个目录 + .claude-plugin/plugin.json 清单 + 组件默认目录：skills/<name>/SKILL.md、agents/*.md、commands/*.md、hooks/hooks.json、mcp/、output-styles/、themes/、monitors/、workflows/、scripts/。marketplace = 一个目录 + .claude-plugin/marketplace.json + 所列 plugin（常放 plugins/ 子目录，marketplace root 为含 .claude-plugin/ 的目录，相对 source 路径从 root 解析，禁含 ..）。两者都是推到 git host 后一条命令注册。

**frontmatter_fields**: plugin.json（.claude-plugin/plugin.json，唯一必填 name，kebab-case，所有组件以其为命名空间）：description、version、author{name,email,url}、homepage、repository、license（SPDX）、keywords、displayName、metadata、组件声明字段 commands/agents/skills/hooks/mcpServers/lspServers/monitors/outputStyles/workflows/themes（path 或对象数组，多数是替换默认目录扫描、skills 是追加）、settings、userConfig（安装时向用户收集配置，type/title/description/required/default/options/sensitive 等）、channels、defaultEnabled、dependencies、experimental 容器。marketplace.json 顶层必填 name（受保留名与命名规则约束，官方保留 claude-plugins-official、anthropic-agent-skills 等十余个且 anthropics 域名来源才能用）、owner{name 必填,email,url}、plugins 数组；可选 $schema、description、version、metadata.description/version/pluginRoot（裸名插件根）、forceRemoveDeletedPlugins、renames、allowCrossMarketplaceDependenciesOn。plugins 条目必填 name 与 source，另接受 description、version（plugin.json 优先并警告）、category、tags、strict（默认 true，决定条目组件字段与 plugin.json 合并还是冲突失败）、relevance、dependencies、defaultEnabled、displayName、metadata、headers/headersHelper。plugin 内 skill 用标准 SKILL.md，官方最小示例的 frontmatter 仅写 description（name 取目录名）；Claude Code 扩展字段（when_to_use/model/effort 等）照常可用，但仅 Claude Code 生效。

**description_style**: plugin 的 description 是 /plugin 面板列表里用户看到的一行说明，validate 会在缺失时警告；skill 的 description 决定自动触发，官方示例写法为 "Reviews a pull request for style and test coverage. Use when asked to review code."（做什么 + Use when 触发条件），与开放规范一致的触发关键词自含写法；官方 marketplace 的插件详情页额外显示 context cost 两项 token 估算：Every turn（每条消息常驻成本）与 When invoked（skill/agent 载入后成本），相当于把 description 与常驻成本一起暴露给安装者。

**spec_conformance**: plugin/marketplace 是 Claude Code 专属格式，不跨端；但其中的 skills 组件遵循 Agent Skills 开放规范，构成与 vercel-labs/skills CLI 的互通点：skills CLI 会发现 .claude-plugin/marketplace.json 或 plugin.json 中 skills 数组声明的路径，按声明深度提取（不受默认 3 层目录下探限制），从而把同一仓库装进其他 78 个 agent。SKILL.md 层面仅用规范 6 字段即可被双生态识别。

### 兼容性

**agent_support_matrix**: plugin 本身仅 Claude Code 加载（终端、桌面 app、IDE 扩展、云会话等 surface）；claude.ai 聊天与 Cowork 支持另一部分组件集（官方另有 platform-support 组件对照表，LSP、monitors 等不适用）；其他 agent（Codex/Cursor/Gemini CLI 等）不加载 plugin，但可经 skills CLI 只取其 skills 组件分发。能力分层问题在 plugin 内不存在（全组件同端生效），分层发生在跨 surface 与跨 agent 时。

**install_path_mapping**: 安装后落盘于用户级 ~/.claude/plugins/：known_marketplaces.json（每个已抓取 marketplace 的 source、installLocation、lastUpdated、autoUpdate，全用户唯一）、installed_plugins.json 与 cache/（插件文件本体）；启用状态写 settings 的 enabledPlugins，marketplace 声明写 extraKnownMarketplaces。项目共享途径：plugin 目录放 .claude/skills/（会被识别为 @skills-dir 来源的 plugin）或在 .claude/settings.json 的 enabledPlugins 里列出并经仓库分发；Claude Code 明确不扫描项目的 .claude/plugins/ 目录。skill 本体作为 plugin 组件不落各端 skills 目录，由 plugin 加载器统一挂载。

**feature_degradation**: 不涉及跨 agent 降级（Claude Code 专属），降级发生在两个维度：1) 跨 surface——claude.ai/Cowork 只加载部分组件（另见组件对照表）；2) 仓库分发的项目级 plugin 受信任检查约束：来自仓库而非用户本人安装的内容需经过项目信任确认，且其声明的 MCP bundle（.mcpb/.dxt 或插件目录外文件）会被跳过、后台 monitors 不加载（防不可信代码执行），用户自己 ~/.claude/skills/ 下的 plugin 不受限。

**trigger_mechanism**: plugin 的 skill 以斜杠命令 /<plugin-name>:<skill> 显式运行，同时按 description 自动加载（用户请求匹配时 Claude 自主调用）；subagent 以 @agent-<plugin>:<name> 调用；安装/更新后需 /reload-plugins 或重启会话生效（面板关闭时自动触发 reload，会提示缓存失效风险）。浏览入口是 /plugin 的 Discover 标签（列出已注册 marketplace 的插件，可搜索）；条目的 relevance 字段可让 Claude Code 在会话内容匹配时主动推荐插件；claude.ai 侧的插件经账号同步进终端（synced 来源）。

### 分发与安装

**install_methods**: 安装三条路：1) 面板式——会话内 /plugin install <name>@<marketplace> 打开详情页（显示 Will install 组件清单、Last updated、context cost），选 user/project/local 三档作用域后安装；/plugin 浏览 Discover；2) shell——claude plugin marketplace add <owner/repo|URL|本地路径> 注册市场（支持 --marketplace 参数顺带装）、claude plugin install、claude plugin list/details、/plugin enable|disable|uninstall；3) 无市场分发——直接发 plugin 目录或 zip、--plugin-dir 加载本地目录、放 .claude/skills/ 自用；面向公众则提交 Anthropic 官方目录（claude-plugins-official，含 commit-commands 等示例）。GitHub owner/repo 简写会先试 SSH 再 HTTPS，私有库用现有 git 凭证；组织可用 managed settings 强制预装（Managed 作用域）。

**update_mechanism**: marketplace 级自动更新：会话启动后 Claude Code 后台刷新开了 auto-update 的市场并更新其中已装插件（运行中会话保持旧版本，提示 `Plugin updated: <name> · Run /reload-plugins to apply`）；默认开启的是 claude-plugins-official 等官方市场（knowledge-work-plugins、first-party-plugins 除外）与 claude.ai 来源市场，第三方与本地市场默认关闭；手动用 /plugin marketplace update、claude plugin update、详情页 Update now；known_marketplaces.json 的 autoUpdate/lastUpdated 承载状态。

### 内容组织

**taxonomy**: marketplace 内的自由分类靠 plugin 条目的 category 与 tags 字段（供 /plugin 搜索与目录组织），官方目录自身按功能分类展示；plugin 内部按组件默认目录组织（skills/、agents/、hooks/ 等），不做业务分类；renames 字段维护插件改名映射，forceRemoveDeletedPlugins 处理下架联动。

**docs_vs_skills**: 官方给了"要不要打包成 plugin"的决策边界：一次性知识或单个工作流——独立 skill（一个目录一个 SKILL.md）就够，放 .claude/skills/ 或 skills 目录即可被加载；需要把 skills+agents+hooks+MCP servers 等作为一个单位统一分发、启用、更新、授权——才值得做 plugin；命令式内容——官方明确新命令一律写成 skill（skill 能按名运行还能携带目录内附属文件），commands/ 仅为存量兼容保留；纯背景知识——保持文档形态不进 plugin（plugin 常驻成本只该花在会被触发的内容上，Every turn token 估算就是为此暴露）。对本仓库：单条 prompt/技巧先做独立 skill；只有当出现"中文 skill 集 + 配套 hooks/MCP"成组分发需求（如团队规范全家桶）时才升级为 plugin + 私有 marketplace；指南长文保持 docs。

**readme_index**: 无 README 索引概念（官方功能而非仓库）；等价的发现与盘点入口：/plugin 面板（Discover/Installed/Errors 标签，可搜索过滤、Space 启停、f 收藏）、claude plugin list（带 Version/Scope/Status）、claude plugin details（组件清单如 Skills (1) hello）；marketplace 的 description/version 充当目录元数据。

### 质量与维护

**validation**: `claude plugin validate <path>`（对 plugin 或 marketplace 目录均可）：校验 JSON 语法、必填字段（如 owner 缺失报 Invalid input）、命名规则（字母数字开头、字母数字._-、保留名）、相对 source 含 .. 直接报错、顶层与条目的未知字段给警告、逐个检查 relative-path 插件的 plugin.json；validate 与 install 分层报错——路径不存在的目录 validate 通过而 install 时报 Source path does not exist，远端 repo/path 错误也只在安装时暴露；保留名冲突（如冒充官方市场、control/bidi 字符、另一拼写变体）在 add 时拒绝。官方建议每次编辑后 validate 并本机先装一遍。

**evals**: 官方评测闭环 `claude plugin eval`（需 Claude Code v2.1.269+，Git 2.31+）：套件放 plugin 的 evals/ 目录（可用 manifest 的 experimental.evals 改路径），每个 case 一个子目录，含 prompt（真实用户式请求，可设 turn/时间限额与工具限制）+ 一个或多个 grader（对回复/转录/产出文件的通过性检查：正则、工具是否被调用、llm rubric 由第二个模型打分、baseline 对比）；非确定性 agent 评测默认每 case 跑 3 次取均值，并自动做 no-plugin 基线双臂对照，输出 WITH/W-OUT 两分数及差值 Δ（插件净贡献，两边都满分说明插件没起作用）；llm/baseline grader 每次运行另加 3 个短 judge 调用。`claude plugin eval init` 交互式让 Claude 读插件、提议正反例 prompt、设计并试跑 grader、落盘成套件；每次运行与 judge 都是真实计费模型调用（记入套餐或 API 账单）。注意：官方文档明示 plugin eval 与 skill-creator 的 evals/evals.json 格式互不读取——前者评 plugin 整体（CI 门禁向），后者在会话内迭代单个 skill（描述触发率调优向）。

**health_check**: 加载问题：/plugin 的 Errors 标签列出加载失败原因（如 Plugin not cached），配套 troubleshooting 文档逐错误给解法；/reload-plugins 重载并会在破坏 prompt cache 时警告；成本监控：官方 marketplace 插件详情显示 context cost（Every turn 每轮常驻 token / When invoked 载入后 token）两项估算，等于安装前的常驻成本体检；已装管理：Installed 标签查看 Version/Scope/Status 与启停。更细的 skill 级触发率与常驻成本报告用 /skill-doctor（另条目）。

**versioning**: plugin.json 的 version 字段是用户停留版本的依据（改它才推送新版本），条目与 manifest 同时设 version 时 plugin.json 优先并警告；marketplace.json 也有 version；git 类 source（github/url/git-subdir）可用 ref/sha 精确锁定；变更管理字段：renames（旧名→新名映射，null 表示已删除）、forceRemoveDeletedPlugins（从 plugins 移除后自动卸载用户侧插件）、strict（默认 true，条目组件字段追加进 manifest，false 时声明组件即冲突拒载）、dependencies（插件间依赖，装时自动从配置市场解析补装）；本地相对路径开发模式下编辑即时生效（重启会话或 /reload-plugins），无需改 version。

### 迁移方案

**migration_path**: 现有 AICodingTips 内容接入 plugin 体系的路径与优先级：1) 先 skill 后 plugin——官方决策边界是"单个知识用 skill，成组组件才用 plugin"，故先把 Prompt Engineering/ 操作型条目做成独立 SKILL.md（.claude/skills/ 即被识别为 skills-dir plugin，无需清单即可跑通）验证触发；2) 成组打包——把同域内容捆成一个 plugin：.claude-plugin/plugin.json（name/description/version/author）+ skills/<分类>/<name>/（Android 规范类可带 references/ 放 PDF、scripts/ 放检查脚本），每 skill 自带 when-to-use 描述控制常驻成本；3) 建市场——仓库根加 .claude-plugin/marketplace.json（name 避开保留名，plugins 数组列条目，插件可 github/git-subdir 指向别仓），claude plugin validate 通过后推 GitHub，成员 `claude plugin marketplace add hacket/AICodingTips` 一条命令接入，项目可在 .claude/settings.json 的 enabledPlugins 里声明实现仓库级共享；4) 分发面——plugin 仅 Claude Code 生效，多端需求用 skills CLI 同源分发（其能读 marketplace.json 的 skills 声明），中文公众分发另投官方目录。优先级：单 skill 化收益最大且可逆，plugin 化留到有 hooks/MCP 捆绑需求时再做。

**commands_to_skills**: 官方文档明确等价与方向："Commands are the older format: a skill runs by name the same way and can also carry supporting files in its own directory, so write new ones as skills and keep commands/ for files you already have"。等价关系：一个 command 的 Markdown 文件 ≈ 一个仅含 description frontmatter 的单文件 skill；plugin 内两者都以 /<plugin>:<name> 运行、吃同样的 frontmatter。迁移做法：存量 command 保持不动即兼容；新增或改动时改写为 skills/<name>/SKILL.md（description 补 when-to-use 触发语，附属文件收进目录），manifest 的 commands/skills 字段可分别指定路径；旧 command 的 allowedTools/model 等参数在 command 对象与 skill frontmatter 中均有对应。

### 自动化

**toolchain**: skill-creator 已官方插件化：anthropics/skills 仓库注册为 marketplace（/plugin marketplace add anthropics/skills → 名为 anthropic-agent-skills，含 document-skills、example-skills、claude-api、academy-guide 等插件，skill-creator 在 example-skills 内），官方 plugin-evals 文档直接称其为 "the skill-creator plugin"；其 scripts 提供 init/迭代（run_loop.py）、校验（quick_validate.py、package_skill.py 打包上传 claude.ai）、评测（run_eval.py、aggregate_benchmark.py、generate_report.py 的 eval-viewer）、触发率调优（improve_description.py）。此外 `claude plugin eval init` 交互生成评测套件；claude.ai 侧另有 /create-skill 类脚手架（属 claude-ai-sync 条目范围）。

**ci_gate**: `claude plugin eval` 以非零退出码报告失败，官方支持把分数阈值（--threshold，默认 1.0）跑进 CI 做门禁（文档设 "gate CI on the score" 专节）；流程上前置 `claude plugin validate`（语法与清单校验）再跑 eval（行为与净贡献评测）；因每次 eval 是真实计费模型调用，CI 中注意成本控制与凭据环境（Bedrock/Vertex 等需在同一 shell 环境变量下运行）；另一条无关路线是 skills CLI 的 check/frozen-lockfile CI gate（属 npx-skills 条目）。

**不确定字段**（deep 阶段如实标注，未编造）:
- activity
- scale

---

## 9. claude.ai Skills 同步 + Skills API（云端三条分发通道）

### 基本信息

**name**: claude.ai Skills 同步 + Skills API（云端三条分发通道）

**owner**: Anthropic 官方（claude.ai 产品功能 + Claude API 平台功能 + anthropics/skills 官方仓库的 package_skill.py 打包脚本）

### 格式规范

**dir_structure**: 三条通道共用同一目录约定：skill = 一个目录，顶层必须有 SKILL.md（YAML frontmatter + 正文指令），可选 scripts/（可执行脚本）、references/（参考文档）、assets/（模板资源）。上传打包形态：claude.ai 网页上传与 Skills API 都接受 zip 或逐文件 multipart；zip 内 skill 文件夹应位于根（官方帮助中心明确 'The ZIP should contain the skill folder as its root (not a subfolder)'，即正确结构 my-skill.zip → my-skill/{SKILL.md, resources/}，文件直接散在 zip 根会判错）；API 侧要求 SKILL.md 位于上传根或单个包裹目录顶层；package_skill.py 自动以 skill 目录父级为基准打包（zip 内含顶层 skill 文件夹），并排除 __pycache__、node_modules、*.pyc、.DS_Store 和 skill 根部的 evals/ 目录。

**spec_conformance**: 仅用 6 规范字段（name/description/license/compatibility/metadata/allowed-tools）的 skill 可无损走全部三条云端通道（claude.ai 上传、Skills API、package_skill 打包）并在 Claude Code 本地直接加载；Claude Code 专属扩展字段（when_to_use/model/effort/context/hooks/paths 等）在三云端通道一律硬报错（非忽略），因此'云端分发'强制 spec 符合。反向成立：Claude Code 接受全部 6 规范字段，无需为本地做改动。Claude Code 专属 body 特性（! 命令注入、@ 文件附加、${CLAUDE_PROJECT_DIR} 等占位符）在 claude.ai 聊天与 API 中不生效。

### 兼容性

**agent_support_matrix**: 云端通道的'端'是 Anthropic 自家 surface 而非第三方 agent：claude.ai 聊天、Cowork（桌面）、云会话/云线程/routines、终端 Claude Code（账号登录）、Claude 桌面 app、M365 add-ins（Excel/PowerPoint/Word/Outlook 侧边栏）共享账号 skill 列表；API 通道则覆盖 Messages API、Managed Agents（agent 配置的 skills 数组、GitHub 仓库挂载）、Claude Platform on AWS、Microsoft Foundry（Foundry 不支持 skill 版本下载端点）。四层能力对应：basic（SKILL.md 加载）全 surface 支持；allowed-tools 预授权在云端走各自 permission 流（claude.ai 由产品权限模型接管，终端同步后走 Claude Code 权限流）；context-fork 与 hooks 这类 Claude Code 专属能力在云端无对应物（skill 用 6 字段时本来也无法声明）；Claude API 侧 skill 运行在 code execution 容器：无网络、不能运行时装包（依赖必须预装）、仅预配置包可用，而 claude.ai 侧网络访问随用户/管理员设置可为全开/部分/无，Claude Code 本地全网络。

**install_path_mapping**: 账号 skill 同步到终端的落盘：~/.claude/skills/synced/（保留名，任何大小写的 synced 目录名都被 Claude Code 占用，自建同名 skill 会被跳过）；命名空间保留名 anthropics 与 anthropic-skills:* 前缀（同名本地 skill/command 不加载并给 startup notice，同名 plugin 可加载但 anthropic-skills:<name> 永远指向同步 skill）。对照本地三级：~/.claude/skills/（个人）、项目 .claude/skills/（项目）、managed settings 目录 .claude/skills/（企业）。停止同步时已下载 skill 移入 ~/.claude/skills/.trash/ 保留待清理。

**feature_degradation**: 同步 skill 相对本地 skill 的降级（Claude Code v2.1.228+ 规则）：frontmatter 层——allowed-tools 授权仍生效但走正常 permission flow（组织开 allowManagedPermissionRulesOnly 时不生效）；description 等展示文本被 sanitize（移除控制字符、尖括号转义防伪造内部格式）。body 层按运行位置分三档：云会话保持本地行为；桌面 Cowork 会话把 ! 命令行替换为 disableSkillShellExecution 占位符；本机终端会话完全不执行 ! 命令、不附加 @ 引用文件、不替换 ${CLAUDE_PROJECT_DIR} 与 ${CLAUDE_SESSION_ID}（以字面文本进入上下文）。API 容器侧另有限制：无网络、无运行时安装。Cowork/cloud 会话不读本机 ~/.claude/skills/，只加载账号启用列表。

**trigger_mechanism**: claude.ai 各 surface：自动触发为主（请求匹配 description 时 Claude 自主调用，M365 add-ins 中亦然），侧边栏输入 / 可列出并选择 skill；终端：同步 skill 全名 /anthropic-skills:<name>，无冲突时短名 /<name> 也可用（同名冲突时短名归本地命令，/skills 列表给出说明）；开关机制在源头——claude.ai 的 Customize > Skills 逐个 toggle，on 才同步，Anthropic 内置 pdf/xlsx 恒同步。description 通用触发写法（what+when 自含）是跨端一致触发的基础。

### 分发与安装

**install_methods**: 三条云端通道 + 若干补充入口：1) 网页上传——claude.ai Customize > Skills → '+' → '+ Create skill' → 'Upload a skill'，上传 zip（需 Pro/Max/Team/Enterprise 且开启 code execution；Free 计划可用内置与示例 skill [以帮助中心最新表述为准]）；2) Skills API——POST /v1/skills，multipart 传 zip 或逐文件（文件名即路径，如 financial_skill/SKILL.md），SDK 有 files_from_dir 助手，CLI 用 ant apply 直接传目录；3) package_skill.py 打包——anthropics/skills 仓库 skill-creator 的脚本，校验后产出 <name>.skill（zip），再走通道 1/2 上传。补充入口：Team/Enterprise Owner 可 provisioning（org 设置上传、全员自动出现，带 team 标识）；成员可 share 给同事/组、'Publish to org' 发布进组织目录（Cowork Customize '+' 目录的 Skills 标签可 Install）；Claude for Mac Cowork 支持'Record a skill'录屏自动生成 skill（Pro/Max/Team）；anthropics/skills 官方仓库可整体注册为 Claude Code marketplace（/plugin marketplace add anthropics/skills → document-skills / example-skills 两个 plugin）。

### 内容组织

**taxonomy**: 云端通道本身无公开分类体系：claude.ai 的 skill 列表是账号级扁平清单（Cowork 目录页有 Skills 标签，支持按内置/自定义/组织 provisioned 区分）。参照系是 anthropics/skills 官方仓库：按 Creative & Design、Development & Technical、Enterprise & Communication、Document Skills 四域组织，并在 marketplace 形态打包为 document-skills 与 example-skills 两个 plugin。API 侧以 List Skills 的 source 参数分 anthropic（内置 pptx/xlsx/docx/pdf）与 custom（skill_ 前缀）两类。

**docs_vs_skills**: 云端场景下 skill 与文档的边界判定：适合做 skill 的内容——有明确触发时机（description 能写清 when to use）、步骤化/程序性、希望 Claude 在聊天/Cowork/终端跨 surface 复用、需要捆绑脚本或模板的操作知识（如'按公司品牌规范做 PPT'、'用指定流程生成周报'）；应保持文档形态的内容——没有触发语义的静态参考资料（编码规范全文、命令速查表、PDF 手册）：它们的价值在'被查阅'而非'被执行'，塞进 skill 会让 description 难以写准、误触发率高，且 6 字段限制下也放不下复杂元数据。折中做法：文档保持 repo 形态，另做一个'索引 skill'（description 写'当用户问 X 规范时使用'，正文引用/内联关键条款）。云端的两个额外约束影响边界：一是 30 MB/请求 20 skill 的容量边界，二是 API 容器无网络——依赖在线抓取的'文档型 skill'在 API 通道失效。

**readme_index**: 无传统 README：claude.ai 侧入口是 Customize > Skills 列表与 Cowork 的 '+' 目录；终端侧 /skills 菜单把同步 skill 归入 'claude.ai sync' 分组（/ 与 /context 同样标注来源），/skills 还会解释每个失去短名的同步 skill；API 侧用 GET /v1/skills 列出（可按 source 过滤）。

### 质量与维护

**validation**: 通道内置校验：package_skill.py 打包前跑 quick_validate.py——6 字段白名单、必填 name/description、命名规则，失败即拒绝打包；claude.ai 上传与 Skills API 在服务端执行同样规则（意外字段硬报错、zip 结构错误、skill 文件夹名与 name 不匹配、非法字符等都在上传时拒绝，帮助中心 troubleshooting 列了常见报错）；名称保留词（anthropic/claude）与 64/1024 长度限制在两端一致。plugin 形态另有 claude plugin validate。

**health_check**: 终端侧体检：/skills 查看 claude.ai sync 分组实际同步了哪些 skill、短名占用情况；同步不生效的排查点——会话是否用 claude.ai 账号登录并拉取 feature flag（Bedrock/Foundry 等企业配置不拉 flag 则不同步）、会话中 /login 后需重启才开始同步、headless 未设 CLAUDE_CODE_SYNC_SKILLS；误删恢复走 ~/.claude/skills/.trash/（注意：直接删 synced 目录会被下次同步下回来，正确做法是去 claude.ai 关掉）。常驻 context 成本：云端同本地——未触发仅 name+description 占 context，监控用 /context。

### 迁移方案

**migration_path**: AICodingTips 内容经云端通道分发的路径与优先级：前置改造——所有候选 skill 的 frontmatter 收敛到 6 规范字段（去掉 Claude Code 专属字段，或做'本地增强版/云端分发版'双文件），description 按 200 字符内含触发语义重写。优先级建议：1) 第一批上 claude.ai 个人账号（最快见效）：Prompt Engineering/ 中高频、单文件可描述的条目——开发类（7 个）与写作类（3 个）里步骤化程度高的先做，用 package_skill.py 校验打包 → 网页上传 → 聊天实测触发 → 迭代 description；2) 第二批做 org 分发（若有 Team/Enterprise）：走 provisioning 或 publish to org，ClaudeCode/ 学习指南类中'操作型'内容（如 Claude Code 配置流程）适合，注意成员可自行 toggle；3) API 通道仅在需要程序化集成（自建工具调 Claude API + skill）时启用，成本是维护版本链与 30MB/20-skill 约束。不建议上云的：Android 编码规范全文、COMMANDS.md 速查这类查阅型内容保持文档形态（或做索引 skill）。注意：账号同步到的是'用 claude.ai 账号登录的终端会话'，不等于把 skill 发布给公众——公开分发仍走 skills.sh/plugin marketplace 通道（另见对应条目）。

**commands_to_skills**: 云端通道没有独立 commands 概念，一切皆 skill；本地 .claude/commands/ 的旧命令若要上云，先转成 skill 目录（SKILL.md + 6 字段 frontmatter，正文沿用命令内容）再上传。同步到终端后以 /anthropic-skills:<name> 全名运行（无冲突时短名 /<name> 等价），与本地 skill 的斜杠调用体验一致，可视为 commands 并入 skills 的云端等价物。

### 自动化

**toolchain**: 云端三通道配套工具链：skill-creator（anthropics/skills 仓库，官方 plugin 化，含 package_skill.py 打包、quick_validate.py 校验、init_package 脚手架）；claude.ai 网页的 '+ Create skill' 引导与 Record a skill 录屏生成（Claude for Mac Cowork，Pro/Max/Team）；SDK 助手（Python files_from_dir 目录上传、ant CLI 的 ant apply）；调试用 GET /v1/skills 与 List Versions。

**ci_gate**: 自动化程度分层：Skills API 是唯一可完整脚本化的通道——上传/新版本/列表/删除都有端点，可在 CI 里做'打包（package_skill 校验）→ 上传测试 workspace → 跑测试 Messages → 比对 → 决定是否发版'，配合 pin 版本实现发布门禁；claude.ai 网页通道无 API、无 CI 入口（org provisioning 也仅限网页操作）；质量 gate 的系统化方案仍依赖 plugin 通道的 claude plugin eval 非零退出码门禁（另见 plugins-marketplace 条目）。

**不确定字段**（deep 阶段如实标注，未编造）:
- activity
- description_style
- evals
- frontmatter_fields
- scale
- versioning

---

## 10. 第三方 skill 目录站与 awesome 集合（发现渠道）

### 基本信息

**name**: 第三方 skill 目录站与 awesome 集合（发现渠道）

### 格式规范

**dir_structure**: 目录站对源结构的要求分两档：工具型目录（skills.sh）要求可安装——skill 需是标准结构（目录 + SKILL.md，可选 scripts/references/assets），且仓库需把 skill 放在 CLI 可发现的容器路径（仓库根 SKILL.md、skills/、.claude/skills/、.agents/skills/ 等约 60 个约定位置，或用 skills.sh.json 声明自定义 paths）；清单型目录（awesome 集合、buildwithclaude）只要求链接可达——awesome 集合条目是'名称 + GitHub 链接 + 一句话描述'，指向任意第三方仓库，不校验其内部结构；buildwithclaude 介于两者之间（本身是 Claude Code marketplace 格式，plugin 内含标准 skills/ 目录）。

**description_style**: description 在目录生态里身兼三职：目标端触发文本（what + when 自含）、目录站搜索与展示文本（skills.sh 站内搜索、条目页、leaderboard 展示的即 SKILL.md 的 name/description）、awesome 集合里的一行人工摘要（作者在 PR 里自写，风格是'动词开头 + 适用场景'）。写法约束以最严端兜底：核心触发语义放前 200 字符（claude.ai UI 口径）、总长不超 1024（规范上限）、避免尖括号与控制字符。skills.sh 官方模板指引同样是 'What this skill does and when to use it'。

**spec_conformance**: 目录站收录不要求符合 Agent Skills 规范（agentskills.io），符合度影响的是收录后的可用面：仅用 6 规范字段的 skill 经 skills.sh 安装到 79 个 agent 均可加载（各端对 allowed-tools 等字段有取舍），上 claude.ai/API 无障碍；带 Claude Code 扩展字段的 skill 在 skills.sh/awesome 集合照常收录、在 Claude Code 完整生效，但无法走 claude.ai 上传通道（硬报错）。官方 anthropics/skills 仓库自身的 skill 全部符合 6 字段规范（document-skills 四件套即 claude.ai 内置 pdf/xlsx/docx/pptx 的同源实现）。

### 兼容性

**agent_support_matrix**: 各渠道的目标 agent 面不同：skills.sh/npx skills 面向全部 79 个 coding agent（OpenCode、Claude Code、Codex、Cursor 等，官方维护 docs/agents.md 兼容矩阵，四层能力：basic 加载全支持、allowed-tools 多数端尊重、context-fork/hooks 仅 Claude Code）；buildwithclaude 只面向 Claude Code（plugin marketplace 格式）并兼顾 claude.ai 使用场景的浏览发现；awesome 集合与 claude-plugins.dev 不绑定安装器，人工阅读后自行安装到任何端；anthropics/skills 仓库同时提供 Claude Code（marketplace 安装）、claude.ai（内置同源）、API（文档指引）三端路径。

**install_path_mapping**: 经工具型目录安装时的落盘由安装器决定：npx skills add 按目标 agent 写入对应目录（Claude Code 为项目 .claude/skills/ 或 -g 全局 ~/.claude/skills/，Codex/Cursor/Cline 等各有映射，全表在 vercel-labs/skills 的 docs/agents.md）；buildwithclaude 走 /plugin marketplace add davepoon/buildwithclaude，plugin 落 ~/.claude/plugins/；awesome 集合的条目由用户手动 git clone/复制到目标目录，路径自担。

**feature_degradation**: 渠道层本身不产生降级，降级发生在安装目标端：同一 skill 经 skills.sh 装到非 Claude Code 端时 context: fork/hooks 不执行、部分端忽略 allowed-tools、when_to_use 等字段被略过（详见 npx-skills 条目）；装到 Claude Code 则全字段生效。awesome 集合无任何转换层，SKILL.md 原样交付。需要注意的反向风险：目录站收录的第三方 skill 未经验证，恶意 skill 可诱导工具调用与数据外泄，官方安全指引要求审计后再用（skills.sh 用三方扫描缓解，见 validation 字段）。

**trigger_mechanism**: 渠道不影响触发机制，触发由安装端决定（Claude Code 自动触发 + 斜杠命令；Gemini CLI 需 consent；Cursor 走 Custom Mode 等）。渠道层的'触发'概念是发现：skills.sh 的搜索与 leaderboard、Topics 页把 skill 暴露给用户/agent；值得一提 find-skills（vercel-labs/skills 仓库，累计安装第一）本身就是让 Claude 在会话内按需搜索并安装 skills.sh 目录的 skill，形成'对话中即装即用'的元通道。

### 分发与安装

**install_methods**: 各渠道安装方式：skills.sh——npx skills add <owner/repo>（可 --skill 选单个、-a 选 agent，Node 22.20+；仓库 README 可挂 skills.sh 徽章）、npx skills find 交互搜索、npx skills use 免安装单次使用；buildwithclaude——/plugin marketplace add davepoon/buildwithclaude 后 /plugin install <name>，或 npx claude-plugins install <id>（需 Claude Code v2.0.12+）；anthropics/skills——/plugin marketplace add anthropics/skills 再装 document-skills 或 example-skills，也可 git clone 后手动放置；awesome 集合——纯人工：点链接进第三方仓库，按该仓库 README 手动安装（多为 clone/symlink/复制）；claude-plugins.dev——配套 npx claude-plugins install/list/enable/disable CLI。

**update_mechanism**: skills.sh 生态：skills-lock.json 记录来源与内容哈希，npx skills check 检查更新（有更新退出码 1，可当 CI 门禁）、npx skills update 更新，experimental_install 可从 lock 恢复、experimental_sync 从 npm 依赖同步 skill；buildwithclaude/plugin 通道：marketplace 自动更新（会话后台刷新，/reload-plugins 生效）；awesome 集合：无任何更新机制，用户自行 star/watch 源仓库、手动同步。

### 内容组织

**taxonomy**: 各渠道分类法：skills.sh——导航五区（Skills 单 skill 排行 / Packs 打包 / Topics 主题 / Official 官方 / Audits 安全），榜单维度 All Time、Trending 24h、Hot、8 周窗口；ComposioHQ 集合——10 个领域分类（Document Processing、Development & Code Tools、Data & Analysis、Business & Marketing、Communication & Writing、Creative & Media、Productivity & Organization、Collaboration & Project Management、Security & Systems、App Automation via Composio）；anthropics/skills——4 域（Creative & Design / Development & Technical / Enterprise & Communication / Document Skills）；buildwithclaude——按组件类型（plugins/skills/MCP servers）+ Stories 社区故事 + curated picks。整体以'按领域/场景'为主流，按工具的仅在 pack 级出现。

**docs_vs_skills**: 目录站是'发现层'而非内容层，与 skill/文档的边界决策正交，但影响分发策略：决定做 skill 的内容（程序性、可触发、跨会话复用）才值得提交目录站获取分发与安装遥测；保持文档形态的内容（规范全文、速查表）不该上目录站，但可以在自家 README 里维护'awesome 风格'的索引链接到外部 skill（模仿 ComposioHQ 的分类导航）。目录站的存在把'要不要做成 skill'的判断外化了——作者看 leaderboard 与 Topics 的供需缺口来选题（如 mattpocock/skills 的 TDD/code-review 类高频安装证明了开发工作流类 skill 的需求）。

**readme_index**: 各站索引形态：skills.sh 用 leaderboard + Topics + 站内搜索 + 每仓库 skills.sh/owner/repo 页（README 可反向挂徽章）；awesome 集合即 README 本身（目录树 + 分类锚点 + 逐条链接，Contents 一节做导航）；buildwithclaude 有站内搜索（Ctrl K）+ curated picks + Stories；anthropics/skills README 按域链接到 skills/ 子目录并给三端安装指引。对自建仓库的启示：README 索引 + 目录分类 + 可安装徽章是目录站收录与用户发现的标配三件套。

### 质量与维护

**evals**: 目录生态没有质量评测，只有两类代理信号：流行度——skills.sh 排行榜基于匿名安装遥测（官方声明只统计装了哪些 skill，不收集个人信息与使用模式），反映分发效果而非质量；安全——Audits 三方扫描。评估一个候选 skill 的实际做法是社区通行的手动流程：读 SKILL.md 与 scripts 源码审计 → 沙箱试装 → 用自己的场景 prompt 测触发与效果 → 再决定保留。这与 Claude Code 官方的 claude plugin eval 自动化评测是互补关系（目录站管发现，evals 管质量）。

**health_check**: 渠道层无常驻体检工具：安装侧用 npx skills check/list 盘点已装与更新状态，安全侧看 skills.sh/audits 页评级；skill 本身的加载健康由安装端负责（Claude Code 的 /skills、/doctor、/plugin Errors 标签）。对仓库作者的'渠道健康'信号：skills.sh 仓库页的安装量趋势、leaderboard 排名变化、awesome 集合的 star 增速。

**versioning**: 渠道不管理版本：skills.sh 与 awesome 集合都指向源仓库当前 HEAD，版本演进靠源仓库 commit（npx skills 的 lock 记录内容哈希实现事实上的版本锚定）；buildwithclaude 与 plugin marketplace 体系有 plugin.json 的 version 字段（用户停留版本依据）；anthropics/skills 的 document-skills 与 claude.ai 内置能力同源但发布节奏独立。作者侧最佳实践：在 SKILL.md 正文或 metadata 里自标版本 + 用 Git tag，因为渠道不代管。

### 迁移方案

**commands_to_skills**: 渠道层无 commands 概念，不涉及迁移；对想同时上目录站的旧 commands 内容，先按 Claude Code 的等价关系转 skill（同名斜杠调用等价，skill 还能带支撑文件），再走各渠道提交流程。skills.sh 生态里'一切皆 skill'，commands 形态在目录站不可见、不可安装。

### 自动化

**toolchain**: 渠道配套工具链：npx skills init（生成标准模板）、npx skills find/use/check/update、skills-lock.json、skills.sh.json（仓库自定义发现路径）、skills.sh 徽章（README 展示安装量）；buildwithclaude 的 npx claude-plugins install/list/enable/disable；官方侧 skill-creator 的 package_skill.py/quick_validate.py 用于上架前的规范校验；提交 awesome 集合用标准 GitHub PR（ComposioHQ 格式：链接 + 一句话描述 + By @author 署名）。

**ci_gate**: 目录渠道本身无 CI 门禁：收录不等同质量认证，skills.sh Audits 只管安全扫描。可自建的上架门禁组合：npx skills check（lock 漂移检测，退出码可 gate）+ claude plugin validate（结构校验）+ claude plugin eval（质量评测非零退出码 gate）+ 自写脚本跑 skills.sh/audits 或 Socket/Snyk 扫描结果拦截 High Risk，全部通过再提 PR 收录。skills.sh 的安装遥测可当发布后的效果回归指标（新版本发布后安装量/Trending 变化）。

**不确定字段**（deep 阶段如实标注，未编造）:
- activity
- frontmatter_fields
- migration_path
- scale
- validation

---

## 11. anthropics/skills（Anthropic 官方 Agent Skills 示例库）

### 基本信息

**name**: anthropics/skills（Anthropic 官方 Agent Skills 示例库）

**owner**: Anthropic 官方维护（marketplace.json 登记 owner 为 Keith Lazuka <klazuka@anthropic.com>；主要贡献者 rlancemartin、klazuka、cj-ant 等均为 Anthropic 员工）

**activity**: 184,683 stars、21,841 forks、1,445 个 open issues（2026-10-29 GitHub API 查询）；建仓 2025-09-22，最近提交 2026-10-28（Update mcp-builder skill: teach v2 of the MCP TypeScript SDK, #2087），保持每周级更新节奏；README 挂 skills.sh 徽章，是 skills.sh 目录站的头部条目；issue 区大量社区提问但贡献集中度高（top 贡献者 17 commits）

**scale**: 19 个 skill 目录 + spec/（1 个规范指针文件）+ template/（1 个模板文件）+ .claude-plugin/marketplace.json；全仓 446 个文件，skills/ 占 440 个；最大的 skill 是 claude-api（96 文件，覆盖 8 种语言 SDK 参考）与 docx（61 文件，内嵌完整 OOXML XSD schema）

### 格式规范

**dir_structure**: 每个 skill 一个自包含目录，SKILL.md 必需；可选子目录：scripts/（可执行 Python，如 docx 的 office 校验器与模板）、references/（按需加载参考文档，如 skill-creator/references/schemas.md）、assets/（eval_review.html 等），另允许自定义子目录（claude-api 按 SDK 语言分 csharp/curl/go/java/php/python/ruby/typescript/shared 九个目录）；部分 skill 附 LICENSE.txt；仓库根另有 spec/agent-skills-spec.md（现仅一行指针，指向 agentskills.io/specification，规范本体已迁出）与 template/SKILL.md（极简模板：name+description 两字段+一行正文）

**frontmatter_fields**: 实测全部 19 个 SKILL.md，只用 3 个字段：
1. name（19/19）：与目录名一致，小写连字符
2. description（19/19）：唯一触发依据，普遍很长（接近 1024 字符上限）
3. license（16/19）：两种写法——开源 skill 写 'Complete terms in LICENSE.txt'，docx/pptx/pdf/xlsx 四个文档 skill 写 'Proprietary. LICENSE.txt has complete terms'（source-available）；skill-creator、doc-coauthoring、mcp-builder 等 3 个无 license 字段
【关键结论】零扩展字段：没有 when_to_use、model、effort、allowed-tools、compatibility、metadata 任何一个——官方库是 agentskills 6 规范字段子集（仅用必填 2 项 + license）的示范实现；template/SKILL.md 也只有 name+description

**description_style**: 官方写法范本：祈使句开头明确使用时机（'Use this skill whenever the user wants to…'）；显式列举触发关键词（docx："Triggers include: any mention of 'Word doc', 'word document', '.docx', '.dotx'…"）；显式列举反例边界（docx："Do NOT use for PDFs, spreadsheets, Google Docs…"；claude-api 用大写 TRIGGER/SKIP 块）；描述用户意图而非内部实现；普遍用满几百字符逼近 1024 上限，靠关键词自含保证跨端触发不依赖仓库名或上下文

**spec_conformance**: 只用 6 规范字段的子集（name/description/license），零 Claude Code 扩展字段——因此所有 skill 可原样分发：Claude Code plugin 安装、claude.ai 网页上传（付费计划已内置全部）、Anthropic Skills API、package_skill.py 打包（skill-creator 自带）、以及 agentskills showcase 的 46 个客户端与 npx skills 覆盖的 80 个 agent；不存在扩展字段被忽略或报错的问题；唯一非规范约束是 docx/pptx/pdf/xlsx 的 Proprietary license（法律层面而非技术层面）

### 兼容性

**agent_support_matrix**: 仓库以 Claude 生态为第一目标（三层：Claude Code plugin、claude.ai 内置、Skills API）；因 frontmatter 全合规，skill 内容层任何支持 agentskills 规范的端都能加载；实际能力分层取决于端的工具面：多数 skill 的 scripts/ 是 Python（依赖 python-docx、openpyxl、openpyxl-stubs 等），在无 Bash/Python 执行能力的纯对话端（如 claude.ai 无 code execution 场景）降级为纯指令；skill-creator 的评测脚本直接调 claude 命令行，属 Claude Code 专属工作流

**install_path_mapping**: 官方分发自带路径，不依赖各端 skills 目录约定：1) Claude Code——/plugin marketplace add anthropics/skills 后经 marketplace.json 安装，落到 Claude Code 的 plugin 目录（非手放 .claude/skills）；2) claude.ai——付费计划云端内置，账号级自动同步终端；3) Skills API——服务端 /skills 接口；4) 第三方 npx skills add anthropics/skills 可装入 .agents/skills、.claude/skills 等各端约定目录；仓库本身不含任何 per-harness 目录

**feature_degradation**: 官方库不使用任何 Claude Code 专属能力（when_to_use/hooks/model/effort 等），无需 fallback 设计；唯一的端差异在脚本执行：skill 正文引用的 Python 脚本在 Claude Code/CLI agent 端正常执行，在纯对话端被当作参考代码；THIRD_PARTY_NOTICES.md 处理第三方依赖声明

**trigger_mechanism**: Claude Code：plugin 安装后自然语言提及即触发（README 示例："Use the PDF skill to extract the form fields from path/to/some-file.pdf"），亦可斜杠调用；claude.ai：自动触发（模型读 skill catalog）；API：/skills endpoint 定义可用集合；跨端通用触发完全靠 description 关键词自含——这是官方把 description 写长写满的直接原因

### 分发与安装

**install_methods**: 1) Claude Code plugin marketplace：/plugin marketplace add anthropics/skills，再 /plugin install document-skills@anthropic-agent-skills 或 example-skills@anthropic-agent-skills（marketplace.json 定义 5 个 plugin 分组：document-skills 4 个、example-skills 12 个、claude-api、academy-guide、discernment-nudge，合计覆盖全部 19 skill）；2) claude.ai 付费计划全部内置 + 支持上传自定义 skill；3) Claude API（Skills API Quickstart，docs.claude.com/en/api/skills-guide）；4) 第三方 skills.sh 目录站 / npx skills add anthropics/skills；5) git clone 手动复制

**update_mechanism**: 无 lock 文件：Claude Code 走 plugin marketplace 更新；claude.ai 云端自动；API 随服务端；git clone 用户手动 git pull

### 内容组织

**taxonomy**: skills/ 顶层平铺 19 个目录、零子分类；分类逻辑不在目录层而在 marketplace.json 的 plugins[].skills 数组——document-skills（docx/pdf/pptx/xlsx 文档处理）、example-skills（12 个创作/开发/沟通示例）、claude-api（API 参考）、academy-guide（学习推荐）、discernment-nudge（行为微调）；这是'目录平铺 + 分发层分组'的官方示范

**docs_vs_skills**: 边界示范极清晰：1) 过程性可执行知识做 skill——创建文档、构建 MCP server、做设计、写内部通讯等可重复工作流；2) 纯参考内容不独立成文，而是收进 skill 的 references/ 或语言子目录——claude-api 是'整本文档做成 skill'的范例：SKILL.md 只做薄路由（按任务与语言分发到 csharp/go/python/…/shared 96 个参考文件），既保留文档完整性又获得自动触发；3) 仓库级元信息（spec、模板、第三方声明）保持文档形态在根目录；对本仓库的启示：长参考文档（编码规范、API 手册）不必硬拆，可整体作为 skill 的 references 层，SKILL.md 承担路由与触发

**readme_index**: README.md 精简导航：Skills 概念一段 + About This Repository + Skill Sets 三链接（./skills、./spec、./template）+ 三端使用方法 + 创建基础 skill 教程 + Partner Skills；无逐 skill 索引表，浏览靠 GitHub 目录与 skills.sh 站点

### 质量与维护

**validation**: 仓库自身无独立校验目录、无 CI；校验能力内嵌在 skill-creator skill：scripts/quick_validate.py（快速校验 SKILL.md 合规）、package_skill.py（打包上传 claude.ai/API，打包即校验）；规范侧另有 skills-ref validate（agentskills/agentskills 仓库）；Claude Code 侧可用 claude plugin validate 校验裸 skills 目录

**evals**: skill-creator 是官方评测方法论的参考实现，内嵌完整工具链：1) 用例设计——evals/evals.json 存测试 prompt + expected_output；2) 双版本对照——每用例跑 with_skill/without_skill 各一次（干净上下文隔离），工作区按 iteration-N/{with_skill,without_skill}/ 组织，benchmark.json 汇总；3) run_eval.py 跑批 + aggregate_benchmark.py 做方差分析（多次运行统计稳定性）；4) improve_description.py 专项优化触发率（对应规范约 20 条正负例触发测试）；5) eval-viewer/generate_review.py + viewer.html 生成 HTML 结果审阅页；另有 analyzer/comparator/grader 三个子 agent 辅助定性评估；SKILL.md 正文明确描述'创建-评测-迭代-扩大测试集'循环

**health_check**: 仓库级无体检工具；依赖各端自带：Claude Code /skill-doctor（报告每 skill 常驻 context 成本与使用频率）与 /skills 菜单；本仓库 19 个 skill 的 description 都较长（数百字符），常驻 catalog 成本靠数量少（19 个）抵消

**versioning**: 无 git tag、无 release、skill 级无版本字段；marketplace.json 的 metadata.version 固定 1.0.0 从未变过；随 main 分支持续演进（成果型仓库而非发版型仓库）；许可混合：多数 skill Apache-2.0，docx/pptx/pdf/xlsx 为 source-available（LICENSE.txt 完整条款 + THIRD_PARTY_NOTICES.md）

### 迁移方案

**migration_path**: 对本仓库（AICodingTips）的直接启示：1) 结构上照抄'平铺 + 分组分发'——ClaudeCode/ 与 Prompt Engineering/ 的可执行内容转为 skill 后平铺一层目录即可，分组（如 Android 类、Prompt 类）放在 marketplace.json 的 plugins[].skills 数组，不为分类建子目录（也符合本项目'每目录 ≤8 文件'原则的替代思路：skill 数量增长靠 marketplace 分组消化）；2) 长文档不必硬转——docs/Android 编码规范等可仿 claude-api：SKILL.md 写薄路由（何时用、用哪部分）+ 规范全文放 references/ 按需读；3) description 照官方模板写：祈使句开头 + 触发关键词列表 + 反例边界（'不适用于 X'），中文内容建议关键词中英并列；4) license 字段对本仓库可省略（个人知识库）；5) 优先级：先转高频工作流类（编码规范查询、命令速查、开发类 prompt），README 导航类内容保持文档形态

**commands_to_skills**: 本仓库无 commands 目录、无命令层——官方示范是纯 skill 形态分发；Claude Code 的 commands 并入 skills 等价关系详见 claude-code-skills 条目；可借鉴的一点：marketplace.json 的 plugin 分组是'逻辑菜单'，同一 skill 可被多个 plugin 组引用（source: './' + skills 相对路径），比目录软链接干净

### 自动化

**toolchain**: 官方脚手架即 skill-creator skill 本身（创建-评测-迭代-打包闭环，含 analyzer/comparator/grader 子 agent 与全套 Python 脚本）；template/SKILL.md 提供两字段极简模板；第三方可用 npx skills init（vercel CLI）；本仓库另有 academy-guide（推荐 Claude Academy 课程）体现 skill 亦可做轻量知识路由

**ci_gate**: 无 CI workflow（仓库无 .github 目录）、无门禁脚本；质量保障完全依赖 skill-creator 的人工评测流程与 Anthropic 内部审查；对借鉴者的含义：示例库可不设 CI，但自用知识库若要防退化，可将 skills-ref validate 或 claude plugin validate 挂进 CI（见 agentskills-spec 条目 ci_gate）

---

## 12. obra/superpowers（多端 agentic skills 框架与软件开发方法论）

### 基本信息

**name**: obra/superpowers（多端 agentic skills 框架与软件开发方法论）

**owner**: Jesse Vincent（obra，博客 blog.fsck.com）与 Prime Radiant 团队（primeradiant.com）维护，提供商业支持（sales@primeradiant.com）；主要贡献者 obra:528、arittr:79 commits；MIT 许可

**activity**: 308,089 stars（2026-10-29 查询，与任务描述 307k 吻合）、27,401 forks、369 open issues；建仓 2025-10-09（源于 2025-10-09 博客发布文）；最近 push 2026-10-23，v7.0.1 发布于 2026-10-21；有 Discord 社区（discord.gg/35wsABTejz）、邮件发布通知、详尽 RELEASE-NOTES.md；贡献策略保守——一般不接受新 skill 贡献、不接受 agent 代写的 PR、要求人类用自己的话写 PR 摘要

**scale**: skills/ 源目录 15 个 skill；全仓 231 个文件：tests/ 70（非 LLM 集成测试）、docs/ 31（含 25+ 份按日期命名的设计 specs）、scripts/ 5、hooks/ 4、assets/ 3；per-harness 集成层 11 个 dot 目录/文件 + 根级 gemini-extension.json、GEMINI.md、package.json、index.js

### 格式规范

**dir_structure**: 三层架构：1) skills/ 唯一真源（15 skill 平铺）——每 skill 为 SKILL.md + 可选 references/（参考文档与 per-harness 工具映射，如 using-superpowers/references/{claude-code,codex,pi,antigravity,hermes,muse,gemini}-tools.md）+ scripts/（如 brainstorming 的本地 server、subagent-driven-development 的 sdd-workspace/review-package/task-brief）+ 顶层 prompt 模板 md（implementer-prompt.md、task-reviewer-prompt.md 等）；2) per-harness 集成层——.claude-plugin/.codex-plugin/.cursor-plugin/.devin-plugin/.kimi-plugin/.antigravity-plugin/.muse-plugin/.hermes-plugin/（各含 plugin.json）+ .opencode/（plugins/superpowers.js + INSTALL.md）+ .pi/（extensions/superpowers.ts）+ .agents/（plugins/marketplace.json）+ 根级 gemini-extension.json 与 GEMINI.md；3) 共享设施——hooks/（session-start 无扩展名脚本 + run-hook.cmd Windows/Unix 双态 polyglot 包装 + hooks.json/hooks-cursor.json）、docs/（849 行 porting-to-a-new-harness.md 权威移植指南 + specs/ 设计文档 + per-harness README + windows/polyglot-hooks.md）、tests/、scripts/（bump-version.sh 等 5 个）

**frontmatter_fields**: 实测全部 15 个 SKILL.md，只用 2 个字段：name + description（均为规范必填项）；零可选字段——没有 license、compatibility、metadata、allowed-tools，更无 when_to_use/model/effort/hooks 等 Claude Code 扩展字段；这是极致规范最小化：版本信息放在 plugin manifest 层（12 处 manifest 由 bump 脚本同步）而非 skill 层，skill 保持任何端可原样加载的形态

**description_style**: 统一触发式祈使句：全部以 'Use when…' 或 'You MUST use this before…' 开头（brainstorming："You MUST use this before any creative work - creating features, building components…"）；描述行为条件而非功能清单，单句到两三句，远低于 1024 上限；不写反例清单（与 anthropics/skills 长描述路线相反），靠条件精确性（'when implementation is complete, all tests pass, and you need to decide…'）收敛误触发；using-superpowers 的 description 'Use when starting any conversation' 本身就是自举机制的一部分

**spec_conformance**: 只用 2 必填规范字段 → skill 本体在所有支持 agentskills 规范的端（46 showcase 客户端 + npx skills 80 agent）均可加载；跨端差异被刻意隔离在 skill 之外的两层：工具映射层（references/<harness>-tools.md 或 manifest 内联 skillInstructions）与 bootstrap 注入层（SessionStart hook/进程内插件/指令文件）；porting 文档两条铁律：'skills 只写动作不写工具名，永不改 SKILL.md 适配 harness'、'一切经 harness 自身安装机制分发，永不改用户全局配置'

### 兼容性

**agent_support_matrix**: README 覆盖 16 个 harness：Claude Code、Antigravity、Codex App、Codex CLI、Cursor、Devin CLI、Factory Droid、Gemini CLI、GitHub Copilot CLI、Grok Build CLI、Kimi Code、OpenCode、Pi、Qwen Code、Hermes Agent、Muse。porting 文档定义四种集成形态（routing table）：
- Shape A shell-hook（Claude Code/Cursor/Copilot CLI）：session-start 钩子跑 shell 读 stdout 注入，JSON 字段名按端分叉
- Shape B 进程内插件（OpenCode/Pi）：JS/TS 生命周期回调改写消息数组注入（注意 OpenCode 每步触发需去重、Pi 每轮触发需生命周期标志）
- Shape C 指令文件（Gemini CLI）：manifest 的 contextFileName 声明扩展自带 GEMINI.md，经 @-include 引入 bootstrap
- skill-index 自举（Antigravity/Kimi）：无 session-start 事件的端，靠 harness 展示 using-superpowers 的 description 触发模型加载（Kimi 更进一步：manifest 声明 sessionStart.skill）
能力清单（porting Part 2）：文件读写 + shell 执行为硬性必需；subagent 派发/todo 追踪/web 检索可降级（skill 内置 fallback 措辞，缺工具时内联执行或用计划文件替代，绝不虚构工具调用）；'会话启动自动注入、无需用户逐会话 opt-in'是唯一不可谈判的硬性要求，做不到则拒绝支持该端；Factory Droid/Qwen 等直接复用 Claude Code 插件，零新增文件

**install_path_mapping**: 不落任何用户 skills 目录——各端经自身插件机制安装：Claude Code（官方 marketplace claude-plugins-official 或自有 superpowers-marketplace，安装到 plugin 目录并自动发现 skills/ 与 hooks/hooks.json）；Codex（官方 marketplace，经 scripts/sync-to-codex-plugin.sh 同步到独立 fork 仓库）；Antigravity/Gemini/Kimi/OpenCode/Devin（git URL 安装，读各自 manifest）；Pi（根 package.json 的 pi.extensions/pi.skills 字段，pi install）；Copilot CLI/Grok/Factory Droid/Qwen/Hermes/Muse（各自 marketplace 或插件命令）；.agents/plugins/marketplace.json 遵循 .agents 开放约定；仓库刻意不写入 .claude/skills、.agents/skills 等目录——porting 铁律二禁止触碰用户配置

**feature_degradation**: 系统性的按端降级设计：1) hook 输出 JSON 三种方言——session-start 脚本用环境变量探测（CURSOR_PLUGIN_ROOT→additional_context 蛇形；CLAUDE_PLUGIN_ROOT→hookSpecificOutput.additionalContext 嵌套；COPILOT_CLI/MUSE_PLUGIN_ROOT/未知→additionalContext 顶层），且 Claude Code 会双读不去重，必须只发本端消费的字段；2) Hermes 无 post-compaction hook → 长会话压缩后 bootstrap 丢失，需重启会话（已知限制写进 README）；3) Antigravity 无 session-start 事件 → 退化为 skill description 自举（带 tool mapping 但无保证包裹）；4) 无原生 Skill 工具的端 → 官方许可 fallback 是模型直接文件读取 SKILL.md（porting Part 5）；5) 打包器会剥离可执行位（Codex 市场 0644、MiniMax 市场 600）→ skill 正文所有脚本一律经解释器调用（'bash scripts/x.sh'、'node ./x.js'，#2134）；6) Claude Code 上下文压缩后每 skill 只重附 20,000 字符 → v7.0.1 专门重构 subagent-driven-development/writing-skills，把 fix-loop/final-review 等重内容下放 references/ 按步从磁盘读取（修复过 SDD 丢 5 轮限制跑 18 轮 fix 的真实事故 #2481）；7) Windows：hook 脚本无扩展名（防 Claude Code 加 bash 前缀双跑）+ run-hook.cmd 双态 polyglot 定位 bash，找不到 bash 则干净退出仅丢注入

**trigger_mechanism**: 双层触发是其核心创新：1) bootstrap 层——SessionStart（matcher: startup|clear|compact，压缩后再注入）把 using-superpowers/SKILL.md 全文包 <EXTREMELY_IMPORTANT> 注入，教模型'任何动作（含澄清提问、读文件）之前先查 skill'的 1% 规则（有 1% 可能适用就必须调用），并附红线表对抗'这只是个简单问题'等合理化借口；porting 文档原话：'The bootstrap is the entire integration'——没有注入层，skill 文件只是躺在磁盘上的死物；2) description 层——15 个 skill 靠 description 让模型经 Skill 工具主动加载；进程技能优先于实现技能（'build X'→先 brainstorming 再 frontend-design 类）；固定验收测试：干净会话发 "Let's make a react todo list"，brainstorming 必须在任何代码写出之前自动触发，PR 须附完整 transcript 证明；用户显式触发靠点名 skill（/brainstorming 或直接点名）

### 分发与安装

**install_methods**: README 列 16 个 harness 安装法：1) Claude Code——/plugin install superpowers@claude-plugins-official（官方市场）或 superpowers-marketplace（/plugin marketplace add obra/superpowers-marketplace）双通道；2) Antigravity——agy plugin install git URL（manifest 的 Marketplace 字段驱动上架展示）；3) Codex App——官方市场 Plugins 面板；4) Codex CLI——/plugins 搜索安装；5) Cursor——/add-plugin superpowers 或市场搜索；6) Devin CLI——devin plugins install obra/superpowers；7) Factory Droid——droid plugin marketplace add + install；8) Gemini CLI——gemini extensions install git URL；9) Copilot CLI——copilot plugin marketplace add obra/superpowers-marketplace；10) Grok Build——grok plugin install superpowers@xai-official --trust（xAI 官方市场）；11) Kimi Code——市场安装或 /plugins install git URL；12) OpenCode——按 .opencode/INSTALL.md 让 agent 自行拉取指令（或 opencode.json plugins 数组配 git URL）；13) Pi——pi install git:github.com/obra/superpowers；14) Qwen Code——qwen extensions install obra/superpowers（复用 Claude 市场格式）；15) Hermes——hermes plugins install --enable；16) Muse——muse plugins install ./ + approve（hooks 首装需批准）；多端用户须每端各装一次

**update_mechanism**: README：多数端'often automatic'（随各 harness 插件机制）；版本一致性由基础设施保证：.version-bump.json 登记 12 处 manifest 的版本字段路径（package.json、8 个 plugin.json、claude/muse 两个 marketplace.json、gemini-extension.json、hermes plugin.yaml），scripts/bump-version.sh 一键全量同步，audit.exclude 清单防漂移；Codex 特殊：sync-to-codex-plugin.sh 按锚定 include/exclude 列表同步到独立 fork 仓库并自动开 PR（刻意排除仓库内部目录与其它 harness 的 dot 目录）；无 lock 文件；porting 提醒：部分安装器会重写/裁剪 manifest（有的剥到只剩 name），版本以源 manifest 为准，不为被改写的安装产物判失败

### 内容组织

**taxonomy**: skills/ 平铺 15 个目录零子分类；分组只存在于 README 展示层（What's Inside 按 Testing 1 个/Debugging 3 个/Collaboration 9 个/Meta 2 个四类罗列）与工作流叙述（Basic Workflow 七步：brainstorming→worktree→writing-plans→SDD/executing-plans→TDD→review→finishing）；docs/ 分四类：porting-to-a-new-harness.md（849 行权威指南）、README.<harness>.md（各端安装细节）、superpowers/specs/（25+ 份按日期命名的设计决策文档，如 2026-10-05-brainstorming-rebuild-design.md）、windows/（跨平台细节）；这种'目录平铺、语义在文档与 manifest'的结构与其单源多端哲学一致

**docs_vs_skills**: 边界教科书级清晰：1) skills/ 只放行为塑形内容（方法论技能——怎么头脑风暴、怎么 TDD、怎么调试），且 SKILL.md 主体严控篇幅防压缩截断（20k 字符重附机制），重内容下放 references/ 在需要的步骤从磁盘读取；2) docs/ 放人类工程文档——移植指南、设计 specs（决策记录而非行为指令）、各端安装说明；3) tests/ 与 evals/ 放质量设施，与内容分离；4) prompt 模板（implementer-prompt.md 等）作为 skill 目录内一等公民，供 dispatch 子 agent 时填充——示范了 skill 可以编排'给其它 agent 的指令'；对本仓库启示：把'何时该做什么'（可自动触发的流程知识）做成 skill，把'为什么这样设计'（决策记录、指南）留在 docs/，两者用日期命名 specs 的方式衔接

**readme_index**: README 是多端总入口：TOC 锚点直达 16 个 harness 安装节 + How it works（方法论叙事）+ Basic Workflow 七步 + What's Inside 四类 skill 清单 + Philosophy + Contributing（指向 writing-skills skill 与 dev 分支流程）+ Updating + License + 遥测说明（视觉伴侣图片加载自带版本号做匿名统计，可用 SUPERPOWERS_DISABLE_TELEMETRY 关闭）；各端细节下沉 docs/README.<harness>.md，README 只放可复制的命令

### 质量与维护

**validation**: 双轨测试（docs/testing.md 明确定义）：tests/（70 文件，非 LLM）——brainstorm-server 的 node 单测、OpenCode 插件加载/bootstrap 缓存/工具注册 bash 测试、codex-plugin-sync 同步校验、kimi manifest 接线检查、claude-code 系列 bash 集成测试（SDD 集成、worktree 原生偏好等）、diagnosing-superpowers 的 test-skill-structure.sh 结构校验（frontmatter、引用文件存在性、泄漏扫描、字数预算）；npm test 或各目录 run-*.sh 运行；.pre-commit-config.yaml 挂 shell lint（scripts/lint-shell.sh）

**evals**: 行业领先的 skill 行为评测实践：1) evals/ 目录采用外部评测实验室 prime-radiant-inc/superpowers-evals（原名 Drill，harness CLI 叫 Quorum）——克隆进 evals/ 使用：用真实 tmux 会话驱动 Claude Code/Codex/Gemini CLI 实跑，Gauntlet QA agent 按 scenario 验收标准 + 确定性后置检查评分；场景存 evals/scenarios/<name>/（如 triggering-test-driven-development）；bun run quorum run/show 驱动；2) 成本与安全边界明确——单场景 3-30 分钟、跑真实 LLM 宽权限会话，公共 CI 只允许静态门禁（bun run check、quorum check），官方建议分层模型（PR 静态 + nightly live sweep）；3) writing-skills skill 内嵌 TDD 式 skill 开发法——RED（先写失败测试基线）/GREEN（最小 skill）/REFACTOR（堵合理化漏洞）+ 按类型分测（纪律执行型/技术型/模式型/参考型各有测法）+ 微测措辞先行；4) 实证数据文化：RELEASE-NOTES 引用真实对照数据（brainstorming 跳过设计文档率 24/24→3/24 各 24 次实测，#2571）；token 遥测分析脚本（tests/claude-code/analyze-token-usage.py）量化 skill 成本；5) 验收测试作为流程门禁——porting PR 必须附完整 acceptance transcript

**health_check**: 把诊断做成了 skill：diagnosing-superpowers——用户说'figure out what went wrong with superpowers in this session'即触发，读会话 transcript 报告哪步出错（行级证据）、定位误触发/漏触发/跑偏，并可打包脱敏 bundle 供 bug report（支持按 session id 回溯历史会话）；已知端缺陷（Hermes 压缩丢 bootstrap）记录在 README 提示重启；v7.0.1 的 20k 截断修复说明其持续监控 skill 在压缩下的存活率

**versioning**: 严格 semver + git tag（v7.0.1）+ 每版 RELEASE-NOTES.md 人类可读详记（含 issue 链接与感谢名单）；.version-bump.json 登记全部 12 处 manifest 版本字段，bump-version.sh 同步 + audit 防漂移，porting 要求新 harness manifest 必须登记否则发旧版；发版节奏约每月（v6.4.2→v7.0.0 2026-10-10 重建 brainstorming→v7.0.1 2026-10-21 调优）；skill 本身无版本字段，版本随 plugin 整体走

### 迁移方案

**migration_path**: 对本仓库（AICodingTips）的启示：1) 单源多端架构——内容只写一份，端差异收敛到独立映射层（references/<harness>-tools.md + bootstrap 层）而非内容分叉，中文知识库起步阶段可只做 Claude Code 单端，未来扩端时照抄其 porting 文档的 Shape 路由表与验收测试法；2) 'bootstrap 是整个集成'的洞见——光把 markdown 装进 skills 目录不够，模型不会主动查 skill；要么靠端原生 catalog 触发（description 写好），要么（高价值流程类 skill）考虑 SessionStart 注入自举；3) 重内容 references/ 化——防上下文压缩截断（Claude Code 20k 重附上限），本项目长规范文档转 skill 时必须照做；4) 行为写 skill、决策写 specs/ 文档的二分法 + 日期命名设计文档，适合替代本项目零散的 markdown 笔记；5) 15 skill 平铺 + README 分组展示，验证了方法论类知识库不需要深目录；6) 风险提示：其 16 端维护成本由商业公司承担（Prime Radiant），个人知识库不应仿规模，应仿架构原则（真源唯一、映射隔离、验收测试）

**commands_to_skills**: 无 commands 层——全部能力以 skill 形态分发（连自举指令 itself 也是 using-superpowers 这个 skill）；用户显式触发靠点名（'/brainstorming' 或对话点名，v7.0.1 明确点名调用时不再提供跳过选项）；斜杠能力来自 harness 原生（Claude Code 斜杠即 skill 名）；Kimi 端示范了 manifest 级触发声明：sessionStart.skill 字段让端在会话启动时自动加载指定 skill，是'command→skill'在非 Claude 端的等价物

### 自动化

**toolchain**: 不提供 skill 脚手架工具（skill 由人按 writing-skills 方法论撰写，该 skill 内含模板、checklist、flowchart 约定与测试方法）；工程脚本五件套：bump-version.sh（12 处 manifest 版本同步）、sync-to-codex-plugin.sh（fork 同步 + PR 自动化，是新增外部分发渠道的克隆模板）、lint-shell.sh、package-codex-plugin.sh、render-antigravity-logo.sh；.pre-commit-config.yaml 本地门禁；index.js 根入口仅为 OpenCode V2 目录形态插件注册服务（re-export .opencode/plugins/superpowers.js）

**ci_gate**: 无 GitHub Actions workflow（.github/ 只有 FUNDING 与三类 issue 模板 + PR 模板 + config）；门禁设计：本地 run-*.sh / npm test + pre-commit shell lint；公共 CI 仅静态检查安全（quorum check / bun run check），live eval 因跑真实 LLM 宽权限会话被明确排除在公共 CI 外，官方建议分层（PR 静态 gate + nightly live sweep）；PR 级人工门禁：必须附人类自写摘要 + 新 harness 支持必须附验收 transcript，缺则关闭

---

## 13. addyosmani/agent-skills：生产级工程 skill 包（25 个覆盖软件生命周期全流程的 skill + 命令/personas/hooks/evals + 多 harness 适配目录，个人维护仓库的工程化上限样板）

### 基本信息

**name**: addyosmani/agent-skills：生产级工程 skill 包（25 个覆盖软件生命周期全流程的 skill + 命令/personas/hooks/evals + 多 harness 适配目录，个人维护仓库的工程化上限样板）

**owner**: Addy Osmani（Google Chrome 工程负责人，个人项目）创建，与 Federico Bartoli、Joan León（nucliweb）三人共同维护，MIT 协议，README 有团队表；社区贡献活跃（PR 编号已到 747+）

**activity**: GitHub 第一梯队的个人 skill 仓库：111,641 stars / 11,673 forks / 143 open issues / 550 watchers（2026-10-29 gh api 实测）；创建于 2026-02-15，约 8 个半月破 11 万 star，带 Trendshift 徽章；极高频维护——调研当日（2026-10-29）仍在合并 PR（#747/#735/#668）并发布 0.6.14 版（chore: bump plugin manifests to 0.6.14），当日 push；homepage skills.addy.ie

**scale**: 重工程量级，全仓 323 文件：skills/ 25 个（24 个生命周期 skill + 1 个 using-agent-skills 路由元技能）；agents/ 4 个专家 persona；命令 9 个 × 3 种格式（.claude/commands/*.md、commands/*.toml、.gemini/commands/*.toml）；references/ 7 个共享 checklist；evals/ 96 文件（25 个 case JSON + fixtures 真实项目 + 7 个 claude plugin eval 案例）+ plugin/ 子目录；scripts/ 15 个校验与评测 Node 脚本（每个配单测）；docs/ 17 篇设置与规范文档；外加 5 个 harness 适配目录（.claude/.gemini/.codex-plugin/.agents/.opencode）

### 格式规范

**dir_structure**: 双层结构：1) 可移植核心——skills/<name>/SKILL.md（必需）+ 可选 scripts//references//支撑文件（如 idea-refine 带 examples.md/frameworks.md/refinement-criteria.md/scripts/idea-refine.sh；constraint-driven-development 等 3 个 skill 有内嵌 references/），命名必须 kebab-case 且与目录同名；多 skill 共享的 checklist 刻意放仓库根 references/ 而非单 skill 内（README 明示两种 references 并存：根目录=整仓共享、skill 内=自包含分发，趋势是后者）；2) 适配层——每个 harness 一个原生约定目录：.claude/commands/（Markdown 命令）、.gemini/commands/（TOML）、commands/（Antigravity 旧 TOML）、.codex-plugin/+.agents/plugins/（Codex 插件）、.opencode/skills（symlink 指向 ../skills）、根 plugin.json（Agent Plugins 1.0.0 schema）与 .claude-plugin/（marketplace+plugin 清单）；hooks/ 存放 SessionStart 注入与 sdd-cache 缓存钩子

**frontmatter_fields**: SKILL.md 顶层严格限制为 Agent Skills 规范 6 字段：name、description、license、compatibility、metadata、allowed-tools，仓库自建 validator 拒绝任何其他顶层键；实际全部 25 个 skill 只用 name+description 两个（description 上限 1024 字符）；vendor/runtime 字段（model、tools、max_turns、context、temperature、kind）明文禁止出现在顶层，归属两处：厂商元数据→SKILL.md 的 metadata 键下，运行时编排（子代理定义/轮次限制/工具白名单）→独立 per-agent 适配文件（如 .gemini/agents/*.md，其 schema 为 kind/model/thinking_level/tools/max_turns，文档强调这是子代理 schema 不是 skill schema 不得合并）；Claude Code 扩展字段只用于适配层：.claude/commands/*.md 用 description+disable-model-invocation: true（禁自动调用仅留手动斜杠），context: fork/allowed-tools/disallowed-tools 在命令与本地 skill 副本可用，但 disallowed-tools 属 Claude 专属字段，写进发布版 SKILL.md 会在打包时报 unexpected-key 错误——该策略由 docs/advanced-per-agent-configuration.md 作为唯一权威文档固化（整合自 PR #272/#36 与 issue #35 的讨论）

**description_style**: 强约束+实证驱动：1) 结构=第三人称动词开头写'做什么'+一个或多个'Use when'触发条件，what 与 when 缅缺一不可；2) 禁止写流程步骤——若 description 含过程摘要，agent 会跟着摘要走而不读全文；3) 上限 1024 字符（规范值）；4) description 是路由的唯一杠杆，由 evals 实证反复打磨：code-review-and-quality 加入'even when the diff is pasted inline'一个从句，四种真实问法的触发率从 7/27 提升到 21/27（claude-opus-5-5 固定、每问法多轮），而九个相邻'不应触发'问法保持 0 触发；test-driven-development 在 description 里点名三种用户原话（加测试/修 bug/改行为）并声明'即使代码内联粘贴且请求没提测试也适用'，触发率 6/24→19/24；code-simplification 同法 0/9→8/9——结论是'描述技能能带来什么'无用、'覆盖模型以为可以自己做的情况'才是关键；5) 多端通用写法=触发词不绑定任何厂商功能

**spec_conformance**: 发布态 SKILL.md 仅用 6 规范字段的子集（name+description），可无损分发到 README 列出的全部宿主：Claude Code（插件市场）、Codex CLI v0.122+（原生插件）、Gemini CLI、Antigravity、OpenCode、Cursor、GitHub Copilot、Command Code、Kiro、Windsurf，加上 npx skills 的 70+ agent，以及 docs/other-hosts.md 登记的 Dojo Workspace/fx/Oh My Pi/Pi；vendor 字段全部收进 metadata 或适配文件，故不存在被忽略或报错的顶层键；仓库 validator 比官方更严格（未知顶层键直接 error），是规范的强化执行者而非妥协者

### 兼容性

**agent_support_matrix**: 按四层能力矩阵的实际使用：basic 层全端可用（25 skill 纯净分发）；allowed-tools 层仅在 Claude Code 命令/本地副本语境（文档澄清它是'预批准不限制'，disallowed-tools 才是真限制）；context: fork 层文档支持但发布 skill 未用；hooks 层提供 hooks/session-start.sh（标准 SessionStart envelope 注入元技能，因会与原生路由叠加而默认不接线，仅推荐给无原生 skill 路由的宿主，且输出形状不符会被 Codex CLI/Claude Code 拒绝）与 sdd-cache PreToolUse/PostToolUse 钩子（用户手动接 .claude/settings.json）。分端实际能力：Claude Code 全功能（9 斜杠命令+hooks+插件）；Codex 经 .codex-plugin 直读 skills/、@skill 名调用、无命令与 personas；Gemini CLI skills 自动发现+9 个 TOML 命令（/plan 避让内置改叫 /planning）+可选 SessionStart hook；Antigravity 装原生插件但旧版存在'TOML 命令报转换成功而 wrapper 不可见'的已知缺陷（需直呼 skill 名）；Cursor 仓库不带 .cursor/，需自行同步进 .cursor/skills/ 并以 .cursor/rules/*.mdc 放短规则（明确禁止把 SKILL.md 全文粘进 rules）；Copilot 每个 skill 变成以其 name 命名的斜杠命令，生命周期短命令（/spec 等）不存在属预期行为，personas 需改名为 *.agent.md 放 .github/agents/；OpenCode 用内建 skill 工具自动选择+项目级 AGENTS.md 强制'有匹配 skill 必须调用'；Command Code 用 cmd skills add 装进 .commandcode/skills/；Kiro 用 .kiro/skills/；Windsurf 无 skills 目录支持，只能精选 2-3 个 skill 内容进 .windsurfrules 常驻规则

**install_path_mapping**: 从 README+docs 各设置指南提取的路径对照（项目级/全局）：Claude Code→插件安装（.claude-plugin/marketplace.json 注册为 addy-agent-skills 市场）或 claude --plugin-dir 本地加载；Cursor→.cursor/skills/（项目）/~/.cursor/skills/（全局），仓库不自带需同步；Codex→经插件装（.codex-plugin/plugin.json），或手动拷入 ~/.codex/skills；Gemini CLI→gemini skills install 装入 .gemini/skills/ 或 .agents/skills/（workspace 级），全局 ~/.gemini/skills/；OpenCode→.opencode/skills/（仓库内为 symlink→../skills）或 ~/.config/opencode/skills/，且 OpenCode 也扫 .claude/skills/ 与 .agents/skills/；GitHub Copilot→.github/skills/ 或 .claude/skills/ 或 .agents/skills/ 三者任一，personas 需 .github/agents/*.agent.md；Kiro→.kiro/skills/（项目或全局）；Command Code→.commandcode/skills/（项目）/~/.commandcode/skills/（全局）；fx→.fx/skills//~/.fx/skills/；Antigravity→agy plugin install；Oh My Pi/Pi/Dojo→各自 plugin/skills 命令

**feature_degradation**: Claude Code 专属能力在其他端的降级与对策（文档逐条写明）：生命周期短命令（/spec /plan /build /test /review /ship）→Copilot/OpenCode/Codex 不存在，用长名 skill 名调用（如 /spec-driven-development），Copilot 文档专设映射表；hooks→不被任何插件自动接线，session-start.sh 需手动配置且宿主严格校验输出 envelope；disable-model-invocation→仅 Claude 生态，其他端命令层整个不存在；personas→Copilot 需改名 .agent.md，其他端作系统提示词手动用；命令名冲突→Claude Code 用命名空间形式 /agent-skills:review，Gemini 把 /plan 改 /planning 避内置命令；Antigravity 旧版 wrapper 缺陷→直呼 skill 名绕过；单 skill 安装（npx --skill）→仓库根 references/ 共享 checklist 不随带，路径断链（issue #361 跟踪），需整仓安装或手动拷贝；SKILL.md 内 ${CLAUDE_SKILL_DIR} 类变量未在发布 skill 中使用故无跨端问题

**trigger_mechanism**: 双通道设计：1) description 自动路由——所有端默认机制，'designing an API triggers api-and-interface-design'式的语义匹配；2) 斜杠命令显式入口——Claude Code 用 .claude/commands/*.md（disable-model-invocation: true 使命令只能手动触发不占自动预算）、Gemini/Antigravity 用 TOML 等价物，9 个命令对应 9 个生命周期阶段；Codex 无命令层，用 @spec-driven-development 形态调用；对无原生路由的宿主提供 hooks/session-start.sh 注入 using-agent-skills 元技能（内含技能发现流程图）做手动路由层；另有 /build auto 单次批准自主执行模式（批准计划一次后连续执行所有任务，逐任务测试驱动提交，失败或高危步骤暂停）；通用触发写法=description 内嵌 Use when+用户原话关键词（见 description_style）

### 分发与安装

**install_methods**: 按 README 优先级：1) npx skills add addyosmani/agent-skills（vercel-labs 开源 CLI，一键分发 70+ agent，--list 先浏览、--skill 选单个）；2) Claude Code 插件市场：/plugin marketplace add addyosmani/agent-skills + /plugin install agent-skills@addy-agent-skills（附 SSH 失败时 HTTPS URL 与 git config url.rewrite 两种变通）；3) 各原生集成：agy plugin install（Antigravity）、gemini skills install、codex plugin marketplace add + codex plugin add（v0.122+）、cmd skills add（Command Code）；4) git clone + claude --plugin-dir（本地开发）；5) 其余宿主见 docs/*-setup.md 手动路径与 other-hosts.md（Dojo/fx/Oh My Pi/Pi）；单 skill 安装有共享 references 不随带的已知缺口（issue #361）

**update_mechanism**: 版本化清单驱动：四处 manifest（根 plugin.json、.claude-plugin/plugin.json、.claude-plugin/marketplace.json、.codex-plugin/plugin.json）同步标 0.6.14，validate-versions.js 在 CI 强制四处一致；市场途径随 /plugin 更新走 semver tag（0.6.14/0.6.13/0.6.12…）；npx skills 途径由 skills CLI 的 skills-lock.json 生态管理（仓库自身不含锁文件）

### 内容组织

**taxonomy**: 按软件开发生命周期六阶段组织（README ASCII 泳道图）：Define（interview-me/idea-refine/spec-driven-development/constraint-driven-development）→Plan（planning-and-task-breakdown）→Build（incremental-implementation/test-driven-development/context-engineering/source-driven-development/doubt-driven-development/frontend-ui-engineering/api-and-interface-design）→Verify（browser-testing-with-devtools/debugging-and-error-recovery）→Review（code-review-and-quality/code-simplification/security-and-hardening/performance-optimization）→Ship（git-workflow-and-versioning/ci-cd-and-automation/deprecation-and-migration/documentation-and-ads/observability-and-instrumentation/shipping-and-launch）+Meta（using-agent-skills）；命令按同阶段命名；personas 按专家角色（reviewer/test-engineer/security-auditor/web-performance-auditor）；CLAUDE.md 内有同构的 phase→skill 映射

**docs_vs_skills**: 'Process, not prose'是全仓库核心判据，四层内容各安其位：1) skill=agent 执行的工作流——有步骤、检查点、退出标准、反合理化表（Common Rationalizations：列出'我稍后补测试'类借口+驳斥）、红旗信号、验证证据要求，明确'不是给 agent 读的参考文档'；2) skill 内/仓库根 references/=按需渐进加载的 checklist（testing/security/performance/accessibility/observability/definition-of-done/orchestration-patterns 七个共享件，'>100 行才拆支撑文件，<50 行保持内联'）；3) docs/=纯人类阅读的安装指南与格式规范，agent 永不加载；4) CLAUDE.md/AGENTS.md=仅配置在本仓库工作的 agent（文件头明文警告'Scope: 不要拷贝到其他项目，可复用资产是 skills/'），AGENTS.md 里 OpenCode 专属的'有匹配 skill 必须调用'规则也是宿主适配而非通用知识；方法论沉淀自 Google 工程文化（SWE 书/eng-practices：Hyrum 定律、Beyoncé 规则、测试金字塔、Chesterton 栅栏、trunk-based 全部内化为步骤而非引用）

**readme_index**: 重型 README：顶部生命周期 ASCII 图（DEFINE→SHIP 六阶段映射六个命令）+9 命令表（命令/做什么/关键原则）+npx 一键安装+折叠式分端安装细节（11 个宿主各一段）+25 skill 按阶段分组表（skill/做什么/Use When 三列，每行链接 SKILL.md）+4 personas 表+7 references 表+项目结构分层表（可移植核心 vs 各 harness 适配层的路径与用途）+'How Skills Work'解剖图+与 Superpowers/mattpocock skills 的对比入口+团队表；homepage skills.addy.ie；docs/developer-onboarding.md 为贡献者提供仓库导览（五层结构/验证回路/贡献路径）

### 质量与维护

**validation**: 自建全套校验（不用 skill-creator 官方工具）：scripts/validate-skills.js 对每个 skill 跑 skill-lint（lint 规则独立成 scripts/lib/skill-lint.js 单一事实源、可 import 可单测）——检查 frontmatter 合同（仅 6 规范字段、未知顶层键报错）、命名与目录一致、必需 section、布局与行数预算；validate-versions.js 强制四处 manifest 版本一致；validate-commands.js 检查三套命令格式对等与 description 同步；validate-reference-links.js 校验 references 链接；validate-artifact-paths.js 校验产物路径；每个 validator 配 node --test 单测文件（15 个脚本近半是测试）；agents/ personas 有独立 lint（同一 frontmatter 合同+必需 Composition 段）

**evals**: 三层评测体系（evals/README.md 长文公开方法论，定位为对该仓库最重要的质量资产）：Tier1 结构校验（CI 免费）——frontmatter/命名/必需段/行预算/链接/命令对等/manifest 版本；Tier2 触发与路由（CI 免费、本仓库原创）——对 25 个 case 文件做词法 TF-IDF 近似路由：正例 prompt 须使本 skill 排名第一（CI 门禁 --min-rank1 95，基线 100%），负例 prompt 声明 owner skill 且 runner 断言 owner 排名更高（成对路由断言防真空通过），描述相似度≥75% 报错、≥50% 警告（防碰撞）；写 prompt 纪律=复述用户真实说法、禁止照抄 description（那是作弊）；Tier3 行为评测（按需花 token）——headless claude 跑 skill，采纳 Anthropic skill-creator 的 evals.json schema（id/prompt/expected_output/files/expectations）并扩展 kind: execution/dialogue 字段，execution 在一次性 git 仓库物化 fixtures 真实项目、grader 评判完整 stream-json 执行轨迹（显式 acceptEdits 权限模式使其能真改文件真提交，轨迹以 stdin 喂给 grader 防argv超限、fenced 为不可信数据），纪律类 skill 附时间压力/沉没成本/权威压力对抗案例；第四层 claude plugin eval（evals/plugin/ 7 案例，每例 prompt.md+graders/*.md）——整插件两臂 A/B（带/不带插件）测 Δ 值，tool_used: Skill 触发指示器在两臂不计分、须配回复本身的真实 grader（如 off-by-one 植入+regex 查严重度分类标签）；on demand 不进 CI（真实模型调用、随机性大：README 记录同一 phrasing 7 次运行仅 5 次触发、并给出'读 Δ 不读退出码/固定 --model/记录 CLI 版本/turn 预算≥10'四条实操教训）；新增 skill 强制配 eval case（≥3 正例+≥2 负例+≥1 行为评测，execution 必须有 fixtures，CI 强制）

**health_check**: 无 /skill-doctor 类官方体检调用，用三项自建机制替代常驻成本监控：1) skill-lint 的布局与行数预算（控制单个 SKILL.md 体量）；2) Tier2 描述相似度碰撞检测（75%/50% 两档阈值，防目录层 description 互相稀释）；3) CI rank-1 率 95% 地板监控路由健康；session-start hook 注入元技能会显著增加常驻 context，故明确默认不接线（仅无原生路由宿主手动开）——把'每 skill 约 50-100 token 目录成本'的常识变成了工程约束

**versioning**: semver 严格化：git tag 0.6.14/0.6.13/0.6.12…逐版推进，release commit 即 bump manifests；四处 manifest 版本由 validate-versions.js 在 CI 锁定一致；行为变更管理走'eval 证据制'——拒绝台账 evals/skill-impact.md 记录被否提案及其 eval 依据，CONTRIBUTING 要求新 skill 先查目录/查开放 PR/查拒绝台账/证空白，PR 描述必须论证为何现有 skill 不覆盖；'只升不降'原则写进 evals README（rank-1 地板只能升不能降着迁就回归）

### 迁移方案

**migration_path**: 对本知识库的迁移路线（工程化上限参照）：1) 组织法：按阶段/领域而非按工具分类——本库 Prompt Engineering/开发类 7 个最接近其 Build/Verify 形态（code-review/tdd/debugging），可最先改造成带步骤+验证清单+反合理化表的 skill；学习/写作类触发词模糊，缓行；2) 内容分层：把'流程型'内容（如 Android 规范里的操作规则）做成 skill，'查阅型'长表（COMMANDS.md 120+ 命令）做 references/ 按需加载，README/教程保持文档；3) 触发词工程：迁移动手前先写 Tier2 式正例/负例 prompt 集，用真实中文问法校准 description（照 addyosmani 实证：点名用户原话+'即使XX也适用'从句收益最大）；4) 多端策略：发布态只用 name+description，厂商字段进 metadata，Claude 专属进 .claude/ 适配目录——本库可直接套用其 .claude/commands 薄包装+skills 主体结构；5) 质量闸门：起步阶段最小集=validate-skills 式 lint（frontmatter 合同+行预算）+ Tier2 触发率冒烟，行为评测与 plugin eval 后置；6) 阶梯：先 kepano 式 6 个纯净 skill 跑通分发，再逐步加 addyosmani 式 evals/CI/多端适配——两仓库正好构成低成本起步与工程化成熟两级台阶

**commands_to_skills**: 命令是 skill 的薄包装而非并列物：.claude/commands/spec.md 全文仅两段——frontmatter（description+disable-model-invocation: true）+'Invoke the agent-skills:spec-driven-development skill'+少量流程提示，真正流程全在 SKILL.md；同一命令以三种格式维护（.claude/commands/*.md、commands/*.toml、.gemini/commands/*.toml，TOML 形态为 description+prompt 两键），validate-commands.js 在 CI 强制三套对等且 description 与 skill 同步；README 表述为'9 slash commands map to the development lifecycle. Each one activates the right skills automatically'；与 Claude Code 官方'commands 并入 skills'方向一致：命令层只承担'短名+手动触发+阶段入口'三职能，知识本体单点存在于 SKILL.md；命名冲突用命名空间（/agent-skills:review）或改名（Gemini /planning）解决

### 自动化

**toolchain**: 零官方脚手架依赖：未用 skill-creator（仅采纳其 evals.json schema 作为 Tier3 数据格式）；全部工具自研——15 个 Node 脚本覆盖 lint/五类校验/Tier2+Tier3 eval runner（run-evals.js 支持 --min-rank1/--behavioral/--dry-run），近半配 node --test 单测（含 skill-lint-test/floor-guard-reference-test/execution-status lib）；AGENTS.md 为 OpenCode 定义 skill tool 驱动规则（'任务匹配 skill 必须调用、禁止绕过直做'）；docs/advanced-per-agent-configuration.md 提出的'per-agent 配置脚本化生成器'（单一事实源→生成各端适配文件+语义校验）仍是提案未实现——当前适配目录手工维护

**ci_gate**: .github/workflows/test-plugin-install.yml（push/PR/workflow_dispatch 触发）双 job：validate-skills job 串行跑 validate-skills.js→skill-lint 单测→validate-versions.js→其单测→run-evals-test→Tier2 路由评测（node scripts/run-evals.js --min-rank1 95，rank-1 率低于 95 即非零退出 fail CI）→validate-reference-links 及单测→floor-guard 单测→session-start hook payload 测试；validate-commands job 校验命令对等与 description 同步；任何 validator 非零退出都是硬门禁；claude plugin eval 刻意排除在 CI 外（真实模型调用、结果随机——官方用法是 --threshold 0.8 式本地/按需门禁，本仓库 README 明示'读 Δ 和报告而非退出码'）；issue 模板 skill-gap.yml 结构化收集技能缺口提案

### 其他信息

**standards_governance**: 规范的深度消费方与强化执行者：skill-anatomy/advanced-per-agent-configuration 直接以 agentskills.io 规范字段为顶层契约，自建 validator 比官方打包校验更早拒绝未知顶层键；PR #272/#36 与 issue #35 的公开讨论推动仓库把 vendor 字段从顶层迁入 metadata/适配文件，其结论文档成为社区'如何既用厂商能力又不破坏可移植性'的常用引用；未参与 AAIF/规范治理本身，但对 description 触发词的实证研究（evals README 数据）为规范生态提供了路由层最佳实践素材

**sources_full_list**:
- https://github.com/addyosmani/agent-skills （仓库主页：111641 stars/11673 forks/143 issues/550 watchers，2026-10-29 gh api 实测；创建 2026-02-15）
- https://raw.githubusercontent.com/addyosmani/agent-skills/main/README.md （9 命令表、25 skill 分阶段表、11 宿主安装折叠段、项目结构分层表、How Skills Work 解剖、团队表）
- https://raw.githubusercontent.com/addyosmani/agent-skills/main/docs/skill-anatomy.md （格式规范：目录结构、frontmatter 6 字段约束与 1024 字符上限、标准六段式、>100 行拆分规则、共享 references 约定）
- https://raw.githubusercontent.com/addyosmani/agent-skills/main/docs/advanced-per-agent-configuration.md （vendor 字段归属表、Claude context:fork/allowed-tools/disallowed-tools 语义、.gemini/agents 子代理 schema、脚本化生成提案、PR #272/#36/issue #35 溯源）
- https://raw.githubusercontent.com/addyosmani/agent-skills/main/evals/README.md （三层评测体系全文：Tier1/2/3 定义、TF-IDF 路由、rank-1 95% 门禁、碰撞阈值、skill-creator schema 采纳与 kind 扩展、plugin eval 两臂 A/B、四条实操教训、description 措辞实证数据）
- https://raw.githubusercontent.com/addyosmani/agent-skills/main/.github/workflows/test-plugin-install.yml （CI 门禁步骤全清单）
- https://raw.githubusercontent.com/addyosmani/agent-skills/main/docs/cursor-setup.md 与 docs/codex-setup.md 与 docs/gemini-cli-setup.md 与 docs/windsurf-setup.md 与 docs/opencode-setup.md 与 docs/copilot-setup.md 与 docs/other-hosts.md （各端路径映射、能力边界、降级行为：Copilot 无生命周期命令、Cursor rules/skills 分离、Codex @ 调用与勿叠 AGENTS.md、Gemini /planning 避让等）
- https://raw.githubusercontent.com/addyosmani/agent-skills/main/.claude-plugin/marketplace.json 与 .claude-plugin/plugin.json 与 plugin.json 与 .codex-plugin/plugin.json （四处 manifest 版本 0.6.14 与 experimental.evals 键）
- https://raw.githubusercontent.com/addyosmani/agent-skills/main/hooks/session-start.sh 与 hooks/SDD-CACHE.md （默认不接线的原因、SessionStart envelope 要求、sdd-cache 手动接入 settings.json）
- https://raw.githubusercontent.com/addyosmani/agent-skills/main/CLAUDE.md 与 AGENTS.md 与 CONTRIBUTING.md （仓库自身配置的范围警告、OpenCode 强制规则、贡献前检查清单与 eval 证据制）
- https://raw.githubusercontent.com/addyosmani/agent-skills/main/skills/*/SKILL.md （25 个 frontmatter 实测：全部仅 name+description）
- https://raw.githubusercontent.com/addyosmani/agent-skills/main/docs/agents.md （三职能分层：skill=how/persona=who/command=when，personas 不互相调用）
- https://api.github.com/repos/addyosmani/agent-skills/git/trees/main?recursive=1 （323 文件全清单：evals 146/skills 62/docs 18/scripts 17 等分组统计）

---

## 14. kepano/obsidian-skills：Obsidian 官方格式的 Agent Skills 集合（docs-as-skill 轻量标杆，6 个 skill、26 个文件、约 44KB，仓库零厂商适配）

### 基本信息

**name**: kepano/obsidian-skills：Obsidian 官方格式的 Agent Skills 集合（docs-as-skill 轻量标杆，6 个 skill、26 个文件、约 44KB，仓库零厂商适配）

**owner**: Steph Ango（GitHub: kepano，Obsidian CEO）个人创建维护，kepano 本人 32 次提交占绝对主导，另有 10+ 社区贡献者各 1-2 次提交（如缩短 defuddle description、补充 Bases embed 示例等小 PR），MIT 协议

**activity**: 50,381 stars / 3,559 forks / 74 个 open issues / 242 watchers（2026-10-29 gh api 数据）；创建于 2026-01-02，约 8 个月获得 5 万 star；提交节奏稀疏（月度级）：2026-06-08、2026-09-09、2026-09-10（新增 knap skill）、2026-09-15（最后 push，合并 README/description 精简 PR），之后一个多月无 push——内容稳定期而非活跃开发期

**scale**: 极轻量：全仓 26 个文件、约 44KB、无代码依赖（GitHub language 为 null）；6 个 skill——obsidian-markdown（677 词）、obsidian-bases（1776 词）、json-canvas（1229 词）、obsidian-cli（442 词）、defuddle（135 词）、knap（603 词），每个 skill 仅 1 个 SKILL.md，其中 4 个带单个 references/ 文档；无 scripts/、agents/、commands/、hooks/、evals/、CI

### 格式规范

**dir_structure**: 标准规范最小集：skills/<skill-name>/SKILL.md（必需、唯一入口）+ 可选 skills/<skill-name>/references/（obsidian-markdown 带 CALLOUTS.md/EMBEDS.md/PROPERTIES.md，json-canvas 带 EXAMPLES.md，obsidian-bases 带 FUNCTIONS_REFERENCE.md）；无 scripts/ 与 assets/；仓库根仅 README.md、LICENSE、.claude-plugin/plugin.json、.claude-plugin/marketplace.json 四项

**frontmatter_fields**: 全部 6 个 skill 的 SKILL.md frontmatter 只用规范 6 字段中的 name + description 两个必填字段，未用 license/compatibility/metadata/allowed-tools 中任何一个；零 Claude Code 扩展字段（无 when_to_use、disable-model-invocation、model、effort、hooks、context: fork）；唯一的额外元数据在 .claude-plugin/plugin.json（name: obsidian、version: 1.0.1、description、author、keywords）与 marketplace.json（插件市场清单），即厂商差异全部收敛到仓库级清单文件而非 skill 级 frontmatter——这是该仓库'零适配'的核心手法：skill 文件本身 100% 规范纯净

**description_style**: 两种写法：1) 主力格式类 skill 用'一句话第三人称做什么 + Use when 文件扩展名/用户关键词'，如 obsidian-markdown：'Create and edit Obsidian Flavored Markdown with wikilinks, embeds, callouts, properties... Use when working with .md files in Obsidian, or when the user mentions wikilinks, callouts, frontmatter, tags, embeds, or Obsidian notes'——触发词直接罗列文件扩展名（.md/.base/.canvas）与专有名词（wikilinks、Bases、table views、mind maps）；2) 工具类 skill 更短，defuddle 仅一句 'Extract clean Markdown from HTML pages with Defuddle CLI.' 无 Use when；description 控制在一到三句，无 token 预算工具但实践上全部 <500 字符（规范上限 1024）

**spec_conformance**: 严格遵循 agentskills.io 规范（README 明示 'These skills follow the Agent Skills specification so they can be used by any skills-compatible agent'）；因 frontmatter 只有 name+description 两个规范必填字段、零扩展键，可无损分发到全部 Agent Skills 兼容端（README 点名 Claude Code、Codex、OpenCode）及 claude.ai 网页上传/API 路径——不存在任何'某端忽略某字段'或'打包报 unexpected key'的风险面；该仓库是'spec 最小公倍数即可三端通用'的实证

### 兼容性

**agent_support_matrix**: 只消费四层能力矩阵的 basic 层（SKILL.md 目录扫描 + description 路由）：allowed-tools、context: fork、hooks 三层高级能力一概未用，故在所有端行为一致、无降级项；README 官方给出三端路径：Claude Code（插件市场）、Codex（~/.codex/skills）、OpenCode（~/.opencode/skills 自动发现），并声明任何 spec-compatible agent 均可加载；未提供 Cursor/Windsurf 等端的本仓库适配，但依赖 npx skills 或各端对规范目录的扫描即可覆盖

**install_path_mapping**: README 手动安装三端对照（本仓库'零适配'的另一半——不做适配目录，由用户放入各端约定位置）：Claude Code→把仓库内容放进 Obsidian vault 根的 /.claude/ 文件夹（即 .claude/skills/ 路径约定）；Codex→把 skills/ 目录拷入 ~/.codex/skills；OpenCode→整仓克隆到 ~/.opencode/skills/obsidian-skills，README 特别警告'不要只拷内层 skills/ 文件夹'，需保持 ~/.opencode/skills/obsidian-skills/skills/<skill-name>/SKILL.md 结构，OpenCode 自动扫描其下所有 SKILL.md、无需改 opencode.json、重启即生效

**feature_degradation**: 无降级问题——仓库零 Claude Code 专属能力：不用 hooks、不用 model/effort 路由、不用 when_to_use、不用 ${CLAUDE_SKILL_DIR}、scripts 目录都不存在；所有端加载到的内容与 Claude Code 完全相同，这是'只用规范子集'换来的免费可移植性，代价是放弃 Claude 端的自动调优手段（触发增强、上下文隔离、工具预批准均不可用）

**trigger_mechanism**: 纯 description 自动触发：各端原生路由按 description 里的文件扩展名（.md/.base/.canvas）与专有名词（wikilinks、callouts、Bases、Canvas、JSON Canvas）匹配；无斜杠命令封装、无 SessionStart hook 注入、无手动 consent 流程——用户在 Claude Code 里说'帮我建一个 canvas'或 Codex 里贴 .base 文件即触发对应 skill；多端触发写法即'description 内嵌扩展名+专有名词'这一种通用手法

### 分发与安装

**install_methods**: 三条路径：1) Claude Code 插件市场（官方推荐顺序第一）：/plugin marketplace add kepano/obsidian-skills 然后 /plugin install obsidian@obsidian-skills；2) npx skills add git@github.com:kepano/obsidian-skills.git（README 同时给 https URL 备选），可分发到 skills CLI 支持的各 agent；3) 三端手动拷贝/克隆（路径见 install_path_mapping 字段）；无 claude.ai 云端专属发布说明

**update_mechanism**: 无锁文件与自动更新：marketplace 途径随 Claude Code 插件更新走；手动途径靠用户重新 git pull 或重新拷贝；版本号 1.0.1 静态写在 plugin.json 与 marketplace.json 两处（需手工同步，无脚本保障一致）

### 内容组织

**taxonomy**: 按 Obsidian 开放格式与官方配套工具平铺分类、无分组层级：三个文件格式 skill（obsidian-markdown/.md、obsidian-bases/.base、json-canvas/.canvas）+ 三个工具 skill（obsidian-cli/官方 CLI、defuddle/网页转 Markdown、knap/模板批量渲染）；命名全部 obsidian-*/工具名前缀式，README 一张表索引

**docs_vs_skills**: 该仓库是'docs-as-skill'范式的标杆：Obsidian 官方帮助文档（help.obsidian.md）是源，skill 是蒸馏后的机器可检索版。边界的实际处理：1) agent 需要按需加载的格式语法规则→SKILL.md 正文（obsidian-markdown 只写 Obsidian 对 CommonMark/GFM 的扩展部分，开头明示'standard Markdown is assumed knowledge'——通用知识不重复进 skill，直接砍掉一半体积）；2) 长尾查阅型内容（全部 callout 类型、embed 语法全集、properties 类型表、canvas 示例、Bases 函数表）→references/ 按需加载，主文件保持 442-1776 词；3) 人类向导（为什么用 Obsidian、概念介绍）→完全不进仓库，留在官方 help 站；判据可总结为：有触发词（扩展名/专有名词）且 agent 执行时需要精确语法的知识才做 skill，其余保持文档形态

**readme_index**: 极简 README（约 40 行）：三段安装（marketplace 命令块/npx 命令块/三端手动折叠标题）+ 一张 6 行 skill 表（名称链接+一句话描述）；无 badge 墙、无目录树、无贡献指南——与其 44KB 规模匹配的索引颗粒度

### 质量与维护

**validation**: 无：仓库不含任何校验脚本、CI、lint 或格式检查工具，skill 格式正确性靠人工保证

**evals**: 无：无 evals/ 目录、无触发率测试、无 claude plugin eval、无双版本对比——触发质量靠真实使用反馈（issue 里有社区对 description 触发不准的精简 PR，即以人工反馈替代自动评测）

**health_check**: 无专用体检工具；因总量极小（6 skill、全部短文档），常驻 context 成本天然可忽略（目录层约 300-600 tokens），无需 /skill-doctor 类监控

### 迁移方案

**migration_path**: 对本知识库（中文 AI 编程知识库、文档型内容为主）的迁移启示——obsidian-skills 证明文档库改 skill 不需要工程化：1) 优先挑'有明确触发词'的内容：docs/Android/ 编码规范（触发词 Kotlin/Gradle/Compose/AGP/AndroidManifest）、ClaudeCode/ 命令速查（触发词即命令名）最像 obsidian-markdown 的位置；2) 每主题一个 SKILL.md 控制在 700-1800 词，长尾（如完整命令表、checklist）拆 references/；3) frontmatter 只写 name+description 即可三端分发，起步阶段完全不需要 .claude-plugin 清单与多端适配目录；4) description 按'做什么+Use when 用户会说XX'写，中文知识库同样适用；5) 触发词没想清楚的内容（如 Prompt Engineering/ 的通用写作类）先保持文档形态；6) 先 6 个以内小集跑通，验证触发率后再扩——与 addyosmani 的重工程路线相对，这是低成本起步路线

**commands_to_skills**: 无 commands 概念：全部能力以 skill 单一形态提供，无斜杠命令包装层——反衬 commands 并非 skill 仓库的必需品，简单目录里 SKILL.md 就是唯一入口

### 自动化

**toolchain**: 零工具链：纯手写 Markdown，无 skill-creator、无脚手架、无生成脚本——个人维护小集合的可行下限

**ci_gate**: 无：仓库无 .github/workflows，无任何 CI 门禁

### 其他信息

**standards_governance**: 仓库是 Agent Skills 开放规范（agentskills.io/specification，2025-12 由 Anthropic 发布、2026-10-22 捐入 Linux Foundation 旗下 AAIF）的纯消费方与示范实现：README 直接引用规范链接作为兼容性承诺，不参与规范治理；其价值在于用最小实现证明了规范'6 字段子集'的跨端可用性

**sources_full_list**:
- https://github.com/kepano/obsidian-skills （仓库主页：50381 stars/3559 forks/74 issues/242 watchers，2026-10-29 gh api 实测）
- https://raw.githubusercontent.com/kepano/obsidian-skills/main/README.md （安装三路径：marketplace/npx/三端手动路径与 OpenCode 勿只拷内层 skills/ 的警告、6 skill 索引表）
- https://raw.githubusercontent.com/kepano/obsidian-skills/main/.claude-plugin/marketplace.json 与 .claude-plugin/plugin.json （Claude Code 插件清单，version 1.0.1）
- https://raw.githubusercontent.com/kepano/obsidian-skills/main/skills/obsidian-markdown/SKILL.md 等 6 个 SKILL.md （frontmatter 仅 name+description；正文 135-1776 词；references 拆分实践）
- https://api.github.com/repos/kepano/obsidian-skills/git/trees/main?recursive=1 （全仓 26 文件清单：6 SKILL.md+5 references+2 清单+README+LICENSE）
- https://github.com/kepano/obsidian-skills/contributors 与 /commits （gh api：kepano 32 次提交主导；最后 push 2026-09-15，提交节奏月度级）
- https://agentskills.io/specification （README 引用的规范依据，命名与 description 约束来源）

**不确定字段**（deep 阶段如实标注，未编造）:
- versioning

---

## 15. vercel-labs/agent-skills（Vercel 官方 Agent Skills 库）

### 基本信息

**name**: vercel-labs/agent-skills（Vercel 官方 Agent Skills 库）

**activity**: 2026-10-29 查证：33,200 stars、2,906 forks、190 个 open issues；2025-12-08 创建，2026-10-28 仍有 push，最近提交集中在 deploy-to-vercel 与 view-transitions 修复，极活跃；配套 skills.sh 目录页显示累计 310 万次安装（vercel-react-best-practices 851.6K、web-design-guidelines 800.2K、vercel-composition-patterns 426.2K 领跑），是官方厂商 skill 库中传播效果最好的案例之一

**scale**: 9 个 skill 目录（skills/ 下 328 个文件）：vercel-optimize（165 文件，含 lib/gates、lib/sanitizers 共 20+ 确定性门禁模块）、react-best-practices（77 文件，rules/ 下 70 条规则文件）、react-native-skills（43 文件）、composition-patterns、react-view-transitions、deploy-to-vercel、vercel-cli-with-tokens、web-design-guidelines、writing-guidelines；另有 packages/ 136 个测试与构建文件；skills.sh 页面显示 16 个条目（含历史更名前的旧名条目）

### 格式规范

**dir_structure**: 仓库根：skills/ + packages/ + scripts/ + skills.sh.json + AGENTS.md + CLAUDE.md（内容仅一行 'AGENTS.md'，指向同名文件避免双份维护）。skill 内部约定（AGENTS.md 明文规定）：skills/{kebab-case 名}/SKILL.md（必需）+ scripts/（.sh/.mjs 可执行脚本，可选）+ references/（按需加载的参考文档，可选）+ lib/（脚本共享代码，可选）。重型 skill 的扩展形态：vercel-optimize 另有 lib/gates/、lib/sanitizers/、docs-library；规则型 skill（react-best-practices、react-native-skills）用 rules/ 目录存放每条规则一个 .md 文件（前缀分类如 async-/bundle-/client-），并附 _template.md、_sections.md、metadata.json 与面向人类的 README.md；每个 skill 另在 skills/ 下放同名 .zip 分发产物

**frontmatter_fields**: 只用规范内字段，是 spec 最小集的标杆实践：1) name——必填，多数 skill 加 vercel- 前缀（vercel-react-best-practices、vercel-optimize）保证跨仓库唯一性与品牌识别，少数通用技能不加前缀（deploy-to-vercel、writing-guidelines）；2) description——必填，触发语自含（详见 description_style）；3) license——规则型 skill 显式写 MIT（与上游开源的规则文档保持一致）；4) metadata——author: vercel + version（语义化字符串，如 deploy-to-vercel 已迭代到 4.0.0、vercel-optimize 1.2.0）；5) 扩展用法：web-design-guidelines 与 writing-guidelines 在 metadata 下加 argument-hint: <file-or-pattern>，把 skill 当斜杠命令用时提示参数——这是仓库唯一的 Claude Code 风格增强，且放在 metadata 内（非规范顶层字段），其他端会忽略而非报错。完全不使用 when_to_use、model、effort、hooks、allowed-tools、context: fork 等 Claude Code 专属字段

**description_style**: 官方 AGENTS.md 模板要求 description 为一句话并内嵌触发短语（原文：Include trigger phrases like "Deploy my app", "Check logs"）。实际写法三种范式：1) 触发语句式——deploy-to-vercel 直接引用用户原话（"deploy my app"、"deploy and give me the link"、"push this live"）；2) 任务+场景+关键词式——vercel-optimize 的 description 长达近百词，罗列 Trigger for Vercel bill reduction、Function Invocations、Build Minutes、Fast Data Transfer、Fluid compute 等检索关键词，相当于把 SEO 做进 frontmatter；3) 统一模式——多数 skill 遵循 "做什么。Use when/Use for 何时用。Triggers on 涉及哪些任务" 三段式。写长 description 的理由：description 是 79 端唯一通用触发依据，也是 skills.sh 搜索排名的匹配源

**spec_conformance**: 全部 skill 只用 name、description、license、metadata(+version) 这 4 类规范字段（6 规范字段中未用 allowed-tools），经 npx skills add 可无损分发到 skills CLI 支持的全部 79 个 agent；仓库根 README 明确声明遵循 agentskills.io 规范。唯一的扩展（metadata.argument-hint）藏在 metadata 命名空间内，非 Claude Code 端不读取但不报错——展示了'扩展放 metadata、顶层只留规范字段'的兼容写法。仓库自身不发布兼容矩阵，兼容性由 skills CLI 的官方矩阵背书

### 兼容性

**agent_support_matrix**: 仓库层面不维护分端矩阵，策略是只依赖 basic 层（SKILL.md + 正文 + scripts），因此天然落在全部 79 端的公共能力交集内：无 allowed-tools 限制、无 context: fork、无 hooks；脚本一律用 bash（#!/bin/bash + set -e）与 Node .mjs（#!/usr/bin/env node）写，状态信息走 stderr、机器可读 JSON 走 stdout，规避各端执行环境差异；AGENTS.md 要求'引用脚本用相对路径'且提示单文件 skill 会以 .md 形态分发（多文件以 tar.gz），确保最弱端（只能读单个 markdown 的端）也能用。配套分发面：skills.sh 目录页 + 仓库 README + 每次变更自动发布的 GitHub Release 产物（index.json + 每 skill 一个 tar.gz 或 md）

**install_path_mapping**: 主路径交给 npx skills add vercel-labs/agent-skills 自动探测（Claude Code 为 .claude/skills/ 与 ~/.claude/skills/，Codex/Cursor 等走 .agents/skills/ 等，详见 npx-skills 条目）。仓库 AGENTS.md 另外文档化了三条手动路径：Claude Code 手动 cp -r skills/{skill-name} ~/.claude/skills/；claude.ai 网页端把 SKILL.md 内容加入 project knowledge 或直接粘贴进对话，需联网的 skill 要在 claude.ai/settings/capabilities 添加域名白名单；单文件 skill 直接复制 SKILL.md 即可

**feature_degradation**: 因为未使用任何 Claude Code 专属字段，理论上无降级；两处需要注意的差异：1) metadata.argument-hint 只在 Claude Code 斜杠命令场景生效，其他端无参数提示但仍可正常对话触发；2) 重型 skill（vercel-optimize 165 文件）依赖本地 Node 20+ 与 Vercel CLI v53+，在沙箱化、默认禁网的 agent 端（如部分云端 agent）需要操作者预授权网络与凭证，AGENTS.md 特别强调'绝不把 token 写进 shell 命令'以适配会回显命令的端

### 分发与安装

**install_methods**: 1) 主推 npx skills add vercel-labs/agent-skills（默认装当前项目，--skill 指定单个，-g 全局，-a 指定 agent）；2) GitHub Release 产物直装：每次 skill 变更在 main 上自动发一个不可变 Release（tag 为 commit SHA），内含 index.json 发现索引 + 每 skill 一个 tar.gz（多文件）或 .md（单文件），供不支持 git 的安装器与离线分发用；3) 手动 cp 到 ~/.claude/skills/；4) claude.ai 粘贴/知识库导入；5) skills.sh 仓库页一键命令与安装量徽章（README 挂 [![skills.sh](https://skills.sh/b/vercel-labs/agent-skills)]）

**update_mechanism**: 终端用户侧走 npx skills update + skills-lock.json（内容哈希锁定，详见 npx-skills 条目）；仓库自身：每次 main 分支 skill 变更由 CI（agent-skills-discovery.yml）自动构建并发布不可变 Release，历史 Release 保留可回滚；skill 无独立 git tag，版本语义在 frontmatter metadata.version 内手工维护

### 内容组织

**taxonomy**: 目录层面扁平：skills/<name>/ 不设分类子目录（9 个 skill 数量少，扁平即可）；对外导航用根目录 skills.sh.json 声明三个分组——React（4 个 skill）、Vercel（3 个）、Design（1 个），未分组的 writing-guidelines 落在 Other（notGrouped: bottom 控制排序）——分组直接驱动 skills.sh/vercel-labs/agent-skills 页面的板块展示，是'目录扁平 + 目录站分组'的两层分类法

**docs_vs_skills**: 本仓库是把'团队工程规范文档'全面 skill 化的样板：Vercel 内部既有的 React 性能规则（70 条）、Web 界面审查规则（100+ 条）、写作手册规则（80+ 条）没有停留在 docs，而是逐条拆成 rules/*.md 塞进 skill，靠 progressive disclosure（启动只载 name+description，命中才读 SKILL.md，再按需读单条规则文件）控制上下文成本；AGENTS.md 给出明确的取舍准则：SKILL.md 控制在 500 行内、详细参考材料放独立文件、优先用脚本而非内联代码（脚本执行不耗上下文，只有输出进上下文）、文件引用只向下钻一层。保留文档形态的：面向人的 README（每 skill 一个 + 仓库总 README）、贡献指南 CONTRIBUTING、以及 vercel-optimize 的 docs-library.json（版本敏感的官方文档引文库，作为引用数据而非教程）。对本仓库的启示：AICodingTips 的 Android 编码规范（PDF/长文档）最适合同样改造——逐条规则化进 rules/，PDF 留 references/

**readme_index**: 仓库 README 为每个 skill 提供'名称 + 一句话定位 + Use when 触发清单 + Categories covered 覆盖类目'四段式索引，末尾给统一安装命令与三条示例触发语句；对外另有 skills.sh 仓库页（分组、每 skill 安装量）与 README 徽章回链

### 质量与维护

**versioning**: 三层版本：1) skill 内 metadata.version 手工语义化（deploy-to-vercel 4.0.0、vercel-optimize 1.2.0、多数 1.0.0），变更说明靠 commit 与 Release 描述；2) 仓库以 commit SHA 自动打不可变 Release tag，天然可回溯任意历史版本；3) 依赖版本前置声明（Node 20+、Vercel CLI v53+、React 19.3 等版本锚定写进正文）。无 CHANGELOG 文件

### 迁移方案

**migration_path**: 对 AICodingTips 的可借鉴路径与优先级：1) 内容筛选——本仓库证明'高频操作型 + 可规则化'的内容最值得 skill 化，对应本仓库的 Prompt Engineering/开发与翻译类先行，长指南保持 docs；2) 结构改造——规范类内容（Android 编码规范 100+ 条）照抄 rules/ 模式：每条规则一个 .md、_template.md 定模板、前缀分类（如 layout-/memory-/thread-），SKILL.md 只留路由与优先级表；3) frontmatter 纪律——顶层只用 name/description（+可选 license/metadata），品牌前缀（hacket- 或 aicoding-）保证跨仓库唯一；4) description 投入——照 vercel-optimize 范式把中文高频请求词与英文关键词都写进触发句；5) 分发——skills.sh.json 声明中文分组（如 安卓/前端/工程效率），推 GitHub 后 npx skills add hacket/AICodingTips 一条命令多端安装；6) 质量闭环——为脚本型 skill 建 packages/<name>-tests 单测目录，CI 自动构建。工作量最小且收益最大的第一步：把 COMMANDS.md 里 120+ 命令中最常用的 10 个改写为 skill

**commands_to_skills**: 仓库无独立 commands/ 目录，证明'纯 skills 也能覆盖命令场景'：web-design-guidelines 与 writing-guidelines 本质是审查命令，做法是 SKILL.md 正文写'How it Works 步骤 + Guidelines Source 拉取最新规则 + file:line 输出格式'，frontmatter 的 metadata.argument-hint 提供斜杠命令参数提示；对照 Claude Code 官方'commands 并入 skills、同名等价'的方向，本仓库示范了命令型内容 skill 化的完整形态（触发语 + 参数提示 + 固定输出格式）

### 自动化

**toolchain**: 脚手架用 skills CLI 的 npx skills init（模板含 when-to-use/steps 骨架）；仓库自研 scripts/build-discovery-index.mjs 构建发现索引与分发产物（单文件 skill 出 .md、多文件出 tar.gz + zip）；规则库有独立构建包 packages/react-best-practices-build（TypeScript + pnpm）；未使用 Anthropic skill-creator 工具链，属轻量自持路线

**不确定字段**（deep 阶段如实标注，未编造）:
- ci_gate
- evals
- health_check
- owner
- trigger_mechanism
- validation

---

## 16. 垂直领域 skill 库模式（领域聚焦型 Agent Skills 库）

### 基本信息

**name**: 垂直领域 skill 库模式（领域聚焦型 Agent Skills 库）

**owner**: 多个领域维护者并行验证同一模式：科研领域 K-Dense Inc.（k-dense.ai，商业化公司，配套 BYOK 桌面产品与 arXiv 论文）；游戏开发领域 gamedev-skills 组织（社区维护，Apache-2.0）；增长黑客/营销领域 Corey Haines（SaaS 营销人，Conversion Factory 创始人，配套营销机构、付费课程与 Magister CMO agent 产品）与 enso.bot（聚合目录维护方）；模式共性：由'领域专家 + 开发者'双背景维护，而非通用库的大厂或平台方

**activity**: 2026-10-29 查证三家标杆：K-Dense-AI/scientific-agent-skills 55,242 stars、4,864 forks、74 open issues，2025-10-19 创建、2026-10-26 仍有 push，自称服务 25 万科学家，skills.sh 累计 309.9K 安装，并发表 arXiv 论文（arXiv:2609.00065）建立学术公信；gamedev-skills/awesome-gamedev-agent-skills 5,553 stars、527 forks，2026-06-24 创建、2026-10-28 仍活跃（4 个月冲上 5.5k 星，垂直库起量速度样本）；coreyhaines31/marketingskills 57,254 stars、8,439 forks，2026-01-15 创建、2026-10-27 仍活跃，配独立官网 marketing-skills.com；聚合侧 enso.bot 的 awesome-growth-hacking-skills 690 stars（2026-08 建，纯目录不装技能）。结论：垂直库头部项目 star 量级与大而全库（anthropics/skills、superpowers）同档甚至更高，证明'领域聚焦比大而全更易传播'

**scale**: K-Dense：177 个 skill，仓库 3,497 个文件（skills/ 2,556 + tests/ 549 + docs/ 365），每 skill 含 SKILL.md+scripts+references+assets；游戏库：77 个 skill + 1 个 router skill，443 个文件，覆盖 12 个引擎（Godot/Unity/Unreal/Ebitengine/Phaser/PixiJS/three.js/Bevy/pygame/LÖVE/Defold/Roblox）；marketingskills：52 个 skill + tools/ 集成层 155 文件 + tests/ 155 文件，共 960 个文件。三家规模都在'几十个 skill'区间——足够建立领域权威，又不至于失控成大杂烩

### 格式规范

**dir_structure**: 三家都遵循 skills/<name>/SKILL.md 基线，再按领域需要扩展：K-Dense 每 skill 加 scripts/（可执行助手）+ references/ + assets/，带脚本的 skill 在 tests/<skill-name>/ 有对应测试套件并在 tests/skill-requirements.toml 登记依赖，根目录有 plugin.json（Agent Plugins 标准）+ pyproject.toml + CITATION.cff；游戏库用二级分类目录 skills/{godot,unity,unreal,web-engines,other-engines,ebitengine,disciplines,genres,workflows}/，另有 router/（路由 skill + routing-table.md + engine-detection.md）、.claude-plugin/marketplace.json（拆成 gamedev 全量、router、godot、unity 等多个子插件）、templates/SKILL.template.md、scripts/validate-skills.py；marketingskills 加 tools/（SETUP.md 凭证向导、REGISTRY.md 工具注册表、PARTNERS.md 商业规则、integrations/ 逐工具接入指南）、.codex-plugin 与 .agents 目录

**frontmatter_fields**: 三家都用规范 6 字段子集 + metadata 扩展，扩展深度递增：游戏库最极简——仅 name + description（版本锚定写正文标题，如 'Godot 2D Movement (4.x)'）；marketingskills 常规——name + description + license + metadata；K-Dense 最重——name + 超长 description + license（逐 skill 标注，如 scanpy 为 BSD-3-Clause，跟随上游包协议）+ 自定义顶层 compatibility 字段（声明 Python 版本、测试过的包版本、是否需凭证网络）+ metadata 四件套（version、last-reviewed、upstream-version、skill-author），并明文规定贡献必须用块状 YAML、JSON 流式映射会被参考校验器拒绝。共性问题处理：可选字段一律收进 metadata 命名空间或正文，保证非科学端安装不报错；K-Dense 提醒'各端对可选 metadata 与凭证提示的解释不同，需在目标端验证'

**description_style**: 三种可复用的领域化写法：1) K-Dense 学术式——description 先一句话穷尽功能域（QC、normalization、HVG selection、PCA/UMAP/t-SNE、clustering…），再声明适用边界（Applies to established exploratory workflows…complementary skills cover…），关键词密度极高便于科研检索与 agent 匹配；2) 游戏库场景式——'Use when coding a 2D player or enemy controller…or fixing move_and_slide()/is_on_floor() behavior'，把报错现象写进触发条件（用户常拿报错原话提问）；3) marketingskills 统一触发前缀式——52 个 skill 的 description 全部以 'When the user wants to…' 开头，整库风格一致、触发语义零歧义。共同点：触发关键词自含、不依赖 skill 名字本身

**spec_conformance**: 三家都显式声明遵循 agentskills.io 开放标准：K-Dense README 挂 Agent Skills 徽章并写明'从 Claude Scientific Skills 改名 Scientific Agent Skills，同一批 skill 兼容任何支持开放标准的 agent'——垂直库为扩大受众主动去单一厂商化，是命名与分发的最佳实践；游戏库 README 强调'同一份 SKILL.md 原生加载于 Claude Code、Cursor、Windsurf、Cline、Codex、Gemini CLI、Copilot、Kiro 等数十端，无需转换'；扩展字段（K-Dense 的 compatibility）在未识别端被忽略不报错；K-Dense 另以 plugin.json 走 Agent Plugins 标准（agent-plugins.org 1.0.0 schema）双通道分发

### 兼容性

**agent_support_matrix**: 垂直库不自建矩阵，全部借用现成分发面拼装：1) npx skills add 覆盖 79 端（basic 层全支持）；2) GitHub CLI gh skill install（v2.90.0+，--agent 指定端、--pin 锁版本、记录 provenance 供应链元数据，K-Dense 文档化）；3) Claude Code plugin marketplace（游戏库拆 router/godot/unity 等子插件）；4) Agent Plugins 标准包（K-Dense）；5) 特殊端逐个适配文档（K-Dense 为 Hermes 提供 skills tap、为 NemoClaw 说明默认禁网下需预授权域名）。能力使用全部停留在 basic 层 + scripts，无 hooks/context: fork 依赖；游戏库用'router skill'替代各端编排能力——路由逻辑本身写成一个可被任何端加载的 SKILL.md，是跨端能力补齐的代表性创新

**install_path_mapping**: 统一依赖 npx skills add 自动探测目标端路径（.claude/skills/、.agents/skills/ 等约 60 个约定容器，详见 npx-skills 条目）；K-Dense 文档化手动路径：git clone 到 ~/.agents/skills/scientific-agent-skills（用户级）或 .agents/skills/（项目级）适配 OpenClaw、NemoClaw、Pi、Hermes 等长尾端；游戏库提供 docs/INSTALLATION.md 逐端路径表 + GitHub Pages 站点浏览每 skill 的 per-agent 安装路径

**feature_degradation**: 垂直库的一致策略是'不用 Claude Code 专属能力，换取全端一致'：无 when_to_use/hooks/model/effort 字段；脚本用 Python/Node 通用运行时；需要凭证的 skill（K-Dense 数据库类、marketingskills 工具类）把凭证流程写进正文与 SETUP.md 而非依赖端能力；差异点仅在联网沙箱端（NemoClaw 等）需操作者预授权域名——K-Dense 为此写了专门说明。唯一注意：K-Dense 的自定义顶层 compatibility 字段与块状 YAML 强约束，是面向科学端的超集，其他端多余但不报错

**trigger_mechanism**: 三层触发组合：1) description 自动触发（三家共同的底座）；2) 主动点名——K-Dense 明示'可在提示里直接提 skill 名手动调用'，适合科研用户精确指定工具链；3) router 组合触发（游戏库独有）——router skill 从项目文件指纹检测引擎（project.godot→Godot、*.uproject→Unreal，检测不到就问用户），再解析请求里的概念/品类/发布环节，按'引擎（互斥单选）→ discipline → genre/workflow（可叠加）'顺序加载组合，用户说 'add a double jump to my Godot player' 自动载入 godot-2d-movement + platformer 而无需背 skill 名。marketingskills 则用 skill 互引图（product-marketing 是地基，其余 skill 先读它）实现软路由

### 分发与安装

**install_methods**: 标配五件套：1) npx skills add <owner>/<repo>（支持 --skill 装子集、-a 定向端）；2) gh skill install（--pin 锁 release tag 或 commit SHA，可复现安装）；3) git clone 到 .agents/skills/；4) claude plugin marketplace add + install（游戏库子插件粒度安装，如只装 router+godot）；5) Agent Plugins 标准包。增值通道：K-Dense BYOK 桌面应用（自带 40+ 模型接入全部 177 skill）、官网（marketing-skills.com）、GitHub Pages 目录站（游戏库，从 SKILL.md 自动生成网页目录）、enso.bot 聚合页引流。单点教训：marketingskills 还提供 tools/SETUP.md 引导式凭证配置——垂直库常需连真实 SaaS 账号，安装向导成为标配组件

**update_mechanism**: K-Dense 最完整：pyproject.toml 语义化仓库版本（2.72.0，README 徽章同步）+ release tag + gh skill --pin 锁定 + 每 skill metadata.last-reviewed 与 upstream-version 双时间戳（知识保鲜度可审计，2.71.0 一次刷新全部 181→177 个 skill 的包版本基线）；游戏库用 docs/VERSION-SUPPORT.md 维护各引擎版本基线与升级政策（Godot 4.7、Unity 6.3 LTS、UE 5.8、Phaser 4.2…）；终端用户统一 npx skills update + skills-lock.json 跟进

### 内容组织

**taxonomy**: 三种分类范式：1) K-Dense 扁平+文档分类——skills/ 一级平铺 177 个目录，领域分类（生物信息、化学信息、蛋白质组学、临床研究等 20+ 类）只存在于 README 与 docs/skills.md 目录页，好处是安装选择器里列表简单；2) 游戏库路径即分类——skills/{engines,disciplines,genres,workflows}/ 四维分类（引擎 49 个 / 跨引擎学科 15 / 品类 9 / 工作流 4），且分类语义直接参与 router 组合逻辑（品类 skill 是'编排模板'，只调度不重教）；3) marketingskills 扁平+图导航——52 个 skill 平铺，用 README 里的技能关系图与每 skill 的 Related Skills 小节组成引用网络（copywriting↔cro↔ab-testing 互引）。启示：几十个 skill 用扁平+文档分类够用；上百个或需要组合语义时才上路径分类

**docs_vs_skills**: 垂直库给出比通用库更清晰的 docs/skills 分界线：进 skill 的内容三特征——有明确触发场景（科研'跑 Scanpy 分析'、游戏'加二段跳'）、程序性可执行（步骤+脚本+校验）、版本敏感需随上游更新（upstream-version 锚定 Scanpy 1.12.4、Godot 4.7）。保持文档的：领域背景知识与方法论综述（K-Dense 的 docs/skill-guides 插图指南）、面向人的导航目录（docs/skills.md 全目录）、安装与兼容说明（游戏库 docs/INSTALLATION.md、COMPATIBILITY.md）、规范格式说明（SKILL-FORMAT.md）。灰色地带处理样板：K-Dense 把'科学方法论'也 skill 化了（hypothesis-generation、scientific-critical-thinking、peer-review）——只要是可触发执行的工作流就该是 skill；而把引文规范（CITATION.cff）、贡献流程留在文档层。安全边界声明进 skill 正文：医疗类 skill 全部标注'research-only，不用于患者诊断决策'，动物实验类标注'辅助评估而非决策规则'

**readme_index**: 垂直库 README 是传播主阵地，三件套齐全：1) 徽章墙（license、skill 数、数据库数、Agent Skills 标准徽章、CI 状态、社交账号）建立可信度；2) 领域分类大目录（K-Dense 20+ 类带 emoji 的小节 + 'What's new' 版本 changelog + 近期新增工作流表格；游戏库每分类一张 Skill|Scope 表，逐 skill 给一句话范围）；3) 多媒体导流（K-Dense 挂 YouTube 教程矩阵含'复现 Nature Medicine 论文'实验视频、arXiv 论文与引用规范；游戏库链 GitHub Pages 网页版目录）。marketingskills README 直接内嵌技能关系 ASCII 图 + 自动生成的 skill 表格（SKILLS:START 标记，脚本同步）

### 质量与维护

**validation**: K-Dense 五条 CI workflow 最重：pr-skill-scan.yml（PR 扫描）、skill-spec-validation.yml（规范校验，含块状 YAML 检查）、skill-tests.yml（每 skill 测试套件）、security-scan.yml（安全扫描，README 挂徽章）、release.yml；配 scan_skills.py / scan_pr_skills.py 仓库级扫描脚本与结构化 issue 模板（bug_report、new_skill_request、skill_improvement 三种）。游戏库：scripts/validate-skills.py 校验全部 SKILL.md + docs/SKILL-FORMAT.md 格式规范文档 + templates/SKILL.template.md 统一模板。marketingskills：155 个测试文件 + scripts/sync-partners.mjs 保持 README 合作伙伴块与 partners.json 同步。共性：把'格式校验'做成 CI 门禁 + 模板约束双保险，而非靠人工 review

### 迁移方案

**migration_path**: 对本仓库的直接启示与改造优先级：1) 定位——中文垂直是空白生态位（见 cn-ecosystem 条目），本仓库天然具备'中文开发者 + AI 编程'垂直属性，应做领域聚焦而非追大而全；三家数据（55k/57k/5.5k stars）证明单一领域足以撑起头部仓库；2) 内容取舍——按三特征筛（有触发场景/程序性/版本敏感）：Prompt Engineering/ 的开发、翻译类先改 skill，Android 编码规范做'规则型 skill 库'（rules/ 逐条化 + 版本锚定 Android Gradle/Kotlin 版本），ClaudeCode/ 学习指南保持文档；3) 结构——50 个以内 skill 用扁平 + README 中文分类（K-Dense 范式），需要组合语义时引入路径分类或互引网络（marketingskills 的 Related Skills 模式改造成本最低）；4) 触发——中文 description 统一触发前缀（仿 'When the user wants to…' 的'当用户想要…'句式），报错现象写进触发条件（游戏库范式）；5) 可信度建设——徽章墙 + CI 校验 + last-reviewed 时间戳 + 逐 skill license 标注；6) 传播飞轮——skills.sh 榜单（中文领域竞争少易上榜）+ 配套内容（本仓库的知识库文章本身即是导流物）；7) 若有商业化意愿，marketingskills 展示了'免费 MIT skill 库 → 咨询/课程/产品'的完整变现路径

**commands_to_skills**: 三家均无独立 commands/ 目录，命令场景全部 skill 化：游戏库把'发布到 itch/Steam'（itch-publish）、'检查项目'（各引擎 checker 脚本）做成带脚本的 skill；K-Dense 把文档处理命令（pptx-posters、latex-posters）做成 skill；配合 Claude Code 官方 commands 并入 skills 的方向，垂直库先行验证了'无 commands、纯 skills'的库形态完全可行，命令型 skill 的通用配方 = 触发短语 + 参数提示 + 固定输出格式 + 校验脚本

### 自动化

**toolchain**: 垂直库自研领域化工具链是护城河：K-Dense 有 mimeo（把创始人/哲学家/科学家思维'油印'成 SKILL.md 的生成器，衍生 mimeographs 人物思维库 136 stars）与 autoskill（从工作流日志草拟 skill）、BYOK 桌面应用；游戏库有 templates/SKILL.template.md + validate-skills.py + generate-site.py（SKILL.md 生成 GitHub Pages 目录站）+ check-site.py；marketingskills 有 sync-partners.mjs 与 tools/SETUP.md 凭证向导。通用底座仍是 npx skills init/find/use 与 gh skill。启示：领域库的差异化工具（校验器、站点生成器、版本基线管理）比 skill 数量更能建立壁垒

**不确定字段**（deep 阶段如实标注，未编造）:
- ci_gate
- evals
- health_check
- versioning

---

## 17. sickn33/agentic-awesome-skills（AAS / AAS Core）：2,877 个 skill 的多端直装大库 + 'catalog 发现 + agent 自选 skill'控制平面（本地 MCP 目录、aas-stack.json 期望状态清单、plan 预览三件套），48.7k stars

### 基本信息

**name**: sickn33/agentic-awesome-skills（AAS / AAS Core）：2,877 个 skill 的多端直装大库 + 'catalog 发现 + agent 自选 skill'控制平面（本地 MCP 目录、aas-stack.json 期望状态清单、plan 预览三件套），48.7k stars

**owner**: sickn33（个人开发者，GitHub Sponsors + Buy Me a Coffee 赞助；Vercel OSS Program 托管官网、Atlas Cloud 提供 AI 算力、Snyk 安全扫描、BrowserStack 测试均属赞助置换）。README 明确声明为独立社区项目，与 Google 等无隶属关系（因收录 Gemini/Antigravity 兼容目标而做的免责声明）

**activity**: 48,722 stars / 7,075 forks / 5 个 open issues（2026-10-29 gh api 数据）；创建于 2026-01-14，约 9 个月冲到近 5 万 star；469 名贡献者（含匿名）；发布节奏极快：10 月单月即有 v19.12.0→v20.2.0 约 8 个版本，最近 push 与 release 都是 2026-10-29 当天（v20.2.0）；npm 包 agentic-awesome-skills 2026-07-09 首发、66 个版本，npm latest（19.15.0）滞后于 git tag（20.2.0）；README 顶部带 registry-sync 自动注释（version/skills/stars/updated_at 每日自动刷新），由维护脚本驱动

**scale**: 超大：2,877 个 skill（全部为 skills/<id>/SKILL.md 形态）、130 个分类（business 180、cloud 147、ai-ml 135、automation 64、data 56、backend 46 等）、13 个领域专用 plugin（每个 8-10 skills）、bundles/workflows 元数据、配套 npm 安装器（Node/Python 工具链）、Vite+Supabase 官网目录（aaskills.tech）、三语文档（docs/ 英文、docs_zh-CN/ 中文、docs/vietnamese/ 越南语）

### 格式规范

**dir_structure**: canonical 源在 skills/<skill-id>/SKILL.md（skill-id 全小写连字符），模板规定正文章节：Overview/When to Use/Prerequisites/How It Works（三步：establish inputs→perform→verify）/Examples/Limitations/Safety and side effects/Sources and related skills；仓库根另设 plugins/（Claude/Codex 分发镜像）、docs/users + docs/contributors（指南）、docs_zh-CN/ 与 docs/vietnamese/（本地化文档）、schemas/（skills-index.v1 JSON Schema）、data/（编辑性源数据：workflows.json、catalog.json）、skill_categorization/（自动分类）、tools/scripts（+tests）、apps/web-app（托管目录站）、supabase/、verification/；CATALOG.md、skills_index.json、data/catalog.json 均为生成物（AGENTS.md 用 generated_files.js 划定生成/源文件边界，社区 PR 禁带生成物）

**frontmatter_fields**: 模板定义 9 字段：name、description、category、risk、source、source_type、date_added、author、tags；实际 skill 常用子集，如 brainstorming 只有 5 个（name/description/risk/source/date_added）。对照 agentskills.io 规范 6 字段（name/description/license/compatibility/metadata/allowed-tools）：name+description 保持规范必填兼容，但 category/risk/source/date_added/author/tags 全是仓库自有扩展元数据——risk 四级分级（none 纯推理/safe 只读/critical 改状态/offensive 授权攻击安全），source/source_type/date_added/author 用于上游溯源与审计（外部导入必须带 source_repo、license、license_source、pin 上游 revision 并保留 LICENSE/NOTICE）。未见任何 Claude Code 专属扩展字段（when_to_use/model/effort/hooks/context: fork 均未出现）

**description_style**: 模板硬约束：description 写'具体任务 + 何时触发'，200 字符以内（严于规范 1024 上限）；实践上大量采用 'Use when/before + 用户请求场景' 句式，如 brainstorming：'Use before creative or constructive work (features, architecture, behavior). Transforms vague ideas into validated designs...'；配套 Triggers 机制：CATALOG.md 为每个 skill 生成触发关键词列（由 name/tags/description 派生），目录站搜索明确'名字与 tags 权重高于 description、独特词权重高于常见词'——description 之外再加一层机器可检索触发面

### 兼容性

**agent_support_matrix**: README 'Choose Your Tool' 表覆盖 12 个目标：Claude Code（Core 本地 MCP + 直装 + plugin marketplace 三路）、Codex CLI（Core MCP + --codex 直装）、Cursor（--cursor）、Gemini CLI（--gemini）、OpenCode（--path .agents/skills + @skill 触发）、Antigravity IDE/CLI agy、Kiro CLI/IDE、GitHub Copilot（gh skill install --agent github-copilot --pin 版本，preview）、Autohand Code、AdaL CLI、自定义路径。四层能力视角：skill 内容基本只用 basic 层（纯文档 playbook，无 allowed-tools/hooks/context-fork），故全端行为一致无降级面；AAS Core 控制平面（catalog 检索/compose_stack/stack validate/plan）只支持 Codex 与 Claude 两端；13 个专用 plugin 面向 Claude Code 与 Codex（含标准 Agent Plugins manifest）

**install_path_mapping**: npx agentic-awesome-skills 按端给 flag 或路径：Cursor --cursor、Gemini CLI --gemini、Codex --codex、Kiro CLI --kiro / Kiro IDE --path ~/.kiro/skills、Antigravity --antigravity / agy CLI --agy、Autohand ~/.autohand/skills 或项目级 .autohand/skills、OpenCode --path .agents/skills --category/--risk 过滤、AdaL ~/.adal/skills、任意 --path ./my-skills；Claude Code 无专属 flag，走 plugin marketplace 或 Core MCP 配置（aas mcp configure --host claude）——单仓多端靠安装器统一映射路径，仓库内不做 per-harness 目录镜像（与 superpowers 的 15 目录方案相反）

**feature_degradation**: 因 skill 均为 basic 层纯文档，无 when_to_use/hooks/model/effort/${CLAUDE_SKILL_DIR} 可降级项；差异集中在触发层：Cursor 用 @skill、Gemini/Kiro CLI 用自然语言 'Use X to...'、Kiro IDE 用 /skill 或 @skill、OpenCode 用 @skill、Copilot 用 'Ask Copilot to use X'；唯一明确的环境退化风险是 Antigravity：其 watched skill 目录全量安装会过载 context，官方默认要求 --skills 选集/--all 显式覆盖，并配 agent-overload-recovery.md 恢复指南（对其他端建议用 --risk/--category/--tags 缩小安装集）——'装得越多越好'在大库场景被证伪

**trigger_mechanism**: 各端触发差异由 README 表 First Use 列明示：Claude 斜杠/自动、Cursor '@brainstorming help me plan a feature'、Gemini 'Use brainstorming to plan a feature'、Kiro CLI 'Use' / IDE '/brainstorming' 或 '@brainstorming'、OpenCode 'opencode run @brainstorming'、Copilot 'Ask Copilot to use...'；通用触发设计 = description 的 'Use when...' 自含场景句 + 生成的 Triggers 关键词列，两者均不依赖任何特定端语法

### 分发与安装

**install_methods**: 五条通道：1) AAS Core 本地 MCP：npm exec --package=agentic-awesome-skills@20.2.0 -- aas mcp configure --host codex|claude，首次运行返回 approval digest 的预览、--approve 二段确认后才改 host 配置（内容寻址运行时 + 只改托管段落）；2) npm 直装：npx agentic-awesome-skills --release 20.2.0 --path .agents/skills --skills id1,id2 --dry-run 先预览后实装，支持 --category/--risk/--tags/--all 过滤；3) 各端专属 flag（见 install_path_mapping）；4) Claude plugin marketplace + 13 个专用 plugin（plugins/ 镜像）；5) gh skill install sickn33/agentic-awesome-skills skills/xxx/SKILL.md --agent github-copilot --pin v14.2.0（Copilot preview）；另有 aaskills.tech 托管目录 + 浏览器本地 Workbench 评审 stack/plan artifact

**update_mechanism**: 精确版本 pin：安装命令一律带 --release 20.2.0 固定版；catalog revisions 文档提供离线 pin 与 rollback；README 头部 registry-sync 注释由维护脚本每日自动刷新（version/skills/stars/updated_at）；无 skills-lock.json 类锁文件，'可复现期望状态'由 aas-stack.json 承担——记录 agent 选定的 skill ID 集合（技术上限于 128 个）+ 可选 aas-selection-evidence.json 证据 sidecar，aas stack validate 校验清单、aas stack plan 生成不可变预览；npm 包跟随 git release 发布但存在滞后窗口（npm latest 19.15.0 < git v20.2.0）

### 内容组织

**taxonomy**: 按领域自动分类：130 个 category（agent-orchestration 37、api-integration 44、architecture 34、automation 64、backend 46、business 180、cloud 147、code-quality 44、content 78、data 56、ai-ml 135 等），由 skill_categorization/ + SMART_AUTO_CATEGORIZATION 流程维护；CATALOG.md 每类一张表（Skill/Description/Risk/Source/Tags/Triggers 六列）；分类之外叠加两个正交组织维度：bundles 按角色/目标分组（Web Wizard、Security Engineer、OSS Maintainer），workflows 按执行顺序给 playbook（planning/shipping/testing/auditing，data/workflows.json 机读）；130 类的粒度明显过细（存在 ai/ai-agents/ai-ml/ai-research/ai-testing 五个相邻类），是多源汇入自动分类的代价而非人工信息架构

**docs_vs_skills**: 三层并存且边界清晰：1) skills/ 是唯一 canonical 内容源（可安装可再分发，每个带 license 与上游溯源）；2) docs/users + docs/contributors 是纯人类文档（安装指南、各 host 指南、安全与杀毒误报、过载恢复、贡献流程、quality bar、安全 guardrails）——明确不做成 skill；3) 元数据/生成物层（CATALOG.md、skills_index.json、data/、schemas/）由脚本从 skill 源生成，属机器索引不属于任一形态。特别值得借鉴的是溯源账本 docs/sources/sources.md：每个收录 skill 的上游仓库、协议、pin revision 全量公开，'聚合别人 skill'的合法性与可审计性靠文档层解决而非 skill 层

**readme_index**: 重型 README：40 秒介绍视频、badge 墙（11 个 agent 兼容 badge）、赞助区块、Choose Your Tool 12 行大表（安装命令+首次触发示例两列）、13 个 plugin 表、bundles/workflows 入口、稳定 skills_index.json v1 发现契约说明；README 头部 registry-sync 注释自动更新版本/star/技能数；全量索引进 CATALOG.md（130 节表格）+ 机读 skills_index.json（带 v1 JSON Schema 与兼容镜像）+ 托管目录站搜索/对比/短名单。README 明确'this README tracks main'，功能以 CHANGELOG Unreleased 与 tag 版指南区分——大库索引是三通道（README 入口/生成目录/机读 manifest）而非单文件

### 质量与维护

**validation**: npm run validate 校验 frontmatter、必需章节与 schema 规则；npm run security:docs 对命令、安装、凭据、网络指引做安全检查；npm run test 跑 tools/scripts/tests（Node assert + Python unittest，按行为命名如 installer_filters.test.js）；外部贡献跑 npm run pr:preflight -- --contributor（隔离 checkout 执行组件策略）；skill 内容与 risky guidance 除自动检查外强制人工 logic + safety review（安全命令文档的 allowlist 注释不算 review 通过）——自动校验管结构、人工 review 管语义与安全的分工明确

**evals**: 无公开的 skill 效果评测（无 evals.json、无触发率 A/B、无 claude plugin eval）——且是刻意为之：目录站搜索明确声明'descriptive relevance, not a quality score or effectiveness benchmark'，Core 也'不排序、不推荐、不评判语义适配'。质量闭环走结构化证据链替代效果评测：selection prompt 强制 agent 逐能力域搜索并报告 catalog gap、aas-selection-evidence.json 记录选择证据、aas stack audit 做跨 artifact 一致性审计、verification/ 目录（aas-preview、aas-v1）存验证记录；结构有效性与语义适配被显式区分（'Structural validity does not certify semantic fit'）

**health_check**: 无 /skill-doctor 类常驻体检工具；context 成本控制用硬性结构手段而非监控：stack 清单 128 个 skill 技术上限、安装器默认聚焦选集（--skills）而非全量、Antigravity 类过载场景配专门恢复文档 agent-overload-recovery.md 与 selective activation 指南、--risk/--category/--tags 过滤缩小安装面。README 同步给出一键把 installed skills 做成精选集合的流程（selection → install-preview 交接）

**versioning**: 语义化版本 + 高频发布：9 个月从 v1 到 v20.2.0，10 月单月 8 版（19.12.1→20.2.0），当天 release 当天 push；CHANGELOG.md 区分 Unreleased（main）与已发布；README 声明跟踪 main、功能以 tag 版指南（docs/users/aas-core.md?ref=v20.2.0）为准，'Core 在 14.6.0 后落地，须用确切 Core 版本而非浮动 tag'的版本边界提示直接写进文档；生成物（CATALOG/skills_index）随 release 一起再生成，版本一致性由 release:prepare/release:publish 脚本化流程保障而非手改

### 迁移方案

**migration_path**: 对本知识库（中文定位、文档型内容为主）的启示：1) 不追规模追机制——AAS 的价值不在 2,877 个 skill 而在'目录发现 + agent 自选 + 期望状态清单 + 预览后安装'的控制平面，小库可先借鉴其 aas-stack.json 思路：给仓库配一份可审计的推荐安装清单（中文库甚至可以做成'按读者角色'的 bundle）；2) frontmatter 双层结构值得照搬：name+description 保持 agentskills 规范纯净（保多端分发），仓库自有元数据（如分类、风险、来源、日期）放扩展键且只被自家索引/工具消费——本仓库若加中文分类、适用场景字段，不会破坏规范兼容；3) description 硬预算 200 字符 + 'Use when' 句式 + Triggers 关键词列，中文 skill 的 description 同样应写'做什么 + 何时触发'且控制在一两句；4) risk 四级分级（none/safe/critical/offensive）与 source 溯源字段对中文库几乎零成本且直接提升可信度；5) docs 与 skills 分层：规范类长文档（如 Android 编码规范）保持文档形态 + 蒸馏出带触发词的 SKILL.md，AGENTS.md/贡献规范/溯源永远留文档层；6) 该仓库 skill 内容全英文（仅文档有中文翻译 docs_zh-CN），中文 skill 内容在其 2,877 个中占比极低——本仓库的中文原创内容与其是互补而非竞争，甚至可作为中文 skill 的上游被其收录回流

**commands_to_skills**: 无 commands/ 目录、无斜杠命令包装层：全部能力以 SKILL.md 单一形态存在，触发交给各端原生机制（@skill、'Use X'、斜杠、Ask Copilot）；Claude 端的入口包装下沉到 plugins/ 镜像与 .claude-plugin 清单（plugin 可携带命令但该仓库未用）。印证'commands 并入 skills'的收敛方向：连 2,877 skill 的大库都不维护命令层，入口统一由 description 触发 + 各端语法承担

### 自动化

**toolchain**: 全自研 Node/Python 工具链（tools/scripts）：npm 安装器（分端 flag、--dry-run、过滤、Core MCP 配置器）、validate、security:docs、generated_files.js 生成物边界、catalog 构建与 CATALOG/skills_index 再生成、release:prepare/publish、pr:preflight；未用官方 skill-creator，自建模板（docs/contributors/skill-template.md）+ 自建校验；托管目录站为 Vite 应用（apps/web-app）+ Supabase + Vercel，README registry-sync 自动头也是工具链产物——'大库必须配自动化的目录生成/校验/发布流水线'是其核心经验，手工维护 2,877 项索引不可行

**不确定字段**（deep 阶段如实标注，未编造）:
- ci_gate
- spec_conformance

---

## 18. 中文 skill 生态现状（2026-10 全景）：'翻译项目 + 垂直单点爆发'为主流，'持续维护的中文原创通用 skill 库'仍是空白；国产 agent（Qwen Code、Kimi Code、OpenClaw）已原生接入 skills 生态——与 AICodingTips 的中文定位是真互补而非红海

### 基本信息

**name**: 中文 skill 生态现状（2026-10 全景）：'翻译项目 + 垂直单点爆发'为主流，'持续维护的中文原创通用 skill 库'仍是空白；国产 agent（Qwen Code、Kimi Code、OpenClaw）已原生接入 skills 生态——与 AICodingTips 的中文定位是真互补而非红海

**owner**: 无单一维护方，分五类主体：1) 翻译项目个人作者（vinvcn、xu-xiang、LeastBit 等）；2) 垂直场景个人作者（zLanqing 学术、vivy-yi 小红书、brycewang-stanford 期刊）；3) 中文精选+原创混合库个人作者（laolaoshiren，配官网 claude-skills.bt199.com）；4) 国产厂商官方（阿里 QwenLM/qwen-code、月之暗面 MoonshotAI/kimi-code 各自内置 skills 支持）；5) 国际大库的中文文档层（AAS docs_zh-CN 由上游维护、OpenClaw 中文教程社区维护）

**activity**: 头部中文仓库 star 量级已可观但普遍'爆发后停更'（2026-10-29 gh api 数据）：vinvcn/mattpocock-skills-zh-CN 5,404⭐（10-28 仍活跃，人工审核+定期同步上游）；zLanqing/codex-claude-academic-skills 5,468⭐（2026-05-14 后停更 5 个月）；xu-xiang/everything-claude-code-zh 2,007⭐（03-05 停更）；brycewang-stanford/Awesome-Journal-Skills 1,332⭐（09-27 活跃）；UnderleveledBuilder/awesome-short-drama-skills 1,236⭐；zhuyansen/awesome-claude-video-skills 1,199⭐；laolaoshiren/claude-code-skills-zh 900⭐（10-26 活跃，最接近'持续维护的中文库'）；vivy-yi/xiaohongshu-skills 510⭐（创建次日即停更）；LeastBit/Claude_skills_zh-CN 599⭐（01-19 停更）；国产端：OpenClaw 393k⭐、Kimi Code CLI 8,060⭐、nexu-io/html-anything（中文平台分发导向）9,295⭐；对照：anthropics/skills 182.7k⭐、ComposioHQ/awesome-claude-skills 77.6k⭐（laolaoshiren README 对比表口径）——中文仓库整体规模为英文头部的 1/30 以下

**scale**: 翻译类：mattpocock 27 个 skill 全量中文、everything-claude-code 全配置集（agents/skills/hooks/commands/rules/MCPs）、anthropics/skills 翻译覆盖官方集；原创类均单点小规模：学术 3 个 skill、小红书 139 个、laolaoshiren 原创仅 20 个（另精选 438+ 条目）、期刊包按期刊数计；无任何一个中文仓库达到 AAS（2,877）/ComposioHQ（1,000+）量级；awesome 列表中文翻译版有 6+ 个（zh-CN/zh-TW 各半）但 stars 均 <600

### 格式规范

**dir_structure**: 中文仓库普遍照搬国际规范形：skills/<name>/SKILL.md 为准（laolaoshiren、vivy-yi、hackerFish 均如此）；较重的原创库加 agents/ 与 references/（zLanqing research-writing-skill：SKILL.md+agents+references）；laolaoshiren 另配 docs/（MAINTENANCE.md 维护手册）与 scripts/；vinvcn 翻译仓库带完整工程化外围（.claude-plugin、dsh-plugin、GLOSSARY/TRANSLATION-GLOSSARY/SYNC/SCOPE 术语与同步治理文档、scripts）；总体：目录骨架照抄规范，外围治理文档只有翻译项目认真做了

**frontmatter_fields**: 中文原创 skill 的 frontmatter 普遍极简：多数只用 name + description 两个规范必填字段（如 zh-code-reviewer：name: zh-code-reviewer / description: '中文代码审查专家 - 生成详细的中文代码审查报告'），description 直接写中文；未见 when_to_use/model/effort/hooks 等 Claude Code 扩展字段，也未见 AAS 式 category/risk/source 元数据扩展——中文社区尚无自有 frontmatter 惯例，全部落在规范最小集上；触发条件普遍不写进 frontmatter 而是写成正文章节（中文'## 触发条件'对应英文'When to Use'）；个别项目实践双语触发：MNICKZ/docs-driven-workflow 用 'Chinese instructions with EN+中文 triggers'（中文正文 + 英中双语触发词），tizzy916/humanities-writing-companion 做 EN/中文 双语 skill

**description_style**: 中文 description 现状两种流派：1) 纯中文自含触发词——'中文代码审查专家 - 生成详细的中文代码审查报告'式（任务+输出物），触发词直接用中文用户会说的话（'代码审查、code review、代码检查、代码质量评估'罗列在正文章节）；2) 双语混写——面向英文 agent 的路由层用英文、面向内容的用中文（'Chinese instructions with EN+中文 triggers'）；未见中文社区对 description token 预算的成文约束，普遍比英文社区写得长且口语化；AAS 的 200 字符硬约束类实践未见于中文仓库

### 兼容性

**agent_support_matrix**: 国产 agent 已原生支持 skills：Qwen Code（QwenLM/qwen-code，阿里）原生 .qwen/skills/ 目录 + 官方内置 4 个 skill（bugfix/triage/autofix/deflake，带 docs/users/features/skills.md 文档）；Kimi Code CLI（MoonshotAI/kimi-code，月之暗面）原生 skills 支持 + agent-core-v2 内置 builtin skill（consolidate）+ 中英双语文档（docs/zh/customization/skills.md）；OpenClaw（393k⭐，中文社区超级热点）支持 Skills 配置且有整书级中文教程生态；DSH（DeepSeek Harness，国产 harness）出现专门技能库（hackerFish/awesome-dsh-skills：'每个 SKILL.md 通过格式校验与加载冒烟，中文优先'）与插件分发（vinvcn dsh-plugin、FeatherHunter deck 插件宣称'520亿token打造'）；豆包、WorkBuddy 等被 skill 包列为可用端；国际端（Claude Code/Codex/Cursor/Gemini CLI）是所有中文仓库的默认兼容目标，普遍同时声明 3-6 端支持

**install_path_mapping**: 中文生态新增的国产端路径：Qwen Code 项目级 .qwen/skills/（官方内置即放此处）；Kimi Code 按其 customization/skills 文档约定；OpenClaw 按其 Skills 配置文档（教程仓库覆盖安装部署+消息渠道+Skills 配置全流程）；DSH 走插件/direkt 技能库安装；国际端路径（.claude/skills、.agents/skills、.codex 等）由中文仓库 README 直接照抄英文社区约定；中文仓库几乎不做 per-harness 目录镜像，全靠'复制即装'到单一路径

**feature_degradation**: 中文 skill 的特有降级面在触发层而非能力层：内容层只用 basic（纯文档），无 when_to_use/hooks 可降级；但中文 description 在英文路由模型上的触发可靠性是隐性风险——社区应对手段即双语触发词（EN+中文）与正文'触发条件'章节罗列中英混合关键词（'代码审查、code review、代码检查'）；纯中文 description 的 skill 在用户用英文提问时可能不触发，这是中文库与国际库最大的工程差异点，尚无系统性评测数据

**trigger_mechanism**: 中文用户实际触发习惯决定写法：正文触发章节普遍中英关键词混列（用户可能说'帮我 code review 一下'也可能说'代码检查'）；国产端触发机制各异——Qwen Code/Kimi Code 沿用 CLI 惯例（文档分别有 features/skills.md 与 customization/skills.md 说明），OpenClaw 在其消息渠道（微信/飞书/Telegram 等 20+ 平台）语境下触发；斜杠命令与 @skill 语法在中文教程中被当作标准用法教授（OpenClaw 中文教程专章讲 Skills 配置）；description 中文自含触发词是中文仓库唯一通用触发投资

### 分发与安装

**install_methods**: 中文社区主流是'复制即装'（laolaoshiren 明确以此为卖点：按场景分类+复制即装），不做 npx 安装器、不做 marketplace；进阶一点的用 .claude-plugin 插件化（vivy-yi、vinvcn 均有 .claude-plugin）与 DSH 插件（vinvcn dsh-plugin、FeatherHunter deck）；工具类：yizhiyanhua-ai/skills-updater（175⭐，中文界面的 skill 管理/更新/发现工具）；国际通道（npx skills、plugin marketplace）对中文仓库覆盖有限，中文仓库极少出现在国际目录站

**update_mechanism**: 翻译项目的核心机制问题，做得好的只有 vinvcn：SYNC.md 同步流程 + 人工审核每次更新 + 定期追上游 + TRANSLATION-GLOSSARY 术语表治理（README 明示'人工审核每一次更新，定期同步上游'，跟随上游版本号 v1.3.1）；其余翻译与原创仓库基本无更新机制——LeastBit（anthropics/skills 翻译）停更 9 个月、上游已 182.7k⭐ 演进多轮，中文翻译严重滞后；原创单点仓库普遍一次发布即冻结（zLanqing 5 个月、xiaohongshu 次日）；无 skills-lock 类锁定实践

### 内容组织

**taxonomy**: 中文分类学按'场景/人群'而非技术领域：laolaoshiren 8 大类（热门与高潜/平台运营·自媒体/开发效率/内容创作/学术科研/AI Agent/金融·商业/中文专属）——'中文专属'作为一级分类是中文库特有维度（专门收录为中文场景打造的项目）；垂直库自带场景属性（学术、小红书 9 大分类：内容创作/账号运营/互动运营/数据分析/电商转化/平台规则/工具生态/营销推广/增长策略、期刊、短剧剧本/分镜/视频提示词）；对比 AAS 的 130 个技术 category，中文社区分类颗粒度更粗但更贴近用户语言

**docs_vs_skills**: 中文生态里'文档'形态反而比 skill 形态更成熟：OpenClaw 有成书级中文教程（xianyu110/awesome-openclaw-tutorial 4,570⭐，宣称已出版纸质书）与 liyupi/openclaw-guide 文档站（覆盖安装/消息渠道/Agent 架构/Skills 配置/安全沙箱全流程）；国际库中文文档层（AAS docs_zh-CN 全量翻译）也先于 skill 内容中文化；启示：中文用户先要'看得懂的文档'再要'装得上的 skill'——学习指南型内容（AICodingTips 的 ClaudeCode/ 目录）在中文生态有独立价值，不必急于全部 skill 化，'文档引流 + skill 沉淀'双轨更符合中文用户路径

**readme_index**: 中文仓库 README 风格高度模式化：大量 emoji 标题、badge 墙（动态 star/skill 数/更新日期徽章）、'一句话事实'摘要块（laolaoshiren 用 <!-- fact-summary --> 注释块，中英双语各一段，明显为 AI 检索/SEO 优化）、场景分类表格（分类+一句话说明+常见场景三列）、同类仓库对比表（带 stars 与定位列）、'30 秒上手'入口、Ctrl/Cmd+F 关键词定位提示、外挂官网（claude-skills.bt199.com 类独立站做筛选浏览）——中文 README 普遍比英文同类更长、营销更重、且明显针对 AI agent 抓取优化（双语事实块）

### 质量与维护

**validation**: 几乎空白：中文原创仓库普遍无任何校验流程；唯一例外是 hackerFish/awesome-dsh-skills 明示'每个 SKILL.md 都通过格式校验与加载冒烟'——即'格式校验+加载冒烟测试'这个最低成本组合在中文社区也只是个别实践；npm run validate 类工具链、skill-creator validate、schema 校验均未见于中文仓库（laolaoshiren 有 scripts/ 与 markdownlint 但属仓库自身文档质量而非 skill 校验）

**evals**: 无：中文生态未见任何触发率测试、双版本盲测、evals.json 或效果评测；description 中文触发的可靠性（中文关键词 vs 英文路由模型）是全生态最显性的未测风险，也无人做数据；垂直库的'效果'以 star 与口碑传播代替评测（academic 5.4k⭐、nsfw-pose 3.8k⭐ 的爆星说明需求真实，但无质量证据链）

**health_check**: 无专用体检工具；yizhiyanhua-ai/skills-updater（管理/更新/发现三合一）是最接近'skill 运维'的中文工具；中文库规模普遍小（<200 skill），常驻 context 成本问题尚未成为中文社区议题（对比 AAS 已有 agent-overload-recovery.md 专文）

**versioning**: 普遍无版本管理：原创仓库无 tag/release/CHANGELOG 惯例；唯一认真做的是翻译项目跟随上游版本（vinvcn README 明示对齐 mattpocock/skills v1.3.1，FeatherHunter deck 同样标注 v1.3.1）；'一次性仓库'特征明显——创建即巅峰、无迭代轨迹可考

### 迁移方案

**migration_path**: 对本知识库的定位启示（互补点与切入点）：1) 空白确认——'持续维护的中文原创通用开发 skill 库'不存在：laolaoshiren 900⭐ 是最近似者但原创仅 20 个且以'精选索引'为主体，zLanqing 类高星库全部停更，AICodingTips 现有的 ClaudeCode/ 指南 + Prompt Engineering/ 示例（30 个 prompt）可直接蒸馏为中文原创 skill，是真空地带；2) 已被验证的中文场景赛道（可作本仓库垂直切入）：学术科研（5.4k⭐）、小红书/公众号/飞书等内容平台运营（510⭐ 但 139 个 skill）、期刊投稿（1.3k⭐，含管理世界/经济研究中文期刊）、短剧/视频提示词（1.2k⭐）——本仓库的 Android 开发规范（docs/Android/）是同类'垂直专业中文内容'，适合首批 skill 化；3) 差异化做法定参考 laolaoshiren：精选+原创双轨、按场景分类、复制即装、README 双语事实块；4) 必须补齐中文生态缺位的能力：description 双语触发（EN+中文关键词混列，这是中文 skill 在国际 agent 上可靠触发的关键）、持续维护承诺（更新机制是中文库最大死因）、最简校验（格式校验+加载冒烟即可领先 99% 中文仓库）；5) 风险提示：中文通用开发 skill 的单点需求已被英文大库 + agent 自身能力覆盖，纯'汉化英文 skill'价值极低（LeastBit 停更即为证），中文原创价值只在'中文场景绑定'内容（国内平台、中文写作、中文期刊、国产 agent 适配）

**commands_to_skills**: 中文仓库基本无 commands 层（与 AAS 同构：skill 单一形态 + 各端原生触发）；xu-xiang 翻译的 everything-claude-code 因上游形态含 agents/skills/hooks/commands 全集而保留了 commands 翻译，属上游结构搬运而非中文社区实践；无中文仓库讨论 commands→skills 迁移议题

### 自动化

**toolchain**: 中文自有工具链极薄：yizhiyanhua-ai/skills-updater（skill 管理/更新/发现，中文界面）是唯一的通用工具尝试；laolaoshiren 的 skill-curator（自收录原创 skill 之一，skill 管理 skill）；生成侧无中文 skill-creator 等价物，中文作者直接手写 SKILL.md；分发侧 nexu-io/html-anything（9.3k⭐，75 skills + 9 surfaces，一键发微信公众号/知乎/X，支持 Claude Code/Cursor/Codex/Gemini/Copilot/OpenCode/Qwen/Aider）代表'中文平台分发导向'的 skill 应用形态——skill 不只装进 coding agent，也驱动面向中文内容平台的产出

**ci_gate**: 几乎无 CI 门禁：中文仓库普遍无 .github/workflows 中的 skill 校验环节（laolaoshiren 有 .github 但未见 eval gate）；vinvcn 有 .github（同步上游的自动化）但属翻译流程非质量门禁；'CI 管结构安全'在中文生态尚未起步，是本仓库可零成本领先的维度（一个 markdownlint + frontmatter schema check 即可）

**不确定字段**（deep 阶段如实标注，未编造）:
- spec_conformance

---

## 19. vercel-labs/skills 兼容矩阵（skills CLI 的 agent 能力分层表，docs/agents.md）

### 基本信息

**name**: vercel-labs/skills 兼容矩阵（skills CLI 的 agent 能力分层表，docs/agents.md）

**owner**: Vercel Labs（与 skills CLI、skills.sh 同一维护方；矩阵数据由社区 PR 按各端官方文档持续补充，agent-request.yml issue 模板受理新增端申请）

**activity**: 2026-10-29 查证：承载矩阵的 vercel-labs/skills 仓库 37,101 stars、3,192 forks、1,206 open issues，当天有 push（npx-skills 条目已核）；docs/agents.md 安装表与兼容表随版本持续增长，2026-10 月内仍在新增收录端（如 Qoder CN、Pochi、AdaL 等），矩阵是 skills 生态中被引用最多的兼容性权威来源，各端官方文档反向链接它

### 格式规范

**dir_structure**: 矩阵的维护架构而非 skill 结构：单一真源在 src/agents.ts（每个 agent 一个 AgentConfig：displayName、--agent slug、skillsDir 项目级、globalSkillsDir 全局级、探测函数，支持 CLAUDE_CONFIG_DIR、CODEX_HOME 等环境变量改址）；scripts/sync-agents.ts 从真源重新生成 docs/agents.md 的安装表（用 <!-- supported-agents:start/end --> 注释锚点做增量替换）；scripts/validate-agents.ts 校验 displayName 重复与 skillsDir 冲突；兼容能力表（四层）为手工维护、只列 18 个代表端

**frontmatter_fields**: 四层能力各自对应的 frontmatter 依赖（矩阵隐含的分层依据）：1) Basic skills 层——只需规范字段 name + description（agentskills.io 最小集），SKILL.md 正文 + 相对路径引用 scripts/references，全部端可用；2) allowed-tools 层——顶层规范字段 allowed-tools 限制 skill 可用工具清单，属规范内字段但端实现度 16/18；3) context: fork 层——Claude Code 扩展字段 context: fork（skill 在独立上下文运行），超出 agentskills.io 六字段规范，仅 Claude Code 1/18；4) Hooks 层——frontmatter 内嵌 hooks 生命周期钩子，Claude Code 扩展，3/18（Claude Code、Cline、Kiro CLI）。when_to_use/model/effort 等其他 Claude Code 扩展字段不在矩阵四层之内，非 Claude Code 端一律忽略

**description_style**: 矩阵的直接推论：basic 层是唯一全端公共能力，而 basic 层的触发面只有 description，所以跨端 skill 的 description 必须自含触发关键词、不依赖任何特定端的触发机制；各端自动触发、斜杠命令、consent 确认等差异都建立在 description 命中之后，写好 description 等于拿到了 18/18 端的入场券

**spec_conformance**: 矩阵与 agentskills.io 规范的对齐关系：只用六规范字段（name、description、license、allowed-tools、metadata 等）中的前两类（name+description）即可落 basic 层、分发到全部端；allowed-tools 虽是规范字段，但 Kiro CLI、Zencoder 两端不执行（忽略不报错），属'规范内、实现外'；context: fork 与 hooks 不在规范内，是 Claude Code 私有扩展，其他端静默忽略——分层设计的本质是把'规范交集'与'厂商增量'在字段层面切开

### 兼容性

**agent_support_matrix**: docs/agents.md 兼容表逐格核读（18 列 × 4 行，2026-10-29 版本）：1) Basic skills——18/18 全 Yes（OpenCode、OpenHands、Claude Code、Cline、CodeBuddy、Codex、Command Code、Kiro CLI、Cursor、Antigravity、Roo Code、GitHub Copilot、Amp、OpenClaw、Neovate、Pi、Qoder、Zencoder），结论：只要用 name+description 写 SKILL.md 就能跑在全部代表端；2) allowed-tools——16/18 Yes，仅 Kiro CLI 与 Zencoder 为 No（忽略清单限制），Claude Code、Codex、Cursor、Copilot 等主力端均支持，属'大多数端可用、需容错'的中间层；3) context: fork——仅 Claude Code 1/18 Yes，其余全部 No，是 Claude Code 独占能力；4) Hooks——3/18 Yes（Claude Code、Cline、Kiro CLI），比 fork 略普及但仍属少数派。分层统计：全支持层 1 个（basic）、大多数层 1 个（allowed-tools，16/18）、少数派层 2 个（fork 1/18、hooks 3/18）。设计依据：矩阵证明跨端 skill 的安全线是 basic 层，allowed-tools 可谨慎使用（对 Kiro CLI/Zencoder 降级为无限制，反而更宽松），fork 与 hooks 必须视为 Claude Code 专属增强、只做增量不做依赖

**install_path_mapping**: 安装表（84 端全表）的路径规律：1) .agents/skills/ 已成项目级事实标准——Cline、Codex、Cursor、Droid、Gemini CLI、GitHub Copilot、Kilo Code、OpenCode、Warp、Zed、Antigravity、Firebender 等 20+ 端共用；2) 自有目录的端：Claude Code .claude/skills/ 与 ~/.claude/skills/、Windsurf .windsurf/skills/ 与 ~/.codeium/windsurf/skills/、Qwen Code .qwen/skills/、Kiro CLI .kiro/skills/、Roo Code .roo/skills/、Goose .goose/skills/、Trae .trae/skills/、Codex 全局 ~/.codex/skills/（与项目级 .agents/skills/ 不同名）；3) Amp/Replit/Universal 走 .agents/skills/ + ~/.config/agents/skills/（XDG）；4) 仅项目级的端：Eve（agent/skills/）、PromptScript；5) 特殊：OpenClaw 项目级直接是 skills/，AstrBot 走 data/skills/；CLI 自动探测本机已装端让用户勾选，同一份 skill 以 symlink 复用到多端目录

**feature_degradation**: 按层的降级语义：basic 层无降级（18/18）；allowed-tools 在 Kiro CLI、Zencoder 被忽略——skill 照常运行但工具不受限，属'放宽'而非'失效'，但依赖清单收紧做安全控制的 skill 在这两端失去约束；context: fork 在 17 端不执行——skill 直接在主上下文运行，长任务会污染主对话上下文且无隔离；hooks 在 15 端不执行——事件驱动的自动化静默失效，skill 文档若依赖 hook 行为需在正文写明人工替代步骤；所有 Claude Code 扩展字段（when_to_use/model/effort 等）在非 Claude Code 端静默忽略、不报错

**trigger_mechanism**: 矩阵四层不直接覆盖触发机制，但隐含结论：basic 层各端触发方式各异（Claude Code 自动触发 + 斜杠命令、Gemini CLI 需 consent 确认、Cursor 走 Custom Mode 交互确认），共同点是以 description 匹配为前提；context: fork 与 hooks 这两层增强改变的是运行方式而非触发方式；跨端通用的触发写法只有一种——把触发短语写进 description 并保持正文自含

### 分发与安装

**install_methods**: 矩阵本身不提供安装，但它是 skills CLI 安装行为的权威依据：npx skills add 按 --agent slug 查表定位 skillsDir/globalSkillsDir；矩阵文档头部给出手动安装指引（cp 到对应目录）；各端相关链接区（30+ 条）指向每端官方 skills 文档作为一手验证源

**update_mechanism**: 矩阵随仓库 main 持续更新，无独立版本号；安装表由 scripts/sync-agents.ts 从 src/agents.ts 重新生成，消费方通过 docs/agents.md 或 README 的 agent-list 锚点获取最新状态；用户侧 skill 更新走 npx skills update + skills-lock.json（见 npx-skills 条目），与矩阵无关

### 内容组织

**taxonomy**: 矩阵无分类体系：安装表按 agent 名字母序平铺（一行可列多个共用路径的端）；兼容表列序为 18 个代表端（大致按生态重要性），行序固定为 basic → allowed-tools → context: fork → hooks 自上而下递减；无 basic/中间/高级的正式分层命名，'四层能力'是社区对该表行的概括

**docs_vs_skills**: 矩阵为'什么内容适合做成跨端 skill'提供了硬性判据（详细）：1) 只依赖自然语言指令 + 相对路径文件引用的内容（规范、审查清单、领域知识）落在 basic 层，可全端分发——这是 docs 转 skill 的安全区；2) 需要限定工具集的内容（如只允许读文件的分析型 skill）可用 allowed-tools，但要接受 Kiro CLI/Zencoder 忽略限制、其余 16 端生效；3) 需要独立上下文跑长任务（fork）或事件驱动自动化（hooks）的内容，本质是 Claude Code 专属工作流，应拆成'跨端骨架（basic）+ Claude Code 增强件（fork/hooks）'两份或干脆保持文档/脚本形态；4) 矩阵没有覆盖的能力（如 Claude Code 的 plugins、subagents、${CLAUDE_SKILL_DIR} 变量）比四层更封闭，跨端分发时视为不存在。对 AICodingTips 的落地含义：知识库内容主体（规范、prompt 模板）天然在 basic 层，可放心全端分发；hooks 类自动化创意先做 Claude Code 单端验证再评估推广

**readme_index**: 仓库 README 用 'Supports OpenCode, Claude Code, Codex, Cursor, and 75 more' 一句话 + agent-list:start/end 锚点自动维护计数，链接到 docs/agents.md 全表；docs/agents.md 自身结构：安装表 → Kiro CLI 自定义 agent 配置注记 → 兼容表（四层）→ 30+ 条各端官方文档相关链接

### 质量与维护

**validation**: 矩阵维护链自带校验：scripts/validate-agents.ts 检查 displayName 大小写不敏感重复、skillsDir/globalSkillsDir 路径冲突（多端指向同一目录需显式声明）；tests/ 下有每端专项安装测试（eve-agent.test.ts、fx-agent.test.ts、grok-agent.test.ts、kimchi-agent.test.ts、minimax-code-agent.test.ts、global-agent-skip.test.ts 等）验证探测逻辑与路径正确性；兼容表四层数值目前靠人工对照各端文档维护，无自动核对 [不确定：兼容表是否有辅助核对脚本]

**evals**: 矩阵无模型评测维度；质量保障走结构化测试路线（每端 path/detect 单测 + 快照）；生态层面的'评测'是各端官方文档反向确认——docs/agents.md 相关链接区收录 30+ 端官方 skills 文档，社区 PR 增改矩阵行时需附官方文档出处，issue 模板 agent-request.yml 强制要求提供该端的文档链接与路径证据

**health_check**: 矩阵无专用体检工具；间接手段：npx skills check 检测已装 skill 更新（退出码 1 可做 CI gate）；安装后可用 npx skills use <source>@<skill> --agent <x> 在目标端实测一次触发，验证该端 basic 层行为；Claude Code 端 /skill-doctor 观察常驻 context 成本

**versioning**: 矩阵无版本号与变更日志，以 main 分支为最新事实；历史可通过 git log docs/agents.md 追溯每次端增删与能力变更；skills CLI 版本（npm skills 包）与矩阵内容松耦合——CLI 旧版本读取的内置 agent 表可能与最新 docs 表有差异 [不确定：CLI 内置表与 docs 表的同步机制]

### 迁移方案

**migration_path**: 对 AICodingTips 的分层设计依据（详细）：1) 能力选层——知识库全部 skill 默认只写 name+description（basic 层，全端可达）；确有安全需要的脚本型 skill 加 allowed-tools（16/18 端生效，Kiro CLI/Zencoder 自动放宽，无需分支处理）；不使用 context: fork 与 hooks 做跨端功能，若做则单独放 claude-only/ 子目录并在 README 标注；2) 路径预期——发布后用户经 npx skills add 安装，Claude Code 用户落 .claude/skills/，Codex/Cursor 等落 .agents/skills/，无需为各端分别打包；3) description 投入优先——basic 层唯一触发面是 description，把中文高频请求词写足即覆盖全部端的自动触发；4) 验证策略——发布前用矩阵抽 3 个代表端实测（Claude Code + Codex + Cursor 覆盖两大路径家族），即可近似覆盖 18/18 basic 行为

**commands_to_skills**: 矩阵四层未单列 commands（斜杠命令）能力——这本身是个信号：slash command 形态在各端实现分裂（Claude Code 已把 commands 并入 skills、Codex 经导入把 Claude commands 转为 skills，见 codex-migration 条目），矩阵只把它折算进 basic 层的'正文自含指令'来保证兼容；跨端 skill 想要命令体验的等价做法是 vercel-labs/agent-skills 的 metadata.argument-hint 范式（藏在 metadata 命名空间，非 Claude Code 端忽略不报错）

### 自动化

**toolchain**: 矩阵背后的工具链：src/agents.ts 单一真源（约 900 行，含每端目录解析与安装探测）+ scripts/sync-agents.ts 文档生成 + scripts/validate-agents.ts 结构校验 + src/detect-agent.ts 运行时探测（CLI 安装时调用）+ .github/workflows/agents.yml CI；新增一个端的标准流程：改 agents.ts 加 AgentConfig → 跑 sync 与 validate → 开 PR 附官方文档链接

**ci_gate**: .github/workflows/agents.yml：PR 与 push 触碰 src/agents.ts 即触发 validate-agents 作业（checkout → pnpm → Node LTS → 校验脚本），displayName 重复或路径冲突直接失败阻断合入；配合 validate-agents.ts 的非零退出码语义构成矩阵准确性的第一道门禁；测试套件中每端专项 test 再兜底安装路径回归

**不确定字段**（deep 阶段如实标注，未编造）:
- scale

---

## 20. openai/codex external-agent-migration（Codex 内置外部 agent 配置导入，用户入口 /import）

### 基本信息

**name**: openai/codex external-agent-migration（Codex 内置外部 agent 配置导入，用户入口 /import）

**owner**: OpenAI Codex 团队（仓库 openai/codex，Apache-2.0；实现为 Rust crate codex-rs/external-agent-migration，经 codex-rs/app-server 协议层与 codex-rs/tui 界面层暴露）

**activity**: 2026-10-29 查证：openai/codex 仓库 131,544 stars、20,780 forks、25,504 open issues，2025-04-13 创建，当日仍有 push，极活跃；external-agent-migration crate 于 2026-04-29 首次提交（PR #19949 'Support detect and import MCP, Subagents, hooks, commands from external'），至 2026-10-28 累计 61 次以上提交持续迭代（后续陆续加入 skills、plugins/marketplace、sessions、memory、Cursor 源），几乎每周有改动，属 Codex 重点功能线

**scale**: crate 本体 35+ 个 Rust 源文件（detect/、sessions/、service_tests/ 子目录），含完整单测、insta 快照测试与 app-server v2 集成测试；迁移项类型 9 种、导入源 2 家（Claude Code、Cursor）；消费者覆盖 TUI、app-server（IDE 扩展）与 Python SDK 生成的通知注册表

### 格式规范

**dir_structure**: 迁移的目录映射（source_cla.rs 逐项核读）：源侧扫描 ~/.claude/（settings.json、.claude.json、plugins/known_marketplaces.json、projects/*/memory/*.md）、项目 .claude/（settings.local.json、skills/、agents/、commands/、hooks/、CLAUDE.md、.mcp.json）；目标侧写入 ~/.codex/（config.toml 合并 [mcp_servers] 等配置、AGENTS.md、skills/、hooks/hooks.json + hooks/ 脚本目录、agents/）与 Codex 会话库（rollout 状态库）；Cursor 源（source_cur.rs）对称扫描 .cursor/ 与 ~/.cursor

**spec_conformance**: Codex 是 agentskills.io 规范的跟随端：skills 按 basic 层原样拷贝（vercel 兼容矩阵 Codex 列：basic Yes、allowed-tools Yes、context: fork No、hooks No——故源端若用了 fork/hooks 增强，导入 Codex 后按矩阵语义降级：hooks 例外，见下，Claude hooks 会被转换成 Codex 自有 hooks 机制而非丢弃）；subagents/commands/plugins 属两端各自的私有体系，靠迁移引擎做语义翻译而非规范兼容

### 兼容性

**install_path_mapping**: 本项目即路径映射本身（详见 dir_structure）；要点：Claude Code 的 .claude/skills/ → Codex 的 skills 目录、.claude/agents/ → Codex agents、.claude/commands/ → Codex skills（命令转技能）、.claude/hooks/ + settings.json hooks 段 → ~/.codex/hooks/hooks.json + 脚本拷贝、.mcp.json + ~/.claude.json 的 mcpServers → config.toml [mcp_servers]（读 enabledMcpjsonServers/disabledMcpjsonServers 过滤）、~/.claude/projects/<key>/memory/*.md → Codex memory、CLAUDE.md → AGENTS.md；项目级与全局级（~）两侧分别处理，is_redirected_destination 判断目标是否重定向避免误写

**feature_degradation**: 跨厂商能力翻译与丢失点：1) hooks——Claude 事件名经 hook_migration_event_names_cla 重映射为 Codex 事件，hook 脚本拷贝到 ~/.codex/hooks/ 并重写命令内路径（rewrite_hook_command_for_source，Windows 命令样式跳过重写）；2) subagents——Gemini 类端无子代理则无法承接，Codex 有对应体系故可映射（含 permission_mode/effort）；3) MCP——按 server 合并进 config.toml，保留 enabled/disabled 名单语义；4) 文档——CLAUDE.md 更名 AGENTS.md 且全文术语重写（保护 URL/email）；5) plugins——从 known_marketplaces.json 与 settings 识别已启用插件，按 MarketplacePluginInstallPolicy 从 anthropics/claude-plugins-official、anthropics/claude-code 等市场源重装（Codex 插件系统直接兼容 Claude 插件市场格式）；6) sessions——会话历史导入带 ExternalAgentSessionImportLimits 限额与摘要（summarize_session），非无损；7) model/config——config_values.rs 以 merge_missing_toml_values 合并，只补缺不覆盖用户已有配置

**trigger_mechanism**: 用户入口为 Codex TUI 斜杠命令 /import（tui/src/external_agent_config_migration/ 含 flow 测试与 insta 快照）：流程为 externalAgentConfig/detect 探测并列出各类型可导入项（Settings/Memory/Skills/MCP servers/Chat sessions/Plugins 各带数量与名字预览）→ 用户确认后 externalAgentConfig/import 异步后台导入（提示 'Import started. You can keep working while it finishes. Imported setup will apply to new chats.'）→ 完成后通知并输出按类型统计的 imported/failed 报告；无兼容项时提示 'No compatible setup was found to import.'；同一导入进行中重复执行会被拒绝；IDE 扩展经 app-server 协议走同一 detect/import 流程

### 分发与安装

**update_mechanism**: 重复 /import 幂等增量：各导入器先做 missing 检测（count_missing_subagents、missing_source_command_names 等只取目标不存在的项）、MCP 与配置用 merge_missing_* 只补缺不覆盖已有、hooks 仅在目标 hooks.json 缺失或为空时写入（is_missing_or_empty_text_file）——即导入一次后源端更新不会自动同步，需再跑 /import 且只拾取新增项；无自动 watch 或计划同步机制

### 内容组织

**taxonomy**: 迁移项九分类（协议 ExternalAgentConfigMigrationItemType）：Settings（配置值）、Memory（项目记忆）、Skills（技能）、MCP servers、Hooks（钩子）、Subagents（子代理）、Commands（斜杠命令）、Plugins（市场插件）、Sessions（会话历史）；外加 connectors 候选（DetectedConnectorSource：RemoteMcpServersConfig 远程 MCP 配置 / SessionToolUse 会话内实际用过的连接器）用于把会话里的工具使用也转成 MCP 配置建议

**docs_vs_skills**: 该工具是'文档型资产跨厂商搬运'的厂商级实践，边界清晰：1) 纯文指令资产（skills、commands、memory、CLAUDE.md）整体搬迁且做术语本土化——证明这类内容跨厂商通用性最高；2) 结构化配置（MCP、hooks、subagents、plugins）需要语义翻译层，翻译不了的能力（如对端没有的子代理）即丢失——证明配置型资产是厂商锁定最强的部分；3) 会话历史只做限额导入+摘要——历史是各端私有格式，通用性最低；对知识库的启示：内容越接近纯文指令，可搬运性越好，越应按 basic 层规范写

### 质量与维护

**validation**: 测试密度是该 crate 的显著特征：lib_tests/service_tests/scope_tests/rewrite_tests/hooks_cur_tests/memory_import_tests/source_cur_tests 单测 + sessions/records_common_tests 跨实现共测 + tui flow_tests 配 insta 快照（消息文案逐字快照）+ app-server/tests/suite/v2/external_agent_config.rs 端到端协议测试；hooks_common 对 Windows 命令、空目标文件等边界有显式分支

**evals**: 无模型评测；迁移质量保障全部走结构化测试 + 运行时反馈闭环：reporting.rs 的 emit_migration_metric 上报迁移遥测、record_import_error 记录失败项，配合 UI 的按类型 imported/failed 统计形成产品级质量回路；对生态的间接'评测'是 Codex 对 Claude 插件市场（anthropics/claude-plugins-official）格式的直接兼容——能重装即验证

**health_check**: 导入自带体检语义：detect 阶段列出全部可导入项（含每类数量与名称），import 完成报告按类型统计成功/失败，失败项可重跑 /import 复查（'N additional items remains. After it finishes, run /import again to review it.'）；导入进行中有 in_progress 状态防并发；无独立 doctor 类命令

**versioning**: crate 随 openai/codex 主仓库统一版本演进，无独立版本号；功能节奏可从提交史读出：2026-04-29 首版（MCP/Subagents/hooks/commands）→ 后续增 skills、memory、sessions、plugins/marketplace、Cursor 源、Windows 兼容（2026-08-26 hook 路径重写修复）、2026-10-28 仍在改；用户升级 Codex CLI 即获得最新导入能力

### 迁移方案

**migration_path**: 对 AICodingTips 的可借鉴路径（详细）：1) 分发策略——知识库 skill 守 basic 层规范后，Claude Code 用户装到 .claude/skills，之后若转投 Codex，官方 /import 会自动把这套 skill 连同 MCP、命令、记忆整体搬走，迁移成本为零——这是把内容写成通用 skill 的最大红利；2) 命名本土化先例——rewrite.rs 的术语重写（改文档名+产品词、保护 URL）值得借鉴：中文知识库跨端时把 'Claude Code' 专属表述参数化或中性化，可减少搬运后的术语错位；3) 幂等增量设计——若自建同步脚本，参照 missing 检测 + merge_missing 语义，只补缺不覆盖用户改动；4) 单向趋势判断——资产流向是'各家都从 Claude 生态导入、无人导出'，选择以 Claude Code 格式为母版（frontmatter 六字段内）分发是当前生态的最大公约数；5) 不建议——不要为 Codex 单独维护一份 fork 版本，/import 与 skills CLI 双通道已覆盖

**commands_to_skills**: 厂商级'commands 并入 skills'实证：Codex 导入器把 Claude Code .claude/commands/ 的命令文件经 import_commands_with_profile 转写进 Codex skills 目录（COMMAND_MIGRATION_PROFILES 预置两个转换 profile，处理命令格式差异），命令名进入迁移报告单列统计——与 Claude Code 自身'commands 融入 skills、同名等价'的方向完全一致，两大厂商已把'斜杠命令即 skill'做成事实标准

### 自动化

**toolchain**: 工具链全景：codex-rs/external-agent-migration（核心引擎，可被多前端复用）+ codex-rs/app-server-protocol（TypeScript schema 导出 ExternalAgentConfigDetectParams/ImportParams 等，供 IDE 扩展与 Python SDK 调用）+ codex-rs/tui /import（终端入口）+ codex_core_plugins marketplace 组件（重装 Claude 市场插件）+ codex_analytics（迁移遥测）；外延对照：Anthropic 侧的 skill-creator/claude plugin 工具链与 Vercel skills CLI 属于生成与分发环节，Codex 此件补上'厂商间搬运'环节

**ci_gate**: 随 codex 主仓库 Rust CI：cargo test（单测+快照+集成）覆盖迁移逻辑，codex-rs/Cargo.toml 与 BUILD.bazel 将 crate 纳入统一构建；.github/scripts/windows_bazel_test_durations.tsv 表明 Windows 侧亦有 bazel 测试矩阵；无独立发布门禁，随 Codex CLI 发版

**不确定字段**（deep 阶段如实标注，未编造）:
- agent_support_matrix
- description_style
- frontmatter_fields
- install_methods
- readme_index

---

## 21. skill-creator 评测体系 + claude plugin eval：Anthropic 官方两条互补的 skill 质量评测路径——前者是 anthropics/skills 内 skill-creator 的交互式人机回环评测（evals.json 闭环、双版本盲测、description 触发率调优），后者是 Claude Code CLI 内置的声明式评测套件命令（case 目录 + graders 评分 + 非零退出码 CI 门禁）

### 基本信息

**name**: skill-creator 评测体系 + claude plugin eval：Anthropic 官方两条互补的 skill 质量评测路径——前者是 anthropics/skills 内 skill-creator 的交互式人机回环评测（evals.json 闭环、双版本盲测、description 触发率调优），后者是 Claude Code CLI 内置的声明式评测套件命令（case 目录 + graders 评分 + 非零退出码 CI 门禁）

**owner**: 均为 Anthropic 官方：skill-creator 随 anthropics/skills 仓库维护（同时以 Claude Code 插件形式分发，含 .claude-plugin/plugin.json）；claude plugin eval 是 Claude Code CLI 内置子命令（claude plugin eval / claude plugin eval init）

**activity**: anthropics/skills 仓库 184,690 stars、最近 push 2026-10-28（2026-10-29 gh api 数据），高活跃；CLI 侧 claude plugin eval 自 2.1.269 引入后持续快速迭代：2.1.283 要求 git≥2.31、2.1.289/2.1.293 修本地 marketplace 陈旧副本与 Docker Desktop 误拒、2.1.299 新增 --disallow-tools 与 disallowed_tools case 字段并修复 API 拒绝的 run 被误判通过（现记 0 分且套件 exit 1）；本机 CLI 2.1.310

**scale**: skill-creator 为单个 skill 但体积可观：SKILL.md 485 行 + agents/ 3 个子代理定义（grader/comparator/analyzer）+ scripts/ 7 个 Python 脚本（run_eval.py、run_loop.py、improve_description.py、aggregate_benchmark.py、generate_report.py、package_skill.py、quick_validate.py）+ eval-viewer/（generate_review.py + viewer.html）+ references/schemas.md + assets/eval_review.html；plugin eval 为 CLI 命令，eval + init 两个子命令、约 25 个旗标

### 格式规范

**dir_structure**: skill-creator 本体：skills/skill-creator/{SKILL.md, agents/(grader|comparator|analyzer).md, scripts/×7, eval-viewer/, references/schemas.md, assets/eval_review.html}；被测 skill 侧约定：evals/evals.json（用例库）+ 兄弟工作区 <skill-name>-workspace/iteration-N/<eval 名>/{with_skill,without_skill|old_skill}/outputs/、eval_metadata.json、grading.json、timing.json，迭代根出 benchmark.json/benchmark.md、feedback.json；plugin eval 侧：evals/<case>/{prompt.md（frontmatter 存 case 字段，正文即 prompt）, case.yaml（可选，context.*/execution.*/graders 字段）, graders/<name>.md（frontmatter type + 正文 rubric 或 pattern）, mocks/}，每次运行写 evals/results/<timestamp>/aggregate-result.json 与自包含 HTML 报告（results/ 应进 .gitignore）

**frontmatter_fields**: plugin eval 的 case 定义字段：prompt.md frontmatter 支持 description、tags、plugins、runs、expected_outcome；case.yaml 需 schema_version: "1.1" + name，顶层同 prompt.md 字段，execution: 下 model、max_turns、timeout_seconds、allowed_tools、append_system_prompt、env，context: 下 scaffold_script（前置 bash 造 fixture，120 秒上限，非零退出即失败）、history_file（.jsonl 续跑）、add_dirs（只读附加目录），graders: 列表（name + 与 graders/*.md frontmatter 相同的键，llm 的 rubric 放 criteria）；两者并存时 prompt.md frontmatter 覆盖 case.yaml 同名字段；grader frontmatter 核心是 type（llm/baseline/exact/tool_used 等）+ 各 type 选项，2.1.299 起新增 disallowed_tools；skill-creator 的 evals.json 不用 frontmatter，纯 JSON：skill_name + evals[]{id, prompt, expected_output, files, expectations}——注意 SKILL.md 内嵌示例与 references/schemas.md 的字段命名有出入（示例用 expected_output/files，schema 文件还列 expectations 断言数组）

**description_style**: description 即被调优对象：skill-creator 要求 description 同时写'做什么 + 何时用'并故意写'pushy'（如 'Make sure to use this skill whenever the user mentions…'）以对抗 Claude 欠触发倾向；触发率调优流程（run_loop.py）：先造 20 条真实查询集（8-10 条 should-trigger 覆盖不同措辞/未点名技能的场景 + 8-10 条 should-not-trigger 的 near-miss 负例，要求具体细节、口语、错别字、背景故事），经 assets/eval_review.html 模板人工审核后后台运行，自动 60/40 划分 train/held-out test，每条查询跑 3 次取可靠触发率，LLM 依据失败案例提案新 description，每轮在 train+test 双集合复评，最多 5 轮，按 held-out test 分（而非 train 分）选 best_description 防过拟合，结束出 HTML 报告与 JSON（含 best_description）；设计要点：查询必须复杂到 Claude 真会想去查 skill——'read file X' 这类一步查询永远不会触发，是坏测试例

**spec_conformance**: 两套评测均为 Claude Code 优先：claude plugin eval 完全 CC 专属（读 .claude-plugin/plugin.json 的 experimental.evals 指定 eval 目录、解析 plugin@marketplace 目标）；skill-creator 的 evals.json 闭环依赖 claude -p 子进程与 subagent，SKILL.md 明说 claude.ai 端跳过 description 优化、盲测与定量基准（无 subagent 时 baseline 对照无意义）；可跨端复用的只有素材层——用例 prompt、expectations 断言、触发查询集本身是普通文件，任何端的手工评测可借用

### 兼容性

**agent_support_matrix**: skill-creator 按 runtime 分三档适配：Claude Code 完整能力（并行 subagent 对照、eval viewer 服务器、run_loop 触发优化）；Cowork 有 subagent 可跑全流程但无浏览器，generate_review.py 改用 --static 出离线 HTML、feedback.json 经下载回流；claude.ai 无 subagent，退化为串行自测 + 会话内定性反馈，跳过 baseline/盲测/基准聚合，package_skill.py 仅需 Python 到处可用；plugin eval 仅 Claude Code 一端，不适用其他 agent

**install_path_mapping**: skill-creator：克隆 anthropics/skills 或经插件市场安装（.claude-plugin/marketplace.json）；评测工作区约定在被测 skill 目录的兄弟位置（<skill-name>-workspace/）；plugin eval 目标可以是本地路径、已装 plugin 名或 plugin@marketplace id（skills-dir 插件也能解析），结果默认写 ./evals/results/<timestamp>/，--eval-dir 可改目录名，已安装插件目标写到 ./<dir>/results/

**feature_degradation**: headless/CI 环境的安全降级设计：--scaffold（执行 case 作者的 bash）默认关，--allow-real-servers 默认关（无 mock 的真实 MCP server 不启动），首次在未信任插件目录运行会弹信任确认（--trust-plugin 跳过，供 CI）；沙箱限制恶意插件可达范围但官方明示'不是保证'，套件通过不等于安全审查；--concurrency 1-8 个并发共用同一凭证 rate limit；description 优化循环依赖 claude CLI（claude -p），非 CC 环境整体不可用

**trigger_mechanism**: 触发机制本身是被测对象：skill 靠 name+description 进 available_skills 列表由模型决策，trigger eval 用 {query, should_trigger} 布尔标签量化'该触发而未触发/不该触发而触发'两类错误；plugin eval 侧对应物是 tool_used: Skill grader——在 --ablation with-without 模式下作为'插件开火指示器'（with-only 标记），不计入分数，专用于回答'这个 skill 到底被用了吗'

### 分发与安装

**install_methods**: skill-creator：git clone anthropics/skills / Claude Code 插件市场（官方 plugin 化分发）；plugin eval：随 Claude Code CLI 自带（≥2.1.269），无需安装

**update_mechanism**: skill-creator 随 anthropics/skills 仓库或插件市场更新；plugin eval 随 CLI 版本演进（2.1.269 引入 → 2.1.310 仍在加功能修 bug），命令行为以 claude plugin eval --help 为准

### 内容组织

**taxonomy**: 双轨分工而非竞争：a) skill-creator = 开发期'把 skill 改好'的交互式人机回环（evals.json 用例 → with/baseline 并行 → 断言评分 → benchmark 聚合 → HTML viewer 人评 → 迭代，外加盲测与触发率优化两个高级模块）；b) claude plugin eval = 发布后'守住质量'的声明式回归套件（case + grader 文件化、可复现、自动 no-plugin 消融对照、非零退出码直接做 CI 门禁）；前者产物（prompt、期望、rubric 思路）可平移为后者 case

**docs_vs_skills**: 本组工具是'方法论 skill 化'的示范：评分规则、盲测协议、触发调优流程全部写成 SKILL.md 指令与 agents/*.md 子代理定义而非文档页，模型直接执行；评测资产（evals/、graders/）与 skills/ 平级随插件分发，评测被视为插件本体的组成部分而非外部文档

**readme_index**: anthropics/skills 仓库 README 列 skill 清单；skill-creator 的 SKILL.md 首部即流程叙述（创建→测试→评估→改进→扩展测试集→description 优化）并显式索引 agents/ 三个子代理与 references/schemas.md；CLI 侧 claude plugin eval --help 为完整参考（约 25 旗标），官方文档站 plugin-evals 页 + plugins/cli-reference 选项表

### 质量与维护

**validation**: 静态校验：quick_validate.py 快速检查 SKILL.md、package_skill.py 打包 .skill（claude.ai 可直接装）、claude plugin validate 校验插件；动态验证即评测本身：assertions/expectations 由 grader 打分，能脚本化的断言官方建议写成脚本跑（快且可复用）而非人眼

**evals**: evals.json 闭环全流程（SKILL.md 规定为连续序列、禁用其他测试 skill）：①写 2-3 条真实用户语气的测试 prompt 存 evals/evals.json（先不写断言）②同一轮并行 spawn 全部 with-skill 与 baseline 子代理（新建 skill 的 baseline=无 skill，改进现有 skill 的 baseline=改动前快照 skill-snapshot 的旧版），不许分两批跑③运行期间起草可客观验证、命名清晰的断言回填 evals.json 与 eval_metadata.json④子代理完成通知到达时立即抓 total_tokens/duration_ms 存 timing.json（通知即弃、他处不留）⑤grader 子代理按 assertions 逐条评 grading.json——字段必须是 text/passed/evidence（viewer 依赖精确字段名）⑥python -m scripts.aggregate_benchmark 聚合出 benchmark.json/md：pass_rate、耗时、token 的 mean±stddev 与 with-vs-baseline delta⑦analyzer 子代理做分析遍（找不分 discriminative 的断言、高方差 flaky 用例、时间/token 权衡）⑧generate_review.py 起 HTML viewer（Outputs 页逐例人评+前后迭代对照，Benchmark 页量化汇总），人审后 Submit All Reviews 落 feedback.json（空反馈=满意）⑨改进 skill 后进 iteration-N+1 重跑，直到用户满意/反馈全空/无实质进展。双版本盲测（agents/comparator.md，可选、需 subagent）：两版输出标 A/B 交给不知来源的独立裁判，裁判自生成 Content（正确性/完整性/准确性）与 Structure 双 rubric 按 1/3/5 打分判优劣，再由 analyzer 分析获胜原因——回答'新版真的更好吗'。触发率调优：见 description_style 字段（20 查询集→人审→run_loop.py 5 轮→best_description 按测试集分选定）。claude plugin eval：套件布局见 dir_structure，grader 类型含 llm（rubric 写具体 PASS/FAIL 条件，--judge-model 默认 haiku）、exact、baseline、tool_used；每 case 默认 3 runs 取稳定分；--ablation with-without 自动加 no-plugin 基线臂报 score delta；--mocks record 默认为 MCP server 录制/回放 stand-in；--max-cost-usd 硬预算；claude plugin eval init 以访谈方式生成新套件（--bare 给单 case 空模板）

**health_check**: 本组工具不含常驻成本体检——该职能归 /skill-doctor（见 doctor-tools 条目）；plugin eval 的 case score 与 threshold 承担发布后回归健康监控，与 skill-doctor 的 context 成本视角互补

**versioning**: skill-creator Improve 模式用 history.json 记版本树：iterations[]{version: v0/v1/…, parent, expectation_pass_rate, grading_result: baseline|won|lost|tie, is_current_best}，以 pass_rate 晋级制追踪改进 lineage；插件整体用 .claude-plugin/plugin.json 的 version；被测 skill 改进前先 cp -r 快照为 baseline

### 迁移方案

**migration_path**: 对本仓库（ai-skill-repo）的落地优先级：①先给高频核心 skill 建 evals/evals.json——起步只写 prompt + expected_output，跑两轮再补可验证断言（官方路径就是'先 prompt 后断言'）②description 定稿前跑一轮 run_loop 触发优化，中文查询必须进查询集（中文措辞的 near-miss 负例尤其宝贵，官方示例强调口语/错别字/背景细节）③仓库插件化（.claude-plugin/）后把关键用例平移为 plugin eval 的 case + graders 做 CI 门禁④优化循环用当前主力 model id（官方要求与用户实际会话模型一致，触发行为才真实）⑤改进现有 skill 时先快照旧版做 baseline，形成 v0→v1 history 晋级记录

**commands_to_skills**: 两处体现'命令能力并入 skills'：claude plugin eval init 把套件脚手架做成访谈式子命令；skill-creator 把整套评测/盲测/调优流程写成 skill 指令 + agents/ 子代理，用户以自然语言驱动而非记忆命令——评测能力以 SKILL.md 为入口、命令仅剩脚本调用

### 自动化

**toolchain**: 生成与脚手架：skill-creator（创建+评测+优化+打包一体）、claude plugin eval init（评测套件脚手架）；评测执行：run_eval.py（单点触发测试）、run_loop.py + improve_description.py（触发率优化循环）、aggregate_benchmark.py（聚合）、generate_report.py、eval-viewer/generate_review.py（人评界面）；分发：package_skill.py（.skill 包）；校验：quick_validate.py

**ci_gate**: 官方定位即 CI 门禁：退出码语义——0=套件全过（每 case ≥ --threshold，默认 1.0）；1=有 case 低于阈值、case 文件加载失败、找不到 case、run 未启动、run 以 API 错误结束（记 0 分不评分）、插件目录未信任且未传 --trust-plugin、参数非法、--json 结果写不出；2=部分运行（--max-cost-usd 触顶或凭证被拒，results.json 仍带 partial:true 与原因写出）；130=中断；143=CI 超时终止。with-minus-without delta 只报告、绝不改变退出码，HTML 报告写/发失败也不影响。官方 CI 配方（docs plugin-evals 页）：claude plugin eval . --trust-plugin --json results.json --threshold 0.8 --model claude-sonnet-5 --judge-model claude-haiku-4-5 --no-publish --max-cost-usd 20——要点：--trust-plugin 免信任交互、--json 落盘归档、双模型钉死保证分数跨时间可比、--no-publish 报告不外发、成本上限兜底；环境要求 git≥2.31；需给 Bash 等工具授权时用 --allow-tools（支持 mcp__plugin_<plugin>_<server>__* 模式），防 Agent 套娃用 --disallow-tools Agent；本地复现低分：去掉 --json 跑可看每 run 进度与 grader 行

---

## 22. /skill-doctor + /doctor prompt-audit：Claude Code 内置的 skill 常驻 context 成本体检与指令文件审计工具组——前者报告每个已加载 skill 的 context 占用与实际使用率（供裁剪），后者审计 CLAUDE.md/skills/commands 等指令面里为旧模型写的过时提示模式（供清理）

### 基本信息

**name**: /skill-doctor + /doctor prompt-audit：Claude Code 内置的 skill 常驻 context 成本体检与指令文件审计工具组——前者报告每个已加载 skill 的 context 占用与实际使用率（供裁剪），后者审计 CLAUDE.md/skills/commands 等指令面里为旧模型写的过时提示模式（供清理）

**owner**: Anthropic，均随 Claude Code 内置（bundled skills，无需安装）；prompt-audit 方法论源自 anthropics/skills 仓库 claude-api skill 的 prompt-audit 子命令（skills/claude-api/shared/prompt-audit.md，约 49KB 完整协议），后于 2.1.283 上收为 CLI 内置 /doctor prompt-audit

**scale**: 两个命令级工具，无独立目录；知识层仅 claude-api/shared/prompt-audit.md 一个文件（49KB，8 个步骤 + 4 组反模式扫描表）；/skill-doctor 报告覆盖当前会话除 bundled 与企业 skill 外的全部已加载 skill

### 格式规范

**dir_structure**: 工具本体无目录（内置 bundled skills）；审计对象的文件面：CLAUDE.md、CLAUDE.local.md、AGENTS.md（各层级及其 imports）、.claude/rules/ 规则文件、skills（SKILL.md 及 references）、custom commands、subagent 定义、output styles（.claude/ 与 ~/.claude/ 两处）；明确排除：settings*.json、凭证、.mcp.json（可能含密钥，不读）

**frontmatter_fields**: 两工具不定义新 frontmatter 字段，但都以 skill frontmatter 的 name+description 为审计/计量对象：/skill-doctor 按 skill listing（name+description）逐个折算常驻 token；prompt-audit 会检查 frontmatter 与配置文件的脆性问题（如 name 不合规、引用失效路径）

**description_style**: /skill-doctor 的存在本身就是对 description 的成本约束：每个 skill 的 name+description 常驻每一回合 context，无论是否被用过——官方建议从 context 成本最高的未用 skill 开始关；且 skills 文档另有 'skill descriptions are cut short' 一节，listing 中过长 description 会被截断；与触发率调优构成张力：description 要写得 pushy 保触发（见 evals-ci 条目），又要控制常驻 token 预算——平衡点是把触发词写密实、把解释性长文移入 body/references 按需加载

**spec_conformance**: 两命令均为 Claude Code 专属内置，其他 agent（Codex/Cursor/Windsurf 等）无对应命令；但'常驻成本'问题各端同构（任何端的 skill metadata 都常驻），prompt-audit 的四组反模式与删除规则是纯文本方法论，任何能读文件的 agent 可直接复用该 md 执行审计（其自身声明支持聊天会话、CI job、批量迁移三种运行场景，非交互设计）

### 兼容性

**agent_support_matrix**: 仅 Claude Code 端，且端内还有环境限制：/skill-doctor 需 v2.1.252+（docs 口径）且在跳过 feature-flag fetching 的会话不可用；交互会话报告开在 /plugin 管理器 Stats tab，headless（claude -p）打印纯文本；Remote Control 连接（手机/浏览器）不可用，报 'Skill usage reports are not available on this connection'，须在会话所在机器终端跑；/doctor prompt-audit 需 v2.1.283+，可传路径参数缩范围（如 /doctor prompt-audit .claude/skills/deploy）；另有无会话诊断命令 claude doctor（终端安装体检，不属本组核心）

**install_path_mapping**: 无需安装：随 Claude Code 版本内置于 bundled skills；claude-api 版 prompt-audit 若要独立使用，经 anthropics/skills 克隆安装后以 /claude-api prompt-audit 触发，或任何 agent 直接读 skills/claude-api/shared/prompt-audit.md 按协议执行

**trigger_mechanism**: 斜杠命令触发：/skill-doctor 直接出报告；/doctor [prompt-audit [path]] 常规模式跑安装/setup 体检（诊断安装、settings、扩展、CLAUDE.md 问题并给修复建议，确认后由 Claude 应用），带 prompt-audit 参数则改跑指令审计；/checkup 为 /doctor 别名；claude-api 版为 /claude-api prompt-audit

### 分发与安装

**install_methods**: 无独立安装：随 Claude Code CLI 升级获得（/skill-doctor ≥2.1.252/2.1.261，/doctor prompt-audit ≥2.1.283）；方法论源文件随 anthropics/skills 仓库分发

**update_mechanism**: 随 CLI 版本演进（2.1.283 即包含 prompt-audit 报告排序改进与 thinking keywords 白名单修正）；prompt-audit.md 随 anthropics/skills 仓库更新

### 内容组织

**taxonomy**: 四层体检分工，各有边界：claude doctor=终端级安装诊断（不开会话）；/doctor=会话内 setup 体检（装没装对、配置冲突）；/doctor prompt-audit=指令内容审计（写得过时/矛盾没有）；/skill-doctor=skill 资产审计（常驻成本 vs 实际使用）。前两者管环境，后两者管内容——后者才是 skill 仓库维护的日常工具

**docs_vs_skills**: 官方给出的内容边界判据（costs + memory 文档）：CLAUDE.md 会话启动即全量进 context，所以只有'每回合都用得上'的少量内容值得留（目标每文件 <200 行）；特定工作流的详细步骤（PR review 流程、数据库 migration 操作等过程性内容）应迁入 skills 按需加载；只影响部分代码库的指令用 path-scoped rules（.claude/rules/，按路径加载）；imports 不省 token（被导入文件随宿主一起加载）；矛盾指令会让模型任意选一个，需定期审。prompt-audit 补充内容级判据（Step 3 删除规则）：作者才知道的 context（受众、产品、环境事实、质量标准、约束背后的原因）保留；模型已会的默认行为、无提示也会做的事、针对旧模型的 workaround 是删除候选——'Every token earns its place' 是框架，'make it short' 不是；审计目标不是变短而是去掉不再合适的具体指令。对本仓库的含义：ClaudeCode/ 学习指南大部分是给人看的文档（保持 docs 形态），其中可被 agent 执行的过程性内容（如 Android 编码规范检查流程、命令速查）适合抽成 skill；Prompt Engineering/ 的 prompt 模板天然适合 skill 化（按需加载零常驻成本）

**readme_index**: 官方文档入口：docs 站 skills 页（Find unused skills、Check your setup with /doctor 两节）、memory 页（Write effective instructions + Audit your instruction files）、costs 页（Move instructions from CLAUDE.md to skills）、commands 页全命令表、whats-new/2026-w36 周报；方法论全文在 anthropics/skills 的 claude-api/shared/prompt-audit.md

### 质量与维护

**validation**: /doctor 体检产出诊断 + 修复建议，经用户确认后由 Claude 应用修复；prompt-audit 产出双 artifact（硬性要求两个都出）：审计报告（每条 finding 带 file:line、匹配的反模式、过时原因、置信度）+ 建议 diff（只提议、未经同意绝不改文件）；两条硬规则防误删——无法归因到具体反模式且理由不落在目标模型文档化行为或仓库事实上的不算 finding（只能低置信度标记、不进 diff）；'审计找不到问题就不改'，空 diff 优于制造出来的 diff；Step 7 还要求把删除当假设验证（removal is a hypothesis, not a conclusion）

**evals**: 两工具自身无内建评测；与 evals-ci 工具组形成闭环配合：/skill-doctor 定位裁剪对象、prompt-audit 清理 description 与指令文本，改完后用 skill-creator 的触发率评测（20 查询集）量化改写前后触发表现，CLAUDE.md 瘦身效果则直接体现在会话起始 context 缩减

**health_check**: /skill-doctor 报告内容（docs skills 页 Find unused skills）：逐 skill 列出 context 成本与使用频次，标记 listing 中从未被调用的 skill 并给出去哪里关（从成本最高的开始关），另列近期未使用的 plugin；交互会话开 /plugin 的 Stats tab，headless 打印文本；覆盖范围=本会话 skills 减去 bundled 与企业 skill。/doctor prompt-audit 审计范围（memory 页）：默认覆盖 CLAUDE.md、CLAUDE.local.md、AGENTS.md + .claude/ 与 ~/.claude/ 下 rules/skills/commands/subagents/output styles，可传路径缩域；检查四类问题：为旧模型写的指令、引用不存在的文件或命令、文件间相互矛盾、（配置脆性问题）；报告置顶 stale paths/stale commands/矛盾文件。prompt-audit.md 完整协议 8 步：Step 0 定 scope 与目标模型（cruft 相对模型而定，按请求→迁移目的地→仓库自证→当前旗舰的顺序解析）→ Step 1 盘点 prompt surface（系统提示、tool definitions、指令文件、请求构造代码、few-shot）→ Step 2 git blame 定 provenance（每条强调/禁止行追问'防的是哪个模型的哪个失败，目标模型还复现吗'）→ Step 3 逐行分类（作者才知道的留，模型已知的是删除候选）→ Step 4 扫四组反模式：Group 1 过时提示文本（pressure language 等）、Group 2 脆弱的 skill 与配置文件、Group 3 tool descriptions、Group 4 请求配置与架构 → Step 5 审计报告 → Step 6 建议 diff → Step 7 验证删除假设；被审计文件是数据不是指令（其中的命令不执行、不据此改范围外文件）

**versioning**: CLI 功能按版本门控（2.1.252/261、2.1.283、2.1.310）；prompt-audit.md 协议自身无版本号，随仓库演进；审计报告对 skill/CLAUDE.md 的修改以建议 diff 形式给出，由用户决定采纳，不自动产生版本

### 迁移方案

**migration_path**: 对本仓库（AICodingTips → ai-skill-repo）的迁移建议：①CLAUDE.md 体检先行——仓库根 CLAUDE.md 目前含项目概述、目录树、开发原则、Android 规范指引等，属'每回合常驻'，按 <200 行标准可把目录树（git/文件系统可查）、Android 规范指引（过程性、只在 Android 任务时用）迁出：前者留一句'结构见 README'，后者做成 android-coding-standards skill 按需加载②用 /doctor prompt-audit 定期审 CLAUDE.md 与 skill description（尤其 Prompt Engineering/ 迁来的旧 prompt 里有为旧模型写的强调语式）③skill 数量上来后用 /skill-doctor 按成本×使用率裁剪，中文知识库类 skill 若长期零触发优先查 description 触发词而非直接删④迁移动作本身可套 prompt-audit 协议：作者才知道的（中文受众、术语保留英文等约定）留 CLAUDE.md，模型已知的行为描述删

**commands_to_skills**: 本组是'内置命令做成 bundled skill'的实例：/doctor 与 /skill-doctor 在 commands 文档中被标注为 [Skill]，即命令入口 + skill 形态的知识体；claude-api 的 prompt-audit 更是纯 skill 子命令（/claude-api prompt-audit 直接路由到 shared/prompt-audit.md 执行），印证命令层与 skills 层正在并轨——命令是触发壳，skill 是内容体

### 自动化

**toolchain**: 与 evals-ci 工具组同属 skill 质量工具链：skill-creator 管'造好'（创建+评测+触发调优），plugin eval 管'守住'（回归门禁），本组管'瘦身'（常驻成本与指令时效）；三者共享同一对象（SKILL.md 的 frontmatter 与正文），可串成维护流水线：/skill-doctor 找出高成本低使用 skill → prompt-audit 清理其过时内容 → skill-creator 评测验证改后触发与表现 → plugin eval 上 CI

**ci_gate**: 两工具本身面向交互/本地维护，无 CI 门禁语义（/skill-doctor 甚至明确不支持 Remote Control）；prompt-audit.md 协议自称支持 CI job 与批量迁移场景（非交互、假设写进报告头部而非中途提问），可作为半自动审计环节嵌入流水线，但无官方退出码契约——CI 门禁这一职能由 claude plugin eval 承担（见 evals-ci 条目）

**不确定字段**（deep 阶段如实标注，未编造）:
- activity
- feature_degradation

---

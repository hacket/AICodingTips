## Problem Statement

AICodingTips 目前是纯文档知识库（Claude Code 指南、Prompt 示例、Android 规范），内容只能被人阅读，无法被 code agent 直接使用。用户希望把它变成个人 AI skill 仓库：任何 code agent（Claude Code、Codex、Gemini CLI、Cursor 等）都能一键装载并按需触发这些知识，同时仓库继续作为 AI 文档存放处。

## Solution

单仓单源改造：仓库根新增 skills/ 目录作为唯一 skill 源（Agent Skills 开放标准格式），现有文档按「可触发 + 程序性 + 版本敏感」三判据逐步转化为 skill，其余留在 docs。README 提供两条安装通道（npx skills 一条命令装进 84 个 agent + 手动路径说明），中文定位填补持续维护的中文原创 skill 库空白。首个 skill 为 Android 编码规范。

## User Stories

1. 作为仓库主人，我想把 Android 编码规范变成一个 skill，以便任何 code agent 在我写 Android 代码时自动按规范审查
2. 作为仓库主人，我想让访客用一条命令（npx skills add）装走我的全部 skill，以便最大化分发面
3. 作为仓库主人，我想让 skill 在 Claude Code、Codex、Cursor 三端都被发现并正确触发，以便验证多端兼容承诺
4. 作为仓库主人，我想 SKILL.md 只用 6 个规范字段，以便云端上传（claude.ai/Skills API）不报错、全端零降级
5. 作为仓库主人，我想 description 用中英双语触发词，以便英文界面 agent 和中文提问都能命中
6. 作为仓库主人，我想仓库继续存放 AI 文档，以便知识库属性不丢失
7. 作为仓库主人，我想 CLAUDE.md 瘦身到 200 行以内，以便降低每次会话的常驻 context 成本
8. 作为仓库主人，我想仓库级常驻说明用 AGENTS.md 承载，以便所有 agent 通用而非仅 Claude Code
9. 作为仓库主人，我想 commands 不单独维护，以便避免同名等价文件的双份漂移
10. 作为 Claude Code 用户，我想在项目里 symlink 本仓库 skills 后自动获得 Android 规范能力，以便无需手动粘贴规范
11. 作为 Codex 用户，我想通过 skills CLI 把本仓库 skill 装进 ~/.codex/skills，以便 Codex 会话中使用同一套规范
12. 作为 Cursor 用户，我想在 .cursor/skills 或 .agents/skills 装载本仓库 skill，以便 Cursor Agent 自动触发
13. 作为 Gemini CLI 用户，我想在 consent 确认后使用本仓库 skill，以便满足该端的确认流程
14. 作为不装 CLI 的访客，我想 README 提供手动复制路径说明，以便按需手动安装
15. 作为中文开发者，我想读到中文写就的 skill 正文与 description，以便低门槛理解与二次修改
16. 作为潜在贡献者，我想从 README 索引快速看清仓库有哪些 skill 与文档，以便定位贡献点
17. 作为仓库主人，我想现有 Prompt Engineering 示例中的高频角色 prompt 转为 skill，以便写作/翻译场景直接触发
18. 作为仓库主人，我想版本敏感的内容（如 Claude Code 命令速查）转为可独立更新的 skill，以便随版本迭代不污染文档主体
19. 作为仓库主人，我想 skill 写法遵循官方 description 模式（祈使句 + Use when + Do NOT 反例），以便触发率有实证方法支撑
20. 作为仓库主人，我想未来扩展新 skill 时有既定结构可循，以便仓库规模增长后不混乱

## Implementation Decisions

- 单仓单源：仓库根 skills/ 目录为唯一 skill 源，每 skill 一个目录；docs 与既有指南目录保留，承担文档属性
- 格式：Agent Skills 开放标准（agentskills.io，已捐入 AAIF 治理）；frontmatter 仅用 6 规范字段（name/description/license/compatibility/metadata/allowed-tools），Claude Code 扩展字段一律下沉 metadata，不顶层裸写
- description 规范：中英双语触发关键词，祈使句 + Use when 场景 + Do NOT 反例；description 是唯一跨端触发依据
- 分发：README 双通道——skills CLI（npx skills add，覆盖 84 agent，symlink + 锁文件）与手动路径说明（Claude Code / Codex / OpenCode 三路径写法）；不做 plugin marketplace、不做 per-harness 目录
- 迁移顺序：Android 编码规范 → Prompt Engineering 高频角色 prompt → Claude Code 指南中程序性内容；其余内容留 docs
- docs/skill 边界三判据：可触发（有明确调用场景）、程序性（步骤化可执行）、版本敏感（需随版本更新）；三条不满足留文档
- 指令文件：CLAUDE.md 瘦身至 200 行内，目录树等过程性内容迁出；根 AGENTS.md 承载跨端常驻说明
- 模板参照 kepano/obsidian-skills（轻量起步），工程化目标形态 addyosmani/agent-skills（10+ skill 后再引入 validator 与触发率门禁）
- 仓库定位：持续维护的中文原创 skill 库（调研确认该生态位空白）

## Testing Decisions

- 好测试只测外部行为：agent 是否能发现 skill、是否在应触发场景触发、不该触发时不触发、触发后执行结果符合规范；不测目录内部组织等实现细节
- 主 seam（最高层）：仓库 skills/ 整体经 skills CLI 装载后，三端（Claude Code / Codex / Cursor）端到端实测发现与触发；description 触发验收采用 20 条正/负例 query（约 10 条应触发 + 约 10 条近似不应触发）作为该 seam 的验收细则
- 辅 seam：SKILL.md frontmatter 规范校验（仅 6 规范字段、name 与目录一致、description 长度约束），校验不过即测试失败
- 先例：本仓 ai-skill-repo 的字段覆盖校验流程；anthropics/skills 的 skill-creator 校验与 evals 方法论（20 query 法为其官方推荐）

## Out of Scope

- CI 评测门禁（TF-IDF 触发率门禁、plugin eval 双臂对比）——待 skill 数量到 10+ 后另立 spec
- per-harness 适配目录与 bootstrap 注入层（superpowers 式重型方案）
- plugin marketplace 注册与 claude.ai / Skills API 云端分发
- 中文社区面（掘金/知乎）补充调研（WebSearch 配额 2026-11-19 恢复后可另行调研）
- 中文 description 触发率的量化实测（无公开基线，属后续实验）

## Further Notes

- 方案依据 2026-10-29 深度调研（22 items、25 字段全验证），完整结论见仓库 ai-skill-repo/PLAN.md 与 report.md；84 端兼容矩阵见 ai-skill-repo/results/compat-matrix.json
- 关键事实更正记录：Agent Skills 已捐入 Linux Foundation 旗下 AAIF（2026-10-30 核实 Anthropic 公告页），PLAN.md 附注有载
- 交接文档：/tmp/handoff-aicodingtips-skill-repo.md

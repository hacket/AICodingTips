# AICodingTips 改造方案：多 agent 个人 skill 仓库

> 依据 2026-10-29 深度调研（22 items，见 report.md）。结论一句话：不自造格式、不做 per-harness 目录，单仓单源 + Agent Skills 开放标准 + npx skills 分发。

## 布局

```
AICodingTips/
├── skills/          # 唯一 skill 源（spec 兼容，每 skill 一个目录）
├── docs/            # AI 文档存放处（知识库属性保留）
├── AGENTS.md        # 通用规则唯一真源（跨端）；CLAUDE.md 经 @AGENTS.md 导入
├── CLAUDE.md        # @AGENTS.md 导入 + Claude 专属补充，瘦身 <200 行
└── README.md        # 索引 + 两种安装法
```

## 六条硬规则（调研实证）

1. **frontmatter 只用 6 规范字段**：name/description/license/compatibility/metadata/allowed-tools。Claude Code 扩展字段（when_to_use 等）藏 `metadata`——vercel 实测云端上传不报错、84 端零降级；顶层裸写扩展字段在 claude.ai/Skills API 硬报错。
2. **description 双语触发词**：EN+中文关键词（中文触发可靠性无人测，社区对策双语）。写法照 anthropics：祈使句 + Use when + Do NOT 反例。description 是唯一通用触发依据。
3. **分发两通道写进 README**：`npx skills add hacket/AICodingTips`（84 端 symlink + skills-lock.json）+ 手动路径说明（kepano 式）。不建 marketplace（仅 Claude Code）、不建 per-harness 目录（superpowers 级维护量）。
4. **迁移优先级**：Android 编码规范（垂直专业内容，中文垂直赛道已验证）> Prompt Engineering/ 高频角色 prompt > ClaudeCode/ 指南（大部分保持 docs）。commands 不单独维护，已并入 skills 同名等价。
5. **docs/skill 边界三判据**：可触发 + 程序性 + 版本敏感 → skill；不满足留 docs。参考 kepano/obsidian-skills 全仓 44KB。
6. **质量闭环后置**：起步只做 skill-creator 生成 + 20 条正/负例 query 调 description；CI eval 门禁等 10+ skill 再上。

## Agent 支持（2026-10-29 实测）

- 全量：skills CLI 安装表 84 agent 条目（详见 results/compat-matrix.json）
- 四层矩阵：basic 18/18 全支持；allowed-tools 16/18（Kiro CLI、Zencoder 不支持）；context:fork 仅 Claude Code；hooks 仅 Claude Code/Cline/Kiro CLI
- 主流端：Claude Code、Codex、Cursor、Gemini CLI（唯一 consent 确认端）、Copilot、Windsurf、OpenCode、Amp、Cline、Zed、Warp；国产 Qwen Code、Kimi Code、Trae、DSH 已原生支持
- 本方案只用 basic 层 → 全端零降级

## 起步四步

1. `skills/android-coding-standards/SKILL.md`：skill-creator 把现有 Android 规范转首个 skill
2. README 加安装节（npx skills + 手动路径）
3. 实测三端加载：Claude Code（.claude/skills）、Codex（~/.codex/skills）、Cursor（.cursor/skills）
4. CLAUDE.md 瘦身，目录树等迁出（/doctor 判据）

## 生态位

持续维护的中文原创通用 skill 库是空白（最大翻译库 5.4k stars，原创库仅 20 个 skill）——中文定位是生态位不是负担。

## 附注

- 治理归属已核（2026-10-30 curl 实证 anthropic.com 公告页 200）：Agent Skills 已捐入 Linux Foundation 旗下 AAIF，spec 仓库 agentskills/agentskills 仍为技术宿主。results/agentskills-spec.json 中「未入基金会」表述过时。

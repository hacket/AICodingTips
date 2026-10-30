# CLAUDE.md

@AGENTS.md

通用规则见 AGENTS.md（导入生效），以下仅为 Claude Code 专属补充。

## 项目结构速览

- `ClaudeCode/` - Claude Code 中文学习指南（01-Core / 02-Extensions / 03-Best-Practices，各目录有 README 导航）
- `Prompt Engineering/` - Prompt 示例库（Role / Plan / 开发 / 学习 / AI / 其他）
- `docs/` - 参考文档（Android 规范手册、CLAUDE.md 开发准则、commands 命令文档）
- `skills/` - Agent Skills（开放标准格式，多 agent 通用；本仓 `.claude/skills/` 内 symlink 指向此处）
- `ai-skill-repo/` - skill 仓库改造的调研与方案（内部资料，不进公开导航）

## Android 开发建议

为 Android 项目提供建议时，优先参考 `docs/Android/` 下的阿里巴巴规范与 AndroidX 注解指南；完整规范见 `ClaudeCode/01-Core/07-Android编码规范.md`（首个 skill 化目标）。

## Claude Code 工作约定

- 本仓已配置 120+ Commands 与 4 个 Skills（含根 `skills/` 的 android-coding-standards），索引见 `ClaudeCode/02-Extensions/COMMANDS.md` 与 `SKILLS.md`
- 常驻规则改动一律改 AGENTS.md，本文件只追加 Claude Code 专属内容

# AICodingTips

> 中文 AI 编程知识库 · 面向多 agent 的个人 skill 仓库

两部分内容：

- **文档知识库**：Claude Code 中文学习指南、Prompt 示例集、参考文档——给人读
- **Agent Skills**：标准格式 skill，给 code agent 用——一条命令装进 80+ agent

## 🤖 Agent Skills

| Skill | 说明 |
|---|---|
| [android-coding-standards](skills/android-coding-standards/SKILL.md) | 阿里巴巴 Android 编码规范：命名、MVVM、AndroidX 注解、协程线程、测试、Review 清单 |

- 格式：[Agent Skills 开放标准](https://agentskills.io)（仅规范字段，全端零降级）
- 改造方案与调研：`ai-skill-repo/PLAN.md`

### 安装

**方式一：skills CLI（推荐，80+ agent 通用）**

```bash
npx skills add hacket/AICodingTips
```

**方式二：手动 symlink（以 android-coding-standards 为例）**

```bash
# Claude Code（项目级）
ln -s ../../skills/android-coding-standards .claude/skills/android-coding-standards
# Codex / Gemini CLI / Cursor 等互操作路径
mkdir -p ~/.agents/skills ~/.codex/skills
ln -s <本仓库路径>/skills/android-coding-standards ~/.agents/skills/android-coding-standards
ln -s <本仓库路径>/skills/android-coding-standards ~/.codex/skills/android-coding-standards
```

已实测：Claude Code 自动触发与 `/` 手动调用。Codex/Gemini CLI 走 `~/.agents/skills/` 同一格式。

## 📚 文档导航

### [Claude Code 教程](ClaudeCode/)

循序渐进的中文学习路径：

- [01-Core 核心功能](ClaudeCode/01-Core/) - 安装、基本用法、命令参考、CLAUDE.md 指南
- [02-Extensions 扩展系统](ClaudeCode/02-Extensions/) - Sub-Agents、MCP、Hooks，及 [COMMANDS.md](ClaudeCode/02-Extensions/COMMANDS.md)（120+ 命令）与 [SKILLS.md](ClaudeCode/02-Extensions/SKILLS.md)（3 个自建技能）
- [03-Best-Practices 最佳实践](ClaudeCode/03-Best-Practices/) - 官方建议、使用技巧、开源项目

### [Prompt Engineering 示例集](Prompt%20Engineering/)

按场景分类的实用 Prompt：角色扮演（Role）、规划思考（Plan）、代码开发（开发）、学习教育（学习）、AI 分析（AI）、其他工具（其他）。

### [参考文档](docs/)

- [Android/](docs/Android/) - 阿里巴巴 Android 开发手册与 AndroidX 注解指南
- [CLAUDE.md/](docs/CLAUDE.md/) - 开发准则与 Miles Technical Co-Founder Prompt
- [commands/](docs/commands/) - 自定义命令文档（gh、SuperClaude）

## 📖 学习路径

- **新手**：[安装与配置](ClaudeCode/01-Core/01-安装与配置.md) → [基本用法](ClaudeCode/01-Core/02-基本用法.md) → [常用命令](ClaudeCode/01-Core/03-常用命令参考.md)
- **进阶**：[扩展系统](ClaudeCode/02-Extensions/01-扩展系统概述.md) → Commands / Skills / MCP / Hooks
- **实战**：[最佳实践](ClaudeCode/03-Best-Practices/README.md) + [Prompt 示例](Prompt%20Engineering/README.md)

## 🤝 贡献

欢迎提 Issue / PR：修错误、补技巧、分享 Prompt 或 skill。

## 📝 许可

MIT License

## 🔗 相关资源

- [Claude Code 官方文档](https://code.claude.com/docs/zh-CN)
- [Claude Code GitHub](https://github.com/anthropics/claude-code)
- [Agent Skills 规范](https://agentskills.io)

---

**最后更新**: 2026-10-31

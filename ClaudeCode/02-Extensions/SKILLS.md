# Claude Code - Skills 说明文档

> 本仓 `.claude/skills/` 下的自建 Skills 索引与说明

2026-10 清理：原 16 个第三方文档处理类 Skills（docx、pdf、xlsx、pptx、canvas-design 等）已移除——它们现以官方插件分发，无需随仓维护。详见 git 历史（commit 1697a08）。

## Skills 概览

**总数**: 3 个

| Skill | 用途 | 触发场景 |
|---|---|---|
| [video-downloader](../../.claude/skills/video-downloader/SKILL.md) | 从 YouTube 等平台下载视频，支持多格式与清晰度 | 离线观看、剪辑素材、归档 |
| [source-tracing](../../.claude/skills/source-tracing/SKILL.md) | 从二手内容回溯权威原始信源，结构化验证消息真伪 | 信息核验、溯源、理解原始语境 |
| [obsidian-wikilinks-converter](../../.claude/skills/obsidian-wikilinks-converter/SKILL.md) | Obsidian WikiLink（[[...]]）转标准 Markdown 链接 | README 等文档 GitHub 兼容化、批量转换 |

## 与 Skills 系统的关系

- Skills 的概念、frontmatter 规范与 progressive disclosure 机制，见 [01-Claude Agent Skill（官方）](skills/01-Claude%20Agent%20Skill（官方）.md)
- 仓库未来会把可触发、程序性、版本敏感的内容迁入根 `skills/` 目录（Agent Skills 开放标准，多 agent 通用），方案见 `ai-skill-repo/PLAN.md`

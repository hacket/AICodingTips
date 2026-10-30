# AGENTS.md

所有 code agent（Claude Code、Codex、Gemini CLI、Cursor 等）通用的仓库规则。本文件是通用规则的唯一真源；CLAUDE.md 通过 `@AGENTS.md` 导入，只保留 Claude Code 专属补充，避免双份漂移。

## 仓库定位

中文 AI 编程知识库 + 多 agent 个人 skill 仓库：

- 文档目录供人阅读：`ClaudeCode/`（学习指南）、`Prompt Engineering/`（Prompt 示例）、`docs/`（参考文档）
- `skills/`：Agent Skills 开放标准格式的可触发能力（首个：android-coding-standards），方案见 `ai-skill-repo/PLAN.md`

## 语言和术语

- 主要使用简体中文
- 技术术语保留英文：Android、Kotlin、Java、Python、Git、Claude Code、MCP、Hooks 等
- 表达简洁自然，避免"AI 味道"很重的句式

## 文档编写

- 普通 Markdown 文档不使用 YAML frontmatter（`SKILL.md` 例外，按 Agent Skills 规范）
- 内部链接使用相对路径
- 导航职责归各级 README，不在多个文件重复维护同一份清单
- 简洁直接，不写废话；单篇过长需拆分

## 目录组织

- 每个目录下文件数量 ≤ 8，超过需创建子目录分类
- 新内容优先放入既有分类目录，不新建平行目录

## Skill 约定

- `SKILL.md` frontmatter 只用规范 6 字段：name、description、license、compatibility、metadata、allowed-tools
- Claude Code 专属扩展字段一律下沉 `metadata`，不顶层裸写（云端通道会硬报错）
- description 用中英双语触发词：祈使句 + Use when 场景 + Do NOT 反例

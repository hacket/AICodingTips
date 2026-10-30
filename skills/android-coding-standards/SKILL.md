---
name: android-coding-standards
description: Apply Alibaba-based Android coding standards (Android 编码规范) when writing or reviewing Android code. Use when the user asks to write, modify, refactor, or review Android/Kotlin code, mentions Android 编码规范、阿里巴巴 Android 手册、命名规范, or wants a code review checklist. Covers naming, MVVM structure, AndroidX annotations, coroutines and threading, Room, testing, and a review checklist. Do NOT use for iOS or non-Android projects.
license: MIT
---

# Android 编码规范

基于阿里巴巴 Android 开发手册。为本仓库 Android 开发与审查的权威标准；完整原文与手册见文末链接。

## 命名

- 包名全小写：`com.company.app`
- 类名大驼峰：`MainActivity`、`UserManager`
- 方法/变量小驼峰：`getUserInfo()`、`userName`
- 常量全大写下划线：`MAX_PAGE_SIZE`、`TAG`

## 风格

- 4 空格缩进；运算符两侧空格；左大括号不换行
- 复杂逻辑写注释；公开 API 用 KDoc（`@param`/`@return`）

## 架构（MVVM）

```
com.company.app/
├── ui/       # Activity、Fragment、自定义 View
├── data/     # Repository、数据源
├── domain/   # UseCase
└── utils/
```

- Activity 只做 UI 绑定与观察，业务逻辑放 ViewModel
- Adapter 用 `ListAdapter` + `DiffUtil`
- 网络请求用协程并包 `Result` 错误处理；Room 操作用 suspend DAO

## AndroidX 注解（必须用）

- 资源：`@LayoutRes`、`@DrawableRes`、`@StringRes`、`@ColorRes`
- 线程：`@UiThread`、`@WorkerThread`
- 范围：`@IntRange`、`@FloatRange`、`@ColorInt`、`@Px`
- 有限集合用 `@IntDef` 替代 enum（零内存开销）
- 其他：`@Keep`（防混淆）、`@RequiresApi`、`@RequiresPermission`、`@CallSuper`

## 性能与安全

- 协程用 `lifecycleScope`；耗时操作 `withContext(Dispatchers.IO)`，主线程只更新 UI
- 及时取消订阅、移除监听器，防内存泄漏；图片加载用 Glide/Coil
- 敏感数据加密存储、HTTPS 通信、密钥不硬编码

## 测试

- 单元测试命名 `方法_条件_结果`，用 Given-When-Then 结构
- UI 交互用 Espresso

## Code Review 检查清单

- [ ] 命名符合规范；类职责单一；包结构合理
- [ ] 无重复/未使用代码；异常处理完善；注解齐全（资源/线程/范围）
- [ ] 无内存泄漏；耗时操作在后台线程；敏感数据加密
- [ ] 核心逻辑有单测；复杂逻辑有注释

## 深入参考

以下链接位于本仓库内：clone 或 symlink 安装时可访问；`npx skills add` 仅复制本 skill 目录，链接不随行，需要全文时到仓库 `docs/Android/` 与 `ClaudeCode/01-Core/07-Android编码规范.md` 查看。

- [阿里巴巴 Android 开发手册](../../docs/Android/阿里巴巴Android%20开发手册.pdf)
- [详细开发规范](../../docs/Android/alibaba-android-development-standards.md)
- [AndroidX 注解指南](../../docs/Android/androidx_annotation_guide.md)
- [规范全文（教程版）](../../ClaudeCode/01-Core/07-Android编码规范.md)

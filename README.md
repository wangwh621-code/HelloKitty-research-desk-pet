# 研伴桌宠

本项目参考并基于 **eatingwang012** 的 [Codex Kitty Desktop Pet](https://github.com/eatingwang012/codex-kitty-desktop-pet) 改作。感谢原作者。Windows 桌宠的窗口、托盘、Codex 状态监听和打包框架来自上游，代码沿用 GPL-3.0。

在上游基础上，本项目补充了科研任务识别、对应动画、可导入的 Codex 内置宠物图集和中文使用说明。公开版使用奶油色机器人主题。

## 两个版本

| 版本 | 适合什么场景 | 如何切换动画 |
|---|---|---|
| Windows 独立桌宠 | 想让宠物浮在桌面上，并按科研任务切换动作 | 从本机 Codex 会话识别当前任务类别，并结合审批、完成和失败状态 |
| Codex 内置宠物 | 想在应用的宠物设置里直接选用 | 由 Codex 客户端按自己的状态和交互规则切换 |

内置宠物通过图集定义动作。按对话关键字切换 PPT 等科研主题的功能由独立桌宠提供。两者可以同时安装。

## Windows 快速开始

需要 Windows 10 或 11、Python 3.13，以及已经在此电脑上使用过的 Codex Desktop 或 CLI。

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe run_pet.pyw
```

从源码目录运行时，可加 `--demo` 轮播状态与科研主题。正常模式下，宠物可拖动，系统托盘可显示、隐藏或退出桌宠。使用自定义 Codex 数据目录时，启动前可设置 `CODEX_HOME`。

## 任务触发

在 Codex Desktop 或 CLI 发起任务。桌宠读到本机任务开始事件后，按最近收到的用户消息匹配下列主题。

| 示例 | 主题 | Hello Kitty 可选主题的动作 |
|---|---|---|
| 把这篇论文做成组会 PPT | 组会、答辩与幻灯片 | 用指示棒讲图 |
| 检索近五年相关文献 | 文献阅读与综述 | 翻阅论文 |
| 润色论文引言 | 写作与润色 | 写笔记 |
| 做统计分析和回归 | 数据分析 | 检查并讲解图表 |
| 设计对照组和实验流程 | 实验设计与记录 | 调显微镜 |
| 调试 Python 脚本 | 代码与复现 | 写工作记录 |
| 用 matplotlib 做科研配图 | 科研配图 | 用指示棒检查图表 |
| 回复审稿意见 | 投稿与返修 | 翻阅稿件 |
| 帮我做研究计划 | 计划与排期 | 抱沙漏 |
| 我先喝杯咖啡 | 休息 | 喝咖啡 |

任务同时包含多个主题时，优先识别明确的交付物关键词。例如“根据论文做 PPT”会优先走 PPT 主题。这是本地规则匹配，简短的“继续”可能落入通用工作状态。审批、错误、完成和拖动等事件会按状态优先级覆盖科研动画。没有匹配时播放通用工作动画。只在网页端发起、没有同步到本地日志的会话无法触发独立桌宠。

## Codex 内置版

公开仓库的 `native/research-robot` 包含可导入的图集和本地包元数据。如果你的客户端有 **设置 → 个性化 → Pet → 上传宠物**，选择该图集并启用。支持本地宠物目录的 Codex Desktop 也可把整个 `research-robot` 文件夹放到 `%USERPROFILE%\.codex\pets\`，然后在 Pets 设置里刷新并选中。客户端版本不同，入口可能有所差异。

## 本地数据

桌宠只读本机 Codex 会话与日志。主题匹配在本机内存中进行，只向动画播放器传递类别，不复制或上传对话正文。若只想显示运行、等待等通用状态，先退出桌宠，再把 `%LOCALAPPDATA%\CodexKittyPet\settings.json` 中的 `match_task_theme` 设为 `false`，然后重新启动。

## 维护和发布

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
$env:QT_QPA_PLATFORM = "offscreen"
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\build.ps1 -Python .\.venv\Scripts\python.exe -Version 1.1.0
```

源码沿用 GPL-3.0，保留原项目署名和许可证。GitHub Actions 支持 Windows 测试和构建，推送 `v*` 标签会生成 GitHub Release。公开版 ZIP 可直接解压后作为仓库内容。另附的 Hello Kitty 主题包包含角色素材，公开分发前请确认具有相应授权。详见 [素材说明](ASSET_LICENSE.md)。

上游项目 [eatingwang012/codex-kitty-desktop-pet](https://github.com/eatingwang012/codex-kitty-desktop-pet)。内置宠物入口见 [ChatGPT Pets 官方说明](https://learn.chatgpt.com/docs/pets)。


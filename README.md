[<img src="./route.svg" width="100%" alt="Hi there! I'm Hccfly. Python / AI Agents / Backend">](https://hccfly.github.io/ey_Etf-/)

## 📖 About Me

- 👋 我是 **Hccfly**，用 Python 写 AI Agent 和后端服务。
- 🔍 我喜欢拆开框架看它怎么工作。为了弄懂 Agent 怎么调工具、记住上下文，我先[手写了一版运行时](https://github.com/Hccfly/agent-lab)，后来才迁到 LangGraph。
- 🧪 我还给旅行计划写过[单元测试](https://github.com/Hccfly/ScenicPilot/blob/main/tests/test_validation.py)。有道题是「一家三口，预算 50 元，去珠海长隆玩一天」。想通过这道测试，Agent 得知道什么时候该说「这趟走不通」。
- ✍️ 我在[个人博客](https://hccfly.github.io/ey_Etf-/blog.html)写技术笔记。有时一个「保存」按钮就够我写一篇。

## 🛠️ What I'm Up To

最近在琢磨一个问题，**Agent 执行到一半出了错，怎么从上次停下的地方继续？**

~~~yaml
language: Python
agents:   [LangGraph, RAG, ReAct]
backend:  [FastAPI, SQLite, SSE]
~~~

- 🧰 **[RepoPilot](https://github.com/Hccfly/RepoPilot)** · 一个命令行 Coding Agent。先看 diff，再决定要不要应用补丁。测试全过之后，还有一次[独立审查](https://github.com/Hccfly/RepoPilot/blob/main/tests/test_verification.py)。
- 🗺️ **[ScenicPilot](https://github.com/Hccfly/ScenicPilot)** · 给行程规划加上营业时间、路程和预算约束。如果其中一站临时闭园，就修改行程，再从头核对一遍。
- 🔬 **[agent-lab](https://github.com/Hccfly/agent-lab)** · 在[离线实验](https://github.com/Hccfly/agent-lab/blob/main/tests/test_checkpoint_resume.py)里，我让 Agent 做完前两个任务就中断。模拟重启后，它从 SQLite 读回进度，只跑第三个任务。
- 🧩 **[prompt-lab](https://github.com/Hccfly/prompt-lab)** · 同一道题换四种提示词，对比模型做摘要、分类和信息提取时的表现。

## 📚 Things I've Written

- [手写的 Agent，为什么最后迁到了 LangGraph？](https://github.com/Hccfly/langgraph-agent-migration/blob/master/index.md)
- [Agent 说自己在「自进化」，到底改了什么？](https://github.com/Hccfly/rsi-agent-self-evolution)
- [点了「保存」，数据真的安全了吗？](https://hccfly.github.io/ey_Etf-/posts/file-save-durability.html)
- [做坐姿检测，怎么选 MediaPipe Pose 和 MoveNet？](https://hccfly.github.io/ey_Etf-/posts/mediapipe-vs-movenet.html)

## 📊 GitHub Activity

<!-- public-activity:start -->
📦 **9** 个公开原创仓库　·　🐍 **4** 个以 Python 为主　·　⭐ **16** 个 Star

最近推送的项目 · 默认分支最新提交

- `2026-12-14` [rsi-agent-self-evolution](https://github.com/Hccfly/rsi-agent-self-evolution) · [更新 Hermes 与 OpenClaw 的自进化机制，厘清 RSI 判据](https://github.com/Hccfly/rsi-agent-self-evolution/commit/7db60150b358955a812aca799da6307ebe5978b2)
- `2026-11-24` [RepoPilot](https://github.com/Hccfly/RepoPilot) · [容忍模型输出的截断与错误 hunk 计数](https://github.com/Hccfly/RepoPilot/commit/91f2c91d8fb37d2d573c6d6b9d248a1cb0bc6670)
- `2026-11-20` [ScenicPilot](https://github.com/Hccfly/ScenicPilot) · [keep API contract tests off the local .env model settings](https://github.com/Hccfly/ScenicPilot/commit/2f5489e1cfebc3eb53442b4614668f67d96832b6)
<!-- public-activity:end -->

## 📬 Get in Touch

有让 Agent 犯难的例子？欢迎来 [ScenicPilot](https://github.com/Hccfly/ScenicPilot/issues) 出一道行程题，或者到 [agent-lab](https://github.com/Hccfly/agent-lab/issues) 一起聊聊怎么复现。

[个人网站](https://hccfly.github.io/ey_Etf-/) · [博客](https://hccfly.github.io/ey_Etf-/blog.html) · [全部仓库](https://github.com/Hccfly?tab=repositories)

<sub>Inspired by <a href="https://github.com/Raymo111/Raymo111">Raymo111</a> · <a href="./route.svg">Intro</a> · <a href="./.github/workflows/activity.yml">Activity workflow</a></sub>

<img src="./route.svg" width="100%" alt="Hccfly · AI Agents &amp; Travel">

你好，我是 **Hccfly**。我用 Python 做 AI Agent，也在[个人网站](https://hccfly.github.io/ey_Etf-/)上写技术笔记。

**我给旅行计划写测试。** 在 [ScenicPilot](https://github.com/Hccfly/ScenicPilot) 里，我让一家三口去珠海长隆玩一天，再让行程中的一个景点临时关闭。Agent 得把这一站撤掉，重新核对时间和预算。要是把全家的预算压到 50 元，它还得知道什么时候该说「这趟走不通」。[看这两个离线用例 ↗](https://github.com/Hccfly/ScenicPilot/blob/main/tests/test_validation.py)

### 另外两个实验

- **[agent-lab](https://github.com/Hccfly/agent-lab) · 进程重启后，哪些步骤需要重跑？**<br>
  我把手写的 Agent 迁到 LangGraph，用 SQLite 保存进度。在[离线恢复实验](https://github.com/Hccfly/agent-lab/blob/main/tests/test_checkpoint_resume.py)里，前两个任务已经完成，重启后就从第三个接着跑。
- **[RepoPilot](https://github.com/Hccfly/RepoPilot) · 测试全过了，代码就能交付吗？**<br>
  我写了一个命令行 Coding Agent。它先展示 diff，等我批准才改文件。即使测试通过，任务也会[停在 `REVIEW`](https://github.com/Hccfly/RepoPilot/blob/main/tests/test_verification.py)，交给独立的审查步骤。

### 写下来的东西

- [手写的 Agent，为什么最后迁到了 LangGraph？](https://github.com/Hccfly/langgraph-agent-migration/blob/master/index.md)
- [Agent 说自己在「自进化」，到底改了什么？](https://github.com/Hccfly/rsi-agent-self-evolution)
- [点了「保存」，数据真的安全了吗？](https://hccfly.github.io/ey_Etf-/posts/file-save-durability.html)

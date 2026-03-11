# Claude Code CLI 使用指南

## 核心概念

Claude Code 是 Anthropic 官方的命令行工具，用于在终端中与 Claude AI 进行交互式对话，特别适合编程和技术任务。

## 常用命令/API

```bash
# 基本使用
claude                      # 启动交互式对话
claude -r                   # 恢复之前的会话（交互式选择）
claude --resume <session-id> # 恢复指定会话
claude -p "问题"            # 单次提问模式（用于脚本）

# 会话内命令
/clear                      # 清空当前对话
/fast                       # 切换快速模式
/model                      # 查看当前模型
/help                       # 查看帮助
/commit                     # 智能创建 git commit
/resume                     # 恢复会话（需在启动时使用 --resume）

# 退出
exit                        # 退出当前会话
Ctrl+C                      # 中断当前操作
```

## 实践示例

### 场景 1：日常编程助手
```bash
# 启动 Claude
claude

# 直接提问
> 帮我写一个 Python 函数读取 CSV 文件

# 查看和修改代码
> 这段代码有什么问题？
> 优化这个函数的性能
```

### 场景 2：恢复之前的对话
```bash
# 查看历史会话列表
claude --resume

# 选择要恢复的会话（使用方向键）
# 按回车确认
```

### 场景 3：脚本自动化
```bash
# 在脚本中使用
result=$(claude -p "总结这个日志的错误")
echo $result

# 管道操作
git diff | claude -p "解释这次改动"
```

### 场景 4：智能提交代码
```bash
# 写完代码后
/commit

# Claude 会：
# 1. 分析代码改动
# 2. 生成合适的 commit message
# 3. 执行 git commit
```

## 常见问题

### Q1: 如何查看历史对话？
**A**: 历史记录保存在 `~/.claude/history.jsonl`，但只记录输入的问题。要继续之前的对话，使用 `claude --resume`。

### Q2: /fast 模式有什么用？
**A**: 快速模式使用相同的模型但输出更快，适合需要快速响应的场景。

### Q3: 如何在项目中使用 Claude？
**A**: 在项目目录下运行 `claude`，Claude 会自动识别项目结构和文件。

### Q4: Skills 是什么？
**A**: Skills 是可复用的提示词模板，放在 `~/.claude/skills/` 目录下，可以通过 `/skill-name` 调用。

### Q5: 如何让 Claude 记住我的偏好？
**A**: 使用 `/remember` 命令，或在项目根目录创建 `CLAUDE.md` 文件写入项目规范。

## 参考资源

- 官方文档：https://docs.anthropic.com/claude-code
- GitHub 仓库：https://github.com/anthropics/claude-code
- 配置文件位置：`~/.claude/settings.json`
- 历史记录位置：`~/.claude/history.jsonl`

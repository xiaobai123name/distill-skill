# Claude Code Skill 开发指南

## 核心概念

Claude Code Skill 是可复用的提示词模板，允许用户通过 `/skill-name` 快速调用预定义的功能。Skill 本质上是一个包含特定格式的 Markdown 文件，Claude Code 会读取并执行其中的指令。

## 常用命令/API

### Skill 文件结构
```markdown
---
name: skill-name
description: Skill 的简短描述
trigger: user-invocable
---

# Skill 内容

这里是 Skill 的提示词内容...
```

### Skill 目录位置
```bash
# 全局 Skills（所有项目可用）
~/.claude/skills/skill-name/skill.prompt.md

# 项目级 Skills（仅当前项目）
.claude/skills/skill-name/skill.prompt.md

# 查看已安装的 Skills
ls ~/.claude/skills/
```

### 使用 Skill
```bash
# 在 Claude Code 中调用
/skill-name

# 带参数调用
/skill-name --option value
```

## 实践示例

### 示例 1：创建简单的 Skill

```bash
# 1. 创建 Skill 目录
mkdir -p ~/.claude/skills/hello

# 2. 创建 skill.prompt.md
cat > ~/.claude/skills/hello/skill.prompt.md << 'EOF'
---
name: hello
description: 向用户问好
trigger: user-invocable
---

你是一个友好的助手。当用户调用这个 skill 时，用中文向他们问好，并询问今天需要什么帮助。
EOF

# 3. 重启 Claude Code
exit
claude

# 4. 使用 Skill
/hello
```

### 示例 2：带参数的 Skill

```markdown
---
name: translate
description: 翻译文本到指定语言
trigger: user-invocable
---

你是一个翻译助手。

## 参数解析
用户可能使用：
- `/translate --to chinese` - 翻译到中文
- `/translate --to english` - 翻译到英文

## 任务
1. 识别用户想要翻译的目标语言
2. 要求用户提供要翻译的文本
3. 进行翻译并输出结果
```

### 示例 3：复杂 Skill（distill）

```bash
# 目录结构
~/.claude/skills/distill/
├── skill.prompt.md          # 核心提示词
├── templates/               # 文档模板
│   ├── tech.md
│   ├── methodology.md
│   └── practices.md
├── tech/                    # 生成的技术文档
├── methodology/             # 生成的方法论文档
├── practices/               # 生成的最佳实践文档
└── README.md                # 索引文件
```

skill.prompt.md 内容：
```markdown
---
name: distill
description: 整理对话中的有价值内容
trigger: user-invocable
---

你是一个知识整理助手。

## 工作流程
1. 分析对话历史
2. 提取技术知识、方法论、最佳实践
3. 使用模板生成文档
4. 更新索引
5. Git 提交和推送
```

## 常见问题

### Q1: Skill 文件必须叫 skill.prompt.md 吗？
**A**: 是的，Claude Code 只识别名为 `skill.prompt.md` 的文件。

### Q2: 如何让 Skill 在所有项目中可用？
**A**: 将 Skill 放在全局目录 `~/.claude/skills/` 下。

### Q3: 修改 Skill 后需要重启吗？
**A**: 是的，需要退出并重新启动 Claude Code 才能加载修改后的 Skill。

### Q4: Skill 可以访问文件系统吗？
**A**: 可以，Skill 中的 Claude 拥有完整的工具访问权限（Read、Write、Edit、Bash 等）。

### Q5: 如何调试 Skill？
**A**:
- 检查 frontmatter 格式是否正确
- 确认文件名是 `skill.prompt.md`
- 查看 Claude Code 启动时是否有错误提示
- 使用 `/help` 查看是否列出了你的 Skill

### Q6: Skill 可以调用其他 Skill 吗？
**A**: 不能直接调用，但可以在提示词中建议用户使用其他 Skill。

### Q7: 如何分享 Skill？
**A**:
1. 将 Skill 目录推送到 GitHub
2. 其他人克隆到 `~/.claude/skills/` 目录
3. 重启 Claude Code

```bash
# 安装别人的 Skill
git clone https://github.com/username/skill-name.git ~/.claude/skills/skill-name
```

### Q8: Skill 的 frontmatter 有哪些字段？
**A**:
- `name`: Skill 名称（必需）
- `description`: 简短描述（必需）
- `trigger`: 触发方式，通常是 `user-invocable`（必需）
- `version`: 版本号（可选）
- `author`: 作者（可选）

## 参考资源

- Skill 示例：https://github.com/xiaobai123name/distill-skill
- Claude Code 文档：https://docs.anthropic.com/claude-code
- 全局 Skills 目录：`~/.claude/skills/`
- 项目 Skills 目录：`.claude/skills/`

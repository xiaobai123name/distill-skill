# 我的知识库

最后更新：2026-03-11

## 📚 技术知识（Tech）

### Claude Code
- [基础使用](tech/claude-code/basics.md) - Claude Code CLI 核心命令和使用方法
- [Skill 开发](tech/claude-code/skill-development.md) - 如何创建和部署自定义 Skill

### Git
- [凭证管理](tech/git/credential-management.md) - 避免重复输入密码的方法

## 🎯 方法论（Methodology）

- [增量整理法](methodology/incremental-documentation.md) - 在学习过程中持续整理，及时巩固知识
- [先讨论后实现法](methodology/discuss-then-implement.md) - 充分讨论需求和方案后再编码，避免返工

## ⚡ 最佳实践（Best Practices）

- [AI 协作](practices/ai-collaboration.md) - 与 AI 高效协作的技巧和注意事项

---

**统计**：
- 技术文档：3 篇
- 方法论：2 篇
- 最佳实践：1 篇
- 总计：6 篇

---

## 使用说明

### 添加新文档

使用 `/distill` 命令自动整理对话内容：

```bash
/distill                    # 交互式选择
/distill --tech <topic>     # 整理技术知识
/distill --methodology      # 整理方法论
/distill --practices        # 整理最佳实践
/distill --all              # 全部整理
```

### 目录结构

```
my-knowledge/
├── tech/              # 技术知识
├── methodology/       # 方法论
├── practices/         # 最佳实践
├── templates/         # 文档模板
└── README.md          # 本文件
```

### 文档分类说明

- **技术知识（Tech）**：具体的技术、工具、命令、代码等
- **方法论（Methodology）**：工作流程、思维框架、高层次的方法
- **最佳实践（Practices）**：具体的操作建议、技巧、注意事项

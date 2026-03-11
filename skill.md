---
name: distill
description: 整理对话中的有价值内容，生成结构化文档并推送到 GitHub
version: 1.0.0
author: User & Claude
---

# Distill Skill

整理对话中有价值的内容，包括技术知识（术）和工作方法（道）。

## 使用方法

```bash
/distill                    # 交互式选择模式
/distill --tech <topic>     # 整理技术知识
/distill --methodology      # 整理方法论
/distill --practices        # 整理最佳实践
/distill --all              # 全部整理
```

## 功能

1. **技术知识整理**：提取命令、代码、概念、FAQ
2. **方法论提炼**：识别工作流程、思维框架
3. **最佳实践总结**：归纳推荐做法和避免事项
4. **自动索引**：更新 README.md
5. **版本控制**：自动 git commit 和可选 push

## 目录结构

```
my-knowledge/
├── tech/              # 技术知识
├── methodology/       # 方法论
├── practices/         # 最佳实践
├── templates/         # 文档模板
└── README.md          # 索引
```

## 配置

配置文件位于 `.distill/config.json`，可自定义：
- GitHub 自动推送
- 提交信息前缀
- 目录路径

## 示例

### 整理技术知识
```
用户: /distill --tech git
AI: 分析对话，提取 Git 相关内容...
    保存到: tech/git/authentication.md
    已更新 README.md
    推送到 GitHub? [y/n]
```

### 整理方法论
```
用户: /distill --methodology
AI: 识别到工作模式：增量整理
    创建: methodology/incremental-documentation.md
    已更新 README.md
```

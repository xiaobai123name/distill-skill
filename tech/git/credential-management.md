# Git 凭证管理

## 核心概念

Git 推送到 GitHub 时需要身份验证。GitHub 已不再支持密码认证，必须使用 Personal Access Token 或 SSH 密钥。每次输入凭证很麻烦，可以通过凭证管理器或 SSH 密钥来避免重复输入。

## 常用命令/API

### 配置凭证管理器
```bash
# Windows 使用凭证管理器（推荐）
git config --global credential.helper manager

# 或使用 Windows 凭证存储
git config --global credential.helper wincred

# 查看当前配置
git config --global credential.helper
```

### SSH 密钥方式
```bash
# 生成 SSH 密钥
ssh-keygen -t ed25519 -C "your.email@example.com"

# 查看公钥
cat ~/.ssh/id_ed25519.pub

# 测试 SSH 连接
ssh -T git@github.com

# 修改远程仓库地址为 SSH
git remote set-url origin git@github.com:username/repo.git

# 验证修改
git remote -v
```

### 临时缓存凭证
```bash
# 缓存 15 分钟
git config --global credential.helper 'cache --timeout=900'

# 缓存 1 小时
git config --global credential.helper 'cache --timeout=3600'
```

## 实践示例

### 方案一：使用凭证管理器（最简单）

```bash
# 1. 配置凭证管理器
git config --global credential.helper manager

# 2. 第一次推送时输入凭证
cd D:/my_share
git push
# Username: xiaobai123name
# Password: [粘贴 Personal Access Token]

# 3. 以后推送自动使用保存的凭证
git push  # 不再需要输入
```

### 方案二：使用 SSH 密钥（最安全）

```bash
# 1. 生成密钥（一路回车）
ssh-keygen -t ed25519 -C "your.email@example.com"

# 2. 复制公钥
cat ~/.ssh/id_ed25519.pub
# 输出类似：ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAI... your.email@example.com

# 3. 添加到 GitHub
# - 登录 GitHub
# - Settings → SSH and GPG keys
# - New SSH key
# - 粘贴公钥，保存

# 4. 修改仓库地址
git remote set-url origin git@github.com:xiaobai123name/distill-skill.git

# 5. 测试连接
ssh -T git@github.com
# 输出：Hi xiaobai123name! You've successfully authenticated...

# 6. 以后推送不需要密码
git push
```

### 方案三：临时缓存（不推荐）

```bash
# 缓存 1 小时
git config --global credential.helper 'cache --timeout=3600'

# 第一次推送输入凭证
git push
# Username: xiaobai123name
# Password: [Token]

# 1 小时内不需要再输入
git push
```

## 常见问题

### Q1: Personal Access Token 在哪里创建？
**A**:
1. 登录 GitHub
2. 右上角头像 → Settings
3. Developer settings → Personal access tokens → Tokens (classic)
4. Generate new token (classic)
5. 勾选 `repo` 权限
6. 复制生成的 Token（只显示一次）

### Q2: 凭证管理器保存在哪里？
**A**: Windows 凭证管理器保存在系统的凭证保险箱中，可以在"控制面板 → 凭据管理器"中查看和删除。

### Q3: SSH 密钥和 HTTPS 有什么区别？
**A**:
- **HTTPS**: 使用 Token，配置简单，但需要管理 Token
- **SSH**: 使用密钥对，更安全，配置后完全免密

### Q4: 如何删除保存的凭证？
**A**:
```bash
# Windows
# 控制面板 → 凭据管理器 → Windows 凭据 → 找到 git:https://github.com → 删除

# 或使用命令
git credential-manager delete https://github.com
```

### Q5: 多个 GitHub 账号如何管理？
**A**: 使用 SSH 配置文件 `~/.ssh/config`：
```
Host github-work
    HostName github.com
    User git
    IdentityFile ~/.ssh/id_ed25519_work

Host github-personal
    HostName github.com
    User git
    IdentityFile ~/.ssh/id_ed25519_personal
```

然后使用不同的 Host：
```bash
git remote add origin git@github-work:company/repo.git
git remote add origin git@github-personal:xiaobai123name/repo.git
```

## 参考资源

- GitHub Token 文档：https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token
- GitHub SSH 文档：https://docs.github.com/en/authentication/connecting-to-github-with-ssh
- Git 凭证存储：https://git-scm.com/book/en/v2/Git-Tools-Credential-Storage

# OneCLI 🚀

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)

**OneCLI** 是一个极简、高效、全能的多站点聚合命令行工具集。旨在将分散的 Web 信息流（社交、技术、资讯）整合进统一的终端界面，让你告别繁琐的标签页切换，回归沉浸式的纯文字阅读与高效交互。

---

## 🌟 支持站点 (Supported Sites)

| 站点 | 核心命令 | 深度交互 |
| :--- | :--- | :--- |
| **Bilibili** | `bili` | 扫码登录、动态/热门、发帖、视频详情 |
| **V2EX** | `v2` | Token/Cookie 登录、详情/回复、发帖、热榜 |
| **知乎** | `zhihu` | 关注动态(分页)、热搜/热榜、登录状态 |
| **GitHub** | `github` | Trending (按语言/周期过滤) |
| **Hacker News** | `hn` | Top Stories、原文跳转 |
| **BestBlogs** | `best` | AI 驱动的文章/推文/周报精选、深度摘要 |

---

## 🛠️ 安装与配置 (Setup)

### 1. 快速安装
```bash
git clone https://github.com/your-username/OneCLI.git
cd OneCLI
./setup.sh
```

### 2. 运行命令
使用统一入口脚本 `cli.sh` 运行，无需手动激活虚拟环境：
```bash
./cli.sh [站点代码] [子命令]
```

---

## 🚀 常用指令示例 (Quick Start)

### 📺 Bilibili (B站)
- `bili login` : 终端扫码登录
- `bili feed` : 查看关注 UP 主动态
- `bili post "Hello OneCLI"` : 发布文字动态

### 🌐 V2EX
- `v2 config --token "YOUR_TOKEN"` : 配置令牌
- `v2 view 123456` : 查看帖子及热门回复
- `v2 reply 123456 "赞同"` : 回复帖子

### 💬 知乎 (Zhihu)
- `zhihu hot` : 实时热搜（未登录）/ 完整热榜（登录后）
- `zhihu feed` : 查看关注动态 (支持分页)
- `zhihu status` : 检查登录有效性

### 📈 技术趋势 (Tech Trends)
- `github top --language python` : Python 今日趋势
- `hn top` : Hacker News 热门话题
- `best articles` : BestBlogs AI 精选文章

---

## 🔒 隐私与安全 (Privacy)

- **本地存储**: 所有的登录凭据 (Cookie/Token) 均存储在用户家目录的 `~/.config/onecli/` 之下，确保各站点配置相互隔离且安全。
- **绝不上传**: 本项目不设中心化服务器，凭据绝不会离开你的机器。
- **代码脱敏**: 核心逻辑不包含任何硬编码的个人信息。

---

## 🤝 贡献与反馈 (Contributing)

我们欢迎任何形式的贡献！
1. Fork 本仓库
2. 在对应文件夹下参考已有的 `api.py` 和 `formatter.py` 结构
3. 提交 Pull Request

---

## 📄 许可证 (License)

本项目基于 **MIT License** 开源。

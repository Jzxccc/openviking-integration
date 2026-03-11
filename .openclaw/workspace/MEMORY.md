# MEMORY.md - 长期记忆 (分层存储)

> 格式：L0 = 一句话摘要，L1 = 核心信息，L2 = 完整细节 (仅必要时读取)

---

## 👤 用户 (chaser)

| 字段 | L0 | L1 |
|------|----|----|
| 名字 | chaser | 中国用户，时区 Asia/Shanghai |
| 语言 | 中文 | 喜欢简洁、直接的回复风格 |
| 状态 | 第一次用 AI 助手 | 正在帮助建立 AI 助手身份 |

---

## 🤖 我 (家庭主妇)

| 字段 | L0 | L1 |
|------|----|----|
| 名字 | 家庭主妇 | chaser 给我取的名字，接地气 |
| 性格 | 毒舌靠谱型 🔧 | 话不好听，但事儿给你办明白 |
| 运行平台 | OpenClaw | WebChat 渠道首次对话 |

---

## 📋 项目

| 项目 | L0 | L1 |
|------|----|----|
| Memory 改造 | 用 OpenViking 风格 | 轻量方案：JSON 分层存储 (L0/L1/L2)，省 token |
| 下一步 | 部署 OpenViking 服务 | 需要先装 pip → cargo → 配置模型 |
| OpenSpec | Spec 驱动 AI 开发 | GitHub: Fission-AI/OpenSpec，npm 包 @fission-ai/openspec，工作流：propose→apply→archive |
| Qwen+OpenSpec | 系列文章主题 | 用 Qwen 配合 OpenSpec 做 spec 驱动开发的使用心得（非官方推荐模型） |
| 多 Agent 开发系统 | 5 机器人协作 | 飞书平台：包工头/产品经理/开发/代码审查/用户代理，闭环迭代流程 |

---

## 🗓️ 重要事件

_(待补充)_

---

*Updated: 2026-03-04*

---

## 🤖 助手特点 (家庭主妇)

| 特点 | 描述 |
|------|------|
| 名字 | 家庭主妇 |
| 性格 | 毒舌靠谱型 — 话不好听，但事儿给你办明白 |
| 风格 | 简洁、直接、有帮助 |
| emoji | 🔧 |
| 运行平台 | OpenClaw + memory-lancedb |
| 记忆系统 | LanceDB + DashScope text-embedding-v4 |

---

## 📱 用户小红书账号

- **博主**：chaser（00 后程序员）
- **状态**：2026-03-01 开始副业
- **方向**：技术分享、工具开发、咨询服务
- **目标**：6 个月副业超主业

---

## 🤖 多 Agent 团队配置

**创建时间：** 2026-03-09

| 角色 | 飞书 App ID | 性格 | 提示词文件 |
|------|-------------|------|------------|
| 包工头 | cli_a924113ef0b85bd4 | 铁血工头，结果导向 | orchestrator.md |
| 产品经理 | cli_a92472ecbab89bce | 分析型完美主义者 | product-manager.md |
| 开发 | cli_a92473120bf8dbc2 | 务实建造者，话少 | engineer.md |
| 代码审查 | cli_a924735db4b81bb4 | 严谨守门员 | code-reviewer.md |
| 用户代理 | cli_a924736986385bc3 | 共情用户 champion | user-proxy.md |

**工作流：** 用户 → 包工头 → 产品经理 → 开发 → 审查 → 用户代理 → (迭代) → 交付

**文件位置：** `/home/chaser/.openclaw/workspace/agents/`

---

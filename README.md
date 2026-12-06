<div align="center">

# Omniprediction

简洁通用的群体智能引擎，预测万物
</br>
<em>A Simple and Universal Swarm Intelligence Engine, Predicting Anything</em>

[中文文档](./README.md) | [English](./README-EN.md)

</div>

## ⚡ 项目概述

**Omniprediction** 是一款基于多智能体技术的新一代 AI 预测引擎。通过提取现实世界的种子信息（如突发新闻、政策草案、金融信号），自动构建出高保真的平行数字世界。在此空间内，成千上万个具备独立人格、长期记忆与行为逻辑的智能体进行自由交互与社会演化。你可透过「上帝视角」动态注入变量，精准推演未来走向——**让未来在数字沙盘中预演，助决策在百战模拟后胜出**。

> 你只需：上传种子材料（数据分析报告或者有趣的小说故事），并用自然语言描述预测需求</br>
> Omniprediction 将返回：一份详尽的预测报告，以及一个可深度交互的高保真数字世界

## 📸 系统截图

<div align="center">
<table>
<tr>
<td><img src="./static/image/Screenshot/运行截图1.webp" alt="截图1" width="100%"/></td>
<td><img src="./static/image/Screenshot/运行截图2.webp" alt="截图2" width="100%"/></td>
</tr>
<tr>
<td><img src="./static/image/Screenshot/运行截图3.webp" alt="截图3" width="100%"/></td>
<td><img src="./static/image/Screenshot/运行截图4.webp" alt="截图4" width="100%"/></td>
</tr>
<tr>
<td><img src="./static/image/Screenshot/运行截图5.webp" alt="截图5" width="100%"/></td>
<td><img src="./static/image/Screenshot/运行截图6.webp" alt="截图6" width="100%"/></td>
</tr>
</table>
</div>

### 我的愿景

Omniprediction 致力于打造映射现实的群体智能镜像，通过捕捉个体互动引发的群体涌现，突破传统预测的局限：

- **于宏观**：我们是决策者的预演实验室，让政策与公关在零风险中试错
- **于微观**：我们是个人用户的创意沙盘，无论是推演小说结局还是探索脑洞，皆可有趣、好玩、触手可及

从严肃预测到趣味仿真，我们让每一个如果都能看见结果，让预测万物成为可能。

## 🔄 工作流程

1. **图谱构建**：现实种子提取 & 个体与群体记忆注入 & GraphRAG构建
2. **环境搭建**：实体关系抽取 & 人设生成 & 环境配置Agent注入仿真参数
3. **开始模拟**：双平台并行模拟 & 自动解析预测需求 & 动态更新时序记忆
4. **报告生成**：ReportAgent拥有丰富的工具集与模拟后环境进行深度交互
5. **深度互动**：与模拟世界中的任意一位进行对话 & 与ReportAgent进行对话

## 🚀 快速开始

### 源码部署

#### 前置要求

| 工具 | 版本要求 | 说明 | 安装检查 |
|------|---------|------|---------|
| **Node.js** | 20.19+ 或 22.12+ | 前端运行环境，包含 npm | `node -v` |
| **Python** | ≥3.11, ≤3.12 | 后端运行环境 | `python --version` |
| **uv** | 最新版 | Python 包管理器 | `uv --version` |

> `uv` 未安装？见 [uv 官方安装文档](https://docs.astral.sh/uv/getting-started/installation/)。

#### 1. 配置环境变量

```bash
# macOS / Linux / Git Bash
cp .env.example .env

# Windows CMD / PowerShell
copy .env.example .env
```

然后用编辑器打开 `.env` 填写密钥。

**必需的环境变量：**

```env
# LLM API配置（支持 OpenAI SDK 格式的任意 LLM API）
# 推荐使用阿里百炼平台qwen-plus模型：https://bailian.console.aliyun.com/
# 注意消耗较大，可先进行小于40轮的模拟尝试
LLM_API_KEY=your_api_key
LLM_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
LLM_MODEL_NAME=qwen-plus

# Zep Cloud 配置（必须先注册账号获取 Key，否则后端启动会直接退出）
ZEP_API_KEY=your_zep_api_key
```

> **关于 Zep**：Omniprediction 使用 [Zep Cloud](https://app.getzep.com/) 存储知识图谱与 Agent 记忆，**没有本地替代方案**。`ZEP_API_KEY` 缺失时后端会校验失败并退出。每月免费额度足以支撑小规模试跑。
>
> **可选配置 `LLM_BOOST_*`**：`.env.example` 中预置了 `LLM_BOOST_API_KEY=your_api_key_here` 等占位符，用于双平台并行时给 Reddit 分配第二个 LLM 服务商以提速。**如果不需要，请把这些行整段删除或注释掉**——只要 `LLM_BOOST_API_KEY` 非空，程序就会认为已配置加速模型并实际使用它，填入占位符会导致模拟启动后立即报错。

#### 2. 安装依赖

```bash
# 一键安装所有依赖（根目录 + 前端 + 后端）
npm run setup:all
```

或者分步安装：

```bash
# 安装 Node 依赖（根目录 + 前端）
npm run setup

# 安装 Python 依赖（后端，自动创建虚拟环境）
npm run setup:backend
```

> 首次执行 `uv sync` 需要联网下载依赖（含 `camel-oasis`、`zep-cloud` 等），耗时可能较久。

#### 3. 启动服务

```bash
# 同时启动前后端（在项目根目录执行）
npm run dev
```

**服务地址：**
- 前端：`http://localhost:3000`
- 后端 API：`http://localhost:5001`

**单独启动：**

```bash
npm run backend   # 仅启动后端
npm run frontend  # 仅启动前端
```

**首次运行排查：**

| 现象 | 原因与处理 |
|------|-----------|
| 后端启动即退出，终端打印「配置错误」 | `.env` 缺少 `LLM_API_KEY` 或 `ZEP_API_KEY` |
| `uv: command not found` | 未安装 uv，见上方安装链接 |
| 端口被占用 | 改 `FLASK_PORT`（后端）或 `frontend/vite.config.js` 的 `server.port` |
| 前端页面空白但接口正常 | 浏览器控制台查看是否有跨域/代理错误 |


## 📄 许可证

本项目采用 **AGPL-3.0** 许可证。详见 [LICENSE](./LICENSE) 文件。

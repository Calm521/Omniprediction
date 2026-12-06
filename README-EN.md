<div align="center">

# Omniprediction

简洁通用的群体智能引擎，预测万物
</br>
<em>A Simple and Universal Swarm Intelligence Engine, Predicting Anything</em>

[中文文档](./README.md) | [English](./README-EN.md)

</div>

## ⚡ Overview

**Omniprediction** is a next-generation AI prediction engine powered by multi-agent technology. By extracting seed information from the real world (such as breaking news, policy drafts, or financial signals), it automatically constructs a high-fidelity parallel digital world. Within this space, thousands of intelligent agents with independent personalities, long-term memory, and behavioral logic freely interact and undergo social evolution. You can inject variables dynamically from a "God's-eye view" to precisely deduce future trajectories — **rehearse the future in a digital sandbox, and win decisions after countless simulations**.

> You only need to: Upload seed materials (data analysis reports or interesting novel stories) and describe your prediction requirements in natural language</br>
> Omniprediction will return: A detailed prediction report and a deeply interactive high-fidelity digital world

## 📸 Screenshots

<div align="center">
<table>
<tr>
<td><img src="./static/image/Screenshot/运行截图1.webp" alt="Screenshot 1" width="100%"/></td>
<td><img src="./static/image/Screenshot/运行截图2.webp" alt="Screenshot 2" width="100%"/></td>
</tr>
<tr>
<td><img src="./static/image/Screenshot/运行截图3.webp" alt="Screenshot 3" width="100%"/></td>
<td><img src="./static/image/Screenshot/运行截图4.webp" alt="Screenshot 4" width="100%"/></td>
</tr>
<tr>
<td><img src="./static/image/Screenshot/运行截图5.webp" alt="Screenshot 5" width="100%"/></td>
<td><img src="./static/image/Screenshot/运行截图6.webp" alt="Screenshot 6" width="100%"/></td>
</tr>
</table>
</div>

### My Vision

Omniprediction is dedicated to creating a swarm intelligence mirror that maps reality. By capturing the collective emergence triggered by individual interactions, we break through the limitations of traditional prediction:

- **At the Macro Level**: We are a rehearsal laboratory for decision-makers, allowing policies and public relations to be tested at zero risk
- **At the Micro Level**: We are a creative sandbox for individual users — whether deducing novel endings or exploring imaginative scenarios, everything can be fun, playful, and accessible

From serious predictions to playful simulations, we let every "what if" see its outcome, making it possible to predict anything.

## 🔄 Workflow

1. **Graph Building**: Seed extraction & Individual/collective memory injection & GraphRAG construction
2. **Environment Setup**: Entity relationship extraction & Persona generation & Agent configuration injection
3. **Simulation**: Dual-platform parallel simulation & Auto-parse prediction requirements & Dynamic temporal memory updates
4. **Report Generation**: ReportAgent with rich toolset for deep interaction with post-simulation environment
5. **Deep Interaction**: Chat with any agent in the simulated world & Interact with ReportAgent

## 🚀 Quick Start

### Source Code Deployment

#### Prerequisites

| Tool | Version | Description | Check Installation |
|------|---------|-------------|-------------------|
| **Node.js** | 20.19+ or 22.12+ | Frontend runtime, includes npm | `node -v` |
| **Python** | ≥3.11, ≤3.12 | Backend runtime | `python --version` |
| **uv** | Latest | Python package manager | `uv --version` |

> `uv` not installed? See the [official installation guide](https://docs.astral.sh/uv/getting-started/installation/).

#### 1. Configure Environment Variables

```bash
# macOS / Linux / Git Bash
cp .env.example .env

# Windows CMD / PowerShell
copy .env.example .env
```

Then open `.env` in an editor and fill in the keys.

**Required Environment Variables:**

```env
# LLM API Configuration (supports any LLM API with OpenAI SDK format)
# Recommended: Alibaba Qwen-plus model via Bailian Platform: https://bailian.console.aliyun.com/
# High consumption, try simulations with fewer than 40 rounds first
LLM_API_KEY=your_api_key
LLM_BASE_URL=https://dashscope.aliyuncs.com/compatible-mode/v1
LLM_MODEL_NAME=qwen-plus

# Zep Cloud Configuration (register first to obtain a key, or the backend will refuse to start)
ZEP_API_KEY=your_zep_api_key
```

> **About Zep**: Omniprediction uses [Zep Cloud](https://app.getzep.com/) for knowledge graphs and agent memory. **There is no local alternative.** The backend validates `ZEP_API_KEY` at startup and exits if it is missing. The free monthly quota is enough for small trial runs.
>
> **Optional `LLM_BOOST_*` settings**: `.env.example` ships with placeholders such as `LLM_BOOST_API_KEY=your_api_key_here`, used to give the Reddit platform a second LLM provider during parallel simulation. **If you don't need it, delete or comment out that whole block** — as long as `LLM_BOOST_API_KEY` is non-empty, the program treats the boost model as configured and will use it. Leaving the placeholder in place makes the simulation fail right after startup.

#### 2. Install Dependencies

```bash
# One-click installation of all dependencies (root + frontend + backend)
npm run setup:all
```

Or install step by step:

```bash
# Install Node dependencies (root + frontend)
npm run setup

# Install Python dependencies (backend, auto-creates virtual environment)
npm run setup:backend
```

> The first `uv sync` downloads dependencies (`camel-oasis`, `zep-cloud`, etc.) and may take a while.

#### 3. Start Services

```bash
# Start both frontend and backend (run from project root)
npm run dev
```

**Service URLs:**
- Frontend: `http://localhost:3000`
- Backend API: `http://localhost:5001`

**Start Individually:**

```bash
npm run backend   # Start backend only
npm run frontend  # Start frontend only
```

**First-run troubleshooting:**

| Symptom | Cause / Fix |
|---------|-------------|
| Backend exits immediately with "配置错误" | `.env` is missing `LLM_API_KEY` or `ZEP_API_KEY` |
| `uv: command not found` | Install uv (link above) |
| Port already in use | Change `FLASK_PORT` (backend) or `server.port` in `frontend/vite.config.js` |
| Blank page but API works | Check browser console for CORS/proxy errors |


## 📄 License

This project is licensed under the **AGPL-3.0**. See the [LICENSE](./LICENSE) file for details.

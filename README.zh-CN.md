# OpenAgent

[English](README.md) · **简体中文** · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

[English](./README.md) | **简体中文** AI 驱动的全生命周期软件开发平台：FastAPI 后端（Agent 引擎 + 沙箱执行）+ Next.js Web 控制台（中英双语、暗色主题）。所有 Agent 操作在沙箱中执行（默认 Docker，也可 local）。

[English](./README.md) | **简体中文**

AI 驱动的全生命周期软件开发平台：FastAPI 后端（Agent 引擎 + 沙箱执行）+ Next.js Web 控制台（中英双语、暗色主题）。所有 Agent 操作在沙箱中执行（默认 Docker，也可 local）。

> 状态：开发中（`scaffold` 分支）。控制台不少页面目前展示的是前端内置的示例数据，尚未接入后端，详见[已知问题](#已知问题)。

- **Agent 引擎**（`backend/app/agent`）：ReAct 循环、任务规划、多 Agent 编排、模型路由、上下文管理、自愈、防幻觉校验、工具守卫、Computer Use。
- **Agent 工具**：文件操作、Git 操作、代码搜索、Shell 执行。
- **沙箱**（`backend/app/sandbox`）：Docker 沙箱、本地沙箱，由沙箱管理器统一调度。
- **协议**（`backend/app/protocols`）：JSON-RPC 2.0、MCP、AG-UI、A2A。
- **REST API**（FastAPI，37 个路由模块）：会话、Agent、工具、DeepWiki、CodeMap、知识库、Playbook、认证、事件流（SSE）、分析、自动化、Git、MCP 市场、DevBox、密钥、蓝图、技能、API Key、审计、仓库、记忆、PR 审查、通知、工作日志、组织、计费、批量会话、CI/CD、快照、调度、SSO、新手引导、安全、Codex 安全（SAST / SCA / 密钥检测 / 许可证 / IaC / SBOM）、评测、Computer Use。
- **Web 控制台**（`frontend`）：Next.js 14 + TailwindCSS + next-intl（默认中文，可切英文）。
- **命令行**（`cli/openagent_cli.py`）：`init`、`start`、`session new|list|logs`、`handoff`、`status`、`deploy`、`test`、`review`、`config`。
- **桌面端**（`desktop`）：Tauri 2 工程（未验证，见已知问题）。

以下截图均为本地实际运行（`uvicorn` 后端 + `next dev` 前端）后用无头 Chromium 以 1440×900 截取。

## 界面截图

![首页](docs/screenshots/home.png)

*首页*

![会话](docs/screenshots/sessions.png)

*会话*

![CodeMap](docs/screenshots/codemap.png)

*CodeMap*

![知识库](docs/screenshots/knowledge.png)

*知识库*

![分析](docs/screenshots/analytics.png)

*分析*

![设置](docs/screenshots/settings.png)

*设置*

## 功能特性

- **Agent 引擎**（`backend/app/agent`）：ReAct 循环、任务规划、多 Agent 编排、模型路由、上下文管理、自愈、防幻觉校验、工具守卫、Computer Use。
- **Agent 工具**：文件操作、Git 操作、代码搜索、Shell 执行。
- **沙箱**（`backend/app/sandbox`）：Docker 沙箱、本地沙箱，由沙箱管理器统一调度。
- **协议**（`backend/app/protocols`）：JSON-RPC 2.0、MCP、AG-UI、A2A。
- **REST API**（FastAPI，37 个路由模块）：会话、Agent、工具、DeepWiki、CodeMap、知识库、Playbook、认证、事件流（SSE）、分析、自动化、Git、MCP 市场、DevBox、密钥、蓝图、技能、API Key、审计、仓库、记忆、PR 审查、通知、工作日志、组织、计费、批量会话、CI/CD、快照、调度、SSO、新手引导、安全、Codex 安全（SAST / SCA / 密钥检测 / 许可证 / IaC / SBOM）、评测、Computer Use。
- **Web 控制台**（`frontend`）：Next.js 14 + TailwindCSS + next-intl（默认中文，可切英文）。
- **命令行**（`cli/openagent_cli.py`）：`init`、`start`、`session new|list|logs`、`handoff`、`status`、`deploy`、`test`、`review`、`config`。
- **桌面端**（`desktop`）：Tauri 2 工程（未验证，见已知问题）。

## 运行环境

| 层 | 技术 |
| --- | --- |
| 后端 | Python 3.12、FastAPI 0.115、SQLAlchemy 2、Alembic、Pydantic Settings、sse-starlette、OpenAI SDK、tiktoken、tree-sitter |
| 数据库 | 默认 SQLite（`sqlite:///./openagent.db`）；Docker Compose 中为 PostgreSQL 16 |
| 前端 | Next.js 14、React 18、TypeScript、TailwindCSS 3、next-intl、next-themes、lucide-react |
| 桌面 | Tauri 2 |
| 测试 / CI | pytest（153 个用例）、ruff、GitHub Actions |

## 配置

复制 `.env.example` 为 `.env`。主要变量：

| 变量 | 说明 |
| --- | --- |
| `DATABASE_URL` | 数据库地址（后端默认 `sqlite:///./openagent.db`） |
| `LLM_PROVIDER`、`LLM_MODEL` | `openai` / `deepseek` / `qwen` / `anthropic` / `ollama` 及模型名 |
| `OPENAI_API_KEY`、`DEEPSEEK_API_KEY`、`QWEN_API_KEY`、`ANTHROPIC_API_KEY`、`OLLAMA_BASE_URL` | 各模型服务的密钥 / 地址 |
| `SANDBOX_TYPE` | `docker` 或 `local` |
| `SANDBOX_DOCKER_IMAGE`、`SANDBOX_CPU_LIMIT`、`SANDBOX_MEMORY_LIMIT`、`SANDBOX_TIMEOUT` | 沙箱资源限制 |
| `MCP_ENABLED`、`AGUI_ENABLED` | 协议开关 |
| `NEXT_PUBLIC_API_URL` | 前端访问的后端地址（默认 `http://localhost:8000`） |
| `NEXT_PUBLIC_DEFAULT_LOCALE` | 界面默认语言（`zh`） |
| `SECRET_KEY`、`CORS_ORIGINS` | 安全配置，生产环境务必修改 `SECRET_KEY` |

重要：后端（`backend/app/core/config.py`、`services/llm_service.py`）实际读取的是 **`LLM_API_KEY`** 和 `LLM_BASE_URL`；`.env.example` 里按厂商区分的 `OPENAI_API_KEY`、`DEEPSEEK_API_KEY` 等后端代码并不读取。请在 `.env` 中设置 `LLM_API_KEY`，否则 LLM 服务以 Mock 模式运行（返回「[Mock模式] 请配置 LLM_API_KEY …」）。

## 贡献

欢迎通过 Issue 和 Pull Request 参与，详见 [CONTRIBUTING.md](CONTRIBUTING.md)。安全问题请按 [SECURITY.md](SECURITY.md) 私下报告。参与时请遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 安全

请通过 [GitHub Security Advisories](https://github.com/gatesenman/openagent/security/advisories/new) 私下报告安全漏洞，不要在公开 Issue 中报告。详见 [SECURITY.md](SECURITY.md)。

## 许可证

本项目使用 MIT 许可证。详见 [LICENSE](LICENSE) 文件。

## 版本检查与更新

- **当前版本**：见本仓库 `package.json` / `VERSION` / 应用关于对话框中的版本号。
- **检查最新版**：打开 [GitHub Releases](https://github.com/gatesenman/openagent/releases/latest)，或在桌面应用中使用 **帮助 → 检查更新…**（若提供）。
- **在线更新**：桌面安装版可从关于/帮助入口下载最新 Release 安装包并打开安装；库与 CLI 请使用对应包管理器或 `git pull` 后按文档重新安装。
- **命令行检查（可选）**：

```bash
curl -s https://api.github.com/repos/gatesenman/openagent/releases/latest | python3 -c "import sys,json; d=json.load(sys.stdin); print(d.get('tag_name'), d.get('html_url'))"
```

## 版权说明

Copyright © 2026 gaosichun540（ken · https://x.com/gaosichun540）


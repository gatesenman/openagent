# OpenAgent

**English** · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

**English** | [简体中文](./README.zh-CN.md) AI-driven, full-lifecycle software development platform: a FastAPI backend with an agent engine and sandboxed execution, plus a Next.js web console (Chinese/English UI, dark theme).

**English** | [简体中文](./README.zh-CN.md)

AI-driven, full-lifecycle software development platform: a FastAPI backend with an agent engine and sandboxed execution, plus a Next.js web console (Chinese/English UI, dark theme). Agents run inside a sandbox (Docker by default, or local).

> Status: active development (`scaffold` branch). Many console pages currently render built-in sample data rather than live backend data; see [Known issues](#known-issues).

## Screenshots

![Home](docs/screenshots/home.png)

*Home*

![Sessions](docs/screenshots/sessions.png)

*Sessions*

![CodeMap](docs/screenshots/codemap.png)

*CodeMap*

![Knowledge](docs/screenshots/knowledge.png)

*Knowledge*

![Analytics](docs/screenshots/analytics.png)

*Analytics*

![Settings](docs/screenshots/settings.png)

*Settings*

## Features

- **Agent engine** (`backend/app/agent`): ReAct loop, task planner, multi-agent orchestration, model router, context manager, self-healing, anti-hallucination validators, tool guard, computer use.
- **Agent tools**: file operations, git operations, code search, shell execution.
- **Sandboxes** (`backend/app/sandbox`): Docker sandbox and local sandbox behind a sandbox manager.
- **Protocols** (`backend/app/protocols`): JSON-RPC 2.0, MCP, AG-UI, A2A.
- **REST API** (FastAPI, 37 routers): sessions, agents, tools, DeepWiki, CodeMap, knowledge, playbooks, auth, events (SSE), analytics, automations, git, MCP marketplace, devbox, secrets, blueprints, skills, API keys, audit, repos, memory, PR review, notifications, worklog, orgs, billing, batch sessions, CI/CD, snapshots, schedules, SSO, onboarding, security, Codex security (SAST / SCA / secret detection / license / IaC / SBOM), evaluation, computer use.
- **Web console** (`frontend`): Next.js 14 + TailwindCSS + next-intl (Chinese by default, English available).
- **CLI** (`cli/openagent_cli.py`): `init`, `start`, `session new|list|logs`, `handoff`, `status`, `deploy`, `test`, `review`, `config`.
- **Desktop shell** (`desktop`): Tauri 2 project (not verified, see Known issues).

## Requirements

| Layer | Stack |
| --- | --- |
| Backend | Python 3.12, FastAPI 0.115, SQLAlchemy 2, Alembic, Pydantic Settings, sse-starlette, OpenAI SDK, tiktoken, tree-sitter |
| Database | SQLite by default (`sqlite:///./openagent.db`); PostgreSQL 16 in Docker Compose |
| Frontend | Next.js 14, React 18, TypeScript, TailwindCSS 3, next-intl, next-themes, lucide-react |
| Desktop | Tauri 2 |
| Tests / CI | pytest (153 tests), ruff, GitHub Actions |

## Configuration

Copy `.env.example` to `.env`. Main variables:

| Variable | Purpose |
| --- | --- |
| `DATABASE_URL` | Database URL (backend default: `sqlite:///./openagent.db`) |
| `LLM_PROVIDER`, `LLM_MODEL` | `openai` / `deepseek` / `qwen` / `anthropic` / `ollama`, and model name |
| `OPENAI_API_KEY`, `DEEPSEEK_API_KEY`, `QWEN_API_KEY`, `ANTHROPIC_API_KEY`, `OLLAMA_BASE_URL` | Provider credentials / endpoints |
| `SANDBOX_TYPE` | `docker` or `local` |
| `SANDBOX_DOCKER_IMAGE`, `SANDBOX_CPU_LIMIT`, `SANDBOX_MEMORY_LIMIT`, `SANDBOX_TIMEOUT` | Sandbox limits |
| `MCP_ENABLED`, `AGUI_ENABLED` | Protocol switches |
| `NEXT_PUBLIC_API_URL` | Backend URL used by the frontend (default `http://localhost:8000`) |
| `NEXT_PUBLIC_DEFAULT_LOCALE` | UI default locale (`zh`) |
| `SECRET_KEY`, `CORS_ORIGINS` | Security settings — change `SECRET_KEY` in production |

Important: the backend (`backend/app/core/config.py`, `services/llm_service.py`) actually reads **`LLM_API_KEY`** and `LLM_BASE_URL`; the per-provider keys in `.env.example` (`OPENAI_API_KEY`, `DEEPSEEK_API_KEY`, …) are not read by the backend code. Set `LLM_API_KEY` in `.env`. Without it the LLM service runs in mock mode (`[Mock模式] 请配置 LLM_API_KEY …`).

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). Please report security issues privately as described in [SECURITY.md](SECURITY.md), and follow [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) when participating.

## Security

Please report vulnerabilities privately via [GitHub Security Advisories](https://github.com/gatesenman/openagent/security/advisories/new). Do not open public issues for security reports. See [SECURITY.md](SECURITY.md).

## License

This project is licensed under the MIT license. See the [LICENSE](LICENSE) file for details.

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


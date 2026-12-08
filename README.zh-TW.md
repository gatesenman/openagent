# OpenAgent

[English](README.md) · [简体中文](README.zh-CN.md) · **繁體中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

[English](./README.md) | **簡體中文** AI 驅動的全生命周期軟體開發平臺：FastAPI 後端（Agent 引擎 + 沙箱執行）+ Next.js Web 控制臺（中英雙語、暗色主題）。所有 Agent 操作在沙箱中執行（預設 Docker，也可 local）。

[English](./README.md) | **簡體中文**

AI 驅動的全生命周期軟體開發平臺：FastAPI 後端（Agent 引擎 + 沙箱執行）+ Next.js Web 控制臺（中英雙語、暗色主題）。所有 Agent 操作在沙箱中執行（預設 Docker，也可 local）。

> 狀態：開發中（`scaffold` 分支）。控制臺不少頁面目前展示的是前端內建的示例資料，尚未接入後端，詳見[已知問題](#已知問題)。

- **Agent 引擎**（`backend/app/agent`）：ReAct 循環、任務規劃、多 Agent 編排、模型路由、上下文管理、自愈、防幻覺校驗、工具守衛、Computer Use。
- **Agent 工具**：文件操作、Git 操作、程式碼搜尋、Shell 執行。
- **沙箱**（`backend/app/sandbox`）：Docker 沙箱、本地沙箱，由沙箱管理器統一調度。
- **協議**（`backend/app/protocols`）：JSON-RPC 2.0、MCP、AG-UI、A2A。
- **REST API**（FastAPI，37 個路由模塊）：會話、Agent、工具、DeepWiki、CodeMap、知識庫、Playbook、認證、事件流（SSE）、分析、自動化、Git、MCP 市場、DevBox、密鑰、藍圖、技能、API Key、審計、倉庫、記憶、PR 審查、通知、工作日誌、組織、計費、批量會話、CI/CD、快照、調度、SSO、新手引導、安全、Codex 安全（SAST / SCA / 密鑰檢測 / 許可證 / IaC / SBOM）、評測、Computer Use。
- **Web 控制臺**（`frontend`）：Next.js 14 + TailwindCSS + next-intl（預設中文，可切英文）。
- **命令行**（`cli/openagent_cli.py`）：`init`、`start`、`session new|list|logs`、`handoff`、`status`、`deploy`、`test`、`review`、`config`。
- **桌面端**（`desktop`）：Tauri 2 工程（未驗證，見已知問題）。

以下截圖均爲本地實際運行（`uvicorn` 後端 + `next dev` 前端）後用無頭 Chromium 以 1440×900 截取。

## 介面截圖

![首頁](docs/screenshots/home.png)

*首頁*

![會話](docs/screenshots/sessions.png)

*會話*

![CodeMap](docs/screenshots/codemap.png)

*CodeMap*

![知識庫](docs/screenshots/knowledge.png)

*知識庫*

![分析](docs/screenshots/analytics.png)

*分析*

![設定](docs/screenshots/settings.png)

*設定*

## 功能特色

- **Agent 引擎**（`backend/app/agent`）：ReAct 循環、任務規劃、多 Agent 編排、模型路由、上下文管理、自愈、防幻覺校驗、工具守衛、Computer Use。
- **Agent 工具**：文件操作、Git 操作、程式碼搜尋、Shell 執行。
- **沙箱**（`backend/app/sandbox`）：Docker 沙箱、本地沙箱，由沙箱管理器統一調度。
- **協議**（`backend/app/protocols`）：JSON-RPC 2.0、MCP、AG-UI、A2A。
- **REST API**（FastAPI，37 個路由模塊）：會話、Agent、工具、DeepWiki、CodeMap、知識庫、Playbook、認證、事件流（SSE）、分析、自動化、Git、MCP 市場、DevBox、密鑰、藍圖、技能、API Key、審計、倉庫、記憶、PR 審查、通知、工作日誌、組織、計費、批量會話、CI/CD、快照、調度、SSO、新手引導、安全、Codex 安全（SAST / SCA / 密鑰檢測 / 許可證 / IaC / SBOM）、評測、Computer Use。
- **Web 控制臺**（`frontend`）：Next.js 14 + TailwindCSS + next-intl（預設中文，可切英文）。
- **命令行**（`cli/openagent_cli.py`）：`init`、`start`、`session new|list|logs`、`handoff`、`status`、`deploy`、`test`、`review`、`config`。
- **桌面端**（`desktop`）：Tauri 2 工程（未驗證，見已知問題）。

## 執行環境

| 層 | 技術 |
| --- | --- |
| 後端 | Python 3.12、FastAPI 0.115、SQLAlchemy 2、Alembic、Pydantic Settings、sse-starlette、OpenAI SDK、tiktoken、tree-sitter |
| 資料庫 | 預設 SQLite（`sqlite:///./openagent.db`）；Docker Compose 中爲 PostgreSQL 16 |
| 前端 | Next.js 14、React 18、TypeScript、TailwindCSS 3、next-intl、next-themes、lucide-react |
| 桌面 | Tauri 2 |
| 測試 / CI | pytest（153 個用例）、ruff、GitHub Actions |

## 設定

複製 `.env.example` 爲 `.env`。主要變量：

| 變量 | 說明 |
| --- | --- |
| `DATABASE_URL` | 資料庫地址（後端預設 `sqlite:///./openagent.db`） |
| `LLM_PROVIDER`、`LLM_MODEL` | `openai` / `deepseek` / `qwen` / `anthropic` / `ollama` 及模型名 |
| `OPENAI_API_KEY`、`DEEPSEEK_API_KEY`、`QWEN_API_KEY`、`ANTHROPIC_API_KEY`、`OLLAMA_BASE_URL` | 各模型服務的密鑰 / 地址 |
| `SANDBOX_TYPE` | `docker` 或 `local` |
| `SANDBOX_DOCKER_IMAGE`、`SANDBOX_CPU_LIMIT`、`SANDBOX_MEMORY_LIMIT`、`SANDBOX_TIMEOUT` | 沙箱資源限制 |
| `MCP_ENABLED`、`AGUI_ENABLED` | 協議開關 |
| `NEXT_PUBLIC_API_URL` | 前端訪問的後端地址（預設 `http://localhost:8000`） |
| `NEXT_PUBLIC_DEFAULT_LOCALE` | 介面預設語言（`zh`） |
| `SECRET_KEY`、`CORS_ORIGINS` | 安全配置，生產環境務必修改 `SECRET_KEY` |

重要：後端（`backend/app/core/config.py`、`services/llm_service.py`）實際讀取的是 **`LLM_API_KEY`** 和 `LLM_BASE_URL`；`.env.example` 裏按廠商區分的 `OPENAI_API_KEY`、`DEEPSEEK_API_KEY` 等後端程式碼並不讀取。請在 `.env` 中設定 `LLM_API_KEY`，否則 LLM 服務以 Mock 模式運行（返回「[Mock模式] 請配置 LLM_API_KEY …」）。

## 貢獻

歡迎透過 Issue 和 Pull Request 參與，詳見 [CONTRIBUTING.md](CONTRIBUTING.md)。安全問題請按 [SECURITY.md](SECURITY.md) 私下回報。參與時請遵守 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。

## 安全性

請透過 [GitHub Security Advisories](https://github.com/gatesenman/openagent/security/advisories/new) 私下回報安全漏洞，不要在公開 Issue 中回報。詳見 [SECURITY.md](SECURITY.md)。

## 授權條款

本專案使用 MIT 授權條款。詳見 [LICENSE](LICENSE) 檔案。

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


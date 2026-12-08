# OpenAgent

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Español** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

**English** | [简体中文](./README.zh-CN.md) Plataforma de desarrollo de software de ciclo de vida completo impulsada por IA: un servidor FastAPI con un motor de agentes y ejecución en entorno aislado, más una consola web Next.js (IU en chino/inglés, tema oscuro).

**English** | [简体中文](./README.zh-CN.md)

Plataforma de desarrollo de software de ciclo de vida completo impulsada por IA: un servidor FastAPI con un motor de agentes y ejecución en entorno aislado, más una consola web Next.js (IU en chino/inglés, tema oscuro). Los agentes se ejecutan dentro de un entorno aislado (Docker por defecto, o local).

> Estado: desarrollo activo (rama `scaffold`). Muchas páginas de la consola renderizan actualmente datos de ejemplo integrados en lugar de datos en vivo del servidor; véase [Problemas conocidos](#known-issues).

## Capturas de pantalla

![Inicio](docs/screenshots/home.png)

*Inicio*

![Sesiones](docs/screenshots/sessions.png)

*Sesiones*

![CodeMap](docs/screenshots/codemap.png)

*CodeMap*

![Conocimiento](docs/screenshots/knowledge.png)

*Conocimiento*

![Analítica](docs/screenshots/analytics.png)

*Analítica*

![Ajustes](docs/screenshots/settings.png)

*Ajustes*

## Funciones

- **Motor de agentes** (`backend/app/agent`): bucle ReAct, planificador de tareas, orquestación multiagente, enrutador de modelos, gestor de contexto, autocorrección, validadores anti-alucinación, guarda de herramientas, uso del ordenador.
- **Herramientas del agente**: archivos, git, búsqueda de código y ejecución en el shell.
- **Entornos aislados** (`backend/app/sandbox`): entorno aislado Docker y entorno aislado local detrás de un administrador de entornos aislados.
- **Protocolos** (`backend/app/protocols`): JSON-RPC 2.0, MCP, AG-UI, A2A.
- **API REST** (FastAPI, 37 enrutadores): sesiones, agentes, herramientas, DeepWiki, CodeMap, conocimiento, playbooks, autenticación, eventos (SSE), analítica, automatizaciones, git, mercado MCP, devbox, secretos, planos, habilidades, claves de API, auditoría, repositorios, memoria, revisión de PR, notificaciones, registro de trabajo, organizaciones, facturación, sesiones por lotes, CI/CD, instantáneas, programaciones, SSO, incorporación, seguridad, seguridad Codex (SAST / SCA / detección de secretos / licencia / IaC / SBOM), evaluación, uso del ordenador.
- **Consola web** (`frontend`): Next.js 14 + TailwindCSS + next-intl (chino por defecto, inglés disponible).
- **CLI** (`cli/openagent_cli.py`): `init`, `start`, `session new|list|logs`, `handoff`, `status`, `deploy`, `test`, `review`, `config`.
- **Shell de escritorio** (`desktop`): proyecto Tauri 2 (no verificado; véanse los problemas conocidos).

## Requisitos

| Capa | Conjunto |
| --- | --- |
| Servidor | Python 3.12, FastAPI 0.115, SQLAlchemy 2, Alembic, Pydantic Settings, sse-starlette, SDK de OpenAI, tiktoken, tree-sitter |
| Base de datos | SQLite por defecto (`sqlite:///./openagent.db`); PostgreSQL 16 en Docker Compose |
| Front-end | Next.js 14, React 18, TypeScript, TailwindCSS 3, next-intl, next-themes, lucide-react |
| Escritorio | Tauri 2 |
| Pruebas / CI | pytest (153 pruebas), ruff, GitHub Actions |

## Configuración

Copie `.env.example` a `.env`. Variables principales:

| Variable | Propósito |
| --- | --- |
| `DATABASE_URL` | URL de la base de datos (por defecto del servidor: `sqlite:///./openagent.db`) |
| `LLM_PROVIDER`, `LLM_MODEL` | `openai` / `deepseek` / `qwen` / `anthropic` / `ollama`, y el nombre del modelo |
| `OPENAI_API_KEY`, `DEEPSEEK_API_KEY`, `QWEN_API_KEY`, `ANTHROPIC_API_KEY`, `OLLAMA_BASE_URL` | Credenciales / extremos del proveedor |
| `SANDBOX_TYPE` | `docker` o `local` |
| `SANDBOX_DOCKER_IMAGE`, `SANDBOX_CPU_LIMIT`, `SANDBOX_MEMORY_LIMIT`, `SANDBOX_TIMEOUT` | Límites del entorno aislado |
| `MCP_ENABLED`, `AGUI_ENABLED` | Interruptores de protocolo |
| `NEXT_PUBLIC_API_URL` | URL del servidor usada por el front-end (por defecto `http://localhost:8000`) |
| `NEXT_PUBLIC_DEFAULT_LOCALE` | Configuración regional por defecto de la IU (`zh`) |
| `SECRET_KEY`, `CORS_ORIGINS` | Ajustes de seguridad — cambie `SECRET_KEY` en producción |

Importante: el servidor (`backend/app/core/config.py`, `services/llm_service.py`) en realidad lee **`LLM_API_KEY`** y `LLM_BASE_URL`; las claves por proveedor en `.env.example` (`OPENAI_API_KEY`, `DEEPSEEK_API_KEY`, …) no las lee el código del servidor. Establezca `LLM_API_KEY` en `.env`. Sin ella, el servicio LLM corre en modo de simulación (`[Mock模式] 请配置 LLM_API_KEY …`).

## Contribuir

Se aceptan incidencias y solicitudes de incorporación. Consulte [CONTRIBUTING.md](CONTRIBUTING.md). Si existe [SECURITY.md](SECURITY.md), informe los problemas de seguridad en privado según ese documento, y siga [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) al participar.

## Licencia

Este repositorio no incluye un archivo LICENSE, por lo que la licencia no está especificada.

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


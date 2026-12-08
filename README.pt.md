# OpenAgent

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Português** · [Русский](README.ru.md)

**English** | [简体中文](./README.zh-CN.md) Plataforma de desenvolvimento de software de ciclo de vida completo impulsionada por IA: um servidor FastAPI com um motor de agentes e execução isolada, mais uma consola web Next.js (IU em chinês/inglês, tema escuro).

**English** | [简体中文](./README.zh-CN.md)

Plataforma de desenvolvimento de software de ciclo de vida completo impulsionada por IA: um servidor FastAPI com um motor de agentes e execução isolada, mais uma consola web Next.js (IU em chinês/inglês, tema escuro). Os agentes correm dentro de um isolamento (Docker por predefinição, ou local).

> Estado: desenvolvimento ativo (ramo `scaffold`). Muitas páginas da consola renderizam atualmente dados de exemplo integrados em vez de dados em direto do servidor; ver [Problemas conhecidos](#known-issues).

## Capturas de ecrã

![Início](docs/screenshots/home.png)

*Início*

![Sessões](docs/screenshots/sessions.png)

*Sessões*

![CodeMap](docs/screenshots/codemap.png)

*CodeMap*

![Conhecimento](docs/screenshots/knowledge.png)

*Conhecimento*

![Análises](docs/screenshots/analytics.png)

*Análises*

![Definições](docs/screenshots/settings.png)

*Definições*

## Funcionalidades

- **Motor de agentes** (`backend/app/agent`): ciclo ReAct, planeador de tarefas, orquestração multiagente, encaminhador de modelos, gestor de contexto, autocorreção, validadores anti-alucinação, guarda de ferramentas, utilização do computador.
- **Ferramentas do agente**: ficheiros, git, pesquisa de código e execução no shell.
- **Isolamentos** (`backend/app/sandbox`): isolamento Docker e isolamento local atrás de um gestor de isolamentos.
- **Protocolos** (`backend/app/protocols`): JSON-RPC 2.0, MCP, AG-UI, A2A.
- **API REST** (FastAPI, 37 routers): sessões, agentes, ferramentas, DeepWiki, CodeMap, conhecimento, playbooks, autenticação, eventos (SSE), analítica, automações, git, mercado MCP, devbox, segredos, planos, competências, chaves de API, auditoria, repositórios, memória, revisão de PR, notificações, registo de trabalho, organizações, faturação, sessões em lote, CI/CD, instantâneos, calendários, SSO, integração, segurança, segurança Codex (SAST / SCA / deteção de segredos / licença / IaC / SBOM), avaliação, utilização do computador.
- **Consola web** (`frontend`): Next.js 14 + TailwindCSS + next-intl (chinês por predefinição, inglês disponível).
- **CLI** (`cli/openagent_cli.py`): `init`, `start`, `session new|list|logs`, `handoff`, `status`, `deploy`, `test`, `review`, `config`.
- **Shell de ambiente de trabalho** (`desktop`): projeto Tauri 2 (não verificado; ver problemas conhecidos).

## Requisitos

| Camada | Conjunto |
| --- | --- |
| Servidor | Python 3.12, FastAPI 0.115, SQLAlchemy 2, Alembic, Pydantic Settings, sse-starlette, SDK OpenAI, tiktoken, tree-sitter |
| Base de dados | SQLite por predefinição (`sqlite:///./openagent.db`); PostgreSQL 16 no Docker Compose |
| Front-end | Next.js 14, React 18, TypeScript, TailwindCSS 3, next-intl, next-themes, lucide-react |
| Ambiente de trabalho | Tauri 2 |
| Testes / CI | pytest (153 testes), ruff, GitHub Actions |

## Configuração

Copie `.env.example` para `.env`. Variáveis principais:

| Variável | Finalidade |
| --- | --- |
| `DATABASE_URL` | URL da base de dados (predefinição do servidor: `sqlite:///./openagent.db`) |
| `LLM_PROVIDER`, `LLM_MODEL` | `openai` / `deepseek` / `qwen` / `anthropic` / `ollama`, e o nome do modelo |
| `OPENAI_API_KEY`, `DEEPSEEK_API_KEY`, `QWEN_API_KEY`, `ANTHROPIC_API_KEY`, `OLLAMA_BASE_URL` | Credenciais / extremos do fornecedor |
| `SANDBOX_TYPE` | `docker` ou `local` |
| `SANDBOX_DOCKER_IMAGE`, `SANDBOX_CPU_LIMIT`, `SANDBOX_MEMORY_LIMIT`, `SANDBOX_TIMEOUT` | Limites do isolamento |
| `MCP_ENABLED`, `AGUI_ENABLED` | Interruptores de protocolo |
| `NEXT_PUBLIC_API_URL` | URL do servidor usada pelo front-end (predefinição `http://localhost:8000`) |
| `NEXT_PUBLIC_DEFAULT_LOCALE` | Região predefinida da IU (`zh`) |
| `SECRET_KEY`, `CORS_ORIGINS` | Definições de segurança — altere `SECRET_KEY` em produção |

Importante: o servidor (`backend/app/core/config.py`, `services/llm_service.py`) lê de facto **`LLM_API_KEY`** e `LLM_BASE_URL`; as chaves por fornecedor em `.env.example` (`OPENAI_API_KEY`, `DEEPSEEK_API_KEY`, …) não são lidas pelo código do servidor. Defina `LLM_API_KEY` em `.env`. Sem ela, o serviço LLM corre em modo de simulação (`[Mock模式] 请配置 LLM_API_KEY …`).

## Contribuir

Issues e pull requests são bem-vindos. Consulte [CONTRIBUTING.md](CONTRIBUTING.md). Se existir [SECURITY.md](SECURITY.md), reporte problemas de segurança em privado conforme esse ficheiro, e siga [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) ao participar.

## Licença

Este repositório não inclui um ficheiro LICENSE, pelo que a licença não está especificada.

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


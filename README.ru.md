# OpenAgent

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · **Русский**

**English** | [简体中文](./README.zh-CN.md) Платформа разработки ПО полного жизненного цикла на базе ИИ: сервер FastAPI с движком агентов и выполнением в песочнице, плюс веб-консоль Next.js (интерфейс на китайском/английском, тёмная тема).

**English** | [简体中文](./README.zh-CN.md)

Платформа разработки ПО полного жизненного цикла на базе ИИ: сервер FastAPI с движком агентов и выполнением в песочнице, плюс веб-консоль Next.js (интерфейс на китайском/английском, тёмная тема). Агенты работают внутри песочницы (по умолчанию Docker или локально).

> Состояние: активная разработка (ветка `scaffold`). Многие страницы консоли сейчас показывают встроенные образцы, а не живые данные сервера; см. [Известные проблемы](#known-issues).

## Снимки экрана

![Главная](docs/screenshots/home.png)

*Главная*

![Сессии](docs/screenshots/sessions.png)

*Сессии*

![CodeMap](docs/screenshots/codemap.png)

*CodeMap*

![Знания](docs/screenshots/knowledge.png)

*Знания*

![Аналитика](docs/screenshots/analytics.png)

*Аналитика*

![Настройки](docs/screenshots/settings.png)

*Настройки*

## Возможности

- **Движок агентов** (`backend/app/agent`): цикл ReAct, планировщик задач, оркестрация нескольких агентов, маршрутизатор моделей, диспетчер контекста, самовосстановление, проверяющие против галлюцинаций, страж инструментов, использование компьютера.
- **Инструменты агента**: файлы, git, поиск по коду и выполнение в оболочке.
- **Песочницы** (`backend/app/sandbox`): песочница Docker и локальная песочница за диспетчером песочниц.
- **Протоколы** (`backend/app/protocols`): JSON-RPC 2.0, MCP, AG-UI, A2A.
- **REST API** (FastAPI, 37 маршрутизаторов): сессии, агенты, инструменты, DeepWiki, CodeMap, знания, сборники сценариев, аутентификация, события (SSE), аналитика, автоматизации, git, магазин MCP, devbox, секреты, чертежи, навыки, ключи API, аудит, репозитории, память, проверка PR, уведомления, журнал работы, организации, биллинг, пакетные сессии, CI/CD, снимки, расписания, SSO, онбординг, безопасность, безопасность Codex (SAST / SCA / обнаружение секретов / лицензия / IaC / SBOM), оценка, использование компьютера.
- **Веб-консоль** (`frontend`): Next.js 14 + TailwindCSS + next-intl (по умолчанию китайский, английский доступен).
- **CLI** (`cli/openagent_cli.py`): `init`, `start`, `session new|list|logs`, `handoff`, `status`, `deploy`, `test`, `review`, `config`.
- **Оболочка рабочего стола** (`desktop`): проект на Tauri 2 (не проверено, см. известные проблемы).

## Требования

| Слой | Стек |
| --- | --- |
| Сервер | Python 3.12, FastAPI 0.115, SQLAlchemy 2, Alembic, Pydantic Settings, sse-starlette, OpenAI SDK, tiktoken, tree-sitter |
| База данных | По умолчанию SQLite (`sqlite:///./openagent.db`); PostgreSQL 16 в Docker Compose |
| Интерфейс | Next.js 14, React 18, TypeScript, TailwindCSS 3, next-intl, next-themes, lucide-react |
| Рабочий стол | Tauri 2 |
| Тесты / CI | pytest (153 теста), ruff, GitHub Actions |

## Конфигурация

Скопируйте `.env.example` в `.env`. Основные переменные:

| Переменная | Назначение |
| --- | --- |
| `DATABASE_URL` | URL базы данных (по умолчанию сервера: `sqlite:///./openagent.db`) |
| `LLM_PROVIDER`, `LLM_MODEL` | `openai` / `deepseek` / `qwen` / `anthropic` / `ollama` и имя модели |
| `OPENAI_API_KEY`, `DEEPSEEK_API_KEY`, `QWEN_API_KEY`, `ANTHROPIC_API_KEY`, `OLLAMA_BASE_URL` | Учётные данные / конечные точки поставщика |
| `SANDBOX_TYPE` | `docker` или `local` |
| `SANDBOX_DOCKER_IMAGE`, `SANDBOX_CPU_LIMIT`, `SANDBOX_MEMORY_LIMIT`, `SANDBOX_TIMEOUT` | Пределы песочницы |
| `MCP_ENABLED`, `AGUI_ENABLED` | Переключатели протоколов |
| `NEXT_PUBLIC_API_URL` | URL сервера, который использует интерфейс (по умолчанию `http://localhost:8000`) |
| `NEXT_PUBLIC_DEFAULT_LOCALE` | Язык интерфейса по умолчанию (`zh`) |
| `SECRET_KEY`, `CORS_ORIGINS` | Параметры безопасности — в производственной среде смените `SECRET_KEY` |

Важно: сервер (`backend/app/core/config.py`, `services/llm_service.py`) на самом деле читает **`LLM_API_KEY`** и `LLM_BASE_URL`; ключи отдельных поставщиков в `.env.example` (`OPENAI_API_KEY`, `DEEPSEEK_API_KEY`, …) кодом сервера не читаются. Задайте `LLM_API_KEY` в `.env`. Без него служба LLM работает в режиме имитации (`[Mock模式] 请配置 LLM_API_KEY …`).

## Участие

Приветствуются обращения и запросы на слияние. См. [CONTRIBUTING.md](CONTRIBUTING.md). Если есть [SECURITY.md](SECURITY.md), сообщайте о проблемах безопасности конфиденциально по описанной там процедуре и соблюдайте [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Лицензия

В этом репозитории нет файла LICENSE, поэтому лицензия не указана.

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


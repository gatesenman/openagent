# OpenAgent

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · **Deutsch** · [Português](README.pt.md) · [Русский](README.ru.md)

**English** | [简体中文](./README.zh-CN.md) KI-gesteuerte Softwareentwicklungsplattform für den gesamten Lebenszyklus: ein FastAPI-Backend mit einer Agenten-Engine und Sandkastenausführung, plus eine Next.js-Webkonsole (chinesische/englische Oberfläche, dunkles Thema).

**English** | [简体中文](./README.zh-CN.md)

KI-gesteuerte Softwareentwicklungsplattform für den gesamten Lebenszyklus: ein FastAPI-Backend mit einer Agenten-Engine und Sandkastenausführung, plus eine Next.js-Webkonsole (chinesische/englische Oberfläche, dunkles Thema). Agenten laufen in einem Sandkasten (standardmäßig Docker oder lokal).

> Status: aktive Entwicklung (Zweig `scaffold`). Viele Konsolenseiten rendern derzeit eingebaute Beispieldaten statt live Backend-Daten; siehe [Bekannte Probleme](#known-issues).

## Screenshots

![Start](docs/screenshots/home.png)

*Start*

![Sitzungen](docs/screenshots/sessions.png)

*Sitzungen*

![CodeMap](docs/screenshots/codemap.png)

*CodeMap*

![Wissen](docs/screenshots/knowledge.png)

*Wissen*

![Analysen](docs/screenshots/analytics.png)

*Analysen*

![Einstellungen](docs/screenshots/settings.png)

*Einstellungen*

## Funktionen

- **Agentenmaschine** (`backend/app/agent`): ReAct-Schleife, Aufgabenplaner, Multi-Agenten-Orchestrierung, Modellrouter, Kontextverwaltung, Selbstheilung, Anti-Halluzinations-Prüfer, Werkzeugwächter, Computernutzung.
- **Agenten-Werkzeuge**: Dateioperationen, Git, Codesuche, Shell-Ausführung.
- **Sandkästen** (`backend/app/sandbox`): Docker-Sandkasten und lokaler Sandkasten hinter einem Sandkastenverwalter.
- **Protokolle** (`backend/app/protocols`): JSON-RPC 2.0, MCP, AG-UI, A2A.
- **REST-API** (FastAPI, 37 Router): Sitzungen, Agenten, Werkzeuge, DeepWiki, CodeMap, Wissen, Playbooks, Authentifizierung, Ereignisse (SSE), Analytik, Automatisierungen, git, MCP-Marktplatz, Devbox, Geheimnisse, Blaupausen, Fähigkeiten, API-Schlüssel, Prüfung, Repositories, Gedächtnis, PR-Prüfung, Benachrichtigungen, Arbeitsprotokoll, Organisationen, Abrechnung, Stapelsitzungen, CI/CD, Momentaufnahmen, Zeitpläne, SSO, Einführung, Sicherheit, Codex-Sicherheit (SAST / SCA / Geheimniserkennung / Lizenz / IaC / SBOM), Bewertung, Computernutzung.
- **Webkonsole** (`frontend`): Next.js 14 + TailwindCSS + next-intl (standardmäßig Chinesisch, Englisch verfügbar).
- **CLI** (`cli/openagent_cli.py`): `init`, `start`, `session new|list|logs`, `handoff`, `status`, `deploy`, `test`, `review`, `config`.
- **Desktop-Shell** (`desktop`): Tauri-2-Projekt (nicht verifiziert, siehe bekannte Probleme).

## Voraussetzungen

| Schicht | Bestand |
| --- | --- |
| Backend | Python 3.12, FastAPI 0.115, SQLAlchemy 2, Alembic, Pydantic Settings, sse-starlette, OpenAI-SDK, tiktoken, tree-sitter |
| Datenbank | Standardmäßig SQLite (`sqlite:///./openagent.db`); PostgreSQL 16 in Docker Compose |
| Front-End | Next.js 14, React 18, TypeScript, TailwindCSS 3, next-intl, next-themes, lucide-react |
| Desktop | Tauri 2 |
| Tests / CI | pytest (153 Tests), ruff, GitHub Actions |

## Konfiguration

Kopieren Sie `.env.example` nach `.env`. Wichtige Variablen:

| Variable | Zweck |
| --- | --- |
| `DATABASE_URL` | Datenbank-URL (Backend-Standard: `sqlite:///./openagent.db`) |
| `LLM_PROVIDER`, `LLM_MODEL` | `openai` / `deepseek` / `qwen` / `anthropic` / `ollama` und der Modellname |
| `OPENAI_API_KEY`, `DEEPSEEK_API_KEY`, `QWEN_API_KEY`, `ANTHROPIC_API_KEY`, `OLLAMA_BASE_URL` | Anbieteranmeldedaten / Endpunkte |
| `SANDBOX_TYPE` | `docker` oder `local` |
| `SANDBOX_DOCKER_IMAGE`, `SANDBOX_CPU_LIMIT`, `SANDBOX_MEMORY_LIMIT`, `SANDBOX_TIMEOUT` | Sandkastengrenzen |
| `MCP_ENABLED`, `AGUI_ENABLED` | Protokollschalter |
| `NEXT_PUBLIC_API_URL` | Vom Front-End verwendete Backend-URL (Standard `http://localhost:8000`) |
| `NEXT_PUBLIC_DEFAULT_LOCALE` | Standardgebietsschema der Oberfläche (`zh`) |
| `SECRET_KEY`, `CORS_ORIGINS` | Sicherheitseinstellungen — ändern Sie `SECRET_KEY` in der Produktion |

Wichtig: das Backend (`backend/app/core/config.py`, `services/llm_service.py`) liest tatsächlich **`LLM_API_KEY`** und `LLM_BASE_URL`; die anbieterspezifischen Schlüssel in `.env.example` (`OPENAI_API_KEY`, `DEEPSEEK_API_KEY`, …) werden vom Backend-Code nicht gelesen. Setzen Sie `LLM_API_KEY` in `.env`. Ohne sie läuft der LLM-Dienst im Simulationsmodus (`[Mock模式] 请配置 LLM_API_KEY …`).

## Mitwirken

Issues und Pull Requests sind willkommen. Siehe [CONTRIBUTING.md](CONTRIBUTING.md). Falls [SECURITY.md](SECURITY.md) vorhanden ist, melden Sie Sicherheitsprobleme vertraulich gemäß dieser Datei, und halten Sie sich beim Mitwirken an [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).

## Lizenz

Dieses Repository enthält keine LICENSE-Datei; die Lizenz ist daher nicht angegeben.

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


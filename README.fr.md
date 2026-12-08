# OpenAgent

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · **Français** · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

**English** | [简体中文](./README.zh-CN.md) Plateforme de développement logiciel à cycle de vie complet pilotée par l'IA : un serveur FastAPI avec un moteur d'agents et une exécution en bac à sable, plus une console web Next.js (IU chinois/anglais, thème sombre).

**English** | [简体中文](./README.zh-CN.md)

Plateforme de développement logiciel à cycle de vie complet pilotée par l'IA : un serveur FastAPI avec un moteur d'agents et une exécution en bac à sable, plus une console web Next.js (IU chinois/anglais, thème sombre). Les agents s'exécutent dans un bac à sable (Docker par défaut, ou local).

> État : développement actif (branche `scaffold`). De nombreuses pages de la console affichent actuellement des données d'exemple intégrées plutôt que des données serveur en direct ; voir [Problèmes connus](#known-issues).

## Captures d'écran

![Accueil](docs/screenshots/home.png)

*Accueil*

![Sessions](docs/screenshots/sessions.png)

*Sessions*

![CodeMap](docs/screenshots/codemap.png)

*CodeMap*

![Connaissances](docs/screenshots/knowledge.png)

*Connaissances*

![Analytique](docs/screenshots/analytics.png)

*Analytique*

![Paramètres](docs/screenshots/settings.png)

*Paramètres*

## Fonctionnalités

- **Moteur d'agents** (`backend/app/agent`) : boucle ReAct, planificateur de tâches, orchestration multi-agents, routeur de modèles, gestionnaire de contexte, auto-réparation, validateurs anti-hallucination, garde d'outils, utilisation de l'ordinateur.
- **Outils de l'agent** : fichiers, git, recherche de code et exécution de shell.
- **Bacs à sable** (`backend/app/sandbox`) : bac à sable Docker et bac à sable local derrière un gestionnaire de bacs à sable.
- **Protocoles** (`backend/app/protocols`) : JSON-RPC 2.0, MCP, AG-UI, A2A.
- **API REST** (FastAPI, 37 routeurs) : sessions, agents, outils, DeepWiki, CodeMap, connaissances, playbooks, authentification, événements (SSE), analytique, automatisations, git, place de marché MCP, devbox, secrets, plans, compétences, clés d'API, audit, dépôts, mémoire, relecture de PR, notifications, journal de travail, organisations, facturation, sessions par lots, CI/CD, instantanés, planifications, SSO, intégration, sécurité, sécurité Codex (SAST / SCA / détection de secrets / licence / IaC / SBOM), évaluation, utilisation de l'ordinateur.
- **Console web** (`frontend`) : Next.js 14 + TailwindCSS + next-intl (chinois par défaut, anglais disponible).
- **CLI** (`cli/openagent_cli.py`) : `init`, `start`, `session new|list|logs`, `handoff`, `status`, `deploy`, `test`, `review`, `config`.
- **Shell bureau** (`desktop`) : projet Tauri 2 (non vérifié, voir les problèmes connus).

## Prérequis

| Couche | Ensemble |
| --- | --- |
| Serveur | Python 3.12, FastAPI 0.115, SQLAlchemy 2, Alembic, Pydantic Settings, sse-starlette, SDK OpenAI, tiktoken, tree-sitter |
| Base de données | SQLite par défaut (`sqlite:///./openagent.db`) ; PostgreSQL 16 dans Docker Compose |
| Front-end | Next.js 14, React 18, TypeScript, TailwindCSS 3, next-intl, next-themes, lucide-react |
| Bureau | Tauri 2 |
| Tests / CI | pytest (153 tests), ruff, GitHub Actions |

## Configuration

Copiez `.env.example` vers `.env`. Variables principales :

| Variable | Objet |
| --- | --- |
| `DATABASE_URL` | URL de la base de données (défaut du serveur : `sqlite:///./openagent.db`) |
| `LLM_PROVIDER`, `LLM_MODEL` | `openai` / `deepseek` / `qwen` / `anthropic` / `ollama`, et le nom du modèle |
| `OPENAI_API_KEY`, `DEEPSEEK_API_KEY`, `QWEN_API_KEY`, `ANTHROPIC_API_KEY`, `OLLAMA_BASE_URL` | Identifiants / points d'accès du fournisseur |
| `SANDBOX_TYPE` | `docker` ou `local` |
| `SANDBOX_DOCKER_IMAGE`, `SANDBOX_CPU_LIMIT`, `SANDBOX_MEMORY_LIMIT`, `SANDBOX_TIMEOUT` | Plafonds du bac à sable |
| `MCP_ENABLED`, `AGUI_ENABLED` | Interrupteurs de protocole |
| `NEXT_PUBLIC_API_URL` | URL du serveur utilisée par le front-end (par défaut `http://localhost:8000`) |
| `NEXT_PUBLIC_DEFAULT_LOCALE` | Paramètre régional par défaut de l'IU (`zh`) |
| `SECRET_KEY`, `CORS_ORIGINS` | Réglages de sécurité — changez `SECRET_KEY` en production |

Important : le serveur (`backend/app/core/config.py`, `services/llm_service.py`) lit en réalité **`LLM_API_KEY`** et `LLM_BASE_URL` ; les clés par fournisseur dans `.env.example` (`OPENAI_API_KEY`, `DEEPSEEK_API_KEY`, …) ne sont pas lues par le code du serveur. Définissez `LLM_API_KEY` dans `.env`. Sans elle, le service LLM tourne en mode simulé (`[Mock模式] 请配置 LLM_API_KEY …`).

## Contribution

Les issues et les pull requests sont les bienvenues. Voir [CONTRIBUTING.md](CONTRIBUTING.md). Si [SECURITY.md](SECURITY.md) existe, signalez les problèmes de sécurité en privé selon ce document, et respectez [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) lorsque vous participez.

## Licence

Ce dépôt n'inclut pas de fichier LICENSE ; la licence n'est donc pas spécifiée.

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


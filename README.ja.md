# OpenAgent

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · **日本語** · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

**English** | [简体中文](./README.zh-CN.md) AI 駆動の、ライフサイクル全体を扱うソフトウェア開発プラットフォーム：エージェントエンジンとサンドボックス実行付きの FastAPI バックエンドと、Next.js Web コンソール（中国語 / 英語 UI、ダークテーマ）。

**English** | [简体中文](./README.zh-CN.md)

AI 駆動の、ライフサイクル全体を扱うソフトウェア開発プラットフォーム：エージェントエンジンとサンドボックス実行付きの FastAPI バックエンドと、Next.js Web コンソール（中国語 / 英語 UI、ダークテーマ）。エージェントはサンドボックス内で動きます（既定は Docker、またはローカル）。

> 状態：活発な開発（`scaffold` ブランチ）。コンソールの多くのページは現在、ライブのバックエンドデータではなく組み込みのサンプルデータを描画します。[既知の問題](#known-issues) を参照。

## スクリーンショット

![ホーム](docs/screenshots/home.png)

*ホーム*

![セッション](docs/screenshots/sessions.png)

*セッション*

![CodeMap](docs/screenshots/codemap.png)

*CodeMap*

![ナレッジ](docs/screenshots/knowledge.png)

*ナレッジ*

![分析](docs/screenshots/analytics.png)

*分析*

![設定](docs/screenshots/settings.png)

*設定*

## 機能

- **エージェントエンジン**（`backend/app/agent`）：ReAct ループ、タスクプランナー、複数エージェント編成、モデルルータ、コンテキスト管理、自己修復、幻覚防止バリデータ、ツールガード、コンピュータ操作。
- **エージェントツール**：ファイル操作、Git 操作、コード検索、シェル実行。
- **サンドボックス**（`backend/app/sandbox`）：サンドボックスマネージャ配下の Docker サンドボックスとローカルサンドボックス。
- **プロトコル**（`backend/app/protocols`）：JSON-RPC 2.0、MCP、AG-UI、A2A。
- **REST API**（FastAPI、37 ルーター）：セッション、エージェント、ツール、DeepWiki、CodeMap、知識、プレイブック、認証、イベント（SSE）、分析、自動化、git、MCP マーケットプレイス、devbox、秘密、ブループリント、スキル、API キー、監査、リポジトリ、記憶、PR レビュー、通知、作業ログ、組織、課金、一括セッション、CI/CD、スナップショット、スケジュール、SSO、オンボーディング、セキュリティ、Codex セキュリティ（SAST / SCA / 秘密検出 / ライセンス / IaC / SBOM）、評価、コンピュータ利用。
- **Web コンソール**（`frontend`）：Next.js 14 + TailwindCSS + next-intl（既定は中国語、英語も利用可）。
- **CLI**（`cli/openagent_cli.py`）：`init`、`start`、`session new|list|logs`、`handoff`、`status`、`deploy`、`test`、`review`、`config`。
- **デスクトップシェル**（`desktop`）：Tauri 2 プロジェクト（未検証。既知の問題を参照）。

## 動作環境

| 層 | 構成 |
| --- | --- |
| バックエンド | Python 3.12、FastAPI 0.115、SQLAlchemy 2、Alembic、Pydantic Settings、sse-starlette、OpenAI SDK、tiktoken、tree-sitter |
| データベース | 既定は SQLite（`sqlite:///./openagent.db`）。Docker Compose では PostgreSQL 16 |
| フロントエンド | Next.js 14、React 18、TypeScript、TailwindCSS 3、next-intl、next-themes、lucide-react |
| デスクトップ | Tauri 2 |
| 試験 / CI | pytest（153 試験）、ruff、GitHub Actions |

## 設定

`.env.example` を `.env` にコピーします。主な変数：

| 変数 | 用途 |
| --- | --- |
| `DATABASE_URL` | データベース URL（バックエンド既定：`sqlite:///./openagent.db`） |
| `LLM_PROVIDER`、`LLM_MODEL` | `openai` / `deepseek` / `qwen` / `anthropic` / `ollama`、およびモデル名 |
| `OPENAI_API_KEY`、`DEEPSEEK_API_KEY`、`QWEN_API_KEY`、`ANTHROPIC_API_KEY`、`OLLAMA_BASE_URL` | プロバイダの資格情報 / エンドポイント |
| `SANDBOX_TYPE` | `docker` または `local` |
| `SANDBOX_DOCKER_IMAGE`、`SANDBOX_CPU_LIMIT`、`SANDBOX_MEMORY_LIMIT`、`SANDBOX_TIMEOUT` | サンドボックスの上限 |
| `MCP_ENABLED`、`AGUI_ENABLED` | プロトコルのスイッチ |
| `NEXT_PUBLIC_API_URL` | フロントエンドが使うバックエンド URL（既定 `http://localhost:8000`） |
| `NEXT_PUBLIC_DEFAULT_LOCALE` | UI の既定ロケール（`zh`） |
| `SECRET_KEY`、`CORS_ORIGINS` | セキュリティ設定 — 本番では `SECRET_KEY` を変更してください |

重要：バックエンド（`backend/app/core/config.py`、`services/llm_service.py`）が実際に読むのは **`LLM_API_KEY`** と `LLM_BASE_URL` です。`.env.example` のプロバイダごとのキー（`OPENAI_API_KEY`、`DEEPSEEK_API_KEY`、…）はバックエンドコードでは読まれません。`.env` に `LLM_API_KEY` を設定してください。ないと LLM サービスはモックモードで動きます（`[Mock模式] 请配置 LLM_API_KEY …`）。

## 貢献

Issue とプルリクエストを歓迎します。詳細は [CONTRIBUTING.md](CONTRIBUTING.md) を参照してください。 [SECURITY.md](SECURITY.md) がある場合は、その手順に従ってセキュリティ問題を非公開で報告し、参加時は [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) を守ってください。

## ライセンス

このリポジトリには LICENSE ファイルがなく、ライセンスは未指定です。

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


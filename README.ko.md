# OpenAgent

[English](README.md) · [简体中文](README.zh-CN.md) · [繁體中文](README.zh-TW.md) · [日本語](README.ja.md) · **한국어** · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md)

**English** | [简体中文](./README.zh-CN.md) AI 기반의 전체 수명 주기 소프트웨어 개발 플랫폼: 에이전트 엔진과 샌드박스 실행이 있는 FastAPI 백엔드, 그리고 Next.js 웹 콘솔(중국어/영어 UI, 어두운 테마).

**English** | [简体中文](./README.zh-CN.md)

AI 기반의 전체 수명 주기 소프트웨어 개발 플랫폼: 에이전트 엔진과 샌드박스 실행이 있는 FastAPI 백엔드, 그리고 Next.js 웹 콘솔(중국어/영어 UI, 어두운 테마). 에이전트는 샌드박스 안에서 실행됩니다(기본은 Docker, 또는 로컬).

> 상태: 활발한 개발(`scaffold` 분기). 콘솔의 많은 페이지는 현재 실시간 백엔드 데이터가 아니라 내장 샘플 데이터를 렌더링합니다. [알려진 문제](#known-issues)를 보세요.

## 스크린샷

![홈](docs/screenshots/home.png)

*홈*

![세션](docs/screenshots/sessions.png)

*세션*

![CodeMap](docs/screenshots/codemap.png)

*CodeMap*

![지식](docs/screenshots/knowledge.png)

*지식*

![분석](docs/screenshots/analytics.png)

*분석*

![설정](docs/screenshots/settings.png)

*설정*

## 기능

- **에이전트 엔진**(`backend/app/agent`): ReAct 루프, 작업 플래너, 다중 에이전트 오케스트레이션, 모델 라우터, 컨텍스트 관리자, 자가 치유, 환각 방지 검증기, 도구 가드, 컴퓨터 사용.
- **에이전트 도구**: 파일 작업, git 작업, 코드 검색, 셸 실행.
- **샌드박스**(`backend/app/sandbox`): 샌드박스 관리자 아래의 Docker 샌드박스와 로컬 샌드박스.
- **프로토콜**(`backend/app/protocols`): JSON-RPC 2.0, MCP, AG-UI, A2A.
- **REST API**(FastAPI, 라우터 37개): 세션, 에이전트, 도구, DeepWiki, CodeMap, 지식, 플레이북, 인증, 이벤트(SSE), 분석, 자동화, git, MCP 마켓플레이스, devbox, 비밀, 청사진, 기술, API 키, 감사, 저장소, 메모리, PR 검토, 알림, 작업 로그, 조직, 결제, 일괄 세션, CI/CD, 스냅샷, 일정, SSO, 온보딩, 보안, Codex 보안(SAST / SCA / 비밀 탐지 / 라이선스 / IaC / SBOM), 평가, 컴퓨터 사용.
- **웹 콘솔**(`frontend`): Next.js 14 + TailwindCSS + next-intl(기본은 중국어, 영어도 사용 가능).
- **CLI**(`cli/openagent_cli.py`): `init`, `start`, `session new|list|logs`, `handoff`, `status`, `deploy`, `test`, `review`, `config`.
- **데스크톱 셸**(`desktop`): Tauri 2 프로젝트(검증되지 않음, 알려진 문제 참조).

## 요구 사항

| 계층 | 구성 |
| --- | --- |
| 백엔드 | Python 3.12, FastAPI 0.115, SQLAlchemy 2, Alembic, Pydantic Settings, sse-starlette, OpenAI SDK, tiktoken, tree-sitter |
| 데이터베이스 | 기본은 SQLite(`sqlite:///./openagent.db`). Docker Compose에서는 PostgreSQL 16 |
| 프론트엔드 | Next.js 14, React 18, TypeScript, TailwindCSS 3, next-intl, next-themes, lucide-react |
| 데스크톱 | Tauri 2 |
| 테스트 / CI | pytest(테스트 153개), ruff, GitHub Actions |

## 구성

`.env.example`을 `.env`로 복사하세요. 주요 변수:

| 변수 | 용도 |
| --- | --- |
| `DATABASE_URL` | 데이터베이스 URL(백엔드 기본: `sqlite:///./openagent.db`) |
| `LLM_PROVIDER`, `LLM_MODEL` | `openai` / `deepseek` / `qwen` / `anthropic` / `ollama`, 그리고 모델 이름 |
| `OPENAI_API_KEY`, `DEEPSEEK_API_KEY`, `QWEN_API_KEY`, `ANTHROPIC_API_KEY`, `OLLAMA_BASE_URL` | 제공자 자격 증명 / 끝점 |
| `SANDBOX_TYPE` | `docker` 또는 `local` |
| `SANDBOX_DOCKER_IMAGE`, `SANDBOX_CPU_LIMIT`, `SANDBOX_MEMORY_LIMIT`, `SANDBOX_TIMEOUT` | 샌드박스 한도 |
| `MCP_ENABLED`, `AGUI_ENABLED` | 프로토콜 스위치 |
| `NEXT_PUBLIC_API_URL` | 프론트엔드가 쓰는 백엔드 URL(기본 `http://localhost:8000`) |
| `NEXT_PUBLIC_DEFAULT_LOCALE` | UI 기본 로캘(`zh`) |
| `SECRET_KEY`, `CORS_ORIGINS` | 보안 설정 — 운영에서는 `SECRET_KEY`를 바꾸세요 |

중요: 백엔드(`backend/app/core/config.py`, `services/llm_service.py`)가 실제로 읽는 것은 **`LLM_API_KEY`**와 `LLM_BASE_URL`입니다. `.env.example`의 제공자별 키(`OPENAI_API_KEY`, `DEEPSEEK_API_KEY`, …)는 백엔드 코드가 읽지 않습니다. `.env`에 `LLM_API_KEY`를 설정하세요. 없으면 LLM 서비스는 모의 모드로 실행됩니다(`[Mock模式] 请配置 LLM_API_KEY …`).

## 기여

이슈와 풀 리퀘스트를 환영합니다. 자세한 내용은 [CONTRIBUTING.md](CONTRIBUTING.md)를 참고하세요. [SECURITY.md](SECURITY.md)가 있으면 그 안내에 따라 보안 문제를 비공개로 보고하고, 참여 시 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)를 지켜 주세요.

## 라이선스

이 저장소에는 LICENSE 파일이 없어 라이선스가 지정되지 않았습니다.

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


# 네이버 블로그 MCP 서버 & Claude Code Skill

[![Python](https://img.shields.io/badge/Python-3.14+-blue.svg)](https://www.python.org/downloads/)
[![Playwright](https://img.shields.io/badge/Playwright-1.63.0-green.svg)](https://playwright.dev/)
[![MCP](https://img.shields.io/badge/MCP-1.20.0+-orange.svg)](https://modelcontextprotocol.io/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](#-라이선스)

Claude가 네이버 블로그에 글을 쓰고(임시저장/발행) 카테고리를 조회할 수 있게 해 주는 도구입니다.
네이버 블로그 공식 글쓰기 API가 2020년에 종료되어, Playwright 브라우저 자동화로 동작합니다.

> 이 저장소는 [space-cap/naver-blog-mcp](https://github.com/space-cap/naver-blog-mcp)를 fork해서
> 네이버 UI 변경 대응 버그 수정, Python 3.14 / Playwright 1.63 마이그레이션, Claude Code skill을 추가한 버전입니다.
> 자세한 내용은 [이 fork에서 바뀐 점](#-이-fork에서-바뀐-점)을 참고하세요.

## ✨ 할 수 있는 일

- 네이버 로그인 자동화 (세션 저장 후 재사용)
- 글 **임시저장** 또는 **발행** (제목, 본문, 이미지 첨부)
- 블로그 카테고리 목록 조회

## 🤔 Skill과 MCP 중 무엇을 쓸까?

같은 코드를 두 가지 방식으로 쓸 수 있습니다.

| | Claude Code Skill (추천) | MCP 서버 |
|---|---|---|
| 쓰는 곳 | Claude Code | Claude Desktop, Cursor 등 MCP 클라이언트 |
| 동작 방식 | 글을 쓸 때만 CLI를 실행 | 서버가 계속 떠서 브라우저를 켜 둠 |
| 시작 비용 | 없음 (실행할 때마다 몇 초) | 클라이언트를 켤 때마다 Chromium 실행 + 로그인 확인 |
| 컨텍스트 | 쓸 때만 로드 | 도구 설명이 항상 로드 |

Claude Code만 쓴다면 Skill을, Claude Desktop 채팅 앱에서 쓰려면 MCP를 설치하세요.

## 🚀 프롬프트로 설치하기

아래 프롬프트를 **Claude Code에 그대로 붙여넣으면** 설치를 진행합니다.
네이버 비밀번호는 채팅에 쓰지 말고, Claude가 기다리는 동안 `.env` 파일에 직접 입력하세요.

**준비물:** git, 블로그가 개설된 네이버 계정 (uv와 Python 3.14는 설치 과정에서 자동으로 받습니다)

### A. Claude Code에 Skill로 설치 (추천)

```text
네이버 블로그 Claude Code skill을 설치해줘.

1. https://github.com/shain1912/naver-blog-mcp 를 내 홈 폴더 아래(예: ~/naver-blog-mcp)에 git clone 해줘. uv가 없으면 먼저 설치해줘.
2. 저장소 폴더에서 `uv sync`와 `uv run playwright install chromium`을 실행해줘.
3. `.env.example`을 `.env`로 복사해줘. 네이버 아이디와 비밀번호는 내가 .env에 직접 입력할 테니 채팅으로 묻지 말고, 내가 입력했다고 말할 때까지 기다려줘.
4. 내가 입력을 마치면 `uv run naver-blog login`으로 로그인이 되는지 확인해줘.
5. `skills/naver-blog/SKILL.md`를 `~/.claude/skills/naver-blog/SKILL.md`로 복사하고, 파일 안의 `{{REPO_DIR}}`를 모두 저장소의 절대경로(경로 구분자는 `/`)로 바꿔줘.
6. 마지막으로 `uv run naver-blog categories`로 카테고리가 조회되는지 확인해줘.
```

설치가 끝나면 Claude Code에서 "이 내용 네이버 블로그에 임시저장해줘"처럼 요청하면 됩니다.

### B. Claude Desktop에 MCP 서버로 설치

```text
네이버 블로그 MCP 서버를 Claude Desktop에 설치해줘.

1. https://github.com/shain1912/naver-blog-mcp 를 내 홈 폴더 아래(예: ~/naver-blog-mcp)에 git clone 해줘. uv가 없으면 먼저 설치해줘.
2. 저장소 폴더에서 `uv sync`와 `uv run playwright install chromium`을 실행해줘.
3. `.env.example`을 `.env`로 복사해줘. 네이버 아이디와 비밀번호는 내가 .env에 직접 입력할 테니 채팅으로 묻지 말고, 내가 입력했다고 말할 때까지 기다려줘.
4. 내가 입력을 마치면 `uv run naver-blog login`으로 로그인이 되는지 확인해줘.
5. Claude Desktop 설정 파일 claude_desktop_config.json(Windows: %APPDATA%\Claude\, macOS: ~/Library/Application Support/Claude/)에서 기존 내용은 그대로 두고 mcpServers에 아래 항목을 추가해줘. <저장소 절대경로>는 실제 경로로 바꾸고, uv를 찾지 못할 수 있으니 command에는 uv의 절대경로를 넣어줘.
   "naver-blog": {
     "command": "uv",
     "args": ["run", "--directory", "<저장소 절대경로>", "naver-blog-mcp"],
     "env": { "PYTHONIOENCODING": "utf-8" }
   }
6. 끝나면 Claude Desktop을 완전히 종료했다가 다시 실행하라고 알려줘.
```

> **참고:** Claude Code에서도 MCP로 쓰고 싶다면 1~4단계 후 다음 명령으로 등록합니다.
> 단, Claude Code 세션을 열 때마다 브라우저가 실행되므로 Claude Code에서는 Skill을 권장합니다.
>
> ```bash
> claude mcp add naver-blog --scope user -e PYTHONIOENCODING=utf-8 -- uv run --directory <저장소 절대경로> naver-blog-mcp
> ```

## 🛠️ 수동 설치

```bash
# 1. 저장소 클론
git clone https://github.com/shain1912/naver-blog-mcp.git
cd naver-blog-mcp

# 2. 의존성과 브라우저 설치 (uv가 Python 3.14를 자동으로 받음)
uv sync
uv run playwright install chromium

# 3. 환경 변수 설정 후 .env 편집
cp .env.example .env

# 4. 로그인 확인
uv run naver-blog login
```

`.env` 예시:

```env
NAVER_BLOG_ID=your_naver_id
NAVER_BLOG_PASSWORD=your_password

HEADLESS=true   # false로 바꾸면 브라우저 창이 보임 (디버깅용)
SLOW_MO=0       # 액션 사이 딜레이(ms)
LOG_LEVEL=INFO
```

이후 Skill로 쓰려면 `skills/naver-blog/SKILL.md`를 `~/.claude/skills/naver-blog/`에 복사하고 `{{REPO_DIR}}`를 저장소 경로로 바꾸세요.
MCP로 쓰려면 [claude_desktop_config.json](claude_desktop_config.json) 예시를 참고해 등록하세요.

## 📖 사용 방법

### Skill / CLI

Claude Code에 자연어로 요청하면 skill이 아래 CLI를 실행합니다. 직접 실행해도 됩니다.

| 하려는 일 | 명령 |
|---|---|
| 로그인 확인 / 세션 갱신 | `uv run naver-blog login` |
| 카테고리 목록 | `uv run naver-blog categories` |
| 글 임시저장 (기본) | `uv run naver-blog post --title "제목" --content-file body.txt` |
| 글 공개 발행 | 위 명령에 `--publish` 추가 |
| 이미지 첨부 | `--image photo.jpg` (여러 번 지정 가능) |
| 브라우저를 띄워서 실행 (CAPTCHA 등) | `uv run naver-blog --headed login` |

다른 폴더에서 실행할 때는 `uv run --directory <저장소 경로> naver-blog ...` 형식을 씁니다.
결과는 stdout에 JSON으로 출력되고, 로그는 stderr로 나갑니다.

요청 예시:

```
오늘 회고를 정리해서 네이버 블로그에 임시저장해줘.
제목: 10월 둘째 주 개발 회고
```

### MCP Tools

#### `naver_blog_create_post`
블로그에 새 글을 작성합니다.

| 파라미터 | 필수 | 설명 |
|---|---|---|
| `title` | ✓ | 글 제목 |
| `content` | ✓ | 글 본문 (일반 텍스트) |
| `images` | | 첨부할 이미지 파일 경로 배열 |
| `publish` | | `true`(기본)면 발행, `false`면 임시저장 |
| `category`, `tags` | | 스키마에는 있지만 아직 적용되지 않음 |

#### `naver_blog_list_categories`
블로그의 카테고리 목록을 조회합니다. 파라미터는 없습니다.

## ⚠️ 주의사항과 알려진 제한

- **Markdown 미지원:** 네이버 스마트에디터는 Markdown을 지원하지 않습니다. 본문은 일반 텍스트로 쓰세요. 줄바꿈은 문단 줄바꿈이 됩니다.
- **카테고리·태그 미적용:** 파라미터를 받기만 하고 아직 적용하지 않습니다. 에디터에서 직접 지정하세요.
- **발행 검증 안 됨:** 임시저장은 검증했지만, 공개 발행(`--publish`, `publish: true`)은 네이버 발행 화면 변경으로 실패할 수 있습니다. 실패하면 임시저장한 뒤 에디터에서 직접 발행하세요.
- **CAPTCHA / 2단계 인증:** 자동 로그인이 막히면 `uv run naver-blog --headed login`으로 브라우저를 띄워 직접 처리하세요.
- **세션:** `playwright-state/auth.json`에 저장되고 24시간 동안 재사용됩니다.
- **보안:** `.env`와 `playwright-state/`는 절대 커밋하지 마세요 (`.gitignore`에 포함되어 있음).
- **이용약관:** 과도한 자동화나 스팸성 게시는 피하고 정상적인 사용 패턴을 유지하세요.

## 🔄 이 fork에서 바뀐 점

원본(space-cap/naver-blog-mcp) 대비 변경 사항입니다.

**버그 수정 (네이버 UI 변경 대응)**
- 로그인 버튼 셀렉터 갱신, 로그인 성공 판정 수정 (기존에는 항상 실패)
- 브라우저 User-Agent 설정 적용 (HeadlessChrome으로 로그인이 막히던 문제)
- 본문이 제목 중간에 입력되던 문제 수정 (에디터 iframe 안의 제목·본문 위치를 직접 클릭)
- "작성 중인 글이 있습니다" 팝업에서 이전 글을 불러와 섞이던 문제 수정
- `publish=false`가 실제로 임시저장하도록 수정 (기존에는 그대로 발행됨)
- 로그 출력이 MCP 통신(stdout)에 섞이던 문제 수정

**마이그레이션**
- Python 3.13 → 3.14, Playwright 1.55 → 1.63

**추가**
- CLI (`naver-blog`)와 Claude Code skill (`skills/naver-blog/SKILL.md`)

## 📁 프로젝트 구조

```
naver-blog-mcp/
├── src/naver_blog_mcp/
│   ├── server.py              # MCP 서버
│   ├── cli.py                 # CLI (skill에서 사용)
│   ├── config.py              # 설정 (.env)
│   ├── automation/            # Playwright 자동화 (로그인, 글쓰기, 이미지, 카테고리, 셀렉터)
│   ├── services/
│   │   └── session_manager.py # 로그인 세션 저장/재사용
│   ├── mcp/tools.py           # Tool 정의 및 핸들러
│   └── utils/                 # 예외, 재시도, Trace 등
├── skills/naver-blog/SKILL.md # Claude Code skill 템플릿
├── tests/
├── docs/
├── claude_desktop_config.json # Claude Desktop 설정 예시
└── playwright-state/          # 세션·Trace 저장 (Git 무시)
```

## 🔧 개발

```bash
# 개발 의존성 포함 설치
uv sync --extra dev

# 테스트 (로그인이 필요 없는 단위 테스트)
uv run pytest tests/test_error_handling.py -v --asyncio-mode=auto

# 포매팅 / 린트 / 타입 체크
uv run black src/ tests/
uv run ruff check src/ tests/
uv run mypy src/
```

Playwright 디버깅:

```bash
HEADLESS=false SLOW_MO=500 uv run naver-blog categories   # 브라우저를 보면서 느리게 실행
uv run playwright show-trace playwright-state/traces/<trace>.zip   # 실행 기록 보기
```

## 📚 문서

- [설치 가이드](docs/installation-guide.md)
- [Claude Desktop 가이드](docs/claude-desktop-guide.md)
- [사용자 가이드](docs/user-guide.md)
- [배포 가이드](docs/deployment-guide.md)
- [아키텍처 설계서](docs/architecture.md)
- [진행 상황](docs/progress.md) (원본 저장소의 개발 기록)

## 📄 라이선스

MIT License

---

**🤖 Generated with [Claude Code](https://claude.com/claude-code)**

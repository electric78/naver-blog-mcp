"""네이버 블로그 CLI.

Claude Code skill(skills/naver-blog)에서 호출하는 명령줄 진입점입니다.
MCP 서버와 같은 로그인/글쓰기 코드를 사용하되, 필요할 때만 브라우저를 띄웁니다.

사용 예:
    naver-blog login [--headed]
    naver-blog categories
    naver-blog post --title "제목" --content-file body.txt [--image a.jpg] [--publish]

결과는 stdout에 JSON으로 출력하고, 로그는 stderr로 보냅니다.
"""

import argparse
import asyncio
import json
import logging
import sys
from pathlib import Path
from typing import Any, Dict, TextIO

from playwright.async_api import async_playwright

from .config import config, get_browser_config
from .mcp.tools import handle_create_post, handle_list_categories
from .services.session_manager import SessionManager


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="naver-blog", description="네이버 블로그 자동화 CLI")
    parser.add_argument(
        "--headed",
        action="store_true",
        help="브라우저 창을 띄워서 실행 (CAPTCHA를 직접 풀어야 할 때)",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    sub.add_parser("login", help="로그인하고 세션을 저장/확인합니다")
    sub.add_parser("categories", help="블로그 카테고리 목록을 조회합니다")

    post = sub.add_parser("post", help="글을 임시저장합니다 (--publish 시 발행)")
    post.add_argument("--title", required=True, help="글 제목")
    content = post.add_mutually_exclusive_group(required=True)
    content.add_argument("--content", help="글 본문")
    content.add_argument("--content-file", type=Path, help="글 본문이 담긴 UTF-8 텍스트 파일")
    post.add_argument(
        "--image",
        action="append",
        default=[],
        help="첨부할 이미지 경로 (여러 번 지정 가능)",
    )
    post.add_argument(
        "--publish",
        action="store_true",
        help="임시저장하지 않고 바로 공개 발행",
    )
    return parser


async def _run(args: argparse.Namespace) -> Dict[str, Any]:
    config.validate()

    browser_config = get_browser_config()
    if args.headed:
        browser_config["headless"] = False

    async with async_playwright() as p:
        browser = await p.chromium.launch(**browser_config)
        try:
            session_manager = SessionManager(
                user_id=config.NAVER_BLOG_ID,
                password=config.NAVER_BLOG_PASSWORD,
            )
            context = await session_manager.get_or_create_session(
                browser, headless=browser_config["headless"]
            )

            if args.command == "login":
                return {
                    "success": True,
                    "message": "로그인 세션이 유효합니다.",
                    "storage_state_path": session_manager.storage_path,
                }

            page = await context.new_page()

            if args.command == "categories":
                return await handle_list_categories(page)

            body = (
                args.content
                if args.content is not None
                else args.content_file.read_text(encoding="utf-8")
            )
            return await handle_create_post(
                page=page,
                title=args.title,
                content=body,
                images=args.image or None,
                publish=args.publish,
            )
        finally:
            await browser.close()


def main() -> None:
    """CLI 진입점."""
    # 한글 도움말/결과가 Windows 콘솔 코드페이지에서 깨지지 않도록 먼저 UTF-8로 맞춘다
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8", errors="replace")

    args = _build_parser().parse_args()

    # 결과 JSON만 stdout으로 내보내고, 코드 곳곳의 print()와 로그는 stderr로 보낸다
    result_out: TextIO = sys.stdout
    sys.stdout = sys.stderr
    logging.basicConfig(level=config.LOG_LEVEL, stream=sys.stderr)

    try:
        result = asyncio.run(_run(args))
    except Exception as e:
        result = {"success": False, "message": f"{type(e).__name__}: {e}"}

    print(json.dumps(result, ensure_ascii=False, indent=2), file=result_out)
    sys.exit(0 if result.get("success") else 1)


if __name__ == "__main__":
    main()

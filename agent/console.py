from __future__ import annotations

from datetime import datetime, timezone


def run_console_app() -> None:
    """Print something to the console.

    Keep this as the single entry point for console output.
    """
    now = datetime.now(tz=timezone.utc).isoformat()
    print("agent: 콘솔 출력 예제입니다.")
    print(f"agent: 현재 UTC 시간 = {now}")


"""Claude Code PreToolUse hook: 작업 디렉토리 외부 파일의 생성·변경을 차단한다."""
import json
import os
import sys
import tempfile
from pathlib import Path

sys.stderr.reconfigure(encoding="utf-8")
data = json.loads(sys.stdin.buffer.read())
tool_input = data["tool_input"]
raw = tool_input.get("file_path") or tool_input["notebook_path"]
# resolve()로 `..`와 심볼릭 링크를 풀어 우회를 막는다.
target = (Path(data["cwd"]) / Path(raw).expanduser()).resolve()

claude_home = Path(os.environ.get("CLAUDE_CONFIG_DIR") or Path.home() / ".claude")
temp = f"/tmp/claude-{os.getuid()}" if hasattr(os, "getuid") else Path(tempfile.gettempdir()) / "claude"
allowed = [
    Path(os.environ["CLAUDE_PROJECT_DIR"]),
    # 에이전트 자체 작업 파일: 계획, 메모리, 임시 파일
    claude_home / "plans",
    claude_home / "projects",
    Path(temp),
]
if not any(target.is_relative_to(p.resolve()) for p in allowed):
    print(f"작업 디렉토리 외부는 읽기 전용입니다: {target}", file=sys.stderr)
    sys.exit(2)

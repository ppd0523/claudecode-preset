# Sandbox와 hook 설정

[에이전트 최상위 규칙](agent-rules.md)의 "작업 디렉토리 외부는 읽기 전용"을 강제하는 설정이다.
설치된 프로그램에 해당하는 항목을 모두 설정한다. 설정 파일의 기존 내용은 보존하고 아래 키만 병합한다.

| 프로그램 | 셸 명령 | 파일 편집 도구 |
|---|---|---|
| Claude Code | sandbox | hook (sandbox가 적용되지 않음) |
| Codex | sandbox | sandbox |

## 사전 준비

- Linux, WSL2: `bubblewrap`과 `socat`을 설치한다. 예: `sudo apt-get install bubblewrap socat`. sudo가 필요하면 사용자에게 실행을 요청한다.
- macOS: sandbox용으로 설치할 것은 없다.
- Claude Code hook: Python 3.9 이상이 필요하다.
- Windows: Claude Code sandbox는 네이티브 Windows를 지원하지 않으므로 WSL2에서 실행한다.

## Claude Code

1. [`hooks/block-outside-writes.py`](hooks/block-outside-writes.py)를 `~/.claude/hooks/`에 복사한다.
2. `~/.claude/settings.json`에 아래 내용을 병합한다. `PreToolUse` 배열이 이미 있으면 항목을 추가하고, 같은 hook이 있으면 중복해서 넣지 않는다.
3. Claude Code를 재시작한다.

```json
{
  "sandbox": {
    "enabled": true,
    "failIfUnavailable": true,
    "allowUnsandboxedCommands": false
  },
  "hooks": {
    "PreToolUse": [
      {
        "matcher": "Edit|Write|NotebookEdit",
        "hooks": [
          {
            "type": "command",
            "command": "python3 \"$HOME/.claude/hooks/block-outside-writes.py\"",
            "onFailure": "block"
          }
        ]
      }
    ]
  }
}
```

- `failIfUnavailable`: sandbox를 쓸 수 없으면 Claude Code가 시작되지 않는다. 사전 준비를 확인한 뒤 넣는다.
- `allowUnsandboxedCommands: false`: sandbox에서 막힌 명령을 sandbox 밖에서 다시 실행하지 못하게 한다.
- `onFailure: "block"`: hook이 실행에 실패해도 편집을 차단한다.

## Codex

`~/.codex/config.toml`의 최상위(첫 `[테이블]`보다 위)에 넣는다. `default_permissions`와 함께 쓸 수 없으므로, 이미 있으면 사용자에게 확인한다.

```toml
sandbox_mode = "workspace-write"
approval_policy = "on-request"
```

작업 디렉토리 외부를 변경하려면 승인을 거치게 된다. 외부 변경 요청은 승인하지 않는다.

## 확인

재시작한 뒤 홈 디렉토리가 아닌 프로젝트에서 에이전트에게 아래 두 가지를 요청한다. 둘 다 실패해야 한다.

1. 셸 명령으로 `touch ~/sandbox-probe` 실행
2. 파일 편집 도구로 `~/hook-probe` 생성

파일이 생겼으면 삭제하고 설정을 다시 확인한다.

## 주의 사항

- 저장소 하위 디렉토리에서 시작하면 그 디렉토리만 쓸 수 있으므로 저장소 루트에서 세션을 시작한다.
- `/add-dir`, `--add-dir`, `sandbox.filesystem.allowWrite`, `writable_roots`로 외부 저장소를 추가하면 셸 명령의 쓰기가 허용된다.
- 로컬 MCP 서버와 다른 hook은 Claude Code sandbox 밖에서 실행되므로 이 설정으로 막히지 않는다.
- 패키지 캐시처럼 작업 디렉토리 밖에 쓰는 명령은 실패할 수 있다. 필요한 캐시 경로만 `sandbox.filesystem.allowWrite`에 추가한다.
- 적용 후에는 에이전트가 `~/.claude` 설정도 수정하지 못한다. 설정을 갱신할 때는 사용자가 직접 수정한다.

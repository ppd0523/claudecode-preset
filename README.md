# ClaudeCode preset

처음 설치한 에이전트에게 이 저장소에서 아래 문서를 읽고 설정하라고 요청한다.

* [에이전트 최상위 규칙](agent-rules.md): `CLAUDE.md`, `AGENTS.md` 사용자 최상위 파일 내용
* [status-line](statusline-rules.md)



```
npx skills@latest add pbakaus/impeccable

npx skills@latest add mattpocock/skills

npx skills@latest add DietrichGebert/ponytail

npx skills@latest add ppd0523/skills

```

마지막으로 [sandbox와 hook](sandbox-hook-rules.md)을 반드시 설정한다. 적용 후에는 에이전트가 `~/.claude`를 수정할 수 없으므로 다른 설정과 스킬 설치를 모두 마친 뒤에 진행한다.

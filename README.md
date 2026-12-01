# UPLEAT 스킬 모음

유플리트 Claude Code에 설치된 스킬 188개를 한 표로 정리한 페이지입니다.

**페이지 보기 →** https://nameofmin-net.github.io/upleat-skills/

| 그룹 | 개수 | 받기 · 설치 |
|---|---|---|
| 직접 만든 스킬 | 8 | `skills/*.zip`을 `~/.claude/skills/`에 풀기 |
| 개별 설치한 외부 스킬 | 19 | 각 줄의 받는 곳 |
| Figma 공식 플러그인 | 17 | `/plugin install figma@claude-plugins-official` |
| pixelfx 플러그인 | 1 | `/plugin marketplace add patch-gg/pixelfx` → `/plugin install pixelfx@pixelfx` |
| Codex 플러그인 | 5 | `/plugin marketplace add openai/codex-plugin-cc` → `/plugin install codex@openai-codex` |
| Claude 계정 스킬 | 14 | claude.ai 계정에서 동기화 |
| u-maker | 30 | u-maker 앱이 관리 |
| Blender 스킬 플러그인 | 94 | `/plugin marketplace add arjun988/blender-skills` → `/plugin install blender-skills@blender-skills` |

외부 스킬은 재배포하지 않습니다. `skills/`에는 유플리트가 만든 스킬만 들어 있어요.

## 업데이트

```bash
./sync.sh && git add -A && git commit -m "스킬 동기화" && git push
```

`sync.sh`가 zip을 다시 묶고, `tools/gen.py`로 표(마지막 사용일·횟수 포함)를 새로 만듭니다.
새 스킬을 설치했다면 `tools/gen_data.py`에 한 줄 추가하세요. 빠진 스킬은 실행할 때 `WARN`으로 알려줍니다.

## 폴더

- `skills/` 직접 만든 스킬 zip
- `examples/` 직접 만든 스킬의 예시 페이지
- `tools/` 표 페이지 생성기(`gen.py`), 스킬 목록·설명(`gen_data.py`), 페이지 틀(`template.html`)

# UPLEAT 스킬 모음

유플리트 Claude Code에 설치된 스킬 64개를 한 표로 정리한 페이지입니다.

**페이지 보기 →** https://nameofmin-net.github.io/upleat-skills/

| 그룹 | 개수 | 받기 |
|---|---|---|
| 직접 만든 스킬 | 8 | `skills/*.zip` |
| 개별 설치한 외부 스킬 | 19 | `skills/ext/` (impeccable·ip-as-logo는 라이선스 파일 포함) |
| Figma 공식 플러그인 | 17 | `skills/ext/figma-plugin.zip` 또는 `/plugin install figma@claude-plugins-official` |
| pixelfx 플러그인 | 1 | `skills/ext/pixelfx.zip` (MIT) |
| Codex 플러그인 | 5 | `skills/ext/codex-plugin.zip` (Apache 2.0) |
| Claude 계정 스킬 | 14 | docx·pdf·pptx·xlsx·skill-creator만 `skills/ext/` (Apache 2.0). 라이선스 미표기 5개도 `skills/ext/`, Anthropic 전용 3개는 claude.ai에서 켜기 |

**팀 내부 공유용입니다. 링크를 외부에 전하지 마세요.** 외부 스킬 중 MIT·Apache 2.0 스킬은 원본 라이선스 파일을 함께 넣었고, 라이선스 표시가 없는 스킬은 팀 내부 공유용으로만 올렸습니다.

## 업데이트

```bash
./sync.sh && git add -A && git commit -m "스킬 동기화" && git push
```

`sync.sh`가 직접 만든 스킬 zip과 외부 스킬 zip(`tools/build_ext.sh`, `tools/build_team.sh`)을 다시 묶고, `tools/gen.py`로 표(마지막 사용일·횟수 포함)를 새로 만듭니다.
새 스킬을 설치했다면 `tools/gen_data.py`에 한 줄 추가하세요. 빠진 스킬은 실행할 때 `WARN`으로 알려줍니다.

## 폴더

- `skills/` 직접 만든 스킬 zip, `skills/ext/` 외부 스킬 zip
- `examples/` 직접 만든 스킬의 예시 페이지
- `tools/` 표 페이지 생성기(`gen.py`), 스킬 목록·설명(`gen_data.py`), 페이지 틀(`template.html`)

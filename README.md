# UPLEAT 스킬 모음

유플리트가 최근 한 달(2026.10.30–12.01) Claude Code에서 실제로 많이 쓴 스킬 모음입니다.

**페이지 보기 →** https://nameofmin-net.github.io/upleat-skills/

| # | 스킬 | 만든 곳 | 사용 (세션 · 마지막) |
|---|---|---|---|
| 01 | figma (공식 플러그인) | External | 11 · 11.30 |
| 02 | framer | External | 11 · 12.01 |
| 03 | pixelfx | External | 3 · 11.24 |
| 04 | `/meeting-report` | UPLEAT | 2 · 11.27 |
| 05 | `/sketch-to-motion` | UPLEAT | 2 · 11.20 |
| 06 | `/hairline-create` | External | 2 · 11.03 |
| 07 | `/ascii-motion` | UPLEAT | 1 · 12.01 |
| 08 | `/video-meeting-report` | UPLEAT | 1 · 11.17 |
| 09 | `/portfolio-to-cms` | UPLEAT | 1 · 11.02 |

Archive(최근 미사용, zip 제공): `/persona-lab`, `/uxui-playbook`, `/insta-form`

외부 스킬은 재배포하지 않고 설치 방법만 적어 둡니다. `skills/`에는 유플리트가 만든 스킬 8개만 들어 있어요.

## 설치

```bash
# 하나만
unzip ~/Downloads/meeting-report.zip -d ~/.claude/skills/

# 전부
unzip ~/Downloads/upleat-skills-all.zip -d ~/.claude/skills/
```

Claude Code를 새로 열고 `/스킬명`을 입력하거나 말로 요청하면 됩니다.

## 업데이트

로컬 스킬(`~/.claude/skills`)을 고친 뒤:

```bash
./sync.sh && git add -A && git commit -m "스킬 동기화" && git push
```

## 폴더

- `skills/` 다운로드용 zip
- `examples/` 각 스킬의 레퍼런스(예시) 페이지
- `assets/` 카드 이미지·미리보기 영상

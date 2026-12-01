# UPLEAT 스킬 모음

유플리트가 제안·기획·문서·콘텐츠·모션 작업에 쓰는 Claude Code 스킬 9개입니다.

**페이지 보기 →** https://nameofmin-net.github.io/upleat-skills/

| 영역 | 스킬 | 하는 일 |
|---|---|---|
| 제안·기획 | `/uxui-playbook` | RFP → 전략 브리핑 + 제안서 초안 |
| 제안·기획 | `/persona-lab` | 퍼소나 회의로 니즈 충돌 판정 → Key Result |
| 회의·문서 | `/meeting-report` | 녹취록 → 회의록 HTML |
| 회의·문서 | `/video-meeting-report` | 영상 자막 → 장면별 영상 회의록 |
| 포트폴리오·콘텐츠 | `/ppt-to-portfolio` | 완료보고서 PPT/PDF → upleat.com work 페이지 |
| 포트폴리오·콘텐츠 | `/portfolio-to-cms` | 포트폴리오 → Framer CMS draft 등록 |
| 포트폴리오·콘텐츠 | `/insta-form` | URL → 인스타그램 캡션 + 미리보기 |
| 모션 | `/sketch-to-motion` | 스케치·브리프 → Remotion MP4 |
| 모션 | `/ascii-motion` | 주제 → 글자로 그린 9:16 모션 HTML |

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

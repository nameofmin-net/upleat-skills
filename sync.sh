#!/bin/bash
# 로컬 스킬(~/.claude/skills)을 이 저장소의 다운로드용 zip과 예시 파일로 다시 묶는다.
# 스킬을 고친 뒤: ./sync.sh && git add -A && git commit -m "스킬 동기화" && git push
set -e
cd "$(dirname "$0")"
REPO="$PWD"
SRC="${SKILLS_DIR:-$HOME/.claude/skills}"

SKILLS=(uxui-playbook persona-lab meeting-report video-meeting-report portfolio-to-cms insta-form sketch-to-motion ascii-motion)

mkdir -p "$REPO/skills" "$REPO/examples"
cd "$SRC"
for s in "${SKILLS[@]}"; do
  rm -f "$REPO/skills/$s.zip"
  # 숨김 폴더(.impeccable 등)·.DS_Store·node_modules는 빼고 묶는다
  zip -qr -X "$REPO/skills/$s.zip" "$s" -x "*/.*" -x "*.DS_Store" -x "*/node_modules/*"
  echo "zip  $s"
done

# 직접 만든 스킬 전부 받기용 묶음
rm -f "$REPO/skills/upleat-skills-all.zip"
zip -qr -X "$REPO/skills/upleat-skills-all.zip" "${SKILLS[@]}" -x "*/.*" -x "*.DS_Store" -x "*/node_modules/*"
echo "zip  upleat-skills-all"

# 예시(레퍼런스) 페이지 — 브라우저에서 바로 열어보는 용도
for s in insta-form meeting-report persona-lab uxui-playbook video-meeting-report; do
  cp "$s/reference.html" "$REPO/examples/$s.html"
done
cp ascii-motion/examples/christmas-tree.html "$REPO/examples/ascii-christmas-tree.html"
cp ascii-motion/examples/horse-gallop.html "$REPO/examples/ascii-horse-gallop.html"

# 재배포가 허용된 외부 스킬 zip (라이선스 파일 포함)
"$REPO/tools/build_ext.sh"

# 라이선스 미표기 외부 스킬 — 비공개 저장소(../upleat-skills-internal)에 묶기. 그쪽도 따로 커밋·푸시할 것
INTERNAL="$REPO/../upleat-skills-internal"
[ -x "$INTERNAL/build.sh" ] && "$INTERNAL/build.sh"

# 표 페이지 다시 만들기 — 사용 기록(마지막 사용·횟수)도 이때 새로 센다
# 새 스킬을 설치했다면 tools/gen_data.py에 한 줄 추가 (빠진 스킬은 WARN으로 알려줌)
python3 "$REPO/tools/gen.py" "$REPO"
echo "done"

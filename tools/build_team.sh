#!/bin/bash
# 라이선스 표시가 없는 외부 스킬 — 팀 내부 공유용으로 공개 페이지에 함께 올린다 (사용자 결정 2026-12-01). build_ext.sh 다음에 실행.
# Anthropic "All rights reserved" 스킬(built-in-browser·chrome-browser·computer-use)은 넣지 않는다.
set -e
REPO="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$REPO/skills/ext"; STAGE="$(mktemp -d)"; trap 'rm -rf "$STAGE"' EXIT
SK="$HOME/.claude/skills"; PC="$HOME/.claude/plugins/cache"; SYNC=$(ls -d "$SK"/synced/*/ | head -1)
mkdir -p "$OUT"
X=(-x "*/.*" -x "*.DS_Store" -x "*/node_modules/*")
pack() { rm -rf "$STAGE/$2"; cp -R "$1" "$STAGE/$2"; (cd "$STAGE" && zip -qr -X "$OUT/$2.zip" "$2" "${X[@]}"); rm -rf "$STAGE/$2"; }

for n in hairline-create brandkit cate-theme design-taste-frontend design-taste-frontend-v1 full-output-enforcement gpt-taste \
         high-end-visual-design image-to-code imagegen-frontend-mobile imagegen-frontend-web industrial-brutalist-ui \
         minimalist-ui redesign-existing-projects stitch-design-taste framer-code-components; do
  pack "$(readlink -f "$SK/$n")" "$n"
done
# framer — 내 Framer 프로젝트 정보(projects/<id>)는 빼고 템플릿만
rm -rf "$STAGE/framer"; mkdir -p "$STAGE/framer/projects"
cp "$SK/framer/SKILL.md" "$STAGE/framer/"; cp -R "$SK/framer/projects/__template__" "$STAGE/framer/projects/"
(cd "$STAGE" && zip -qr -X "$OUT/framer.zip" framer -x "*.DS_Store"); rm -rf "$STAGE/framer"
# Figma 플러그인 전체 (.claude-plugin·mcp.json 포함)
cp -R "$PC/claude-plugins-official/figma/2.2.211" "$STAGE/figma-plugin"
(cd "$STAGE" && zip -qr -X "$OUT/figma-plugin.zip" figma-plugin -x "*.DS_Store" -x "*/node_modules/*"); rm -rf "$STAGE/figma-plugin"
# Claude 계정 스킬 중 라이선스 미표기
for n in deep-research docs google-workspace import-memory morning; do pack "$SYNC/$n" "$n"; done
echo "team: done"

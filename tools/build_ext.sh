#!/bin/bash
# 재배포가 허용된(MIT·Apache 2.0) 외부 스킬을 라이선스 파일과 함께 zip으로 묶는다.
# 라이선스 표시가 없거나 "All rights reserved"인 스킬은 여기 넣지 않는다.
set -e
REPO="$(cd "$(dirname "$0")/.." && pwd)"
OUT="$REPO/skills/ext"
STAGE="$(mktemp -d)"
trap 'rm -rf "$STAGE"' EXIT
SK="$HOME/.claude/skills"
PC="$HOME/.claude/plugins/cache"
SYNC=$(ls -d "$SK"/synced/*/ | head -1)
APACHE="$PC/openai-codex/codex/1.0.6/LICENSE"   # 표준 Apache 2.0 전문

rm -rf "$OUT"; mkdir -p "$OUT"
X=(-x "*/.*" -x "*.DS_Store" -x "*/node_modules/*")

pack() { # pack <원본 폴더> <zip 이름> [라이선스 파일]
  local src="$1" name="$2" lic="$3"
  rm -rf "$STAGE/$name"; cp -R "$src" "$STAGE/$name"
  [ -n "$lic" ] && cp "$lic" "$STAGE/$name/LICENSE"
  (cd "$STAGE" && zip -qr -X "$OUT/$name.zip" "$name" "${X[@]}")
  rm -rf "$STAGE/$name"
}

# 개별 설치
pack "$(readlink -f "$SK/impeccable")" impeccable "$APACHE"     # SKILL.md: license Apache 2.0
pack "$(readlink -f "$SK/ip-as-logo")" ip-as-logo               # LICENSE(MIT) 포함

# pixelfx 플러그인 (MIT) — node_modules·대용량 readme 이미지 제외
P="$PC/pixelfx/pixelfx/0.3.1"
mkdir -p "$STAGE/pixelfx/docs"
cp -R "$P/.claude-plugin" "$P/skills" "$P/src" "$P/tools" "$P/gallery" "$P/LICENSE" "$P/NOTICE.md" "$P/README.md" "$P/package.json" "$P/package-lock.json" "$STAGE/pixelfx/"
cp "$P/docs/"*.md "$STAGE/pixelfx/docs/"
(cd "$STAGE" && zip -qr -X "$OUT/pixelfx.zip" pixelfx -x "*.DS_Store" && rm -rf pixelfx)

# Codex 플러그인 (Apache 2.0 + NOTICE)
cp -R "$PC/openai-codex/codex/1.0.6" "$STAGE/codex-plugin"   # .claude-plugin 폴더까지 포함
(cd "$STAGE" && zip -qr -X "$OUT/codex-plugin.zip" codex-plugin -x "*.DS_Store" -x "*/node_modules/*" && rm -rf codex-plugin)

# Anthropic 스킬 중 Apache 2.0 표시가 있는 것
for n in docx pdf pptx xlsx skill-creator; do
  grep -q "Apache License" "$SYNC/$n/LICENSE.txt" && pack "$SYNC/$n" "$n"
done
echo "ext: $(find "$OUT" -name '*.zip' | wc -l | tr -d ' ') zips, $(du -sh "$OUT" | cut -f1)"

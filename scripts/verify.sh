#!/usr/bin/env bash
# 금척 로컬 검증 — 컴파일, 단위 테스트, JSON 매니페스트, 클린룸 스모크.
# (GitHub Actions 워크플로는 아직 없음: 이 스크립트가 그 대체재다.)
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"
PYTHON="${PYTHON:-python3}"

echo "== compileall =="
"$PYTHON" -m compileall -q geumcheok cleanroom/engines tests

echo "== unit tests =="
"$PYTHON" -m unittest discover -s tests -v

echo "== JSON manifests =="
"$PYTHON" - <<'PY'
import json
import pathlib

paths = [
    pathlib.Path("keywords.json"),
    pathlib.Path("cleanroom/REGISTRY.json"),
    *sorted(pathlib.Path("cleanroom/modules").glob("*/CONTRACT.json")),
]
for p in paths:
    json.loads(p.read_text(encoding="utf-8"))
    print("json ok:", p)
PY

echo "== shell syntax + clean-room smoke =="
bash -n cleanroom/smoke-all.sh
for f in cleanroom/modules/*/smoke.sh; do bash -n "$f"; done
bash cleanroom/smoke-all.sh

echo "VERIFY_OK"

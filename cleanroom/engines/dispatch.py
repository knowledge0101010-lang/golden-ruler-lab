"""Dispatch CONTRACT.json for EXAONE clean-room."""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from engines import index_engine  # noqa: E402

_KINDS = ("index-card", "archive-card", "model-card", "eval-card", "examples-card")


def main(contract_path: str) -> dict:
    try:
        c = json.loads(Path(contract_path).read_text(encoding="utf-8"))
    except OSError as e:
        return {"ok": False, "error": f"cannot read contract: {e}"}
    except json.JSONDecodeError as e:
        return {"ok": False, "error": f"invalid contract JSON: {e}"}
    kind = c.get("kind", "index-card") if isinstance(c, dict) else None
    if kind in _KINDS:
        return index_engine.run(contract_path)
    return {"ok": False, "error": f"unknown kind {kind}"}


if __name__ == "__main__":
    cp = sys.argv[1] if len(sys.argv) > 1 else "CONTRACT.json"
    result = main(cp)
    print(json.dumps(result, ensure_ascii=False))
    raise SystemExit(0 if result.get("ok") else 1)

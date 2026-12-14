"""EXAONE clean-room index engine."""
from __future__ import annotations

import json
from pathlib import Path


def run(contract_path: str | Path) -> dict:
    try:
        c = json.loads(Path(contract_path).read_text(encoding="utf-8"))
    except OSError as e:
        return {"ok": False, "error": f"cannot read contract: {e}"}
    except json.JSONDecodeError as e:
        return {"ok": False, "error": f"invalid contract JSON: {e}"}
    if not isinstance(c, dict) or not c.get("cleanroom_id"):
        return {"ok": False, "error": "contract missing cleanroom_id"}
    return {
        "ok": True,
        "cleanroom": True,
        "engine": "index",
        "id": c["cleanroom_id"],
        "upstream_url": c.get("upstream_url"),
        "bucket": c.get("bucket"),
        "link_only": True,
        "copies_upstream_source": False,
        "weights_forbidden": True,
    }

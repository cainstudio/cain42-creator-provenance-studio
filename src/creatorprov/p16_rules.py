"""C42-2027-16 Creator Provenance Studio — deterministic evaluator."""
from __future__ import annotations
import hashlib, json
from typing import Any
def _c(i,ok,d): return {"id":i,"ok":bool(ok),"detail":d}
def _hash(obj):
    return hashlib.sha256(json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()[:16]
def evaluate_creator(sample:dict[str,Any]):
    if not isinstance(sample,dict): return {"product":"C42-2027-16","verdict":"ERROR","checks":[],"extra":{}}
    hashes=sample.get('source_hashes') or []; edits=sample.get('human_edits') or {}; disc=sample.get('disclosure') or {}
    ai=bool(sample.get('ai_assisted')); hm=float(sample.get('human_minutes') or 0); am=float(sample.get('ai_minutes') or 0)
    ratio = (hm/(hm+am)) if (hm+am)>0 else 0.0
    checks=[]; add=lambda i,o,d: checks.append(_c(i,o,d))
    add("C1_ASSET_IDENTIFIED", bool(sample.get('asset')), f"asset={sample.get('asset')}")
    add("C2_SOURCE_HASHES", len(hashes)>=1, f"hashes={len(hashes)}")
    add("C3_HUMAN_EDITS_RECORDED", (not ai) or int(edits.get('count') or 0)>0, f"ai={ai}; edits={edits.get('count')}")
    add("C4_DISCLOSURE_PRESENT", disc.get('ai_used')==ai and bool(disc.get('text')), f"ai_used={disc.get('ai_used')}; matches={disc.get('ai_used')==ai}; text={bool(disc.get('text'))}")
    add("C5_HUMAN_CONTRIBUTION", ratio>=0.3, f"human ratio={ratio:.3f}")
    add("C6_CHAIN_OF_CUSTODY", sample.get('chain_verified') is True, f"chain={sample.get('chain_verified')}")
    add("C7_LICENSE_DECLARED", bool(sample.get('license')), f"license={sample.get('license')}")
    failed=[x['id'] for x in checks if not x['ok']]
    verdict='WEAK_PROVENANCE' if (ratio<0.3 or not disc.get('text')) else ('INCOMPLETE' if failed else 'PROVENANCE_COMPLETE')
    return {"product":"C42-2027-16","name":"Creator Provenance Studio","verdict":verdict,"checks":checks,"extra":{"provenance_id":_hash({"asset":sample.get('asset'),"creator":sample.get('creator'),"sources":hashes,"ai":ai,"hm":hm,"am":am}),"human_ratio":round(ratio,4),"ai_assisted":ai,"source_hashes":len(hashes),"failed":failed}}

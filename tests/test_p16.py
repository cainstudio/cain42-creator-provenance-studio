from creatorprov.p16_rules import evaluate_creator
def test_ok():
    r=evaluate_creator({"asset":"p","creator":"a","source_hashes":["h1"],"ai_assisted":True,"human_minutes":60,"ai_minutes":30,"human_edits":{"count":5},"disclosure":{"ai_used":True,"text":"ok"},"chain_verified":True,"license":"CC"})
    assert r['verdict']=='PROVENANCE_COMPLETE'

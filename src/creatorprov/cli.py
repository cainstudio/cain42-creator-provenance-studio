from __future__ import annotations
import argparse,json
from .p16_rules import evaluate_creator
def main(argv=None):
    p=argparse.ArgumentParser(prog='creator-prov'); p.add_argument('sample'); a=p.parse_args(argv)
    r=evaluate_creator(json.loads(open(a.sample).read())); print(json.dumps(r,indent=2)); return 0 if r['verdict']=='PROVENANCE_COMPLETE' else 2
if __name__=='__main__': raise SystemExit(main())

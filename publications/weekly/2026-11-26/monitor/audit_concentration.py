import json, math
from pathlib import Path
rows=json.loads((Path(__file__).parent/'chokepoints-original.json').read_text())
result=[]
for r in rows:
    shares=[float(x['pct'])/100 for x in r['shares'] if float(x['pct'])>0]
    other=max(0,float(r.get('others_pct') or 0))/100
    count=r.get('others_count_estimate')
    k=float(count) if count and float(count)>0 else max(1,math.floor(other/.05+.5))
    hhi=sum(x*x for x in shares)+(other*other/k if other else 0)
    n=1/hhi if hhi else None
    score=max(0,math.floor(100*(1-math.log10(n)/3)+.5)) if n else None
    result.append(dict(id=r['id'],hhi=hhi,effective_suppliers=n,score=score))
assert len(result)==31 and sum(x['score'] is not None for x in result)==27
print(json.dumps(result,indent=2))

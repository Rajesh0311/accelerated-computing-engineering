import csv
import hashlib
import importlib.util
import json
import math
from pathlib import Path
import platform
import sys

ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('prior_replay', ROOT/'baseline15/replay.py')
old = importlib.util.module_from_spec(spec)
spec.loader.exec_module(old)
KEYS = {'first_residual_K','first_time_s','followup_time_s','threshold_K','max_attempts','deadline_s'}


def context(first, attempts=2, deadline=320):
    if not math.isfinite(first) or attempts < 1 or deadline < 220:
        raise ValueError('outside preacquired-first contract')
    return dict(first_residual_K=first,first_time_s=220,followup_time_s=320,
                threshold_K=0.25,max_attempts=attempts,deadline_s=deadline)


def policy(c, acquire, early):
    assert set(c)==KEYS
    first = c['first_residual_K']
    if early:
        return old.replay(first, acquire, max_attempts=c['max_attempts'],deadline=c['deadline_s'])
    # Normal-only fixed comparator: same provider and caps; two readings charged.
    assert c['max_attempts']==2 and c['deadline_s']==320
    second=acquire()
    assert second is not None and math.isfinite(second)
    decision='FLAG' if max(abs(first),abs(second))>c['threshold_K'] else 'CLEAR'
    return {'events':[{'elapsed_s':220,'action':'observe','status':'received','residual_K':first,'observation_attempts':1,'readings_delivered':1},
                      {'elapsed_s':320,'action':'observe','status':'received','residual_K':second,'observation_attempts':1,'readings_delivered':1},
                      {'elapsed_s':320,'action':'decide','status':decision,'residual_K':None,'observation_attempts':0,'readings_delivered':0}],
            'decision':decision,'reason':'fixed_pair','resources':{'observation_attempts':2,'readings_delivered':2,'elapsed_s':320}}


def main():
    out=Path(sys.argv[1]);out.mkdir(exist_ok=False)
    src=json.loads((ROOT/'baseline15/thermal_source.json').read_text())
    archived=json.loads((ROOT/'baseline15/results/traces.json').read_text())
    normal={r['case_id']:r for r in archived if r['scenario']=='normal'}
    rows=[];contexts=[];perturbations=0
    for i,row in enumerate(src['cases']):
        first=row['noisy'][src['times_s'].index(220)]
        second=row['noisy'][src['times_s'].index(320)]
        public=context(first)
        contexts.append(public)
        pair=[]
        for name,early in [('fixed_pair',False),('early_flag_exit',True)]:
            calls=[]
            def acquire():
                calls.append(320);return second
            result=policy(json.loads(json.dumps(public)),acquire,early)
            for key in ['observation_attempts','readings_delivered']:
                assert result['resources'][key]==sum(e[key] for e in result['events'])
            assert result['resources']['observation_attempts']<=public['max_attempts']
            assert result['resources']['elapsed_s']<=public['deadline_s']
            assert len(calls)==result['resources']['observation_attempts']-1
            if early:
                cid=f"{row['family']}:{row['plant']}:{row['seed']}"
                assert result=={k:normal[cid][k] for k in ['events','decision','reason','resources']}
                if abs(first)>0.25:
                    for future in [-1000,1000]:
                        touched=[]
                        def changed():
                            touched.append(True);return future
                        assert policy(public,changed,True)==result and not touched
                        perturbations+=1
            pair.append(result)
            rows.append({'evaluator_index':i,'policy':name,**result})
        assert pair[0]['decision']==pair[1]['decision']
    def forbidden(): raise AssertionError('unexpected acquisition')
    checks=0
    for first in [-0.25,0.25]:
        assert policy(context(first),lambda:0.25,True)['decision']=='CLEAR';checks+=1
    for c,expected in [(context(0.251,1),'FLAG'),(context(0.251,2,319),'FLAG'),(context(0,1),'INCOMPLETE'),(context(0,2,319),'INCOMPLETE')]:
        assert policy(c,forbidden,True)['decision']==expected;checks+=1
    for second in [None,float('nan'),float('inf')]:
        assert policy(context(0),lambda:second,True)['reason']=='source_unavailable';checks+=1
    for first,n,t in [(float('nan'),2,320),(float('inf'),2,320),(0,0,320),(0,2,219)]:
        try: context(first,n,t)
        except ValueError: checks+=1
        else: raise AssertionError('invalid context accepted')
    summaries=[]
    for name in ['fixed_pair','early_flag_exit']:
        group=[r for r in rows if r['policy']==name]
        summaries.append({'policy':name,'cases':len(group),'flags':sum(r['decision']=='FLAG' for r in group),
                          **{k:sum(r['resources'][k] for r in group) for k in ['observation_attempts','readings_delivered','elapsed_s']}})
    result={'decision_pairs_matched':len(src['cases']),'trace_count':len(rows),'unread_future_perturbations':perturbations,
            'boundary_controls':checks,'same_context_schema':sorted(KEYS),'summaries':summaries,
            'scope':'TRUSTED_DEVELOPMENT_REPLAY; OS_ISOLATION_NOT_ESTABLISHED','traces':rows,'contexts':contexts}
    (out/'results.json').write_text(json.dumps(result,sort_keys=True,indent=2,allow_nan=False)+'\n')
    with (out/'summary.csv').open('w') as f:
        w=csv.DictWriter(f,fieldnames=list(summaries[0]));w.writeheader();w.writerows(summaries)
    print(json.dumps({k:v for k,v in result.items() if k not in ['traces','contexts']},sort_keys=True,indent=2))


if __name__=='__main__':main()

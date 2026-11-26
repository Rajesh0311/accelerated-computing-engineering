import csv
import importlib.util
import json
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('reference',ROOT/'prior/baseline15/replay.py')
ref=importlib.util.module_from_spec(spec);spec.loader.exec_module(ref)
PRICES=(0,0.5,1,1.5,2)
BELIEFS=(0,0.5,1)
H=2
WAIT_COST=0.5


def choose(first,p,q,cost_aware):
    if abs(first)>0.25:return 'FLAG'
    return 'ACQUIRE' if not cost_aware or p+WAIT_COST<q*H else 'HOLD'


def execute(first,acquire,p,q,cost_aware):
    action=choose(first,p,q,cost_aware)
    if action=='HOLD':
        events=[{'elapsed_s':220,'action':'observe','status':'received','residual_K':first,'observation_attempts':1,'readings_delivered':1},
                {'elapsed_s':220,'action':'decide','status':'INCOMPLETE','residual_K':None,'observation_attempts':0,'readings_delivered':0}]
        result={'events':events,'decision':'INCOMPLETE','reason':'price_or_success_belief','resources':{'observation_attempts':1,'readings_delivered':1,'elapsed_s':220}}
    else:result=ref.replay(first,acquire,max_attempts=2,deadline=320)
    new_attempts=result['resources']['observation_attempts']-1
    waiting=(result['resources']['elapsed_s']-220)*0.005
    costs={'sunk_first':1,'new_attempt_price':new_attempts*p,'waiting':waiting,'unresolved':H*int(result['decision']=='INCOMPLETE')}
    return action,result,costs


def main():
    out=Path(sys.argv[1]);out.mkdir(exist_ok=False)
    source=json.loads((ROOT/'prior/baseline15/thermal_source.json').read_text())
    traces=[];cells=[];analytic_checks=0
    for q in BELIEFS:
        for p in PRICES:
            losses={};counts={}
            for name,aware in [('early_then_acquire',False),('cost_aware',True)]:
                total=0;complete=0;attempts=0
                for i,case in enumerate(source['cases']):
                    first=case['noisy'][source['times_s'].index(220)]
                    second=case['noisy'][source['times_s'].index(320)]
                    expected=1+(0 if abs(first)>0.25 else (min(H,p+WAIT_COST+(1-q)*H) if aware else p+WAIT_COST+(1-q)*H))
                    weighted=0
                    for available,weight in [(True,q),(False,1-q)]:
                        calls=[]
                        def acquire():calls.append(320);return second if available else None
                        action,result,costs=execute(first,acquire,p,q,aware)
                        assert len(calls)==result['resources']['observation_attempts']-1
                        assert result['resources']['observation_attempts']<=2 and result['resources']['elapsed_s']<=320
                        for key in ['observation_attempts','readings_delivered']:
                            assert sum(e[key] for e in result['events'])==result['resources'][key]
                        assert result['decision']!='CLEAR' or result['resources']['readings_delivered']==2
                        if action!='HOLD':assert result==ref.replay(first,lambda:second if available else None,max_attempts=2,deadline=320)
                        loss=sum(costs.values());weighted+=weight*loss
                        complete+=weight*int(result['decision']!='INCOMPLETE')
                        attempts+=weight*result['resources']['observation_attempts']
                        traces.append({'evaluator_index':i,'policy':name,'price':p,'declared_q':q,'available_branch':available,'branch_weight':weight,'counterfactual_zero_weight':weight==0,'action':action,'trace':result,'costs_synthetic_units':costs,'loss_synthetic_units':loss})
                    assert weighted==expected
                    analytic_checks+=1;total+=weighted
                losses[name]=total;counts[name]={'complete':complete,'incomplete':128-complete,'attempts':attempts}
                cells.append({'q':q,'price':p,'policy':name,'weighted_loss':total,**counts[name]})
            assert losses['cost_aware']<=losses['early_then_acquire']
    assert len(traces)==7680 and analytic_checks==3840
    for p,q in [(0.5,0.5),(1.5,1)]:assert choose(0,p,q,True)=='HOLD'
    def forbidden():raise AssertionError('unacquired source read')
    for first,p,q in [(0.251,0,1),(0,2,1),(0,0,0)]:execute(first,forbidden,p,q,True)
    _,adverse,costs=execute(0,lambda:None,1,1,True)
    assert adverse['decision']=='INCOMPLETE' and sum(costs.values())==4.5
    # Holding has sunk1 + unresolved2 =3: wrong availability belief costs1.5 extra.
    result={'trace_count':len(traces),'weighted_analytic_checks':analytic_checks,'cells':cells,
            'miscalibration':{'declared_q':1,'actual_available':False,'price':1,'query_loss':sum(costs.values()),'hold_loss':3},
            'scope':'SYNTHETIC_UTILITY_TRUSTED_DEVELOPMENT','traces':traces}
    (out/'results.json').write_text(json.dumps(result,sort_keys=True,indent=2,allow_nan=False)+'\n')
    with (out/'summary.csv').open('w') as f:
        w=csv.DictWriter(f,fieldnames=list(cells[0]));w.writeheader();w.writerows(cells)
    print(json.dumps({k:v for k,v in result.items() if k!='traces'},sort_keys=True,indent=2))


if __name__=='__main__':main()

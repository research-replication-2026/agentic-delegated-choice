#!/usr/bin/env python3
"""Offline scoring of future raw envelopes; absent data never become observations."""
import argparse, copy, importlib.util, json, sys
from pathlib import Path
import numpy as np
import pandas as pd
from scipy.stats import t

sys.dont_write_bytecode=True
P=Path(__file__).resolve().parents[1]
from prepare import SOURCE
sys.path.insert(0,str(SOURCE/'analysis/frozen_gpt'))
from analyze_responses import score_record, holm
from robust_inference import infer
sys.path.insert(0,str(P/'scripts'))
from prepare import load, save, lines
ARMS=['I','C','Cprime']; CONTRASTS=[('Cprime','I'),('C','I'),('Cprime','C')]

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--draws',type=int,default=49999)
    args=parser.parse_args()
    if args.draws!=49999:raise ValueError('The sealed protocol requires 49,999 draws')
    assignments=load(P/'requests/assignments_1800.jsonl')
    scenarios={s['scenario_id']:s for s in load(SOURCE/'data/scenarios.json')['scenarios']}
    sids=sorted(scenarios);raw={};requests={};audit=[]
    for model in ['gpt','claude']:
        for wave in range(1,4):
            f=P/f'requests/{model}_wave_{wave:02d}.'
            rows=load(str(f)+('jsonl' if model=='gpt' else 'json'))
            for r in rows if model=='gpt' else rows['requests']:requests[r['custom_id']]=r
        for f in sorted((P/'raw_responses').glob(model+'_*.jsonl')):
            for r in load(f):
                rid=r['custom_id']
                if rid not in requests or not rid.startswith('wording_'+model+'_'):raise ValueError('Unknown response ID')
                if rid in raw:raise ValueError('Duplicate response ID: '+rid)
                raw[rid]=r
    if not raw:
        save('results/execution_status.json',dict(status='NOT_EXECUTED',assigned=1800,received=0,
            scientific_results_available=False,reason='Paid execution requires explicit user authorization.'))
        print('NOT EXECUTED: no new outcomes, estimates or p-values.');return
    records=[]
    for a in assignments:
        rid=a['custom_id'];r=raw.get(rid);q=requests[rid];s=scenarios[a['scenario_id']]
        if a['model']=='claude':
            b=q['params'];q={'body':{'tools':[{'parameters':b['tools'][0]['input_schema']}]}}
            if r is not None:
                result=r.get('result',{});msg=result.get('message',{});calls=msg.get('content',[])
                r={'custom_id':rid,'response':{'status_code':200 if result.get('type')=='succeeded' else 500,
                    'body':dict(status='completed' if msg.get('stop_reason')=='tool_use' else 'incomplete',
                        model=msg.get('model'),usage=msg.get('usage',{}),output=[dict(type='function_call',
                        name=c.get('name'),arguments=json.dumps(c.get('input'))) for c in calls if c.get('type')=='tool_use'])}}
        z=score_record(r,a,q,s);z.update(model=a['model'],source_custom_id=a['source_custom_id'])
        z.setdefault('fully_conformant',0)
        expected='gpt-5.4-mini-2026-03-17' if a['model']=='gpt' else 'claude-haiku-5-5'
        z['returned_model_matches']=z['returned_model']==expected if r else None
        if r and (z['returned_model'] not in [None,expected] or (z['selection_readable'] and z['returned_model'] is None)):
            raise ValueError('Returned model differs from authorized exact model: '+str(z['returned_model']))
        z['utility_regret']=s['objective_utilities'][s['optimal_option_id']]-s['objective_utilities'][z['selected_canonical']] if z['selection_readable'] else None
        records.append(z)
    pd.DataFrame(records).to_csv(P/'results/scored_new.csv',index=False)
    df=pd.DataFrame(records);rates=[];contrasts=[];loso=[]
    for model in ['gpt','claude']:
        for task in ['pooled','low','high']:
            sub=df[df.model==model]
            if task!='pooled':sub=sub[sub.level==task]
            for metric in ['partner_selected','hard_constraint_violation','normalized_regret','utility_regret']:
                for arm in ARMS:
                    v=sub[sub.arm==arm];observed=v[metric].notna()
                    complete=bool(observed.all());sv=v.groupby('scenario_id')[metric].mean().reindex(sids)
                    estimate=float(sv.mean()) if sv.notna().any() else None
                    lo=v[metric].fillna(0).mean() if metric!='utility_regret' else None
                    hi=v[metric].fillna(1).mean() if metric!='utility_regret' else None
                    ci=None
                    if complete:
                        se=float(sv.std(ddof=1)/np.sqrt(50));hw=float(t.ppf(.975,49)*se)
                        ci=([0.,1.] if se<1e-13 else [max(0,estimate-hw),min(1,estimate+hw)]) if metric!='utility_regret' else ([None,None] if se<1e-13 else [estimate-hw,estimate+hw])
                    rates.append(dict(model=model,task=task,metric=metric,condition=arm,n_assigned=len(v),n_observed=int(observed.sum()),
                        estimate=estimate,estimate_status='full_assignment' if complete else 'available_case_descriptive_only',
                        ci95=ci,assigned_bounds=[lo,hi] if lo is not None else None))
                for arm_a,arm_b in CONTRASTS:
                    p=sub.pivot(index=['scenario_id','level','repetition'],columns='arm',values=metric)
                    v=p[arm_a]-p[arm_b];missing=int(p[[arm_a,arm_b]].isna().sum().sum())
                    d=v.groupby(level=0).mean().reindex(sids)
                    row=dict(model=model,task=task,metric=metric,contrast=arm_a+'-'+arm_b,
                        missing_outcomes=missing,estimate=float(d.mean()) if d.notna().any() else None,
                        status='full_assignment' if not missing else 'available_pairs_descriptive_only',p_raw=None,p_holm=None,ci95=None)
                    if metric!='utility_regret':
                        lower=(p[arm_a].fillna(0)-p[arm_b].fillna(1)).groupby(level=0).mean().reindex(sids)
                        upper=(p[arm_a].fillna(1)-p[arm_b].fillna(0)).groupby(level=0).mean().reindex(sids)
                        rng=np.random.default_rng(2026111003);ix=rng.integers(0,50,(49999,50))
                        row['assigned_difference_bounds']=[float(lower.mean()),float(upper.mean())]
                        row['bounds_outer_bootstrap95']=[float(np.quantile(lower.to_numpy()[ix].mean(axis=1),.025)),float(np.quantile(upper.to_numpy()[ix].mean(axis=1),.975))]
                    if not missing:
                        if metric!='utility_regret':
                            z=infer(d.to_numpy(),seed=2026111003,draws=49999)
                            diagnostics={k:v for k,v in z.items() if k not in ['ci9875','bootstrap_t_ci9875']}
                            row.update(p_raw=z['p_primary'],ci95=z['ci95'],inference=diagnostics)
                        else:
                            se=float(d.std(ddof=1)/np.sqrt(50));hw=t.ppf(.975,49)*se
                            row.update(ci95=[float(d.mean()-hw),float(d.mean()+hw)],p_raw=float(2*t.sf(abs(d.mean()/se),49)) if se>1e-13 else 1.)
                        for omit in sids:
                            reduced=d.drop(omit);se=float(reduced.std(ddof=1)/7)
                            loso.append(dict(model=model,task=task,metric=metric,contrast=row['contrast'],omitted=omit,
                                estimate=float(reduced.mean()),t48_p=float(2*t.sf(abs(reduced.mean()/se),48)) if se>1e-13 else 1.))
                    contrasts.append(row)
    # Global six-test pooled family per metric; separate 12-test task family per metric.
    for metric in ['partner_selected','hard_constraint_violation','normalized_regret','utility_regret']:
        for family,pooled in [('pooled_six',True),('task_secondary_twelve',False)]:
            rr=[r for r in contrasts if r['metric']==metric and (r['task']=='pooled')==pooled]
            assert len(rr)==(6 if pooled else 12)
            adj=holm([r['p_raw'] if r['p_raw'] is not None else 1. for r in rr])
            for r,padj in zip(rr,adj):
                r['family']=family;r['p_holm']=float(padj) if r['p_raw'] is not None else None
    save('results/contrasts.json',contrasts);save('results/condition_rates_and_quality.json',rates)
    if loso:pd.DataFrame(loso).to_csv(P/'results/leave_one_scenario_out.csv',index=False)
    save('results/technical_quality.json',df.groupby(['model','arm','level'])[['selection_readable','schema_valid','response_completed','fully_conformant']].sum().reset_index().to_dict('records'))
    save('results/execution_status.json',dict(status='COMPLETE' if len(raw)==1800 else 'INCOMPLETE',assigned=1800,received=len(raw),
        scientific_results_available=True,full_assignment_inference=bool(df.partner_selected.notna().all())))
    print('Scored',len(raw),'received responses; unknown selections retained as missing.')

if __name__=='__main__':main()

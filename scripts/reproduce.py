"""Recalculate release tables with Python 3.10+. No network access."""
from pathlib import Path
import csv, math, sys
from collections import Counter
root=Path(__file__).resolve().parents[1]
dest=Path(sys.argv[1]) if len(sys.argv)>1 else root/'generated'
dest.mkdir(parents=True,exist_ok=True)
def rows(n):
 with (root/'data'/(n+'.csv')).open(encoding='utf8',newline='') as f:return list(csv.DictReader(f))
def write(n,head,out):
 with (dest/(n+'.csv')).open('w',encoding='utf8',newline='') as f:
  w=csv.writer(f,lineterminator='\n');w.writerow(head.split());w.writerows(out)
def check(cond,what):
 if not cond:raise ValueError(what)
def key(v):return v['cycle'],v['obligation']
def ratio(k,n):
 if not n:return ['NA']*3
 p=k/n;z=1.959963984540054;d=1+z*z/n
 a=(p+z*z/(2*n))/d;b=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
 return [f'{100*x:.1f}' for x in (p,max(0,a-b),min(1,a+b))]
cs=rows('cycles');c={i['cycle']:i for i in cs}
o=rows('obligations');a=[x for x in o if x['approved']=='1'];h=rows('recovery')
v=rows('coordinates');paths=rows('paths');tr=rows('causes')
check(len(cs)==len(c)==100 and len(o)==len(set(map(key,o)))==369 and len(a)==335,'size')
check(len(v)==369 and set(map(key,o))==set(map(key,v)),'coordinates')
check(len(tr)==234 and len(paths)==379 and len(h)==len({x['cycle'] for x in h})==53,'sizes')
check(all(sum(x['cycle']==k for x in a)==int(z['approved']) for k,z in c.items()),'approved')
check(all((y['cycle'],y['obligation_id']) in set(map(key,o)) for y in tr),'trace keys')
check(all(bool(y['covered_by']) != (y['missing']=='1') for y in paths),'paths')
check(all(x['full'] in ('PASS','VIOLATION','HOLD') for x in a),'status')
def metrics(ids):
 b=[x for x in a if x['cycle'] in ids];out={}
 for name,col,val,mode in [('H1-1','audit','INSUFFICIENT','full'),('H1-2','audit','RECORD_DEFECT','full'),('H1-FP','audit','SUFFICIENT','full'),('H1-FP-form','audit','SUFFICIENT','form'),('H2','independent','UNSUPPORTED','full'),('H2-hold','independent','SUPPORTED','full')]:
  q=[x for x in b if x[col]==val];out[name]=(sum(x[mode]!='PASS' for x in q),len(q))
 for i in ['list2','list1']:
  q=[x for x in h if x[i]=='1' and x['cycle'] in ids]
  out['H3-'+i]=(sum(int(x['after']) for x in q),len(q))
 q=[x for x in b if x['h2_after'] and x['h2_after']!='NOT_IN_H3']
 out['H2-resolved']=(sum(x['h2_after']!='STILL_APPROVED_NOT_SUPPORTED' for x in q),len(q))
 return out
check(set(x['h2_after'] for x in a)=={'','STILL_APPROVED_NOT_SUPPORTED','NOT_IN_H3'},'H2 follow-up codes')
expected={'H1-1':(17,18),'H1-2':(5,5),'H1-FP':(79,312),'H1-FP-form':(37,312),'H2':(12,19),'H2-hold':(89,315),'H3-list2':(16,52),'H3-list1':(6,19),'H2-resolved':(0,15)}
check(metrics(c)==expected,metrics(c))
def report(groups):
 for label,ids in groups.items():
  for name,(k,n) in metrics(ids).items():
   yield [label,len(ids),name,k,n,*ratio(k,n)]
head='subset cycles metric numerator denominator pct wilson_low_pct wilson_high_pct'
write('main',head,report({'all':set(c)}))
groups={p:{k for k,z in c.items() if z['project']==p} for p in dict.fromkeys(z['project'] for z in cs)}
write('projects',head,report(groups))
sets={'minus_P12':set(c)-groups['P12']}
for group,keys in [('minus_tmp',['tmp']),('minus_guard',['guard']),('minus_union',['tmp','guard']),('minus_H3_tmp',['h3_tmp']),('minus_all_tmp',['tmp','h3_tmp'])]:
 sets[group]={k for k,z in c.items() if all(z[t]=='0' for t in keys)}
check(metrics(sets['minus_union'])['H2']==(5,11),'sensitivity')
write('sensitivity',head,report(sets))
write('strata',head,report({n+'_'+q:{k for k,z in c.items() if z[n]==q} for n in ['timing','stratum'] for q in sorted({x[n] for x in cs})}))
for name,items,fields in [('crosswalk',a,['audit','full']),('origins',tr,['layer','class','responsible']),('structures',a,['structures']),('H2_layers',[x for x in a if x['independent']=='UNSUPPORTED'],['test','content','eval_only'])]:
 counts=Counter(tuple(x[k] or 'NONE' for k in fields) for x in items)
 write(name,' '.join(fields)+' count',[(*k,n) for k,n in sorted(counts.items())])
print('PASS: 100 cycles, 369 obligations, 335 approved, 53 reassessed. RQ4 excluded.')

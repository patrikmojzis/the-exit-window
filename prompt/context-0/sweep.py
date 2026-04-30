#!/usr/bin/env python3
import importlib, statistics
import simulator_param as sim

BASE={
 'TOXIC_CASH':12,'TOXIC_DEBT':10,'TOXIC_RISK':1,'TOXIC_SCORE_MULT':2,'RISK_SCORE_PENALTY':3,'STRESS_SCORE_PENALTY':8,'DEFAULT_SCORE_PENALTY':15
}
SCENARIOS=[]
for cash in [10,12,14,16]:
 for debt in [8,10,12]:
  for score_mult in [1.0,1.5,2.0]:
   for risk_pen in [1,2,3]:
    SCENARIOS.append(dict(TOXIC_CASH=cash,TOXIC_DEBT=debt,TOXIC_SCORE_MULT=score_mult,RISK_SCORE_PENALTY=risk_pen))

def run_scenario(overrides, games=200):
 for k,v in BASE.items(): setattr(sim,k,v)
 for k,v in overrides.items(): setattr(sim,k,v)
 bots,wins,scores,defaults,tox,actions,openings,events=sim.simulate(1000+hash(tuple(sorted(overrides.items())))%100000,games)
 return {
  'overrides':overrides,
  'toxic_wr':wins['toxic_blitz']/games,
  'clean_wr':wins['clean_growth']/games,
  'toxic_score':statistics.mean(scores['toxic_blitz']),
  'clean_score':statistics.mean(scores['clean_growth']),
  'toxic_default':statistics.mean(1 if x else 0 for x in defaults['toxic_blitz']),
  'winner':max(bots,key=lambda b:wins[b])
 }

rows=[run_scenario(s) for s in SCENARIOS]
interesting=sorted(rows,key=lambda r:(abs(r['toxic_wr']-.25), -r['toxic_score']))[:20]
best_toxic=sorted(rows,key=lambda r:r['toxic_wr'], reverse=True)[:20]
with open('toxic_sweep.md','w') as f:
 f.write('# Toxic capital parameter sweep\n\nToy model: 108 scenarios × 200 games. Looking for toxic as situational, not auto-win or auto-lose.\n\n')
 f.write('## Highest toxic win rates\n\n')
 for r in best_toxic:
  f.write(f"- toxic_wr={r['toxic_wr']:.1%}, clean_wr={r['clean_wr']:.1%}, toxic_score={r['toxic_score']:.1f}, default={r['toxic_default']:.1%}, params={r['overrides']}\n")
 f.write('\n## Closest to 25% toxic win rate\n\n')
 for r in interesting:
  f.write(f"- toxic_wr={r['toxic_wr']:.1%}, clean_wr={r['clean_wr']:.1%}, toxic_score={r['toxic_score']:.1f}, default={r['toxic_default']:.1%}, params={r['overrides']}\n")
 print('wrote toxic_sweep.md')
 print(open('toxic_sweep.md').read()[:4000])

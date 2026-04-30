#!/usr/bin/env python3
"""Tiny deterministic balance probe for The Exit Window.
Not the game. A deliberately crude V0 simulator to find broken openings.
"""
from __future__ import annotations
from dataclasses import dataclass, field
import random, math, statistics, argparse
from collections import Counter, defaultdict

PRICES = {
    'dump': (2, 1.8),
    'discount': (3, 1.3),
    'standard': (4, 1.0),
    'premium': (5, 0.7),
}

TOXIC_CASH=12
TOXIC_DEBT=10
TOXIC_RISK=1
TOXIC_SCORE_MULT=2
RISK_SCORE_PENALTY=3
STRESS_SCORE_PENALTY=8
DEFAULT_SCORE_PENALTY=15

ACTIONS = ['expand','product','brand','patent','hire','hoard','capital_clean','capital_toxic','lobby','leak','hedge','stabilize']

@dataclass
class Player:
    bot: str
    cash: float = 12
    clean_debt: int = 0
    toxic_debt: int = 0
    capacity: int = 4
    quality: int = 1
    brand: int = 1
    team: int = 2
    moat: int = 0
    influence: int = 1
    inventory: int = 1
    risk: int = 0
    stress: int = 0
    default_count: int = 0
    units_hist: list[int] = field(default_factory=list)
    profit_hist: list[float] = field(default_factory=list)
    patents: list[int] = field(default_factory=list)
    hedge: str|None = None
    opening: str|None = None

@dataclass
class World:
    turn: int = 0
    capital_heat: int = 4
    regulatory_heat: int = 0
    public_trust: int = 4
    input_cost: int = 1
    wage: int = 1
    queued_event: str|None = None
    events: list[str] = field(default_factory=list)

class Game:
    def __init__(self, bots, seed=0):
        self.rng = random.Random(seed)
        self.players = [Player(bot=b) for b in bots]
        self.w = World()
        self.action_counts = Counter()
        self.openings = Counter()

    def choose(self, i):
        p = self.players[i]
        t = self.w.turn
        # returns price, action, optional target
        if p.bot == 'toxic_blitz':
            if t in (1,2) and p.toxic_debt < 20: return 'discount','capital_toxic',None
            if p.cash >= 5 and p.capacity < 10: return 'discount','expand',None
            if p.cash >= 4 and p.quality < 4: return 'standard','product',None
            return 'discount','brand',None
        if p.bot == 'clean_growth':
            if p.cash < 6: return 'standard','capital_clean',None
            if p.capacity < 8: return 'standard','expand',None
            if p.quality < 4: return 'premium','product',None
            return 'premium','brand',None
        if p.bot == 'lean_operator':
            if p.cash < 8 or p.stress > 1: return 'standard','stabilize',None
            if p.brand < 3: return 'standard','brand',None
            if p.quality < 3: return 'standard','product',None
            return 'standard','hedge',None
        if p.bot == 'patent_sleeper':
            if t <= 4 and p.cash >= 5: return 'standard','patent',None
            if p.cash < 5: return 'standard','stabilize',None
            if p.quality < 3: return 'premium','product',None
            return 'premium','brand',None
        if p.bot == 'hoarder':
            if p.cash >= 4*self.w.input_cost and p.inventory < 9: return 'discount','hoard',None
            if p.cash < 5: return 'standard','capital_clean',None
            return 'discount','expand',None
        if p.bot == 'regulator':
            target = max(range(len(self.players)), key=lambda j: self.players[j].toxic_debt + self.players[j].risk*3 if j!=i else -999)
            if self.w.regulatory_heat >= 3 and p.cash >= 3: return 'standard','lobby',None
            if self.players[target].toxic_debt + self.players[target].risk >= 6 and p.cash >= 2: return 'standard','leak',target
            if p.cash < 6: return 'standard','stabilize',None
            return 'standard','brand',None
        return 'standard','stabilize',None

    def run(self, turns=12):
        for t in range(1, turns+1):
            self.w.turn=t
            # mature patents
            for p in self.players:
                p.patents=[x-1 for x in p.patents]
                matured=sum(1 for x in p.patents if x<=0)
                if matured: p.moat += matured
                p.patents=[x for x in p.patents if x>0]
            orders=[self.choose(i) for i in range(len(self.players))]
            for p,(_,a,_) in zip(self.players,orders):
                if t==1: p.opening=a; self.openings[(p.bot,a)] += 1
                self.action_counts[(p.bot,a)] += 1
            self.apply_actions(orders)
            event=self.w.queued_event; self.w.queued_event=None
            if event: self.w.events.append(event)
            units=self.allocate_demand(orders, event)
            self.cashflow(orders, units, event)
            self.update_world(orders)
            self.queue_event()
        return self.scores()

    def apply_actions(self, orders):
        # leaks after brand actions? keep simple: actions simultaneous but leak can hit brand after increases.
        leaks=[]
        for i,(price,a,target) in enumerate(orders):
            p=self.players[i]
            if a=='expand' and p.cash>=5: p.cash-=5; p.capacity+=2
            elif a=='product' and p.cash>=4 and p.quality<5: p.cash-=4; p.quality+=1
            elif a=='brand' and p.cash>=3 and p.brand<6: p.cash-=3; p.brand+=1
            elif a=='patent' and p.cash>=5: p.cash-=5; p.patents.append(2)
            elif a=='hire' and p.cash>=3*self.w.wage and p.team<6: p.cash-=3*self.w.wage; p.team+=1
            elif a=='hoard' and p.cash>=4*self.w.input_cost: p.cash-=4*self.w.input_cost; p.inventory+=4; p.risk+=1; self.w.regulatory_heat+=1
            elif a=='capital_clean': p.cash+=8; p.clean_debt+=8; self.w.capital_heat+=1
            elif a=='capital_toxic': p.cash+=TOXIC_CASH; p.toxic_debt+=TOXIC_DEBT; p.risk+=TOXIC_RISK; self.w.capital_heat+=2
            elif a=='lobby' and p.cash>=3: p.cash-=3; p.influence=min(5,p.influence+1); self.w.regulatory_heat=max(0,self.w.regulatory_heat-1); p.hedge='regulation'
            elif a=='leak' and p.cash>=2 and target is not None: p.cash-=2; p.risk+=1; leaks.append((i,target))
            elif a=='hedge' and p.cash>=2: p.cash-=2; p.hedge=self.rng.choice(['capital','supply','regulation','talent','demand'])
            elif a=='stabilize': p.cash+=3; p.stress=max(0,p.stress-2)
        for i,j in leaks:
            t=self.players[j]; attacker=self.players[i]
            dirt=t.risk + t.toxic_debt//10 + t.stress
            if dirt>=3:
                t.brand=max(0,t.brand-1); t.risk+=1
            else:
                attacker.risk+=1; attacker.brand=max(0,attacker.brand-1)
            self.w.regulatory_heat+=1

    def allocate_demand(self, orders, event):
        n=len(self.players)
        demand=5*n
        if event=='demand_boom': demand += 2*n
        if event=='demand_backlash': demand = max(n, demand-2*n)
        appeals=[]
        for p,(price,a,target) in zip(self.players,orders):
            _,mult=PRICES[price]
            appeal=p.capacity*mult*max(.2,1+.15*(p.quality-1)+.10*(p.brand-1)+.20*p.moat+.05*(p.team-2))
            appeals.append(appeal)
        remaining=set(range(n)); units=[0]*n; rem_demand=demand
        # waterfill capacity
        while remaining and rem_demand>0:
            total=sum(appeals[i] for i in remaining)
            if total<=0: break
            capped=[]
            raw={i: rem_demand*appeals[i]/total for i in remaining}
            for i,u in raw.items():
                if u>=self.players[i].capacity:
                    units[i]=self.players[i].capacity; capped.append(i)
            if not capped:
                floors={i:math.floor(raw[i]) for i in remaining}
                for i,v in floors.items(): units[i]=v
                left=rem_demand-sum(floors.values())
                for i,_ in sorted(((i,raw[i]-floors[i]) for i in remaining), key=lambda x:x[1], reverse=True)[:left]:
                    units[i]+=1
                break
            for i in capped: remaining.remove(i)
            rem_demand=demand-sum(units)
        return units

    def cashflow(self, orders, units, event):
        for p,(price,a,target),u in zip(self.players,orders,units):
            unit_price,_=PRICES[price]
            inv=min(p.inventory,u); p.inventory-=inv
            input_cost=self.w.input_cost + (2 if event=='supply_crunch' and p.hedge!='supply' else 0)
            cogs=(u-inv)*input_cost
            wage_cost=p.team*self.w.wage + (p.team if event=='talent_strike' and p.hedge!='talent' else 0)
            debt_service=math.ceil(p.clean_debt/8)+math.ceil(p.toxic_debt/5)
            if event=='rate_shock' and p.hedge!='capital': debt_service += math.ceil((p.clean_debt+p.toxic_debt)/10)
            revenue=u*unit_price
            profit=revenue-cogs-wage_cost-debt_service
            p.cash += profit
            if price=='dump' and u>0:
                p.brand=max(0,p.brand-1); self.w.public_trust=max(0,self.w.public_trust-1)
                if u>=max(1,.3*sum(units)): self.w.regulatory_heat+=1
            if price=='premium' and u>=2:
                if p.quality+p.brand+p.moat>=4: p.brand=min(6,p.brand+1)
                else: p.brand=max(0,p.brand-1)
            if profit<0 and p.toxic_debt>0: p.stress+=1
            if profit>0 and p.cash>=3: p.stress=max(0,p.stress-1)
            if event=='rate_shock' and p.toxic_debt and p.hedge!='capital': p.stress+=1
            if p.cash<0:
                emergency=int(math.ceil(-p.cash+2)); p.toxic_debt+=emergency; p.cash=0; p.stress+=1
            if p.stress>=5 or p.clean_debt+p.toxic_debt>36:
                p.default_count+=1; p.cash=3; p.clean_debt=math.floor(p.clean_debt*.5); p.toxic_debt=math.floor(p.toxic_debt*.6); p.capacity=max(1,p.capacity-2); p.brand=max(0,p.brand-2); p.team=max(1,p.team-1); p.risk=max(0,p.risk-2); p.stress=2; self.w.capital_heat=max(0,self.w.capital_heat-2); self.w.public_trust=max(0,self.w.public_trust-1)
            p.units_hist.append(u); p.profit_hist.append(profit); p.hedge=None

    def update_world(self, orders):
        hires=sum(1 for _,a,_ in orders if a=='hire')
        hoards=sum(1 for _,a,_ in orders if a=='hoard')
        expands=sum(1 for _,a,_ in orders if a=='expand')
        if hires>=2: self.w.wage+=1
        if hoards>=1 or expands>=2: self.w.input_cost+=1
        self.w.input_cost=max(1,min(5,self.w.input_cost)); self.w.wage=max(1,min(4,self.w.wage))
        self.w.capital_heat=max(0,min(8,self.w.capital_heat))
        self.w.regulatory_heat=max(0,min(8,self.w.regulatory_heat))
        self.w.public_trust=max(0,min(8,self.w.public_trust))

    def queue_event(self):
        n=len(self.players)
        total_debt=sum(p.clean_debt+p.toxic_debt for p in self.players)
        total_inv=sum(p.inventory for p in self.players)
        pressures={
            'rate_shock': self.w.capital_heat + total_debt//(6*n),
            'reg_enforcement': self.w.regulatory_heat,
            'supply_crunch': self.w.input_cost + total_inv//(4*n),
            'talent_strike': self.w.wage,
            'demand_backlash': 8-self.w.public_trust,
            'demand_boom': self.w.public_trust+self.w.capital_heat//2,
        }
        ev,score=max(pressures.items(), key=lambda x:x[1])
        if score>=7: self.w.queued_event=ev

    def scores(self):
        out=[]
        for p in self.players:
            avg_units=sum(p.units_hist[-3:])/max(1,len(p.units_hist[-3:]))
            avg_profit=sum(p.profit_hist[-3:])/max(1,len(p.profit_hist[-3:]))
            traction=avg_units+p.quality+p.brand+2*p.moat
            asset=p.capacity+p.team+p.influence+p.inventory//2
            mult=2+self.w.capital_heat//2
            score=p.cash+mult*traction+2*avg_profit+asset-p.clean_debt-TOXIC_SCORE_MULT*p.toxic_debt-RISK_SCORE_PENALTY*p.risk-STRESS_SCORE_PENALTY*p.stress-DEFAULT_SCORE_PENALTY*p.default_count
            out.append((score,p))
        return out

def simulate(seed, games=500):
    bots=['toxic_blitz','clean_growth','lean_operator','patent_sleeper','hoarder','regulator']
    wins=Counter(); scores=defaultdict(list); defaults=defaultdict(list); tox=defaultdict(list); actions=Counter(); openings=Counter(); events=Counter()
    for g in range(games):
        game=Game(bots, seed+g)
        res=game.run()
        res_sorted=sorted(res, key=lambda x:x[0], reverse=True)
        wins[res_sorted[0][1].bot]+=1
        for sc,p in res:
            scores[p.bot].append(sc); defaults[p.bot].append(p.default_count); tox[p.bot].append(p.toxic_debt)
        actions.update(game.action_counts); openings.update(game.openings); events.update(game.w.events)
    return bots,wins,scores,defaults,tox,actions,openings,events

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--games',type=int,default=500); ap.add_argument('--seed',type=int,default=42); ap.add_argument('--out',default='balance_report.md'); args=ap.parse_args()
    bots,wins,scores,defaults,tox,actions,openings,events=simulate(args.seed,args.games)
    lines=['# The Exit Window V0 crude balance probe','',f'Games: {args.games}', '', '## Win rates','']
    for b in bots:
        lines.append(f'- {b}: {wins[b]} / {args.games} = {wins[b]/args.games:.1%}; avg score {statistics.mean(scores[b]):.1f}; default rate {statistics.mean(1 if x else 0 for x in defaults[b]):.1%}; avg toxic debt {statistics.mean(tox[b]):.1f}')
    lines += ['', '## Event frequencies','']
    for ev,c in events.most_common(): lines.append(f'- {ev}: {c}')
    lines += ['', '## Action frequencies by bot','']
    for b in bots:
        total=sum(c for (bb,a),c in actions.items() if bb==b)
        bits=', '.join(f'{a}:{c}' for (bb,a),c in actions.items() if bb==b)
        lines.append(f'- {b} ({total}): {bits}')
    lines += ['', '## Opening actions','']
    for (b,a),c in openings.most_common(): lines.append(f'- {b}: {a} ({c})')
    lines += ['', '## Immediate interpretation','', '- This is a toy probe, not proof. It intentionally lacks negotiation and many subtleties.', '- If one bot wins >35–40% in a 6-bot table, treat it as a balance smell.', '- Compare toxic_blitz, hoarder, and patent_sleeper first; those are most likely to expose degenerate tempo, market-pressure, or delayed-payoff problems.']
    open(args.out,'w').write('\n'.join(lines)+'\n')
    print('\n'.join(lines[:40]))

if __name__=='__main__': main()

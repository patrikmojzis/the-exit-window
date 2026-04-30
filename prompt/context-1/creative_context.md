# The Exit Window — Creative Context / North Star

Give this to the coding/design agent alongside the implementation prompt if you want it to preserve the soul of the game.

## One-line pitch

**A simultaneous-turn economic strategy game where founders use clean growth, dirty leverage, market manipulation, and timing to cash out during a fragile exit window before consequences catch up.**

## The fantasy

You are not just “building a company.” You are managing a story the market believes.

Every player is trying to create a company that looks valuable enough to exit. Some do it honestly. Some borrow aggressively. Some fake traction. Some manipulate supply. Some expose others. Some just survive while everyone else overextends.

The core question every turn:

> Do I build real value, buy time, shape the market, or hide the mess long enough to exit?

## What should make players smile

- “Oh shit, the window opened and I’m not ready.”
- “I can exit now with a suspicious valuation… or wait one more turn and maybe explode.”
- “He’s dumping prices. I know he’s dirty. Can I leak him before he exits?”
- “I hoarded inputs and now everyone’s expansion is expensive.”
- “My clean boring company survived the crash and suddenly looks genius.”
- “My fake traction worked… until diligence.”

## Design pillars

### 1. Easy to learn, hard to master

New player understanding:
- build product/brand/capacity
- choose price posture
- manage cash/debt/risk
- exit when the window is open

Advanced mastery:
- timing exit windows
- reading hidden risk bands
- manipulating macro pressure
- punishing dirty players
- making debt work without defaulting
- deciding when fake reported value beats real value

### 2. Every playthrough tells a different market story

The game should not always be “best engine wins.” Different tables should produce different stories:
- frothy VC bubble
- dirty roll-up crash
- supply crunch monopoly
- clean operator survives recession
- fake traction unicorn implodes
- patent moat wins late
- regulator player nukes risky leaders

### 3. Debt buys timing, not stats

Debt should not simply be “+cash with penalty.” That is boring.

Debt should let you do something before others can:
- blitz expand
- subsidize dumping
- fake traction
- accelerate moat
- poach talent
- prepare exit faster

But if timing fails, it becomes a trap.

### 4. Public vs private truth matters

Players should not know exact internals of rivals. They see:
- public traction
- reputation
- debt/risk bands
- market news
- suspicious behavior

The fun is reading the table:
- Is that growth real?
- Is that player overlevered?
- Are they about to exit?
- Should I attack, imitate, or stay clean?

### 5. Diligence Leak is a truth weapon, not a fireball

Leaks should punish dirty/high-risk players hard.

But leaking clean players should backfire. This prevents attack spam and creates deduction.

### 6. The exit window is the main clock

The game should not feel like “12 turns then score.”

It should feel like a market window is opening and closing:
- froth creates opportunity
- macro shocks close it
- dirty players race to leave before audit
- clean players may wait for stronger fundamentals

## What to avoid

- Too many stats that do not change decisions.
- Actions that are just “+1 stat.”
- Debt as generic cash.
- Random events that feel arbitrary.
- Leak/attack spam.
- One solved opening.
- UI before economy.
- Perfect information; hidden uncertainty is important.
- Pure morality scoring. Dirty should sometimes win. Clean should often survive. Both must be viable.

## Tone / theme

Modern startup-finance satire, not medieval trading.

Inspirations/vibes:
- VC bubble mechanics
- WeWork / Theranos / SPAC / roll-up energy
- market cycles and cheap-money traps
- boardroom poker
- “the company is fine if we can close the round before Tuesday”

Funny, but mechanically serious.

## Agent/API friendliness

The game should be excellent for AI agents:
- complete JSON state
- `legal_actions` endpoint/function
- concise public/private reports
- deterministic replay
- hidden info handled explicitly
- simultaneous orders
- clear action schemas
- explainable end-of-turn events

Agents should be able to form strategies like:
- clean compounder
- dirty exit rusher
- hoarder
- activist/regulator
- patent sleeper
- macro hedger
- price war psycho

## Core design test

After any proposed mechanic, ask:

1. What decision does this create?
2. What information does a player need to use it well?
3. What is its conversion path to winning or harming rivals?
4. What counters it?
5. Does it make the exit-window story sharper?

If the answer is weak, cut it.

## North-star sentence

**The Exit Window is a game about turning leverage into timing, timing into valuation, and valuation into escape — unless the truth catches up first.**

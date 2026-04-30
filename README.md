# The Exit Window

Pure Python V1 engine/simulator for **The Exit Window**, an async simultaneous-turn economic strategy game about buying timing with liabilities and escaping before diligence catches up.

No UI yet. This repo is the economy probe: deterministic engine, bot harness, tests, and generated balance report.

## Run

```bash
python3 -m unittest discover -s tests
python3 -m exit_window.sim --games 500 --seed 42 --out balance_report.md
```

Python 3.11+ is required. The current implementation has no runtime dependencies outside the standard library.

## Use The Engine

```python
from exit_window import ExitWindowGame, Order

game = ExitWindowGame(["a", "b"], seed=7)
print([option.to_dict() for option in game.legal_actions("a")])

report = game.play_turn([
    Order("a", "toxic_capital", "discount"),
    Order("b", "product", "standard"),
])

print(report.public)
print(report.private["a"])
```

## Package Layout

- `exit_window/config.py` - exposed rule knobs for balance sweeps.
- `exit_window/models.py` - JSON-friendly dataclasses for orders, state, reports.
- `exit_window/engine.py` - deterministic simultaneous-turn engine.
- `exit_window/bots.py` - dumb archetype bots.
- `exit_window/sim.py` - rotating 6-player simulation harness and report writer.
- `tests/test_engine.py` - required behavior coverage.
- `balance_report.md` - latest 500-game smoke report.
- `DECISIONS.md` - formulas, simplifications, and balance notes.

## Bot Archetypes

- `clean_growth`
- `toxic_blitz`
- `patent_sleeper`
- `hoarder_supply_shark`
- `regulator_diligence_shark`
- `lean_operator`
- `price_war_griefer`
- `exit_timer`

The harness rotates 8 bots through 6-player games, because the engine enforces the 2-6 player rule.

## Current Balance Read

The latest generated report shows clean growth and patent sleeper above the 35% smell line, toxic blitz viable, and hoarder/regulator/price-war underpowered. That is not a bug in the handoff; it is the first useful balance target.

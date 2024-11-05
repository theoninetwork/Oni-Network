# Contributing to Oni Network

## Getting Started

```bash
git clone https://github.com/theoninetwork/OniNetwork.git
cd OniNetwork
pip install -e ".[dev]"
pytest tests/ -v
```

## Development Workflow

1. Fork and create a feature branch: `feature/your-feature`
2. Write tests first — all new logic requires test coverage
3. Run the full suite before committing: `pytest tests/ -v`
4. Follow Conventional Commits: `feat:`, `fix:`, `test:`, `docs:`, `chore:`
5. Open a pull request against `main`

## Code Standards

- Python 3.10+ type hints throughout
- No external runtime deps beyond what's in `requirements.txt`
- Analyzer classes must expose a `score(pulse: NetworkPulse) -> float` method
- Scores must always be in `[0.0, 100.0]`

## Adding a New Analyzer

1. Create `oni/analyzers/your_analyzer.py`
2. Implement `score(self, p: NetworkPulse) -> float`
3. Add tests in `tests/test_analyzers.py`
4. Wire into `OniEngine` weights in `oni/engine.py`

## Reporting Issues

Open an issue with the contract address, input metrics, and the unexpected verdict/score you received.

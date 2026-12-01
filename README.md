# Alamgir

A Python project scaffold. This repository started empty and was bootstrapped
with a modern `src` layout, packaging metadata, tests, linting, and CI.

## Requirements

- Python >= 3.8

## Install (editable, with dev tools)

```bash
pip install -e ".[dev]"
```

## Usage

```python
from alamgir import greet, add, divide

print(greet("Alamgir"))   # Hello, Alamgir!
print(add(2, 3))          # 5
print(divide(10, 2))     # 5.0
```

## Development

Run the test suite:

```bash
pytest
```

Lint and format with Ruff:

```bash
ruff check .
ruff format .
```

## Project layout

```
Alamgir/
├── .github/workflows/ci.yml   # CI: lint + test on push/PR
├── src/alamgir/               # package source
├── tests/                     # pytest tests
├── pyproject.toml             # packaging + tool config
├── .gitignore
├── LICENSE
└── README.md
```

## License

MIT — see [LICENSE](LICENSE).

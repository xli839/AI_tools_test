# Calculator

A small Python calculator package with basic arithmetic functions.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

## Run Tests

```bash
pytest
```

## Usage

```python
from calculator import add, subtract, multiply

add(2, 3)       # 5
subtract(5, 2)  # 3
multiply(4, 3)  # 12
```

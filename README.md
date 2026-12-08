# aoc-helpers

Reusable Python utilities for Advent of Code solutions.

## Install from GitHub

```sh
python -m pip install "aoc-helpers @ git+https://github.com/flying-scotsman/aoc-2025.git@main"
```

## Use

```python
from aoc_helpers import Graph, Grid, get_input, get_two_sections

lines = get_input("inputs/day1.txt")
grid = Grid.from_filename("inputs/day3.txt")
```

The package also provides `get_two_lists`, `get_nested_lists`, and
`measure_runtime`.

# lingua-sentences

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

> Rule-based sentence boundary detection that respects common abbreviations.

Part of [**Lingua Lab**](https://github.com/Sakibpedia/lingua-lab) — a family of small,
dependency-free analytical-linguistics libraries by [S M Nazmuz Sakib](https://github.com/Sakibpedia).

## Install

```bash
pip install -e .
```

No runtime dependencies — standard library only.

## Usage

```python
from lingua_sentences import split

print(split("Dr. Smith arrived. He was late."))
```

## Design notes

A naive punctuation split is followed by a merge pass for known abbreviations such as `Dr.`, `Mr.` and `e.g.`, preventing false sentence breaks.

## Testing

```bash
pip install -e ".[dev]"
pytest
```

4 tests included.

## License

MIT © S M Nazmuz Sakib (2026).

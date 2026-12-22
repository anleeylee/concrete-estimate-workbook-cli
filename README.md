# Concrete Estimate Workbook CLI

> Offline companion for the [ConcreteSketch concrete cost calculator](https://concretesketch.com/concrete-cost-calculator). Project portal: [ConcreteSketch — sketch the pour, get the order](https://concretesketch.com/).

**Offline multi-estimate concrete pricing workbook with line provenance, markup, line-level tax and deposit reporting.**

**Keywords:** concrete cost estimator, construction quote, estimate workbook, markup tax deposit, provenance, Python CLI

## Why this PC companion exists

ConcreteSketch produces an interactive client quote. This PC workbook reprices many estimates from CSV, retains line-level source notes and applies tax classes separately instead of hiding every rate in one browser session.

## Features

- Multiple estimates and material/labor/delivery/other line items
- Configurable markup, per-line tax rate and deposit calculation
- USER_SUPPLIED or REFERENCE provenance retained on every line
- Detailed CSV lines and grouped JSON totals for accounting review

![Concrete Estimate Workbook CLI offline workflow](docs/overview.svg)

## Quick start

Requires Python 3.10+. No third-party runtime packages, account, API key or network connection is needed.

```bash
git clone https://github.com/anleeylee/concrete-estimate-workbook-cli.git
cd concrete-estimate-workbook-cli
$env:PYTHONPATH = "src"  # Windows PowerShell
python -m concrete_estimate_workbook.cli --input examples/estimate-lines.csv --lines priced-lines.csv --output estimate-summary.json --markup 20 --deposit 30
python -m unittest discover -s tests -v
```

On macOS/Linux, use `export PYTHONPATH=src` instead of the PowerShell environment assignment. You can also run `pip install -e .` and use the installed `concrete-estimate-workbook-cli` command.

## Input contract

CSV columns:

```text
estimate_id, category, description, quantity, unit, unit_price, tax_rate_pct, provenance, source_note
```

Numeric fields use the units in their names. The example file demonstrates the complete schema. Invalid, negative or inconsistent quantities fail loudly rather than receiving invented defaults.

## Outputs and calculation boundaries

- Intermediate calculations remain unrounded until a documented purchase, vehicle or reporting boundary.
- Reference constants are separated from user-supplied prices, plant rules and vehicle ratings.
- Outputs are deterministic and suitable for reproducible estimating, testing and data analysis.

## Companion open dataset

The repository includes the same files published as **[Concrete Calculator Parameter Registry](https://www.kaggle.com/datasets/leeanleey/concrete-calculator-parameters)** on Kaggle:

- `data/parameter_registry.csv`
- `data/source_registry.csv`
- `data/cost_model_test_cases.csv`
- `data/data_dictionary.csv`

`data/data_dictionary.csv` defines every published column. `scripts/reproduce_data.py` regenerates the derived tables with the package code. Data is CC BY 4.0; code is MIT.

## Methodology and sources

- [ConcreteSketch methodology and parameter data dictionary](https://concretesketch.com/about) — calculation assumptions, rounding boundaries and provenance tiers.
- [ConcreteSketch concrete cost calculator](https://concretesketch.com/concrete-cost-calculator) — interactive browser version and worked examples.
- [QUIKRETE Concrete Mix No. 1101 data sheet](https://www.quikrete.com/pdfs/data_sheet-concrete%20mix%201101.pdf?sl_via=direct) — nominal bag yields where applicable.

## Limitations

No live regional prices. Every price and tax rate is user supplied or explicitly marked as a reference. Confirm tax treatment, contract terms, plant quotes and labor agreements before sending a client quote.

## Repository structure

```text
concrete-estimate-workbook-cli/
├── README.md
├── index.html
├── sitemap.xml
├── LICENSE
├── CONTRIBUTING.md
├── CHANGELOG.md
├── pyproject.toml
├── requirements.txt
├── .gitignore
├── docs/
│   └── overview.svg
├── examples/
│   └── estimate-lines.csv
├── src/concrete_estimate_workbook/
│   ├── __init__.py
│   ├── __main__.py
│   ├── core.py
│   └── cli.py
├── tests/
│   └── test_core.py
├── scripts/
│   └── reproduce_data.py
└── data/
    ├── LICENSE
    ├── parameter_registry.csv
    ├── source_registry.csv
    ├── cost_model_test_cases.csv
    ├── data_dictionary.csv
```

## Citation

```text
ConcreteSketch contributors (2026). Concrete Estimate Workbook CLI (Version 1.0.0) [Computer software].
https://github.com/anleeylee/concrete-estimate-workbook-cli
Companion data: https://www.kaggle.com/datasets/leeanleey/concrete-calculator-parameters
```

## Contributing and license

See [CONTRIBUTING.md](CONTRIBUTING.md) and [CHANGELOG.md](CHANGELOG.md). Code is released under the [MIT License](LICENSE); datasets under [CC BY 4.0](data/LICENSE).

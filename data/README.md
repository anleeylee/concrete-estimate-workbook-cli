# Concrete Calculator Parameter Registry

> Citation-ready open data companion to the [ConcreteSketch concrete cost calculator](https://concretesketch.com/concrete-cost-calculator). Maintained with links to [ConcreteSketch](https://concretesketch.com/).

## Overview

The registry separates exact definitions, manufacturer-nominal values, industry guidance, code references and editable site defaults. A site default is never represented as a code requirement or live market fact. Cost-model cases are synthetic arithmetic checks with explicit reference prices; they are not regional price data or tax advice.

## Files

- `parameter_registry.csv` — 40 data rows.
- `source_registry.csv` — 11 data rows.
- `cost_model_test_cases.csv` — 4 data rows.
- `data_dictionary.csv` — field names, inferred data types and definitions for every file.
- `datapackage.json` — machine-readable resource manifest.
- `dataset-metadata.json` — Kaggle publication metadata.

## Data provenance and scope

- **Source-listed rows** retain publisher, URL, verification status and applicability notes.
- **Derived rows** are deterministic calculations from the documented formulas, not field measurements.
- **Synthetic scenarios** test algorithms under explicit inputs; they are not presented as supplier prices, legal vehicle ratings or universal plant policies.
- Empty or unknown values are not imputed. Check `record_type`, `verification_status`, `scope` and source URLs before reuse.

## Sources and methodology

- [ConcreteSketch parameter dictionary](https://concretesketch.com/about#data-dictionary)
- [QUIKRETE No. 1101 data sheet](https://www.quikrete.com/pdfs/data_sheet-concrete%20mix%201101.pdf?sl_via=direct)
- [NRMCA CIP 6 mirror](https://www.armofmn.com/assets/pdf/06pr/)
- [Southern Rebar weight table](https://www.southernrebar.com/reference/rebar-weight-per-linear-foot)
- [IRC stairways reference](https://up.codes/s/stairways-and-handrails)

## Reuse and citation

CSV files use UTF-8 encoding and comma delimiters. Numeric values retain enough precision to reproduce the published results; display rounding alone does not define purchase rounding.

```text
ConcreteSketch contributors (2026). Concrete Calculator Parameter Registry (Version 1.0.0) [Data set].
https://www.kaggle.com/datasets/leeanleey/concrete-calculator-parameters
Project portal: https://concretesketch.com/
```

License: **Creative Commons Attribution 4.0 International (CC BY 4.0)**. Attribute ConcreteSketch, link to the license and indicate changes. Code that regenerates derived tables is available in the matching GitHub repository and is MIT licensed.

## Version

- 1.0.0 — initial public release, 2026-12-19.

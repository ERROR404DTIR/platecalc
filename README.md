# PlateCalc

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB) ![Dependencies](https://img.shields.io/badge/dependencies-none-16A34A) ![License](https://img.shields.io/badge/license-MIT-blue)

<p align="center"><img src="assets/banner.svg" alt="PlateCalc animated banner" width="100%"></p>

PlateCalc turns a simple well/sample/value export into a reproducible summary. It subtracts the mean blank reading and reports replicate statistics without making biological interpretations.

## Features
- Reads CSV rows with sample and numeric value columns.
- Optionally subtracts the mean of a named blank sample.
- Reports replicate count, mean, sample standard deviation and CV percent.
- Exports machine-readable JSON and CSV summaries.

## Quick start
Python 3.10+; Python standard library only.

```bash
python3 main.py plate.csv --blank-sample blank
python3 main.py plate.csv --csv-out summary.csv
python3 main.py --self-test
python3 -m unittest discover -s tests -v
```

## Input and output
CSV requires sample and value columns; well and replicate columns are preserved only as source metadata. Blank correction is optional.

## Scope
This is a numerical summarizer. It does not identify assays, choose a biological model or infer clinical meaning from measurements.

## Layout
- `main.py` - command-line application.
- `tests/test_main.py` - synthetic regression tests.
- `assets/banner.svg` - lightweight animated project graphic.
- `.github/workflows/tests.yml` - automated test workflow.

## Contributing
Include a small synthetic fixture and an expected result with bug reports. Keep processing local and add regression tests for new behavior.

## License
MIT. See [LICENSE](LICENSE).

More projects and notes: [error404dt.ir](https://error404dt.ir).

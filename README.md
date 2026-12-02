# Restaurant Tips Visualization

This project explores Seaborn's `tips` sample dataset with a Jupyter notebook
and a rendered HTML report. It focuses on how bills and tips vary by meal time
and day of the week.

## Existing reports

- [`tips_visualization.ipynb`](tips_visualization.ipynb) contains the analysis.
- [`tips_visualization.html`](tips_visualization.html) is a browser-friendly
  notebook export.
- [`charts/`](charts/) contains the exported charts and dashboard.
- `src/tips_visualization/` provides reusable data, analysis, chart, and CLI
  functions.

The analysis compares bill amounts, tip amounts, tip percentages, and numeric
correlations. The charts are descriptive: associations in this sample do not
establish that one factor causes another.

## Run the project

Python 3.10 or newer is required. Install the package and test dependencies:

```shell
python -m pip install -e ".[test]"
```

The CLI loads Seaborn's sample dataset, prints summary metrics, and exports six
PNG charts. Seaborn may need internet access to download the dataset on first
use.

```shell
tips-viz --output-dir charts
```

Run the automated tests with:

```shell
python -m pytest
```

# Regression Error Report

When comparing regressors, look beyond R². An average signed error near zero can hide substantial over- and underprediction; the absolute errors make that easier to spot.

```python
from regression_error_report import error_report

metrics = error_report([10, 20], [12, 16])
assert metrics["mae"] == 3
print(metrics["mean_error"])  # -1.0
```

The bundled command reports MAE, RMSE, median absolute error, signed bias (prediction minus observation), R² and mean absolute percentage error.

```bash
python regression_error_report.py
python -m unittest -v
```

Running the included three-observation demonstration produces MAE about 1.3333, RMSE about 1.6330, bias 0 and R² 0.96. MAPE is about 10% on three nonzero observations.

Constant observed targets yield `None` for R²; R² can be negative in other cases. MAPE excludes zero observed values and includes its support count, or returns `None` if none remain. Near-zero observations may still distort it.

Input values must be finite and observations/predictions aligned. Metrics are unweighted; compare RMSE only across targets in comparable units. The module doesn't train a regressor or fetch data. Python 3.10+, no dependencies.

MIT license.

# Regression Error Report

Compute MAE, RMSE, median absolute error, mean prediction bias, R² and mean
absolute percentage error in one transparent summary.

## Example (Python 3.10+)

    python regression_error_report.py
    python -m unittest -v

    from regression_error_report import error_report
    metrics = error_report([10, 20], [12, 16])
    assert metrics["mae"] == 3

Mean error is prediction minus observation. Constant observed targets make R²
undefined (`None`); R² can be negative. MAPE excludes zero observations and
reports the number included. If no nonzero targets exist it returns `None`.

## Scope

All observations have equal weight. Use like-for-like units; avoid comparing
RMSE across differently scaled targets. MAPE may be unstable near zero.
No data fetching, model fitting or confidence estimates.

MIT License.

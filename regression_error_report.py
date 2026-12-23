"""Numerical errors and goodness-of-fit for a regression model."""
import json
import math
from statistics import median


def error_report(observed, estimated):
    a, b = [float(x) for x in observed], [float(x) for x in estimated]
    if not a or len(a) != len(b):
        raise ValueError("provide nonempty sequences of equal length")
    if not all(math.isfinite(x) for x in a + b):
        raise ValueError("observations and predictions must be finite")
    residual = [p - y for y, p in zip(a, b)]
    if not all(math.isfinite(x) for x in residual):
        raise ValueError("residual overflow")
    n = len(a)
    absolute = [abs(e) for e in residual]
    try:
        squared = math.fsum(e * e for e in residual)
        average = math.fsum(a) / n
        variation = math.fsum((y - average) ** 2 for y in a)
        nonzero_errors = [abs(e / y) for e, y in zip(residual, a) if y != 0]
        result = {
            "count": n,
            "mean_error": math.fsum(residual) / n,
            "mae": math.fsum(absolute) / n,
            "rmse": math.sqrt(squared / n),
            "median_absolute_error": median(absolute),
            "r_squared": 1 - squared / variation if variation else None,
            "mape_percent": (
                100 * math.fsum(nonzero_errors) / len(nonzero_errors)
                if nonzero_errors else None
            ),
            "mape_support": len(nonzero_errors),
        }
    except OverflowError as exc:
        raise ValueError("metric overflow; rescale the data") from exc
    if any(x is not None and not math.isfinite(x) for x in result.values()):
        raise ValueError("metric overflow; rescale the data")
    return result


if __name__ == "__main__":
    print(json.dumps(error_report([10, 20, 30], [12, 18, 30]), indent=2))

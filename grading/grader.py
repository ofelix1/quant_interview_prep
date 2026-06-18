from __future__ import annotations

import json
import pickle
from pathlib import Path

import nbformat
import numpy as np
import pandas as pd
from pandas.testing import assert_frame_equal, assert_series_equal


SECTION_MAP = {'Section 1: Pandas core': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 'Section 2: Groupby, aggregation, and SQL-style analytics': [11, 12, 13, 14, 15, 16, 17, 18, 19, 20], 'Section 3: Joins and pivots': [21, 22, 23, 24, 25], 'Section 4: Datetime and time-series': [26, 27, 28, 29, 30], 'Section 5: NumPy': [31, 32, 33, 34, 35, 36], 'Section 6: Forecasting feature engineering': [37, 38, 39, 40], 'Section 7: Mini modeling': [41, 42, 43, 44, 45], 'Section 8: Visualization': [46], 'Section 9: API/JSON ingestion': [47, 48, 49], 'Section 10: Business interpretation': [50]}
HINTS = {1: 'Use `pd.read_csv` and inspect `market_df.shape`.', 2: 'Use `market_df.columns.tolist()`.', 3: 'Combine `isna()`, `sum()`, and `sort_values()`.', 4: 'Use `duplicated().sum()`.', 5: 'Use boolean filtering with both conditions.', 6: 'Use `drop_duplicates()`.', 7: 'Boolean columns sum like integers.', 8: 'Use `fillna` on a copy or on `clean_df`.', 9: 'Use `sort_values` then select columns with `head(5)`.', 10: 'Use `pd.cut` with quantile-based thresholds.', 11: "Use `groupby('zone')['rt_price'].mean()`.", 12: 'Use named aggregation with `agg`.', 13: 'Group, average, filter, then collect the index.', 14: "Use `rank(method='dense', ascending=False)`.", 15: 'Use `groupby(...).idxmax()`.', 16: 'Sort descending by timestamp, then drop duplicates on node.', 17: 'Use `.abs()` before grouping.', 18: 'Group by both keys, average, sort descending, keep 10.', 19: 'Use `value_counts()` on the cleaned constraint field.', 20: 'Group by both `month` and `zone`.', 21: 'Use a left join so the market rows stay intact.', 22: 'Use the merged DataFrame from the prior question.', 23: "Use `pivot_table` with `aggfunc='mean'`.", 24: 'Use `nunique` alongside mean aggregations.', 25: 'Check for rows where a metadata column is null after the merge.', 26: 'Use `pd.to_datetime` and `min` / `max`.', 27: "Set the datetime index first, then use `resample('D')`.", 28: 'Sort by node and timestamp before using `groupby().shift(24)`.', 29: 'Use `transform` with `rolling(168).mean()`.', 30: 'Sort timestamps and use a cutoff value, not random sampling.', 31: 'Create a temporary array or column, then count the labels.', 32: 'Define ordered conditions and choices.', 33: 'Use `np.percentile`.', 34: 'Use the population mean and standard deviation.', 35: 'Use `np.clip`.', 36: 'Use direct array arithmetic and round the result.', 37: 'Sort by node and timestamp, then use `shift(-1)`.', 38: 'Use grouped `shift(24)` and `shift(168)`.', 39: 'Use grouped rolling transforms after sorting by time.', 40: 'Drop rows with missing required feature or target values.', 41: 'Sort by timestamp and use a timestamp cutoff.', 42: 'Compare `target_next_hour_rt_price` to `lag_24` on the test set.', 43: 'Fit on train and score on the chronological test set.', 44: 'Take the square root of mean squared error.', 45: 'Compare the forest MAE to the baseline MAE from question 42.', 46: 'You only need to return the table feeding the visualization.', 47: 'Use `json.load` and `pd.json_normalize` over the nested records.', 48: 'Aggregate market data to zone/timestamp first, then left join on zone and timestamp.', 49: 'Check missing values after the merge from question 48.', 50: 'This is a concise business summary table.'}


def _project_dir() -> Path:
    return Path(__file__).resolve().parents[1]


def _load_expected():
    with open(_project_dir() / "grading" / "expected_outputs.pkl", "rb") as f:
        return pickle.load(f)


def _normalize(obj):
    if isinstance(obj, pd.DataFrame):
        return obj.sort_index(axis=0).sort_index(axis=1)
    if isinstance(obj, pd.Series):
        return obj.sort_index()
    if isinstance(obj, np.ndarray):
        return np.asarray(obj)
    return obj


def _compare(expected, actual):
    expected = _normalize(expected)
    actual = _normalize(actual)
    if isinstance(expected, pd.DataFrame):
        assert_frame_equal(expected, actual, check_dtype=False, check_like=True, atol=1e-6, rtol=1e-6)
        return
    if isinstance(expected, pd.Series):
        assert_series_equal(expected, actual, check_dtype=False, check_names=True, atol=1e-6, rtol=1e-6)
        return
    if isinstance(expected, np.ndarray):
        np.testing.assert_allclose(expected, np.asarray(actual), atol=1e-6, rtol=1e-6)
        return
    if isinstance(expected, tuple):
        if len(expected) != len(actual):
            raise AssertionError("Tuple lengths differ")
        for e_val, a_val in zip(expected, actual):
            _compare(e_val, a_val)
        return
    if isinstance(expected, float):
        if not np.isclose(expected, actual, atol=1e-6, rtol=1e-6):
            raise AssertionError(f"Float mismatch: expected={expected}, actual={actual}")
        return
    if expected != actual:
        raise AssertionError(f"Value mismatch: expected={expected}, actual={actual}")


def _execute_notebook(notebook_path: Path):
    nb = nbformat.read(notebook_path, as_version=4)
    namespace = {}
    for cell in nb.cells:
        if cell.cell_type != "code":
            continue
        code = cell.source.strip()
        if not code:
            continue
        exec(code, namespace)
    return namespace


def grade_notebook(notebook_path):
    notebook_path = Path(notebook_path).resolve()
    expected = _load_expected()
    actual_ns = _execute_notebook(notebook_path)
    results = []
    for key, exp in expected.items():
        question_num = int(key[1:3])
        act = actual_ns.get(key, None)
        try:
            _compare(exp, act)
            results.append({"question": question_num, "passed": True})
        except Exception as exc:
            results.append(
                {
                    "question": question_num,
                    "passed": False,
                    "expected_type": type(exp).__name__,
                    "actual_type": type(act).__name__,
                    "expected_shape": getattr(exp, "shape", None),
                    "actual_shape": getattr(act, "shape", None),
                    "hint": HINTS[question_num],
                    "error": str(exc),
                }
            )

    total = len(results)
    passed = sum(r["passed"] for r in results)
    print(f"Total Score: {passed} / {total}")
    for section, nums in SECTION_MAP.items():
        section_rows = [r for r in results if r["question"] in nums]
        section_passed = sum(r["passed"] for r in section_rows)
        print(f"{section} -> {section_passed} / {len(section_rows)}")
    failures = [r for r in results if not r["passed"]]
    if failures:
        print("\nFailed Questions:")
        for failure in failures:
            print(
                f"Q{failure['question']:02d} | expected type={failure['expected_type']} shape={failure['expected_shape']} | "
                f"actual type={failure['actual_type']} shape={failure['actual_shape']} | hint={failure['hint']}"
            )
    return {"passed": passed, "total": total, "results": results}

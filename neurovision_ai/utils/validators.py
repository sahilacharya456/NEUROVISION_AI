import pandas as pd
import numpy as np
from typing import Tuple, Optional, List, Union


def validate_dataframe(df: pd.DataFrame, min_rows: int = 1, min_cols: int = 2) -> bool:
    if df is None or df.empty:
        return False
    if df.shape[0] < min_rows:
        return False
    if df.shape[1] < min_cols:
        return False
    return True


def validate_column_exists(df: pd.DataFrame, column: str) -> bool:
    return column in df.columns


def validate_numeric_column(df: pd.DataFrame, column: str) -> bool:
    return validate_column_exists(df, column) and pd.api.types.is_numeric_dtype(df[column])


def validate_categorical_column(df: pd.DataFrame, column: str) -> bool:
    return validate_column_exists(df, column) and (
        pd.api.types.is_object_dtype(df[column]) or
        isinstance(df[column].dtype, pd.CategoricalDtype)
    )


def validate_positive_int(value: int, name: str = "value") -> None:
    if not isinstance(value, int) or value <= 0:
        raise ValueError(f"{name} must be a positive integer, got {value}")


def validate_float_range(value: float, low: float = 0.0, high: float = 1.0, name: str = "value") -> None:
    if not isinstance(value, (int, float)) or value < low or value > high:
        raise ValueError(f"{name} must be between {low} and {high}, got {value}")


def infer_problem_type(y: pd.Series) -> str:
    if pd.api.types.is_numeric_dtype(y):
        unique_ratio = y.nunique() / len(y)
        if unique_ratio < 0.05 or y.nunique() <= 10:
            return "classification"
        return "regression"
    return "classification"


def get_feature_types(df: pd.DataFrame) -> dict:
    return {
        "numeric": df.select_dtypes(include=[np.number]).columns.tolist(),
        "categorical": df.select_dtypes(include=["object", "category"]).columns.tolist(),
        "boolean": df.select_dtypes(include=["bool"]).columns.tolist(),
        "datetime": df.select_dtypes(include=["datetime64"]).columns.tolist(),
    }


def get_numeric_columns(df: pd.DataFrame) -> List[str]:
    return df.select_dtypes(include=[np.number]).columns.tolist()


def get_categorical_columns(df: pd.DataFrame) -> List[str]:
    return df.select_dtypes(include=["object", "category"]).columns.tolist()


def detect_outliers_iqr(df: pd.DataFrame, column: str) -> pd.Series:
    q1 = df[column].quantile(0.25)
    q3 = df[column].quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    return (df[column] < lower) | (df[column] > upper)


def detect_outliers_zscore(df: pd.DataFrame, column: str, threshold: float = 3.0) -> pd.Series:
    z = np.abs((df[column] - df[column].mean()) / df[column].std())
    return z > threshold


def safe_divide(a: Union[int, float], b: Union[int, float], default: float = 0.0) -> float:
    try:
        return a / b if b != 0 else default
    except (ZeroDivisionError, TypeError, ValueError):
        return default

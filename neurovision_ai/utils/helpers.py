"""NeuroVision AI - Helper utilities.

Provides serialization, dataframe utilities, memory optimization, and
report generation helpers.
"""

import pandas as pd
import numpy as np
import os
import json
import pickle
from typing import Any, Dict, List, Optional, Union
from datetime import datetime
from neurovision_ai.utils.logger import logger

__all__ = [
    "save_pickle", "load_pickle", "save_json", "load_json",
    "save_dataframe", "dataframe_summary", "memory_optimize",
    "timestamp", "format_metric", "generate_report_filename",
    "validate_dataset_size",
]


def save_pickle(obj: Any, filepath: str) -> str:
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "wb") as f:
        pickle.dump(obj, f)
    logger.info(f"Saved pickle to {filepath}")
    return filepath


def load_pickle(filepath: str) -> Any:
    """Load a pickled object from disk.

    Warning:
        Only use on trusted files. ``pickle.load`` can execute
        arbitrary code and is **not safe** on untrusted input.
    """
    with open(filepath, "rb") as f:
        obj = pickle.load(f)
    logger.info(f"Loaded pickle from {filepath}")
    return obj


def save_json(data: Dict[str, Any], filepath: str) -> str:
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2, default=str)
    return filepath


def load_json(filepath: str) -> Dict[str, Any]:
    with open(filepath, "r") as f:
        return json.load(f)


def save_dataframe(df: pd.DataFrame, filepath: str, index: bool = False) -> str:
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    if filepath.endswith(".csv"):
        df.to_csv(filepath, index=index)
    elif filepath.endswith(".parquet"):
        df.to_parquet(filepath, index=index)
    elif filepath.endswith(".xlsx"):
        df.to_excel(filepath, index=index)
    else:
        df.to_csv(filepath, index=index)
    logger.info(f"Saved dataframe to {filepath}")
    return filepath


def dataframe_summary(df: pd.DataFrame) -> Dict[str, Any]:
    numeric = df.select_dtypes(include=[np.number])
    categorical = df.select_dtypes(include=["object", "category"])

    return {
        "shape": {"rows": df.shape[0], "columns": df.shape[1]},
        "memory_usage_mb": df.memory_usage(deep=True).sum() / 1024 ** 2,
        "missing_values": df.isnull().sum().to_dict(),
        "missing_pct": (df.isnull().sum() / len(df) * 100).to_dict(),
        "duplicates": df.duplicated().sum(),
        "numeric_columns": numeric.columns.tolist(),
        "categorical_columns": categorical.columns.tolist(),
        "dtypes": df.dtypes.astype(str).to_dict(),
    }


def memory_optimize(df: pd.DataFrame) -> pd.DataFrame:
    """Down-cast numeric columns to reduce memory usage."""
    result = df.copy()
    for col in result.columns:
        col_type = result[col].dtype
        if col_type == "object":
            continue
        col_data = result[col].dropna()
        if col_data.empty:
            continue
        c_min = col_data.min()
        c_max = col_data.max()
        if str(col_type).startswith("int"):
            if c_min > np.iinfo(np.int8).min and c_max < np.iinfo(np.int8).max:
                result[col] = result[col].astype(np.int8)
            elif c_min > np.iinfo(np.int16).min and c_max < np.iinfo(np.int16).max:
                result[col] = result[col].astype(np.int16)
            elif c_min > np.iinfo(np.int32).min and c_max < np.iinfo(np.int32).max:
                result[col] = result[col].astype(np.int32)
        else:
            # Skip float16 — too lossy for ML features
            if c_min > np.finfo(np.float32).min and c_max < np.finfo(np.float32).max:
                result[col] = result[col].astype(np.float32)
    return result


def timestamp() -> str:
    return datetime.now().strftime("%Y%m%d_%H%M%S")


def format_metric(name: str, value: float, decimals: int = 4) -> str:
    if name in ["MAE", "MSE", "RMSE"]:
        return f"{value:.{decimals}f}"
    return f"{value:.{decimals}f}"


def generate_report_filename(prefix: str = "report", ext: str = "csv") -> str:
    return f"{prefix}_{timestamp()}.{ext}"


def validate_dataset_size(df: pd.DataFrame, max_size_mb: int = 200) -> bool:
    size_mb = df.memory_usage(deep=True).sum() / 1024 ** 2
    return size_mb <= max_size_mb

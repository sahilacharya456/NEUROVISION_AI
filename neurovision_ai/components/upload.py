"""NeuroVision AI - Data Upload & Discovery.

Handles CSV file discovery in the project directory and provides
a Streamlit UI for dataset ingestion.
"""

import streamlit as st
import pandas as pd
import os
import glob
from typing import Optional, Tuple, List
from neurovision_ai.utils.logger import logger
from neurovision_ai.utils.validators import validate_dataframe
from neurovision_ai.utils.helpers import dataframe_summary, memory_optimize

__all__ = ["DataUploader", "discover_datasets"]


def _get_project_root() -> str:
    return os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


def discover_datasets() -> List[dict]:
    root = _get_project_root()
    search_dirs = [
        os.path.join(root, "data"),
        os.path.join(root, "house-prices-advanced-regression-techniques"),
    ]
    datasets = []
    for d in search_dirs:
        if os.path.isdir(d):
            for f in glob.glob(os.path.join(d, "*.csv")):
                datasets.append({
                    "path": f,
                    "name": os.path.basename(f),
                    "folder": os.path.basename(d),
                })
    return datasets


class DataUploader:
    def __init__(self):
        self.supported_formats = ["csv"]

    def render(self) -> Optional[pd.DataFrame]:
        st.markdown("### <span style='color:#00D4FF'>⬆️ Dataset Upload</span>", unsafe_allow_html=True)

        discovered = discover_datasets()
        if discovered:
            st.markdown("#### 📂 Select from discovered datasets")
            options = {f"{d['name']} ({d['folder']})": d["path"] for d in discovered}
            selected = st.selectbox("Choose a dataset", ["-- Manual upload --"] + list(options.keys()))
            if selected != "-- Manual upload --":
                path = options[selected]
                df = self._load_from_path(path, os.path.basename(path))
                if df is not None:
                    return df

            st.markdown("---")
            st.markdown("#### 📤 Or upload your own file")

        uploaded_file = st.file_uploader(
            "Choose a CSV file",
            type=self.supported_formats,
            help=f"Supported formats: {', '.join(self.supported_formats).upper()}",
        )

        if uploaded_file is not None:
            df = self._load_file(uploaded_file)
            if df is not None:
                st.success(f"✅ Dataset loaded: {uploaded_file.name} ({df.shape[0]:,} rows × {df.shape[1]:,} cols)")
                return df
        return None

    def _load_from_path(self, path: str, display_name: str) -> Optional[pd.DataFrame]:
        try:
            df = pd.read_csv(path)
            df = memory_optimize(df)
            st.success(f"✅ Dataset loaded: {display_name} ({df.shape[0]:,} rows × {df.shape[1]:,} cols)")
            logger.info(f"Loaded dataset: {display_name}, shape={df.shape}")
            return df
        except Exception as e:
            st.error(f"Error loading {display_name}: {str(e)}")
            logger.error(f"Failed to load {display_name}: {e}")
            return None

    def _load_file(self, uploaded_file) -> Optional[pd.DataFrame]:
        try:
            df = pd.read_csv(uploaded_file)
            df = memory_optimize(df)
            logger.info(f"Loaded dataset: {uploaded_file.name}, shape={df.shape}")
            return df
        except Exception as e:
            st.error(f"Error loading file: {str(e)}")
            logger.error(f"Failed to load file: {e}")
            return None

    def show_preview(self, df: pd.DataFrame):
        preview_tab1, preview_tab2, preview_tab3 = st.tabs(["📊 Data Preview", "📋 Data Info", "⚠️ Quality Report"])

        with preview_tab1:
            st.dataframe(df.head(100), use_container_width=True)
            st.caption(f"Showing first 100 of {len(df):,} rows")

        with preview_tab2:
            info = dataframe_summary(df)
            col1, col2, col3, col4 = st.columns(4)
            col1.metric("Rows", f"{info['shape']['rows']:,}")
            col2.metric("Columns", info['shape']['columns'])
            col3.metric("Memory", f"{info['memory_usage_mb']:.2f} MB")
            col4.metric("Duplicates", info['duplicates'])

            dtype_df = pd.DataFrame({
                "Column": df.columns,
                "Type": df.dtypes.values,
                "Non-Null": df.count().values,
                "Null %": (df.isnull().sum().values / len(df) * 100).round(2),
                "Unique": [df[c].nunique() for c in df.columns],
            })
            st.dataframe(dtype_df, use_container_width=True)

        with preview_tab3:
            has_missing = df.isnull().sum().sum() > 0
            has_duplicates = df.duplicated().sum() > 0

            col1, col2 = st.columns(2)
            col1.markdown(f"**Missing Values:** {'⚠️ Present' if has_missing else '✅ None'}")
            col2.markdown(f"**Duplicate Rows:** {'⚠️ Present' if has_duplicates else '✅ None'}")

            if has_missing:
                missing_df = pd.DataFrame({
                    "Column": df.columns,
                    "Missing": df.isnull().sum().values,
                    "Missing %": (df.isnull().sum().values / len(df) * 100).round(2),
                })
                missing_df = missing_df[missing_df["Missing"] > 0].sort_values("Missing", ascending=False)
                st.dataframe(missing_df, use_container_width=True)

            if has_duplicates:
                st.warning(f"Found {df.duplicated().sum():,} duplicate rows")

    def render_upload_section(self) -> Tuple[bool, Optional[pd.DataFrame]]:
        df = self.render()
        if df is not None:
            self.show_preview(df)
            return True, df
        return False, None

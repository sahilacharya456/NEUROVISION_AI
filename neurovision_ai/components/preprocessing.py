"""NeuroVision AI - Preprocessing Pipeline.

Provides data cleaning, scaling, outlier handling, and duplicate removal.
"""

import streamlit as st
import pandas as pd
import numpy as np
from sklearn.preprocessing import StandardScaler, MinMaxScaler, RobustScaler
from typing import Optional, Dict, Any
from neurovision_ai.utils.logger import logger
from neurovision_ai.utils.validators import get_numeric_columns, get_categorical_columns

__all__ = ["PreprocessingPipeline"]


class PreprocessingPipeline:
    """Interactive preprocessing pipeline for Streamlit dashboards."""

    def __init__(self, df: pd.DataFrame) -> None:
        """Initialize with a copy of the input DataFrame."""
        self.df = df.copy()
        self.numeric_cols = get_numeric_columns(df)
        self.categorical_cols = get_categorical_columns(df)
        self.pipeline_config: Dict[str, Any] = {}
        self.transformers: Dict[str, Any] = {}
        self.transformed_df: Optional[pd.DataFrame] = None

    def render(self) -> Optional[pd.DataFrame]:
        """Render the full preprocessing UI and return transformed data."""
        st.markdown("### <span style='color:#00D4FF'>🧹 Preprocessing Pipeline</span>", unsafe_allow_html=True)

        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "🚫 Missing Values", "📏 Scaling", "📊 Outlier Handling",
            "🗑️ Duplicates", "⚙️ Execute Pipeline"
        ])

        config: Dict[str, Any] = {}

        with tab1:
            config.update(self._render_missing_handling())

        with tab2:
            config.update(self._render_scaling())

        with tab3:
            config.update(self._render_outlier_handling())

        with tab4:
            config.update(self._render_duplicate_handling())

        with tab5:
            return self._render_execution(config)

    def _render_missing_handling(self) -> Dict[str, Any]:
        st.subheader("Missing Value Strategy")
        has_missing = self.df.isnull().sum().sum() > 0

        if not has_missing:
            st.success("✅ No missing values detected")
            return {"missing_strategy": "none"}

        missing_df = pd.DataFrame({
            "Column": self.df.columns,
            "Missing": self.df.isnull().sum().values,
            "Missing %": (self.df.isnull().sum().values / len(self.df) * 100).round(2),
        })
        missing_df = missing_df[missing_df["Missing"] > 0].sort_values("Missing", ascending=False)
        st.dataframe(missing_df, use_container_width=True)

        strategy = st.radio(
            "Strategy for numeric columns",
            ["mean", "median", "most_frequent", "constant (0)", "drop rows"],
            index=1, key="prep_missing_num"
        )
        cat_strategy = st.radio(
            "Strategy for categorical columns",
            ["most_frequent", "constant (missing)", "drop rows"],
            index=0, key="prep_missing_cat"
        )

        # Parse strategies cleanly
        num_strategy_map = {
            "mean": "mean", "median": "median", "most_frequent": "most_frequent",
            "constant (0)": "0", "drop rows": "drop",
        }
        cat_strategy_map = {
            "most_frequent": "most_frequent",
            "constant (missing)": "missing",
            "drop rows": "drop",
        }

        return {
            "missing_strategy": "handle",
            "numeric_missing": num_strategy_map.get(strategy, "median"),
            "categorical_missing": cat_strategy_map.get(cat_strategy, "most_frequent"),
            "drop_missing": "drop" in strategy or "drop" in cat_strategy,
        }

    def _render_scaling(self) -> Dict[str, Any]:
        st.subheader("Feature Scaling")
        if not self.numeric_cols:
            st.info("No numeric columns to scale")
            return {"scaling": "none"}

        scaling_method = st.selectbox(
            "Scaling method",
            ["None", "StandardScaler (Z-score)", "MinMaxScaler (0-1)", "RobustScaler"],
            key="prep_scaling"
        )

        if scaling_method != "None":
            selected_cols = st.multiselect(
                "Columns to scale",
                self.numeric_cols,
                default=self.numeric_cols,
                key="prep_scale_cols"
            )
            return {"scaling": scaling_method.split(" (")[0] if scaling_method != "None" else "none",
                    "scale_cols": selected_cols}

        return {"scaling": "none", "scale_cols": self.numeric_cols}

    def _render_outlier_handling(self) -> Dict[str, Any]:
        st.subheader("Outlier Treatment")
        method = st.radio(
            "Method",
            ["None", "IQR (capping)", "IQR (remove)", "Z-Score (capping)", "Z-Score (remove)"],
            index=0, key="prep_outlier_method"
        )
        if method == "None":
            return {"outlier_method": "none"}

        selected_cols = st.multiselect(
            "Columns to treat",
            self.numeric_cols,
            default=self.numeric_cols,
            key="prep_outlier_cols"
        )
        return {
            "outlier_method": method.lower().replace(" ", "_"),
            "outlier_cols": selected_cols,
        }

    def _render_duplicate_handling(self) -> Dict[str, Any]:
        st.subheader("Duplicate Removal")
        dups = self.df.duplicated().sum()
        if dups > 0:
            st.warning(f"Found {dups} duplicate rows")
            remove = st.checkbox("Remove duplicate rows", True, key="prep_remove_dups")
            return {"remove_duplicates": remove}
        else:
            st.success("✅ No duplicate rows found")
            return {"remove_duplicates": False}

    def _render_execution(self, config: Dict[str, Any]) -> Optional[pd.DataFrame]:
        st.subheader("Execute Pipeline")
        st.json(config)

        if st.button("🚀 Run Preprocessing Pipeline", type="primary", use_container_width=True):
            result = self._execute(config)
            if result is not None:
                st.success(f"✅ Preprocessing complete! Shape: {result.shape}")
                st.dataframe(result.head(), use_container_width=True)
                return result
        return None

    def _execute(self, config: Dict[str, Any]) -> Optional[pd.DataFrame]:
        try:
            df = self.df.copy()

            if config.get("remove_duplicates"):
                before = len(df)
                df = df.drop_duplicates()
                logger.info(f"Removed {before - len(df)} duplicate rows")

            if config.get("missing_strategy") == "handle":
                num_cols = get_numeric_columns(df)
                cat_cols = get_categorical_columns(df)

                num_strategy = config.get("numeric_missing", "median")
                if config.get("drop_missing"):
                    df = df.dropna()
                else:
                    if num_cols:
                        fill_val = {"mean": df[num_cols].mean(), "median": df[num_cols].median(),
                                    "most_frequent": df[num_cols].mode().iloc[0], "0": 0}
                        if num_strategy in fill_val:
                            df[num_cols] = df[num_cols].fillna(fill_val[num_strategy])
                    if cat_cols:
                        cat_fill = config.get("categorical_missing", "most_frequent")
                        if cat_fill == "missing":
                            df[cat_cols] = df[cat_cols].fillna("missing")
                        elif cat_fill == "most_frequent":
                            for col in cat_cols:
                                mode_val = df[col].mode()
                                if not mode_val.empty:
                                    df[col] = df[col].fillna(mode_val.iloc[0])

            if config.get("outlier_method") != "none":
                outlier_method = config["outlier_method"]
                outlier_cols = config.get("outlier_cols", get_numeric_columns(df))
                for col in outlier_cols:
                    if col not in df.columns:
                        continue
                    q1, q3 = df[col].quantile(0.25), df[col].quantile(0.75)
                    iqr = q3 - q1
                    if "iqr" in outlier_method:
                        lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
                    else:
                        mean, std = df[col].mean(), df[col].std()
                        lower, upper = mean - 3 * std, mean + 3 * std

                    if "capping" in outlier_method:
                        df[col] = df[col].clip(lower, upper)
                    elif "remove" in outlier_method:
                        df = df[(df[col] >= lower) & (df[col] <= upper)]

            if config.get("scaling") != "none":
                scale_cols = config.get("scale_cols", get_numeric_columns(df))
                scale_cols = [c for c in scale_cols if c in df.columns]
                if scale_cols:
                    scaler_map = {
                        "StandardScaler": StandardScaler(),
                        "MinMaxScaler": MinMaxScaler(),
                        "RobustScaler": RobustScaler(),
                    }
                    scaler = scaler_map.get(config["scaling"])
                    if scaler:
                        df[scale_cols] = scaler.fit_transform(df[scale_cols])
                        self.transformers["scaler"] = scaler
                        self.transformers["scale_cols"] = scale_cols

            self.transformed_df = df
            return df

        except Exception as e:
            st.error(f"Pipeline execution failed: {str(e)}")
            logger.error(f"Preprocessing failed: {e}", exc_info=True)
            return None

import streamlit as st
import pandas as pd
import numpy as np
from typing import Optional, List
from neurovision_ai.visualizations.plots import (
    create_histogram, create_boxplot, create_violin,
    create_correlation_heatmap, create_missing_value_heatmap,
    create_scatter, create_pairplot,
)
from neurovision_ai.utils.validators import detect_outliers_iqr, get_numeric_columns, get_categorical_columns


class EDAEngine:
    def __init__(self, df: pd.DataFrame):
        self.df = df
        self.numeric_cols = get_numeric_columns(df)
        self.categorical_cols = get_categorical_columns(df)

    def render(self):
        st.markdown("### <span style='color:#00D4FF'>🔬 Exploratory Data Analysis</span>", unsafe_allow_html=True)

        tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
            "📈 Distributions", "📦 Boxplots", "🎻 Violin Plots",
            "🔗 Correlations", "📊 Pairwise", "⚠️ Outliers"
        ])

        with tab1:
            self._render_distributions()

        with tab2:
            self._render_boxplots()

        with tab3:
            self._render_violins()

        with tab4:
            self._render_correlations()

        with tab5:
            self._render_pairwise()

        with tab6:
            self._render_outliers()

    def _render_distributions(self):
        if not self.numeric_cols:
            st.info("No numeric columns available for distribution plots")
            return

        col = st.selectbox("Select column", self.numeric_cols, key="eda_hist_col")
        bins = st.slider("Number of bins", 10, 100, 30, key="eda_hist_bins")
        show_kde = st.checkbox("Show KDE", True, key="eda_hist_kde")

        fig = create_histogram(self.df, col, bins=bins, kde=show_kde)
        st.plotly_chart(fig, use_container_width=True)

        skew = self.df[col].skew()
        kurt = self.df[col].kurtosis()
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Mean", f"{self.df[col].mean():.4f}")
        col2.metric("Std Dev", f"{self.df[col].std():.4f}")
        col3.metric("Skewness", f"{skew:.4f}", delta="Normal" if abs(skew) < 0.5 else "Skewed")
        col4.metric("Kurtosis", f"{kurt:.4f}")

    def _render_boxplots(self):
        if not self.numeric_cols:
            st.info("No numeric columns available for boxplots")
            return

        col = st.selectbox("Select column", self.numeric_cols, key="eda_box_col")
        group_by = st.selectbox(
            "Group by (optional)", ["None"] + self.categorical_cols,
            key="eda_box_group"
        )
        by = None if group_by == "None" else group_by

        fig = create_boxplot(self.df, col, by=by)
        st.plotly_chart(fig, use_container_width=True)

        if by:
            stats = self.df.groupby(by)[col].agg(["mean", "median", "std", "min", "max"]).round(4)
            st.dataframe(stats, use_container_width=True)

    def _render_violins(self):
        if not self.numeric_cols:
            st.info("No numeric columns available for violin plots")
            return

        col = st.selectbox("Select column", self.numeric_cols, key="eda_violin_col")
        group_by = st.selectbox(
            "Group by (optional)", ["None"] + self.categorical_cols,
            key="eda_violin_group"
        )
        by = None if group_by == "None" else group_by

        fig = create_violin(self.df, col, by=by)
        st.plotly_chart(fig, use_container_width=True)

    def _render_correlations(self):
        if len(self.numeric_cols) < 2:
            st.info("Need at least 2 numeric columns for correlation analysis")
            return

        selected_cols = st.multiselect(
            "Select columns (default: all numeric)",
            self.numeric_cols, default=self.numeric_cols[:min(10, len(self.numeric_cols))],
            key="eda_corr_cols"
        )

        if len(selected_cols) >= 2:
            fig = create_correlation_heatmap(self.df, selected_cols)
            st.plotly_chart(fig, use_container_width=True)

            corr_matrix = self.df[selected_cols].corr()
            st.subheader("Top Correlations")
            corr_pairs = []
            for i in range(len(selected_cols)):
                for j in range(i + 1, len(selected_cols)):
                    corr_pairs.append({
                        "Feature 1": selected_cols[i],
                        "Feature 2": selected_cols[j],
                        "Correlation": corr_matrix.iloc[i, j],
                        "Strength": abs(corr_matrix.iloc[i, j]),
                    })
            corr_df = pd.DataFrame(corr_pairs).sort_values("Strength", ascending=False)
            st.dataframe(corr_df, use_container_width=True)

    def _render_pairwise(self):
        if len(self.numeric_cols) < 2:
            st.info("Need at least 2 numeric columns for pairplot")
            return

        selected_cols = st.multiselect(
            "Select columns (2-6 recommended)",
            self.numeric_cols, default=self.numeric_cols[:min(4, len(self.numeric_cols))],
            key="eda_pair_cols"
        )

        if len(selected_cols) >= 2:
            color_col = st.selectbox(
                "Color by (optional)", ["None"] + self.categorical_cols,
                key="eda_pair_color"
            )
            color = None if color_col == "None" else color_col

            with st.spinner("Generating pairplot..."):
                fig = create_pairplot(self.df, selected_cols, color_col=color)
                st.plotly_chart(fig, use_container_width=True)

    def _render_outliers(self):
        if not self.numeric_cols:
            st.info("No numeric columns for outlier detection")
            return

        method = st.radio("Detection method", ["IQR", "Z-Score"], horizontal=True, key="eda_outlier_method")
        threshold = st.slider("Z-Score threshold", 2.0, 5.0, 3.0, 0.1) if method == "Z-Score" else 1.5

        outlier_results = []
        for col in self.numeric_cols:
            if method == "IQR":
                outlier_mask = detect_outliers_iqr(self.df, col)
            else:
                from neurovision_ai.utils.validators import detect_outliers_zscore
                outlier_mask = detect_outliers_zscore(self.df, col, threshold)

            outlier_results.append({
                "Column": col,
                "Outliers": outlier_mask.sum(),
                "Outlier %": round(outlier_mask.sum() / len(self.df) * 100, 2),
            })

        results_df = pd.DataFrame(outlier_results).sort_values("Outliers", ascending=False)
        st.dataframe(results_df, use_container_width=True)

        if results_df["Outliers"].sum() > 0:
            selected_col = st.selectbox(
                "Visualize outliers for", results_df[results_df["Outliers"] > 0]["Column"].tolist(),
                key="eda_outlier_viz"
            )
            fig = create_boxplot(self.df, selected_col)
            st.plotly_chart(fig, use_container_width=True)

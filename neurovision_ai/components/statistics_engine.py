import streamlit as st
import pandas as pd
import numpy as np
from scipy import stats
from typing import Dict, Any
from neurovision_ai.utils.validators import get_numeric_columns


class StatisticsEngine:
    def __init__(self, df: pd.DataFrame):
        self.df = df
        self.numeric_cols = get_numeric_columns(df)

    def render(self):
        st.markdown("### <span style='color:#00D4FF'>📊 Statistical Analysis</span>", unsafe_allow_html=True)

        if not self.numeric_cols:
            st.info("No numeric columns available for statistical analysis")
            return

        tab1, tab2, tab3 = st.tabs(["📋 Summary Statistics", "📈 Distribution Tests", "🔗 Correlation Analysis"])

        with tab1:
            self._render_summary_statistics()

        with tab2:
            self._render_distribution_tests()

        with tab3:
            self._render_correlation_analysis()

    def _render_summary_statistics(self):
        selected_cols = st.multiselect(
            "Select columns",
            self.numeric_cols,
            default=self.numeric_cols[:min(6, len(self.numeric_cols))],
            key="stats_summary_cols"
        )

        if not selected_cols:
            return

        stats_data = {}
        for col in selected_cols:
            data = self.df[col].dropna()
            stats_data[col] = {
                "Count": len(data),
                "Missing": self.df[col].isnull().sum(),
                "Mean": np.mean(data),
                "Median": np.median(data),
                "Mode": data.mode().iloc[0] if not data.mode().empty else np.nan,
                "Variance": np.var(data, ddof=1),
                "Std Dev": np.std(data, ddof=1),
                "Min": np.min(data),
                "Max": np.max(data),
                "Range": np.max(data) - np.min(data),
                "Q1": np.percentile(data, 25),
                "Q3": np.percentile(data, 75),
                "IQR": np.percentile(data, 75) - np.percentile(data, 25),
                "Skewness": stats.skew(data),
                "Kurtosis": stats.kurtosis(data),
                "CV (%)": (np.std(data, ddof=1) / np.mean(data) * 100) if np.mean(data) != 0 else 0,
            }

        summary_df = pd.DataFrame(stats_data).round(4)
        st.dataframe(summary_df.style.format("{:.4f}", na_rep="N/A"), use_container_width=True)

        st.subheader("Quick Insights")
        for col in selected_cols:
            data = self.df[col].dropna()
            skew_val = stats.skew(data)
            kurt_val = stats.kurtosis(data)

            insights = []
            if abs(skew_val) > 1:
                insights.append(f"⚠️ Highly skewed ({skew_val:.2f})")
            elif abs(skew_val) > 0.5:
                insights.append(f"📊 Moderately skewed ({skew_val:.2f})")
            else:
                insights.append(f"✅ Approximately symmetric ({skew_val:.2f})")

            if kurt_val > 2:
                insights.append(f"⚠️ Heavy tails (kurtosis={kurt_val:.2f})")
            elif kurt_val < -1:
                insights.append(f"📊 Light tails (kurtosis={kurt_val:.2f})")
            else:
                insights.append(f"✅ Mesokurtic ({kurt_val:.2f})")

            st.markdown(f"**{col}:** {' | '.join(insights)}")

    def _render_distribution_tests(self):
        col = st.selectbox("Select column for distribution testing", self.numeric_cols, key="stats_dist_col")
        data = self.df[col].dropna()

        if len(data) < 8:
            st.warning("Need at least 8 samples for normality tests")
            return

        col1, col2 = st.columns(2)

        with col1:
            shapiro_stat, shapiro_p = stats.shapiro(data[:5000]) if len(data) > 5000 else stats.shapiro(data)
            st.metric("Shapiro-Wilk W", f"{shapiro_stat:.4f}")
            st.metric("p-value", f"{shapiro_p:.6f}")
            if shapiro_p > 0.05:
                st.success("✅ Data appears normally distributed (p > 0.05)")
            else:
                st.warning("⚠️ Data does NOT follow normal distribution (p < 0.05)")

        with col2:
            ks_stat, ks_p = stats.kstest(data, 'norm', args=(data.mean(), data.std()))
            st.metric("Kolmogorov-Smirnov D", f"{ks_stat:.4f}")
            st.metric("p-value", f"{ks_p:.6f}")
            if ks_p > 0.05:
                st.success("✅ KS test: Data appears normal (p > 0.05)")
            else:
                st.warning("⚠️ KS test: Data deviates from normal (p < 0.05)")

        st.subheader("Descriptive Stats")
        desc = stats.describe(data)
        desc_df = pd.DataFrame({
            "Statistic": ["nobs", "min", "max", "mean", "variance", "skewness", "kurtosis"],
            "Value": [desc.nobs, desc.minmax[0], desc.minmax[1], desc.mean, desc.variance, desc.skewness, desc.kurtosis],
        })
        st.dataframe(desc_df, use_container_width=True)

    def _render_correlation_analysis(self):
        if len(self.numeric_cols) < 2:
            st.info("Need at least 2 numeric columns")
            return

        method = st.selectbox("Correlation method", ["pearson", "spearman", "kendall"], key="stats_corr_method")

        x_col = st.selectbox("X variable", self.numeric_cols, key="stats_corr_x")
        y_col = st.selectbox("Y variable", [c for c in self.numeric_cols if c != x_col], key="stats_corr_y")

        data_x = self.df[x_col].dropna()
        data_y = self.df[y_col].dropna()
        common = data_x.index.intersection(data_y.index)
        data_x, data_y = data_x[common], data_y[common]

        if len(data_x) < 3:
            st.warning("Need at least 3 samples")
            return

        corr_coef, p_value = stats.pearsonr(data_x, data_y) if method == "pearson" else \
            stats.spearmanr(data_x, data_y) if method == "spearman" else \
            stats.kendalltau(data_x, data_y)

        col1, col2, col3 = st.columns(3)
        col1.metric("Correlation", f"{corr_coef:.4f}")
        col2.metric("p-value", f"{p_value:.6f}")
        col3.metric("Significant", "✅ Yes" if p_value < 0.05 else "❌ No")

        strength = "strong" if abs(corr_coef) > 0.7 else "moderate" if abs(corr_coef) > 0.4 else "weak"
        direction = "positive" if corr_coef > 0 else "negative"
        st.info(f"**Interpretation:** {strength.capitalize()} {direction} correlation ({method})")

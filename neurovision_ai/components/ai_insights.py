import streamlit as st
import pandas as pd
import numpy as np
from typing import Dict, Any, Optional, List
from neurovision_ai.utils.logger import logger
from neurovision_ai.utils.validators import get_numeric_columns, infer_problem_type, detect_outliers_iqr
from scipy import stats as scipy_stats


class AIInsightsEngine:
    def __init__(self, df: pd.DataFrame, target: Optional[str] = None,
                 model_results: Optional[Dict[str, Dict[str, float]]] = None):
        self.df = df
        self.target = target
        self.model_results = model_results or {}
        self.numeric_cols = get_numeric_columns(df)

    def render(self):
        st.markdown("### <span style='color:#00D4FF'>🧠 AI Insights Engine</span>", unsafe_allow_html=True)

        tab1, tab2, tab3, tab4 = st.tabs([
            "📊 Data Insights", "📈 Trend Analysis",
            "⚠️ Anomaly Detection", "🔮 Model Interpretation"
        ])

        with tab1:
            self._render_data_insights()

        with tab2:
            self._render_trends()

        with tab3:
            self._render_anomalies()

        with tab4:
            self._render_model_interpretation()

    def _render_data_insights(self):
        st.subheader("Automatic Data Insights")

        insights = []

        # Dataset overview
        insights.append(f"**Dataset Overview:** {len(self.df):,} rows × {len(self.df.columns):,} columns")
        insights.append(f"**Memory Usage:** {self.df.memory_usage(deep=True).sum() / 1024 ** 2:.2f} MB")

        # Missing data
        missing_pct = self.df.isnull().sum().sum() / (self.df.shape[0] * self.df.shape[1]) * 100
        if missing_pct > 0:
            insights.append(f"⚠️ **Data Quality:** {missing_pct:.1f}% of values are missing")
            cols_with_missing = self.df.columns[self.df.isnull().any()].tolist()
            insights.append(f"   Columns with missing values: {', '.join(cols_with_missing[:5])}")
            if len(cols_with_missing) > 5:
                insights.append(f"   ... and {len(cols_with_missing) - 5} more")
        else:
            insights.append("✅ **Data Quality:** No missing values detected")

        # Duplicates
        dup_count = self.df.duplicated().sum()
        if dup_count > 0:
            insights.append(f"⚠️ **Duplicates:** {dup_count:,} duplicate rows found ({dup_count / len(self.df) * 100:.1f}%)")
        else:
            insights.append("✅ **Duplicates:** No duplicate rows found")

        # Numeric analysis
        if self.numeric_cols:
            insights.append(f"**Numeric Features:** {len(self.numeric_cols)} columns")

            # Highly skewed columns
            skewed_cols = []
            for col in self.numeric_cols:
                try:
                    if abs(self.df[col].skew()) > 1:
                        skewed_cols.append(col)
                except Exception:
                    pass
            if skewed_cols:
                insights.append(f"⚠️ **Skewed Features:** {', '.join(skewed_cols[:5])} {'...' if len(skewed_cols) > 5 else ''}")
                for col in skewed_cols[:3]:
                    insights.append(f"   - {col}: skewness = {self.df[col].skew():.2f}")

            # High correlation pairs
            if len(self.numeric_cols) >= 2:
                corr_matrix = self.df[self.numeric_cols].corr()
                high_corr = []
                for i in range(len(self.numeric_cols)):
                    for j in range(i + 1, len(self.numeric_cols)):
                        if abs(corr_matrix.iloc[i, j]) > 0.8:
                            high_corr.append((self.numeric_cols[i], self.numeric_cols[j],
                                               corr_matrix.iloc[i, j]))
                if high_corr:
                    insights.append(f"🔗 **High Correlations ({len(high_corr)} pairs > 0.8):**")
                    for c1, c2, val in high_corr[:5]:
                        insights.append(f"   - {c1} ↔ {c2}: r = {val:.3f}")
                else:
                    insights.append("✅ **Correlations:** No extremely high correlations (>0.8)")

        # Target analysis
        if self.target and self.target in self.df.columns:
            target_data = self.df[self.target]
            if pd.api.types.is_numeric_dtype(target_data):
                insights.append(f"**Target ({self.target}):** mean={target_data.mean():.2f}, std={target_data.std():.2f}")
                insights.append(f"   Range: [{target_data.min():.2f}, {target_data.max():.2f}]")

                if infer_problem_type(target_data) == "regression":
                    insights.append("📈 **Problem Type:** Regression (continuous target)")
                else:
                    insights.append(f"🏷️ **Problem Type:** Classification ({target_data.nunique()} classes)")
                    class_dist = target_data.value_counts(normalize=True)
                    insights.append(f"   Class distribution: {class_dist.to_dict()}")
            else:
                insights.append(f"🏷️ **Target ({self.target}):** {target_data.nunique()} unique values")

        st.markdown("\n\n".join(insights))

    def _render_trends(self):
        st.subheader("Trend Analysis")

        if not self.numeric_cols:
            st.info("No numeric columns for trend analysis")
            return

        col = st.selectbox("Select column for trend analysis", self.numeric_cols, key="insight_trend_col")
        data = self.df[col].dropna()

        if len(data) < 10:
            st.warning("Need at least 10 data points for trend analysis")
            return

        # Rolling statistics
        window = st.slider("Rolling window size", 5, min(100, len(data) // 2), min(20, len(data) // 5), key="insight_roll_window")

        rolling_mean = data.rolling(window=window).mean()
        rolling_std = data.rolling(window=window).std()

        import plotly.graph_objects as go
        from neurovision_ai.visualizations.plots import apply_plotly_template

        fig = go.Figure()
        fig.add_trace(go.Scatter(y=data.values, mode="lines", name="Original",
                                 line=dict(color="#00D4FF", width=1), opacity=0.5))
        fig.add_trace(go.Scatter(y=rolling_mean.values, mode="lines", name=f"Rolling Mean (w={window})",
                                 line=dict(color="#FF6B35", width=2)))
        fig.add_trace(go.Scatter(y=(rolling_mean + 2 * rolling_std).values, mode="lines",
                                 name="Upper Bound", line=dict(color="#FF1744", width=1, dash="dash")))
        fig.add_trace(go.Scatter(y=(rolling_mean - 2 * rolling_std).values, mode="lines",
                                 name="Lower Bound", line=dict(color="#00E676", width=1, dash="dash"),
                                 fill="tonexty", fillcolor="rgba(0, 230, 118, 0.1)"))

        fig.update_layout(title=f"Trend Analysis - {col}",
                          xaxis_title="Index", yaxis_title=col,
                          height=500, hovermode="x unified")
        st.plotly_chart(apply_plotly_template(fig), use_container_width=True)

        # Trend insights
        last_val = rolling_mean.dropna().iloc[-1] if not rolling_mean.dropna().empty else 0
        ref_val = rolling_mean.dropna().iloc[-min(window, len(rolling_mean.dropna()))] if not rolling_mean.dropna().empty else 0
        recent_trend = "upward" if last_val > ref_val else "downward" if last_val < ref_val else "stable"
        volatility = data.std() / data.mean() * 100 if data.mean() != 0 else 0

        col1, col2, col3 = st.columns(3)
        col1.metric("Overall Trend", recent_trend.capitalize())
        col2.metric("Volatility (CV%)", f"{volatility:.1f}%",
                    delta="High" if volatility > 20 else "Low")
        autocorr_val = data.autocorr(lag=1) if len(data) > 1 else 0
        autocorr_val = autocorr_val if pd.notna(autocorr_val) else 0
        col3.metric("Seasonality Strength", f"{autocorr_val:.3f}")

        st.info(f"**Insight:** {col} shows a **{recent_trend}** trend with {'high' if volatility > 20 else 'low'} volatility "
                f"(CV={volatility:.1f}%). The 1-lag autocorrelation is {autocorr_val:.3f}, "
                f"suggesting {'strong' if abs(autocorr_val) > 0.5 else 'weak'} temporal dependence.")

    def _render_anomalies(self):
        st.subheader("Anomaly Detection")

        if not self.numeric_cols:
            st.info("No numeric columns for anomaly detection")
            return

        method = st.radio("Detection Method", ["IQR", "Z-Score", "Isolation Forest"],
                          horizontal=True, key="insight_anomaly_method")

        selected_cols = st.multiselect(
            "Columns to analyze",
            self.numeric_cols,
            default=self.numeric_cols[:min(3, len(self.numeric_cols))],
            key="insight_anomaly_cols"
        )

        if not selected_cols:
            return

        anomaly_results = {}
        import plotly.graph_objects as go
        from neurovision_ai.visualizations.plots import apply_plotly_template

        for col in selected_cols:
            data = self.df[col].dropna()

            if method == "IQR":
                q1, q3 = data.quantile(0.25), data.quantile(0.75)
                iqr = q3 - q1
                lower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr
                anomalies = (data < lower) | (data > upper)
            elif method == "Z-Score":
                z = np.abs((data - data.mean()) / data.std())
                anomalies = z > 3
            else:
                from sklearn.ensemble import IsolationForest
                iso = IsolationForest(contamination=0.1, random_state=42)
                preds = iso.fit_predict(data.values.reshape(-1, 1))
                anomalies = pd.Series(preds == -1, index=data.index)

            anomaly_results[col] = {
                "count": anomalies.sum(),
                "pct": anomalies.sum() / len(data) * 100,
            }

            fig = go.Figure()
            fig.add_trace(go.Scatter(
                x=data.index, y=data.values,
                mode="markers",
                marker=dict(
                    color=["#FF1744" if a else "#00D4FF" for a in anomalies],
                    size=6, opacity=0.7,
                ),
                name=col,
            ))
            fig.update_layout(title=f"Anomalies in {col} ({anomalies.sum()} detected)",
                              xaxis_title="Index", yaxis_title=col, height=400)
            st.plotly_chart(apply_plotly_template(fig), use_container_width=True)

        st.subheader("Anomaly Summary")
        summary_df = pd.DataFrame(anomaly_results).T
        summary_df.columns = ["Anomaly Count", "Anomaly %"]
        summary_df["Anomaly %"] = summary_df["Anomaly %"].round(2)
        st.dataframe(summary_df, use_container_width=True)

        total_anomalies = sum(r["count"] for r in anomaly_results.values())
        if total_anomalies > 0:
            st.warning(f"⚠️ **{total_anomalies} total anomalies detected** across {len(selected_cols)} features. "
                       f"Consider investigating or removing these outliers before modeling.")
        else:
            st.success("✅ **No anomalies detected** with the selected method.")

    def _render_model_interpretation(self):
        st.subheader("Model Interpretation")

        if not self.model_results:
            st.info("No model results available. Train models first.")
            return

        if self.target and self.target in self.df.columns:
            target_data = self.df[self.target]

            st.markdown("**Target Variable Analysis**")
            if pd.api.types.is_numeric_dtype(target_data):
                st.info(f"Target '{self.target}': {target_data.nunique()} unique values, "
                        f"mean={target_data.mean():.2f}, std={target_data.std():.2f}")

                problem_type = infer_problem_type(target_data)
                if problem_type == "regression":
                    st.markdown("**Recommended Models for Regression:**")
                    st.markdown("- **Linear Regression:** Best for linear relationships")
                    st.markdown("- **Random Forest / XGBoost:** Best for non-linear relationships with feature interactions")
                    st.markdown("- **SVM (SVR):** Good for high-dimensional spaces")
                else:
                    st.markdown("**Recommended Models for Classification:**")
                    st.markdown("- **Logistic Regression:** Good baseline, interpretable")
                    st.markdown("- **Random Forest / XGBoost:** Handles non-linear boundaries well")
                    st.markdown("- **SVM (SVC):** Effective in high-dimensional spaces")
            else:
                st.info(f"Target '{self.target}': Categorical with {target_data.nunique()} classes")

        # Model comparison summary
        if self.model_results:
            st.subheader("Performance Summary")

            # Check if regression or classification
            metrics = list(list(self.model_results.values())[0].keys())
            primary_metric = "R²" if "R²" in metrics else "Accuracy"

            best_model = max(self.model_results, key=lambda k: self.model_results[k].get(primary_metric, 0))
            best_score = self.model_results[best_model].get(primary_metric, 0)

            worst_model = min(self.model_results, key=lambda k: self.model_results[k].get(primary_metric, 0))
            worst_score = self.model_results[worst_model].get(primary_metric, 0)

            st.success(f"🏆 **Best Model:** {best_model} ({primary_metric}={best_score:.4f})")
            st.warning(f"📉 **Underperforming Model:** {worst_model} ({primary_metric}={worst_score:.4f})")

            # Score comparison
            improvement = ((best_score - worst_score) / abs(worst_score) * 100) if worst_score != 0 else float('inf')
            if improvement > 10:
                st.info(f"📊 The best model outperforms the worst by **{improvement:.1f}%** in {primary_metric}")

            # Insights about each model
            st.subheader("Model-Specific Insights")
            for model_name, metrics in self.model_results.items():
                with st.expander(f"{model_name}"):
                    for metric, value in metrics.items():
                        if pd.notna(value):
                            st.metric(metric, f"{value:.4f}")

        # Feature importance note
        st.subheader("Best Practices")
        recommendations = [
            "⚠️ **Overfitting:** If train accuracy >> test accuracy, reduce model complexity",
            "📊 **Feature Scaling:** Always scale features for SVM, Logistic Regression, KNN",
            "🔗 **Multicollinearity:** Check VIF scores; remove highly correlated features for linear models",
            "🎯 **Class Imbalance:** Use SMOTE or class weights for imbalanced classification",
            "🧹 **Outliers:** Consider robust scaling or winsorization for outlier-sensitive models",
            "📈 **Cross-Validation:** Use k-fold CV for more reliable performance estimates",
        ]
        for rec in recommendations:
            st.markdown(rec)

    def generate_report(self) -> str:
        lines = []
        lines.append("# NeuroVision AI - Automated Insights Report")
        lines.append("")

        # Dataset overview
        lines.append("## Dataset Overview")
        lines.append(f"- Shape: {self.df.shape}")
        lines.append(f"- Missing values: {self.df.isnull().sum().sum()}")
        lines.append(f"- Duplicates: {self.df.duplicated().sum()}")
        lines.append("")

        # Numeric columns
        lines.append("## Numeric Features")
        for col in self.numeric_cols:
            lines.append(f"- **{col}:** mean={self.df[col].mean():.2f}, std={self.df[col].std():.2f}, "
                        f"skew={self.df[col].skew():.2f}, kurt={self.df[col].kurtosis():.2f}")
        lines.append("")

        # Target
        if self.target and self.target in self.df.columns:
            lines.append("## Target Variable")
            target_data = self.df[self.target]
            lines.append(f"- **{self.target}:** {target_data.nunique()} unique values")
            if pd.api.types.is_numeric_dtype(target_data):
                lines.append(f"- Mean: {target_data.mean():.2f}, Std: {target_data.std():.2f}")
            lines.append("")

        # Model results
        if self.model_results:
            lines.append("## Model Performance")
            for model, metrics in self.model_results.items():
                lines.append(f"### {model}")
                for metric, value in metrics.items():
                    lines.append(f"- {metric}: {value:.4f}")
                lines.append("")

        return "\n".join(lines)

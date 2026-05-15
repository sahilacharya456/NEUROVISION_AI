"""NeuroVision AI - Benchmark System.

Compares trained model performance across metrics and generates
ranking reports.
"""

import streamlit as st
import pandas as pd
import numpy as np
from typing import Dict, Any, Optional, List
from neurovision_ai.utils.logger import logger
from neurovision_ai.visualizations.plots import create_model_comparison

__all__ = ["BenchmarkSystem"]


class BenchmarkSystem:
    def __init__(self, results: Dict[str, Dict[str, float]]):
        self.results = results
        self.benchmark_df: Optional[pd.DataFrame] = None

    def render(self):
        st.markdown("### <span style='color:#00D4FF'>🏆 Benchmark Analysis</span>", unsafe_allow_html=True)

        if not self.results:
            st.info("No model results available. Train models first in the ML Training Center.")
            return

        self.benchmark_df = self._build_benchmark()

        tab1, tab2, tab3 = st.tabs(["📊 Comparison Table", "📈 Visual Comparison", "📋 Detailed Analysis"])

        with tab1:
            self._render_table()

        with tab2:
            self._render_visuals()

        with tab3:
            self._render_analysis()

    def _build_benchmark(self) -> pd.DataFrame:
        records = []
        for model_name, metrics in self.results.items():
            record = {"Model": model_name}
            record.update(metrics)
            records.append(record)

        df = pd.DataFrame(records)
        return df

    def _render_table(self):
        st.subheader("Model Performance Comparison")

        styled_df = self.benchmark_df.style.format("{:.4f}", na_rep="N/A")

        # Highlight best and worst
        metric_cols = [c for c in self.benchmark_df.columns if c != "Model"]
        for col in metric_cols:
            try:
                if col in ["MSE", "MAE", "RMSE"]:
                    styled_df = styled_df.highlight_min(subset=col, color="#00E676", axis=0)
                    styled_df = styled_df.highlight_max(subset=col, color="#FF1744", axis=0)
                else:
                    styled_df = styled_df.highlight_max(subset=col, color="#00E676", axis=0)
                    styled_df = styled_df.highlight_min(subset=col, color="#FF1744", axis=0)
            except Exception:
                pass

        st.dataframe(styled_df, use_container_width=True)

        # Summary
        st.subheader("Summary")
        for metric in metric_cols:
            col_data = self.benchmark_df[metric].dropna()
            if col_data.empty:
                continue
            best_idx = col_data.idxmax() if metric not in ["MSE", "MAE", "RMSE"] else \
                col_data.idxmin()

            if pd.notna(best_idx):
                best_model = self.benchmark_df.loc[best_idx, "Model"]
                best_val = self.benchmark_df.loc[best_idx, metric]
                st.success(f"**Best {metric}:** {best_model} ({best_val:.4f})")

    def _render_visuals(self):
        st.subheader("Performance Visualizations")

        metric_cols = [c for c in self.benchmark_df.columns if c not in ["Model", "CV Std"] and
                       self.benchmark_df[c].notna().sum() > 1]

        for metric in metric_cols:
            fig = create_model_comparison(self.benchmark_df, metric)
            st.plotly_chart(fig, use_container_width=True)

        # Radar chart for multi-metric comparison
        if len(metric_cols) >= 2:
            self._render_radar_chart(metric_cols)

    def _render_radar_chart(self, metrics: List[str]):
        st.subheader("Radar Chart Comparison")
        import plotly.graph_objects as go

        normalized = self.benchmark_df.copy()
        for metric in metrics:
            col_data = normalized[metric].dropna()
            if len(col_data) > 0:
                if metric in ["MSE", "MAE", "RMSE"]:
                    normalized[metric] = 1 - (normalized[metric] - col_data.min()) / \
                                          (col_data.max() - col_data.min() + 1e-10)
                else:
                    normalized[metric] = (normalized[metric] - col_data.min()) / \
                                          (col_data.max() - col_data.min() + 1e-10)

        fig = go.Figure()
        for i, row in normalized.iterrows():
            values = [row[m] for m in metrics]
            values += values[:1]
            fig.add_trace(go.Scatterpolar(
                r=values,
                theta=list(metrics) + [metrics[0]],
                fill="toself",
                name=row["Model"],
            ))

        fig.update_layout(
            polar=dict(
                radialaxis=dict(visible=True, range=[0, 1]),
                bgcolor="rgba(26, 26, 46, 0.8)",
            ),
            title="Model Comparison Radar",
            height=600,
        )
        from neurovision_ai.visualizations.plots import apply_plotly_template
        st.plotly_chart(apply_plotly_template(fig), use_container_width=True)

    def _render_analysis(self):
        st.subheader("Detailed Benchmark Analysis")

        metric_cols = [c for c in self.benchmark_df.columns if c not in ["Model", "CV Std"]]
        report_lines = []

        for metric in metric_cols:
            col_data = self.benchmark_df[metric].dropna()
            if len(col_data) == 0:
                continue

            report_lines.append(f"### {metric}")

            best_idx = col_data.idxmax() if metric not in ["MSE", "MAE", "RMSE"] else col_data.idxmin()
            worst_idx = col_data.idxmin() if metric not in ["MSE", "MAE", "RMSE"] else col_data.idxmax()

            if pd.notna(best_idx):
                report_lines.append(f"- **Best:** {self.benchmark_df.loc[best_idx, 'Model']} = {col_data.loc[best_idx]:.4f}")
            if pd.notna(worst_idx):
                report_lines.append(f"- **Worst:** {self.benchmark_df.loc[worst_idx, 'Model']} = {col_data.loc[worst_idx]:.4f}")
            report_lines.append(f"- **Mean:** {col_data.mean():.4f}")
            report_lines.append(f"- **Std:** {col_data.std():.4f}")
            report_lines.append(f"- **Range:** [{col_data.min():.4f}, {col_data.max():.4f}]")

            if len(col_data) >= 2:
                relative_best = (col_data.loc[best_idx] - col_data.mean()) / col_data.std()
                report_lines.append(f"- **Relative Performance:** {relative_best:+.2f}\u03c3 from mean")

            report_lines.append("")

        st.markdown("\n".join(report_lines))

        # Ranking
        if len(metric_cols) > 0:
            st.subheader("Overall Ranking")
            rankings = []
            for metric in metric_cols:
                col_data = self.benchmark_df[metric]
                if col_data.notna().sum() > 1:
                    ascending = metric in ["MSE", "MAE", "RMSE"]
                    ranked = col_data.rank(ascending=ascending)
                    rankings.append(ranked)

            if rankings:
                avg_rank = pd.concat(rankings, axis=1).mean(axis=1)
                ranking_df = pd.DataFrame({
                    "Model": self.benchmark_df["Model"],
                    "Average Rank": avg_rank,
                }).sort_values("Average Rank")
                st.dataframe(ranking_df.style.format({"Average Rank": "{:.2f}"}), use_container_width=True)
                st.info(f"🥇 **Top Model:** {ranking_df.iloc[0]['Model']} (avg rank: {ranking_df.iloc[0]['Average Rank']:.2f})")

    def get_summary(self) -> Dict[str, Any]:
        if self.benchmark_df is None:
            return {}
        summary = {}
        metric_cols = [c for c in self.benchmark_df.columns if c != "Model"]
        for metric in metric_cols:
            col_data = self.benchmark_df[metric].dropna()
            if len(col_data) > 0:
                summary[metric] = {
                    "best_model": self.benchmark_df.iloc[col_data.idxmax()]["Model"] if metric not in ["MSE", "MAE", "RMSE"]
                    else self.benchmark_df.iloc[col_data.idxmin()]["Model"],
                    "best_value": float(col_data.max() if metric not in ["MSE", "MAE", "RMSE"] else col_data.min()),
                    "mean": float(col_data.mean()),
                    "std": float(col_data.std()),
                }
        return summary

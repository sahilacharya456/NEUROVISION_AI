import streamlit as st
import pandas as pd
import numpy as np
import os
from typing import Dict, Any, Optional
from neurovision_ai.utils.logger import logger
from neurovision_ai.utils.helpers import save_dataframe, save_json, save_pickle, timestamp
from neurovision_ai.app.config import AppConfig

config = AppConfig()


class ExportSystem:
    def __init__(self, df: Optional[pd.DataFrame] = None,
                 results: Optional[Dict[str, Dict[str, float]]] = None,
                 insights_report: Optional[str] = None):
        self.df = df
        self.results = results
        self.insights_report = insights_report

    def render(self):
        st.markdown("### <span style='color:#00D4FF'>📦 Export System</span>", unsafe_allow_html=True)

        tab1, tab2, tab3, tab4 = st.tabs([
            "📊 CSV Export", "📋 JSON Export", "🤖 Model Export", "📄 Report Export"
        ])

        with tab1:
            self._render_csv_export()

        with tab2:
            self._render_json_export()

        with tab3:
            self._render_model_export()

        with tab4:
            self._render_report_export()

    def _render_csv_export(self):
        st.subheader("Export Data as CSV")

        if self.df is not None:
            st.info(f"Current dataset: {self.df.shape[0]:,} rows × {self.df.shape[1]:,} columns")

            include_index = st.checkbox("Include index", False, key="export_csv_index")
            file_name = st.text_input("Filename", f"neurovision_export_{timestamp()}.csv", key="export_csv_name")

            csv = self.df.to_csv(index=include_index)
            st.download_button(
                label="📥 Download CSV",
                data=csv,
                file_name=file_name,
                mime="text/csv",
                use_container_width=True,
                type="primary",
            )

            # Save to disk
            if st.button("💽 Save to Exports Folder", use_container_width=True):
                filepath = os.path.join(config.export_dir, file_name)
                save_dataframe(self.df, filepath)
                st.success(f"✅ Saved to {filepath}")
        else:
            st.info("No data available for export")

    def _render_json_export(self):
        st.subheader("Export as JSON")

        if self.df is not None:
            orient = st.selectbox("JSON orientation",
                                  ["records", "split", "index", "columns", "values"],
                                  index=0, key="export_json_orient")
            file_name = st.text_input("Filename", f"neurovision_export_{timestamp()}.json", key="export_json_name")

            if st.button("💾 Download JSON", type="primary", use_container_width=True):
                json_str = self.df.to_json(orient=orient, indent=2)
                st.download_button(
                    label="📥 Click to Download",
                    data=json_str,
                    file_name=file_name,
                    mime="application/json",
                    use_container_width=True,
                )
        else:
            st.info("No data available for export")

    def _render_model_export(self):
        st.subheader("Export Trained Models")

        if "trained_models" in st.session_state and st.session_state["trained_models"]:
            models = st.session_state["trained_models"]
            selected_model = st.selectbox("Select model to export", list(models.keys()), key="export_model_select")

            if st.button("💾 Save Model", type="primary", use_container_width=True):
                filepath = os.path.join(config.model_dir, f"{selected_model.replace(' ', '_').lower()}_{timestamp()}.pkl")
                save_pickle(models[selected_model], filepath)
                st.success(f"✅ Model saved to {filepath}")
        else:
            st.info("No trained models available. Train models in the ML Training Center first.")

    def _render_report_export(self):
        st.subheader("Export Analysis Report")

        report_content = ""
        if self.insights_report:
            report_content = self.insights_report
        elif self.results:
            report_content = self._generate_default_report()
        else:
            report_content = self._generate_default_report()

        file_name = st.text_input("Filename", f"neurovision_report_{timestamp()}.md", key="export_report_name")

        if report_content:
            st.download_button(
                label="📥 Download Report (Markdown)",
                data=report_content,
                file_name=file_name,
                mime="text/markdown",
                use_container_width=True,
            )

            if st.button("💾 Save Report to Reports Folder", use_container_width=True):
                filepath = os.path.join(config.reports_dir, file_name)
                save_json({"report": report_content, "generated_at": timestamp()}, filepath.replace(".md", ".json"))
                st.success(f"✅ Report saved to {filepath}")

    def _generate_default_report(self) -> str:
        lines = []
        lines.append("# NeuroVision AI - Analysis Report")
        lines.append(f"**Generated:** {timestamp()}")
        lines.append("")

        if self.df is not None:
            lines.append("## Dataset Summary")
            lines.append(f"- Shape: {self.df.shape}")
            lines.append(f"- Columns: {list(self.df.columns)}")
            lines.append(f"- Missing values: {self.df.isnull().sum().sum()}")
            lines.append(f"- Duplicates: {self.df.duplicated().sum()}")
            lines.append("")

        if self.results:
            lines.append("## Model Performance")
            for model, metrics in self.results.items():
                lines.append(f"### {model}")
                for metric, value in metrics.items():
                    lines.append(f"- {metric}: {value:.4f}")
                lines.append("")

        return "\n".join(lines)

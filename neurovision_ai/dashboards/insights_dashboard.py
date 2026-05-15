import streamlit as st
import pandas as pd
from neurovision_ai.components.ai_insights import AIInsightsEngine
from neurovision_ai.components.export import ExportSystem


class InsightsDashboard:
    def __init__(self, df: pd.DataFrame, target: str = None):
        self.df = df
        self.target = target

    def render(self):
        st.markdown("## <span style='color:#00D4FF'>🧠 AI Insights & Export Dashboard</span>", unsafe_allow_html=True)

        tab1, tab2 = st.tabs(["💡 AI Insights", "📦 Export"])

        with tab1:
            model_results = st.session_state.get("model_results", {})
            insights = AIInsightsEngine(self.df, self.target, model_results)
            insights.render()

            if st.button("📝 Generate Insights Report", use_container_width=True):
                report = insights.generate_report()
                st.session_state["insights_report"] = report
                st.success("✅ Insights report generated! Go to Export tab to download.")
                st.text_area("Report Preview", report, height=300)

        with tab2:
            report = st.session_state.get("insights_report", None)
            model_results = st.session_state.get("model_results", {})
            export = ExportSystem(self.df, model_results, report)
            export.render()

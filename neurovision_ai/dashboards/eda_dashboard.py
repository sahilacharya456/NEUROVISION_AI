import streamlit as st
import pandas as pd
from neurovision_ai.components.eda_engine import EDAEngine
from neurovision_ai.components.statistics_engine import StatisticsEngine


class EDADashboard:
    def __init__(self, df: pd.DataFrame):
        self.df = df
        self.eda_engine = EDAEngine(df)
        self.stats_engine = StatisticsEngine(df)

    def render(self):
        st.markdown("## <span style='color:#00D4FF'>🔬 EDA & Statistics Dashboard</span>", unsafe_allow_html=True)

        tab1, tab2 = st.tabs(["📈 Visual EDA", "📊 Statistical Analysis"])

        with tab1:
            self.eda_engine.render()

        with tab2:
            self.stats_engine.render()

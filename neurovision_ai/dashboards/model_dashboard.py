import streamlit as st
import pandas as pd
from neurovision_ai.components.ml_trainer import MLTrainer
from neurovision_ai.components.benchmark import BenchmarkSystem
from neurovision_ai.components.pca_engine import PCAEngine


class ModelDashboard:
    def __init__(self, df: pd.DataFrame, target: str):
        self.df = df
        self.target = target

    def render(self):
        st.markdown("## <span style='color:#00D4FF'>🤖 Model Training & Benchmark Dashboard</span>", unsafe_allow_html=True)

        tab1, tab2, tab3 = st.tabs(["🎯 ML Training", "🏆 Benchmark", "🧬 PCA Analysis"])

        with tab1:
            trainer = MLTrainer(self.df, self.target)
            trained_models, results = trainer.render()
            if trained_models:
                st.session_state["trained_models"] = trained_models
                st.session_state["model_results"] = results

        with tab2:
            if "model_results" in st.session_state and st.session_state["model_results"]:
                benchmark = BenchmarkSystem(st.session_state["model_results"])
                benchmark.render()
            else:
                st.info("Train models in the ML Training tab first")

        with tab3:
            pca = PCAEngine(self.df, self.target)
            pca_result, pca_model = pca.render()
            if pca_result is not None:
                st.session_state["pca_result"] = pca_result
                st.session_state["pca_model"] = pca_model

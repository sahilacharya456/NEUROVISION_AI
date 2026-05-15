"""NeuroVision AI - PCA Engine.

Dimensionality reduction and visualization using Principal
Component Analysis.
"""

import streamlit as st
import pandas as pd
import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from typing import Optional, Tuple
from neurovision_ai.utils.logger import logger
from neurovision_ai.utils.validators import get_numeric_columns
from neurovision_ai.visualizations.plots import (
    create_pca_2d, create_pca_3d, create_explained_variance,
)

__all__ = ["PCAEngine"]


class PCAEngine:
    """PCA dimensionality reduction with 2D/3D visualization."""

    def __init__(self, df: pd.DataFrame, target: Optional[str] = None) -> None:
        self.df = df.copy()
        self.target = target
        self.numeric_cols = get_numeric_columns(df)
        self.pca_model: Optional[PCA] = None
        self.pca_result: Optional[np.ndarray] = None
        self._valid_indices: Optional[pd.Index] = None

    def render(self) -> Tuple[Optional[np.ndarray], Optional[PCA]]:
        st.markdown("### <span style='color:#00D4FF'>🧬 PCA Visualization Engine</span>", unsafe_allow_html=True)

        if len(self.numeric_cols) < 2:
            st.warning("Need at least 2 numeric columns for PCA")
            return None, None

        tab1, tab2, tab3 = st.tabs(["⚙️ Configuration", "📊 2D Visualization", "🎯 3D Visualization"])

        config = {}

        with tab1:
            config = self._render_config()

        with tab2:
            if self.pca_result is not None:
                self._render_2d()
            else:
                st.info("Configure and run PCA first")

        with tab3:
            if self.pca_result is not None:
                self._render_3d()
            else:
                st.info("Configure and run PCA first")

        if st.button("🚀 Run PCA", type="primary", use_container_width=True) and config:
            result = self._execute(config)
            if result is not None:
                return self.pca_result, self.pca_model

        return None, None

    def _render_config(self) -> dict:
        st.subheader("PCA Configuration")

        selected_cols = st.multiselect(
            "Select features for PCA",
            self.numeric_cols,
            default=[c for c in self.numeric_cols if c != self.target][:min(6, len(self.numeric_cols))],
            key="pca_select_cols"
        )

        max_comps = min(10, max(2, len(selected_cols)))
        if max_comps > 2:
            n_components = st.slider(
                "Number of components",
                2, max_comps,
                2, key="pca_n_components"
            )
        else:
            n_components = 2
            st.write("Number of components: **2** (minimum required)")

        scale = st.checkbox("Standardize features", True, key="pca_scale")

        return {
            "cols": selected_cols,
            "n_components": n_components,
            "scale": scale,
        }

    def _execute(self, config: dict) -> Optional[np.ndarray]:
        try:
            cols = [c for c in config["cols"] if c in self.df.columns and c != self.target]
            if len(cols) < 2:
                st.error("Need at least 2 valid numeric columns")
                return None

            X = self.df[cols].dropna()
            self._valid_indices = X.index  # Store valid indices for label alignment

            if config.get("scale", True):
                scaler = StandardScaler()
                X_scaled = scaler.fit_transform(X)
            else:
                X_scaled = X.values

            n_components = min(config["n_components"], X_scaled.shape[1], X_scaled.shape[0])
            self.pca_model = PCA(n_components=n_components)
            self.pca_result = self.pca_model.fit_transform(X_scaled)

            # Store explained variance in session
            st.session_state["pca_explained_variance"] = self.pca_model.explained_variance_ratio_
            st.session_state["pca_components"] = self.pca_model.components_
            st.session_state["pca_feature_names"] = cols

            self._show_pca_summary()
            logger.info(f"PCA completed with {n_components} components, explained variance: {self.pca_model.explained_variance_ratio_.sum():.3f}")

            return self.pca_result

        except Exception as e:
            st.error(f"PCA failed: {str(e)}")
            logger.error(f"PCA failed: {e}", exc_info=True)
            return None

    def _show_pca_summary(self):
        st.subheader("PCA Summary")

        evr = self.pca_model.explained_variance_ratio_
        cumsum = np.cumsum(evr)

        col1, col2, col3 = st.columns(3)
        col1.metric("Components", self.pca_model.n_components_)
        col2.metric("Total Explained Variance", f"{cumsum[-1]:.2%}")
        col3.metric("Features Used", len(st.session_state.get("pca_feature_names", [])))

        for i, (ev, cum) in enumerate(zip(evr, cumsum)):
            st.metric(
                f"PC{i + 1}",
                f"{ev:.2%} variance",
                f"Cumulative: {cum:.2%}",
            )

        # Explained variance plot
        fig = create_explained_variance(evr, cumulative=True)
        st.plotly_chart(fig, use_container_width=True)

        # Component loadings
        st.subheader("Component Loadings")
        loading_df = pd.DataFrame(
            self.pca_model.components_.T,
            columns=[f"PC{i + 1}" for i in range(self.pca_model.n_components_)],
            index=st.session_state["pca_feature_names"],
        )
        st.dataframe(loading_df.style.format("{:.4f}"), use_container_width=True)

    def _render_2d(self):
        st.subheader("2D PCA Projection")

        labels = None
        if self.target and self.target in self.df.columns and hasattr(self, '_valid_indices'):
            labels = self.df.loc[self._valid_indices, self.target].values

        fig = create_pca_2d(self.pca_result, labels)
        st.plotly_chart(fig, use_container_width=True)

    def _render_3d(self):
        st.subheader("3D PCA Projection")

        if self.pca_result.shape[1] < 3:
            st.info("Need at least 3 components for 3D visualization. Re-run PCA with n_components >= 3.")
            return

        labels = None
        if self.target and self.target in self.df.columns and hasattr(self, '_valid_indices'):
            labels = self.df.loc[self._valid_indices, self.target].values

        fig = create_pca_3d(self.pca_result, labels)
        st.plotly_chart(fig, use_container_width=True)

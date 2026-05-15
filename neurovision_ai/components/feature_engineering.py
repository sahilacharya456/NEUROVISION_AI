import streamlit as st
import pandas as pd
import numpy as np
from sklearn.preprocessing import PolynomialFeatures
from sklearn.feature_selection import SelectKBest, f_classif, f_regression
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from typing import Optional, Dict, Any, List, Tuple
from neurovision_ai.utils.logger import logger
from neurovision_ai.utils.validators import get_numeric_columns, infer_problem_type
from neurovision_ai.visualizations.plots import create_feature_importance


class FeatureEngineeringLab:
    def __init__(self, df: pd.DataFrame, target: Optional[str] = None):
        self.df = df.copy()
        self.target = target
        self.numeric_cols = get_numeric_columns(df)
        self.engineered_df: Optional[pd.DataFrame] = None

    def render(self) -> Optional[pd.DataFrame]:
        st.markdown("### <span style='color:#00D4FF'>🧪 Feature Engineering Lab</span>", unsafe_allow_html=True)

        tab1, tab2, tab3, tab4 = st.tabs([
            "➕ Create Features", "📐 Polynomial Features",
            "🔄 Interaction Features", "🎯 Feature Selection"
        ])

        config = {}

        with tab1:
            config["create"] = self._render_create_features()

        with tab2:
            config["polynomial"] = self._render_polynomial()

        with tab3:
            config["interaction"] = self._render_interaction()

        with tab4:
            config["selection"] = self._render_feature_selection()

        if st.button("🚀 Apply Feature Engineering", type="primary", use_container_width=True):
            result = self._execute(config)
            if result is not None:
                st.success(f"✅ Feature engineering complete! Shape: {result.shape}")
                st.dataframe(result.head(), use_container_width=True)
                return result

        return None

    def _render_create_features(self) -> Dict[str, Any]:
        st.subheader("Create Custom Features")

        features_config = []
        num_features = st.number_input("Number of new features to create", 1, 10, 1, key="feat_num_features")

        for i in range(int(num_features)):
            with st.expander(f"Feature {i + 1}", expanded=(i == 0)):
                name = st.text_input(f"Feature name", f"new_feature_{i + 1}", key=f"feat_name_{i}")
                col1 = st.selectbox(f"Column 1", self.numeric_cols, key=f"feat_col1_{i}")
                col2 = st.selectbox(f"Column 2", ["None"] + self.numeric_cols, key=f"feat_col2_{i}")
                operation = st.selectbox(
                    f"Operation",
                    ["Addition (+)", "Subtraction (-)", "Multiplication (*)", "Division (/)",
                     "Ratio", "Product", "Sum", "Difference"],
                    key=f"feat_op_{i}"
                )

                features_config.append({
                    "name": name,
                    "col1": col1,
                    "col2": None if col2 == "None" else col2,
                    "operation": operation.split(" (")[0].lower(),
                })

        return features_config

    def _render_polynomial(self) -> Dict[str, Any]:
        st.subheader("Polynomial Features")

        poly_cols = st.multiselect(
            "Select columns for polynomial expansion",
            self.numeric_cols,
            default=self.numeric_cols[:min(3, len(self.numeric_cols))],
            key="feat_poly_cols"
        )

        degree = st.slider("Polynomial degree", 2, 5, 2, key="feat_poly_degree")
        interaction_only = st.checkbox("Interaction only (no power terms)", False, key="feat_poly_interact")
        include_bias = st.checkbox("Include bias (intercept)", False, key="feat_poly_bias")

        return {
            "cols": poly_cols,
            "degree": degree,
            "interaction_only": interaction_only,
            "include_bias": include_bias,
        }

    def _render_interaction(self) -> Dict[str, Any]:
        st.subheader("Interaction Features")

        interact_cols = st.multiselect(
            "Select columns for interaction terms",
            self.numeric_cols,
            default=self.numeric_cols[:min(4, len(self.numeric_cols))],
            key="feat_interact_cols"
        )

        max_interact = st.selectbox("Maximum interaction order", [2, 3, 4], index=0, key="feat_interact_order")

        return {"cols": interact_cols, "max_order": max_interact}

    def _render_feature_selection(self) -> Dict[str, Any]:
        st.subheader("Feature Selection")

        selection_method = st.selectbox(
            "Selection method",
            ["None", "Variance Threshold", "Select K Best", "Feature Importance (RF)"],
            key="feat_sel_method"
        )

        config = {"method": "none"}

        if selection_method == "Variance Threshold":
            threshold = st.slider("Variance threshold", 0.0, 1.0, 0.01, key="feat_var_thresh")
            config = {"method": "variance", "threshold": threshold}

        elif selection_method == "Select K Best":
            k = st.slider("Number of features to keep", 1, max(1, len(self.numeric_cols)), min(10, len(self.numeric_cols)), key="feat_k_best")
            config = {"method": "kbest", "k": k, "target": self.target}

        elif selection_method == "Feature Importance (RF)":
            n_features = st.slider("Number of features to keep", 1, max(1, len(self.numeric_cols)), min(10, len(self.numeric_cols)), key="feat_rf_n")
            config = {"method": "rf_importance", "n_features": n_features, "target": self.target}

        return config

    def _execute(self, config: Dict[str, Any]) -> Optional[pd.DataFrame]:
        try:
            df = self.df.copy()

            created_features = config.get("create", [])
            for feat in created_features:
                name = feat["name"]
                col1, col2 = feat["col1"], feat["col2"]
                op = feat["operation"]

                if col1 not in df.columns:
                    continue

                if col2 is None or col2 not in df.columns:
                    if op in ["square", "log", "sqrt"]:
                        if op == "square":
                            df[name] = df[col1] ** 2
                        elif op == "log":
                            df[name] = np.log1p(df[col1].clip(lower=0))
                        elif op == "sqrt":
                            df[name] = np.sqrt(df[col1].clip(lower=0))
                    continue

                try:
                    if op in ["addition", "sum"]:
                        df[name] = df[col1] + df[col2]
                    elif op in ["subtraction", "difference"]:
                        df[name] = df[col1] - df[col2]
                    elif op in ["multiplication", "product"]:
                        df[name] = df[col1] * df[col2]
                    elif op in ["division", "ratio"]:
                        df[name] = df[col1] / df[col2].replace(0, np.nan)
                    else:
                        continue
                    logger.info(f"Created feature: {name} = {col1} {op} {col2}")
                except Exception as e:
                    logger.warning(f"Failed to create feature {name}: {e}")

            poly_config = config.get("polynomial", {})
            if poly_config.get("cols") and poly_config.get("degree", 2) >= 2:
                cols = [c for c in poly_config["cols"] if c in df.columns]
                if len(cols) >= 1:
                    poly = PolynomialFeatures(
                        degree=poly_config["degree"],
                        interaction_only=poly_config.get("interaction_only", False),
                        include_bias=poly_config.get("include_bias", False),
                    )
                    poly_result = poly.fit_transform(df[cols])
                    poly_names = poly.get_feature_names_out(cols)
                    poly_df = pd.DataFrame(poly_result[:, 1:], columns=poly_names[1:], index=df.index)
                    df = pd.concat([df, poly_df], axis=1)
                    logger.info(f"Added {poly_result.shape[1] - 1} polynomial features")

            interact_config = config.get("interaction", {})
            if interact_config.get("cols") and len(interact_config["cols"]) >= 2:
                cols = [c for c in interact_config["cols"] if c in df.columns]
                if len(cols) >= 2:
                    poly_interact = PolynomialFeatures(
                        degree=interact_config.get("max_order", 2),
                        interaction_only=True, include_bias=False,
                    )
                    interact_result = poly_interact.fit_transform(df[cols])
                    interact_names = poly_interact.get_feature_names_out(cols)
                    # Only add interaction terms (not original features)
                    orig_count = len(cols)
                    new_names = interact_names[orig_count:]
                    new_data = interact_result[:, orig_count:]
                    for i, name in enumerate(new_names):
                        df[f"interact_{name}"] = new_data[:, i]
                    logger.info(f"Added {len(new_names)} interaction features")

            selection_config = config.get("selection", {})
            method = selection_config.get("method", "none")

            if method != "none":
                numeric_df = df.select_dtypes(include=[np.number])
                if method == "variance":
                    threshold = selection_config.get("threshold", 0.01)
                    variances = numeric_df.var()
                    keep_cols = variances[variances > threshold].index.tolist()
                    df = df[keep_cols + [c for c in df.columns if c not in numeric_df.columns]]
                    logger.info(f"Variance threshold kept {len(keep_cols)}/{len(numeric_df.columns)} features")

                elif method in ["kbest", "rf_importance"]:
                    target = selection_config.get("target")
                    if target and target in df.columns:
                        X = numeric_df.drop(columns=[target], errors="ignore")
                        y = df[target]

                        if X.shape[1] > 1:
                            if method == "kbest":
                                problem_type = infer_problem_type(y)
                                score_func = f_classif if problem_type == "classification" else f_regression
                                k = min(selection_config.get("k", 10), X.shape[1])
                                selector = SelectKBest(score_func=score_func, k=k)
                                selector.fit(X, y)

                                support_mask = np.zeros(X.shape[1], dtype=bool)
                                support_mask[selector.get_support(indices=True)] = True
                                selected_cols = X.columns[support_mask].tolist()
                                df = df[[c for c in df.columns if c in selected_cols or c == target]]
                                logger.info(f"SelectKBest kept {len(selected_cols)} features")

                            elif method == "rf_importance":
                                problem_type = infer_problem_type(y)
                                n_estimators = 50
                                if problem_type == "classification":
                                    rf = RandomForestClassifier(n_estimators=n_estimators, random_state=42)
                                else:
                                    rf = RandomForestRegressor(n_estimators=n_estimators, random_state=42)
                                rf.fit(X, y)

                                importances = pd.DataFrame({
                                    "feature": X.columns,
                                    "importance": rf.feature_importances_,
                                }).sort_values("importance", ascending=False)

                                n_features = min(selection_config.get("n_features", 10), len(importances))
                                top_features = importances.head(n_features)["feature"].tolist()
                                df = df[[c for c in df.columns if c in top_features or c == target]]

                                st.session_state["feature_importance"] = importances
                                logger.info(f"RF importance kept {len(top_features)} features")

            self.engineered_df = df
            return df

        except Exception as e:
            st.error(f"Feature engineering failed: {str(e)}")
            logger.error(f"Feature engineering failed: {e}", exc_info=True)
            return None

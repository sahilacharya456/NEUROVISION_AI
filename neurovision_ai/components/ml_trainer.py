"""NeuroVision AI - ML Training Center.

Provides model training, evaluation, and result visualization for both
regression and classification tasks.
"""

import streamlit as st
import pandas as pd
import numpy as np
from typing import Dict, Any, Optional, Tuple
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.tree import DecisionTreeRegressor, DecisionTreeClassifier
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.svm import SVR, SVC
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    mean_absolute_error, mean_squared_error, r2_score,
    confusion_matrix, roc_auc_score,
)
from neurovision_ai.utils.logger import logger
from neurovision_ai.utils.validators import infer_problem_type, get_numeric_columns
from neurovision_ai.utils.decorators import timer
from neurovision_ai.utils.helpers import save_pickle
from neurovision_ai.app.config import AppConfig

config = AppConfig()

try:
    from xgboost import XGBRegressor, XGBClassifier
    XGB_AVAILABLE = True
except ImportError:
    XGB_AVAILABLE = False

try:
    from lightgbm import LGBMRegressor, LGBMClassifier
    LGBM_AVAILABLE = True
except ImportError:
    LGBM_AVAILABLE = False


class MLTrainer:
    def __init__(self, df: pd.DataFrame, target: str):
        self.df = df
        self.target = target
        self.feature_cols = [c for c in df.select_dtypes(include=[np.number]).columns if c != target]
        self.problem_type = infer_problem_type(df[target])
        self.results: Dict[str, Dict[str, float]] = {}
        self.trained_models: Dict[str, Any] = {}
        self.best_model_name: Optional[str] = None
        self.X_train: Optional[np.ndarray] = None
        self.X_test: Optional[np.ndarray] = None
        self.y_train: Optional[np.ndarray] = None
        self.y_test: Optional[np.ndarray] = None

    def render(self) -> Tuple[Dict[str, Any], Dict[str, Any]]:
        st.markdown("### <span style='color:#00D4FF'>🤖 ML Training Center</span>", unsafe_allow_html=True)

        st.info(f"**Problem Type:** {'📈 Regression' if self.problem_type == 'regression' else '🏷️ Classification'}")
        st.info(f"**Features:** {len(self.feature_cols)} | **Target:** {self.target}")

        tab1, tab2 = st.tabs(["⚙️ Training Config", "📊 Results"])

        with tab1:
            config = self._render_training_config()

        with tab2:
            if self.results:
                self._render_results()
            else:
                st.info("Train models to see results")

        if st.button("🚀 Train Selected Models", type="primary", use_container_width=True):
            with st.spinner("Training models..."):
                self._train_all()
            if self.results:
                st.success("✅ Training complete!")
                st.rerun()

        return self.trained_models, self.results

    def _render_training_config(self) -> dict:
        st.subheader("Model Selection")

        if self.problem_type == "regression":
            available_models = {
                "Linear Regression": "linear_regression",
                "Decision Tree": "decision_tree",
                "Random Forest": "random_forest",
                "XGBoost": "xgboost",
                "LightGBM": "lightgbm",
                "SVM (SVR)": "svm",
            }
            default_models = ["Linear Regression", "Random Forest", "XGBoost"]
        else:
            available_models = {
                "Logistic Regression": "logistic_regression",
                "Decision Tree": "decision_tree",
                "Random Forest": "random_forest",
                "XGBoost": "xgboost",
                "LightGBM": "lightgbm",
                "SVM (SVC)": "svm",
            }
            default_models = ["Logistic Regression", "Random Forest", "XGBoost"]

        selected_names = st.multiselect(
            "Select models to train",
            list(available_models.keys()),
            default=[m for m in default_models if m in available_models],
            key="ml_model_select"
        )

        selected_models = {name: available_models[name] for name in selected_names}

        if not XGB_AVAILABLE and "XGBoost" in selected_models:
            st.warning("⚠️ XGBoost not installed. Install with: pip install xgboost")
            del selected_models["XGBoost"]

        if not LGBM_AVAILABLE and "LightGBM" in selected_models:
            st.warning("⚠️ LightGBM not installed. Install with: pip install lightgbm")
            del selected_models["LightGBM"]

        st.subheader("Training Parameters")
        test_size = st.slider("Test size", 0.1, 0.4, config.test_size, 0.05, key="ml_test_size")
        random_state = st.number_input("Random state", 0, 9999, config.random_seed, key="ml_random_state")
        cv_folds = st.slider("Cross-validation folds", 2, 10, config.cv_folds, key="ml_cv_folds")

        return {
            "models": selected_models,
            "test_size": test_size,
            "random_state": random_state,
            "cv_folds": cv_folds,
        }

    @timer
    def _train_all(self):
        self.results = {}
        self.trained_models = {}

        test_size = st.session_state.get("ml_test_size", config.test_size)
        random_state = st.session_state.get("ml_random_state", config.random_seed)
        cv_folds = st.session_state.get("ml_cv_folds", config.cv_folds)

        X = self.df[self.feature_cols].values
        y = self.df[self.target].values

        # Handle any remaining NaN
        nan_mask = np.isnan(y)
        if nan_mask.any():
            X, y = X[~nan_mask], y[~nan_mask]

        X = np.nan_to_num(X, nan=0.0, posinf=0.0, neginf=0.0)

        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X, y, test_size=test_size, random_state=random_state
        )

        model_map = self._get_model_map()

        selected_models = st.session_state.get("ml_model_select", [])

        progress_bar = st.progress(0)
        status_text = st.empty()

        models_to_train = self._get_selected_models(
            selected_models, model_map
        )
        total = len(models_to_train) or 1

        for i, (model_name, model_key) in enumerate(models_to_train.items()):
            status_text.text(f"Training {model_name}...")

            try:
                model = model_map[model_key]()
                model.fit(self.X_train, self.y_train)
                self.trained_models[model_name] = model

                y_pred = model.predict(self.X_test)
                y_prob = None
                if hasattr(model, "predict_proba") and self.problem_type == "classification":
                    try:
                        y_prob = model.predict_proba(self.X_test)
                    except Exception:
                        pass

                result = self._compute_metrics(self.y_test, y_pred, y_prob)
                self.results[model_name] = result

                # Cross-validation
                try:
                    cv_scores = cross_val_score(model, X, y, cv=min(cv_folds, 5))
                    result["CV Mean"] = cv_scores.mean()
                    result["CV Std"] = cv_scores.std()
                except Exception:
                    pass

                logger.info(f"{model_name} trained: {result}")

            except Exception as e:
                st.warning(f"{model_name} failed: {str(e)}")
                logger.warning(f"{model_name} training failed: {e}")

            progress_bar.progress((i + 1) / total)

        status_text.text("Training complete!")
        if self.results:
            self.best_model_name = max(self.results, key=lambda k: self.results[k].get(
                "R²" if self.problem_type == "regression" else "Accuracy", 0
            ))

    def _get_model_map(self) -> Dict[str, Any]:
        if self.problem_type == "regression":
            return {
                "linear_regression": lambda: LinearRegression(),
                "decision_tree": lambda: DecisionTreeRegressor(random_state=42),
                "random_forest": lambda: RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1),
                "xgboost": lambda: XGBRegressor(n_estimators=100, learning_rate=0.1, random_state=42, verbosity=0),
                "lightgbm": lambda: LGBMRegressor(n_estimators=100, learning_rate=0.1, random_state=42, verbose=-1),
                "svm": lambda: SVR(kernel="rbf"),
            }
        else:
            return {
                "logistic_regression": lambda: LogisticRegression(max_iter=1000, random_state=42),
                "decision_tree": lambda: DecisionTreeClassifier(random_state=42),
                "random_forest": lambda: RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1),
                "xgboost": lambda: XGBClassifier(n_estimators=100, learning_rate=0.1, random_state=42, verbosity=0),
                "lightgbm": lambda: LGBMClassifier(n_estimators=100, learning_rate=0.1, random_state=42, verbose=-1),
                "svm": lambda: SVC(kernel="rbf", probability=True, random_state=42),
            }

    def _get_selected_models(self, selected_names: list, model_map: dict) -> dict:
        name_to_key = {
            "Linear Regression": "linear_regression",
            "Logistic Regression": "logistic_regression",
            "Decision Tree": "decision_tree",
            "Random Forest": "random_forest",
            "XGBoost": "xgboost",
            "LightGBM": "lightgbm",
            "SVM (SVR)": "svm",
            "SVM (SVC)": "svm",
        }
        result = {}
        for name in selected_names:
            key = name_to_key.get(name)
            if key and key in model_map:
                result[name] = key
        return result

    def _compute_metrics(self, y_true: np.ndarray, y_pred: np.ndarray, y_prob: Optional[np.ndarray] = None) -> Dict[str, float]:
        metrics = {}

        if self.problem_type == "regression":
            metrics["MAE"] = mean_absolute_error(y_true, y_pred)
            metrics["MSE"] = mean_squared_error(y_true, y_pred)
            metrics["RMSE"] = np.sqrt(metrics["MSE"])
            metrics["R²"] = r2_score(y_true, y_pred)
            # Adjusted R²
            n = len(y_true)
            p = len(self.feature_cols)
            metrics["Adj. R²"] = 1 - (1 - metrics["R²"]) * (n - 1) / (n - p - 1) if n > p + 1 else metrics["R²"]
        else:
            metrics["Accuracy"] = accuracy_score(y_true, y_pred)
            try:
                metrics["Precision"] = precision_score(y_true, y_pred, average="weighted", zero_division=0)
                metrics["Recall"] = recall_score(y_true, y_pred, average="weighted", zero_division=0)
                metrics["F1 Score"] = f1_score(y_true, y_pred, average="weighted", zero_division=0)
            except Exception:
                pass

            if y_prob is not None and len(np.unique(y_true)) == 2:
                try:
                    metrics["ROC-AUC"] = roc_auc_score(y_true, y_prob[:, 1])
                except Exception:
                    pass

        return metrics

    def _render_results(self):
        st.subheader("Training Results")

        results_df = pd.DataFrame(self.results).T
        results_df.index.name = "Model"
        results_df = results_df.reset_index()

        st.dataframe(results_df.style.format("{:.4f}", na_rep="N/A"), use_container_width=True)

        if self.best_model_name:
            st.success(f"🏆 **Best Model:** {self.best_model_name}")

        # Feature importance for tree-based models
        for model_name, model in self.trained_models.items():
            if hasattr(model, "feature_importances_"):
                st.subheader(f"Feature Importance - {model_name}")
                importances = pd.DataFrame({
                    "Feature": self.feature_cols,
                    "Importance": model.feature_importances_,
                }).sort_values("Importance", ascending=False)
                st.dataframe(importances, use_container_width=True)

        # Confusion matrix for classification
        if self.problem_type == "classification" and self.y_test is not None:
            st.subheader("Confusion Matrices")
            for model_name, model in self.trained_models.items():
                y_pred = model.predict(self.X_test)
                cm = confusion_matrix(self.y_test, y_pred)
                from neurovision_ai.visualizations.plots import create_confusion_matrix
                fig = create_confusion_matrix(cm, title=f"Confusion Matrix - {model_name}")
                st.plotly_chart(fig, use_container_width=True)

        # Residual plots for regression
        if self.problem_type == "regression" and self.y_test is not None:
            st.subheader("Residual Analysis")
            from neurovision_ai.visualizations.plots import create_residual_plot
            for model_name, model in self.trained_models.items():
                y_pred = model.predict(self.X_test)
                fig = create_residual_plot(self.y_test, y_pred, title=f"Residuals - {model_name}")
                st.plotly_chart(fig, use_container_width=True)

    def save_best_model(self, path: str = None):
        if self.best_model_name and self.best_model_name in self.trained_models:
            save_path = path or config.model_dir
            model = self.trained_models[self.best_model_name]
            save_pickle(model, f"{save_path}/{self.best_model_name.replace(' ', '_').lower()}.pkl")
            return True
        return False

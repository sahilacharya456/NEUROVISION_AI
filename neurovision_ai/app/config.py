"""NeuroVision AI - Application Configuration.

Centralized settings for model hyperparameters, directory paths,
and pipeline defaults.
"""

import os
from dataclasses import dataclass, field
from typing import Dict, Any, List

__all__ = ["AppConfig"]


@dataclass
class AppConfig:
    title: str = "NeuroVision AI"
    subtitle: str = "Futuristic Real Estate Intelligence & Prediction Platform"
    version: str = "1.0.0"
    page_icon: str = "🧠"
    layout: str = "wide"
    initial_sidebar_state: str = "expanded"

    theme: Dict[str, str] = field(default_factory=lambda: {
        "primaryColor": "#00D4FF",
        "backgroundColor": "#0A0A1A",
        "secondaryBackgroundColor": "#1A1A2E",
        "textColor": "#E0E0E0",
        "font": "sans serif",
    })

    model_params: Dict[str, Dict[str, Any]] = field(default_factory=lambda: {
        "linear_regression": {},
        "logistic_regression": {"max_iter": 1000, "random_state": 42},
        "decision_tree": {"random_state": 42},
        "random_forest": {"n_estimators": 100, "random_state": 42},
        "xgboost": {"n_estimators": 100, "learning_rate": 0.1, "random_state": 42, "eval_metric": "logloss"},
        "lightgbm": {"n_estimators": 100, "learning_rate": 0.1, "random_state": 42, "verbose": -1},
        "svm": {"kernel": "rbf", "random_state": 42, "probability": True},
    })

    upload_max_size_mb: int = 200
    supported_formats: List[str] = field(default_factory=lambda: ["csv"])
    random_seed: int = 42
    test_size: float = 0.2
    cv_folds: int = 5
    pca_components: int = 2

    export_dir: str = field(default_factory=lambda: os.path.join(os.getcwd(), "exports"))
    model_dir: str = field(default_factory=lambda: os.path.join(os.getcwd(), "models", "saved"))
    data_dir: str = field(default_factory=lambda: os.path.join(os.getcwd(), "data"))
    reports_dir: str = field(default_factory=lambda: os.path.join(os.getcwd(), "reports"))

    def __post_init__(self):
        for d in [self.export_dir, self.model_dir, self.data_dir, self.reports_dir]:
            os.makedirs(d, exist_ok=True)

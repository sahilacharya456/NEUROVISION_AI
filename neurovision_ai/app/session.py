"""NeuroVision AI - Session Management.

Provides a Streamlit-compatible session state wrapper using a
singleton pattern and a typed dataclass.
"""

from typing import Any, Dict, Optional
import streamlit as st
from dataclasses import dataclass, field
import pandas as pd
import numpy as np

__all__ = ["SessionState", "SessionManager"]


@dataclass
class SessionState:
    data: Optional[pd.DataFrame] = None
    target_column: Optional[str] = None
    feature_columns: Optional[list] = None
    problem_type: Optional[str] = None

    preprocessed_data: Optional[pd.DataFrame] = None
    encoded_data: Optional[pd.DataFrame] = None
    engineered_data: Optional[pd.DataFrame] = None
    pca_data: Optional[pd.DataFrame] = None
    pca_model: Optional[Any] = None

    trained_models: Dict[str, Any] = field(default_factory=dict)
    model_results: Dict[str, Dict[str, float]] = field(default_factory=dict)
    benchmark_results: Optional[pd.DataFrame] = None

    selected_model: Optional[str] = None
    predictions: Optional[np.ndarray] = None
    explanation: Optional[str] = None

    history: list = field(default_factory=list)
    current_step: int = 0

    def to_dict(self) -> Dict[str, Any]:
        return {k: v for k, v in self.__dict__.items() if k != "trained_models"}


class SessionManager:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self):
        if self._initialized:
            return
        self._initialized = True
        self._init_session()

    def _init_session(self):
        if "neurovision_session" not in st.session_state:
            st.session_state.neurovision_session = SessionState()

    @property
    def state(self) -> SessionState:
        if "neurovision_session" not in st.session_state:
            st.session_state.neurovision_session = SessionState()
        return st.session_state.neurovision_session

    def reset(self):
        st.session_state.neurovision_session = SessionState()

    def update(self, **kwargs):
        for key, value in kwargs.items():
            if hasattr(self.state, key):
                setattr(self.state, key, value)

    def get(self, key: str, default: Any = None) -> Any:
        return getattr(self.state, key, default)

    def add_to_history(
        self, action: str, details: Optional[Dict[str, Any]] = None
    ) -> None:
        """Append an action record to the session history."""
        self.state.history.append({
            "step": self.state.current_step,
            "action": action,
            "details": details if details is not None else {},
        })
        self.state.current_step += 1

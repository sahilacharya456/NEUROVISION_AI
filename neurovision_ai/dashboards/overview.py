import streamlit as st
import pandas as pd
from neurovision_ai.utils.logger import logger
from neurovision_ai.utils.validators import get_numeric_columns, get_categorical_columns
from neurovision_ai.utils.helpers import dataframe_summary
from neurovision_ai.visualizations.plots import create_missing_value_heatmap


class OverviewDashboard:
    def __init__(self, df: pd.DataFrame):
        self.df = df
        self.numeric_cols = get_numeric_columns(df)
        self.categorical_cols = get_categorical_columns(df)

    def render(self):
        st.markdown("## <span style='color:#00D4FF'>📊 Dataset Overview Dashboard</span>", unsafe_allow_html=True)

        info = dataframe_summary(self.df)

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Rows", f"{info['shape']['rows']:,}", border=True)
        col2.metric("Total Columns", info['shape']['columns'], border=True)
        col3.metric("Memory", f"{info['memory_usage_mb']:.2f} MB", border=True)
        col4.metric("Duplicates", f"{info['duplicates']:,}", border=True)

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Numeric Features", len(self.numeric_cols), border=True)
        col2.metric("Categorical Features", len(self.categorical_cols), border=True)
        col3.metric("Missing Values", f"{self.df.isnull().sum().sum():,}", border=True)
        col4.metric("Missing %", f"{self.df.isnull().sum().sum() / (self.df.shape[0] * self.df.shape[1]) * 100:.2f}%", border=True)

        st.markdown("### Column Overview")
        col_info = pd.DataFrame({
            "Column": self.df.columns,
            "Type": self.df.dtypes.astype(str),
            "Non-Null Count": self.df.count().values,
            "Null Count": self.df.isnull().sum().values,
            "Null %": (self.df.isnull().sum().values / len(self.df) * 100).round(2),
            "Unique": [self.df[c].nunique() for c in self.df.columns],
        })
        st.dataframe(col_info, use_container_width=True)

        if self.df.isnull().sum().sum() > 0:
            st.markdown("### Missing Values Heatmap")
            fig = create_missing_value_heatmap(self.df)
            st.plotly_chart(fig, use_container_width=True)

        st.markdown("### Data Sample")
        st.dataframe(self.df.head(10), use_container_width=True)

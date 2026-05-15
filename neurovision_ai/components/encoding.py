import streamlit as st
import pandas as pd
import numpy as np
from sklearn.preprocessing import LabelEncoder, OrdinalEncoder
from typing import Optional, Dict, Any, List
from neurovision_ai.utils.logger import logger
from neurovision_ai.utils.validators import get_categorical_columns


class EncodingSystem:
    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()
        self.categorical_cols = get_categorical_columns(df)
        self.encoders: Dict[str, Any] = {}
        self.encoded_df: Optional[pd.DataFrame] = None

    def render(self) -> Optional[pd.DataFrame]:
        st.markdown("### <span style='color:#00D4FF'>🔤 Encoding System</span>", unsafe_allow_html=True)

        if not self.categorical_cols:
            st.success("✅ No categorical columns to encode")
            return self.df

        st.info(f"Found {len(self.categorical_cols)} categorical columns: {', '.join(self.categorical_cols)}")

        tab1, tab2, tab3 = st.tabs(["🏷️ One-Hot Encoding", "🔢 Label Encoding", "📊 Ordinal Encoding"])

        encoding_config = {}

        with tab1:
            encoding_config["onehot"] = self._render_onehot()

        with tab2:
            encoding_config["label"] = self._render_label()

        with tab3:
            encoding_config["ordinal"] = self._render_ordinal()

        if st.button("🚀 Apply Encoding", type="primary", use_container_width=True):
            result = self._execute(encoding_config)
            if result is not None:
                st.success(f"✅ Encoding complete! Shape: {result.shape}")
                st.dataframe(result.head(), use_container_width=True)
                return result

        return None

    def _render_onehot(self) -> Dict[str, Any]:
        st.subheader("One-Hot Encoding")
        st.markdown("Creates binary columns for each category (suitable for nominal data)")

        onehot_cols = st.multiselect(
            "Select columns for One-Hot Encoding",
            self.categorical_cols,
            default=self.categorical_cols[:min(3, len(self.categorical_cols))],
            key="enc_onehot_cols"
        )

        drop_first = st.checkbox("Drop first category (avoid multicollinearity)", True, key="enc_onehot_drop")

        return {"cols": onehot_cols, "drop_first": drop_first}

    def _render_label(self) -> Dict[str, Any]:
        st.subheader("Label Encoding")
        st.markdown("Assigns unique integer to each category (suitable for ordinal/target)")

        label_cols = st.multiselect(
            "Select columns for Label Encoding",
            self.categorical_cols,
            key="enc_label_cols"
        )

        return {"cols": label_cols}

    def _render_ordinal(self) -> Dict[str, Any]:
        st.subheader("Ordinal Encoding")
        st.markdown("Maps categories to specified integer values")

        ordinal_col = st.selectbox(
            "Select column for Ordinal Encoding",
            self.categorical_cols,
            key="enc_ordinal_col"
        )
        categories = [str(c) for c in self.df[ordinal_col].dropna().unique().tolist()]

        st.markdown(f"**Categories in '{ordinal_col}':** {categories}")
        st.markdown("Define the order (comma-separated):")
        order_input = st.text_input(
            "Category order (comma-separated, e.g., low,medium,high)",
            ",".join(categories),
            key="enc_ordinal_order"
        )

        return {"col": ordinal_col, "categories": categories, "order": order_input}

    def _execute(self, config: Dict[str, Any]) -> Optional[pd.DataFrame]:
        try:
            df = self.df.copy()
            self.encoders = {}

            onehot = config.get("onehot", {})
            if onehot.get("cols"):
                df = pd.get_dummies(
                    df, columns=onehot["cols"],
                    drop_first=onehot.get("drop_first", True),
                    prefix=onehot["cols"],
                )
                self.encoders["onehot"] = {"cols": onehot["cols"]}
                logger.info(f"Applied one-hot encoding to {onehot['cols']}")

            label = config.get("label", {})
            if label.get("cols"):
                for col in label["cols"]:
                    if col in df.columns:
                        le = LabelEncoder()
                        df[col] = le.fit_transform(df[col].astype(str))
                        self.encoders[f"label_{col}"] = le
                        logger.info(f"Applied label encoding to {col}")

            ordinal = config.get("ordinal", {})
            if ordinal.get("col") and ordinal.get("order"):
                col = ordinal["col"]
                try:
                    order_list = [x.strip() for x in ordinal["order"].split(",")]
                    oe = OrdinalEncoder(categories=[order_list])
                    df[col] = oe.fit_transform(df[[col]].astype(str))
                    self.encoders[f"ordinal_{col}"] = oe
                    logger.info(f"Applied ordinal encoding to {col}")
                except Exception as e:
                    st.warning(f"Ordinal encoding failed for {col}: {e}")

            self.encoded_df = df
            # Convert any remaining object columns to string
            for col in df.select_dtypes(include=["object"]).columns:
                df[col] = df[col].astype(str)
            return df

        except Exception as e:
            st.error(f"Encoding failed: {str(e)}")
            logger.error(f"Encoding failed: {e}", exc_info=True)
            return None

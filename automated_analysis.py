import sys
import os
import warnings
warnings.filterwarnings("ignore")

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import pandas as pd
import numpy as np
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression, LogisticRegression
from sklearn.ensemble import RandomForestRegressor, RandomForestClassifier
from sklearn.tree import DecisionTreeRegressor, DecisionTreeClassifier
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score, accuracy_score, precision_score, recall_score, f1_score

from neurovision_ai.utils.logger import logger
from neurovision_ai.utils.helpers import dataframe_summary, memory_optimize, save_dataframe, save_json
from neurovision_ai.utils.validators import infer_problem_type, get_numeric_columns, get_categorical_columns, detect_outliers_iqr
from neurovision_ai.components.upload import discover_datasets
from neurovision_ai.visualizations.plots import configure_matplotlib
from neurovision_ai.app.config import AppConfig

config = AppConfig()
configure_matplotlib()


def step(msg):
    print()
    print("=" * 60)
    print("  " + msg)
    print("=" * 60)


def main():
    print()
    print("  =================================================")
    print("     NEUROVISION AI - FULL AUTOMATED ANALYSIS")
    print("  =================================================")
    print()

    # 1. Load Dataset
    step("1. LOADING DATASET")
    datasets = discover_datasets()
    main_dataset = None
    for d in datasets:
        if "train" in d["name"].lower():
            main_dataset = d
            break
    if main_dataset is None and datasets:
        main_dataset = datasets[0]
    if main_dataset is None:
        print("  [ERROR] No dataset found!")
        return

    df = pd.read_csv(main_dataset["path"])
    df = memory_optimize(df)
    print(f"  Loaded: {main_dataset['name']}")
    print(f"  Shape: {df.shape[0]:,} rows x {df.shape[1]:,} cols")

    # 2. Data Overview
    step("2. DATA OVERVIEW")
    info = dataframe_summary(df)
    print(f"  Rows: {info['shape']['rows']:,}")
    print(f"  Columns: {info['shape']['columns']}")
    print(f"  Memory: {info['memory_usage_mb']:.2f} MB")
    print(f"  Missing values: {df.isnull().sum().sum():,}")
    print(f"  Duplicates: {info['duplicates']}")
    print(f"  Numeric: {len(info['numeric_columns'])}")
    print(f"  Categorical: {len(info['categorical_columns'])}")

    numeric_cols = get_numeric_columns(df)
    cat_cols = get_categorical_columns(df)

    # 3. Statistics
    step("3. DESCRIPTIVE STATISTICS")
    stats_rows = []
    for col in numeric_cols[:15]:
        data = df[col].dropna()
        if len(data) > 0:
            stats_rows.append({
                "Feature": col,
                "Mean": round(data.mean(), 2),
                "Median": round(data.median(), 2),
                "Std": round(data.std(), 2),
                "Min": round(data.min(), 2),
                "Max": round(data.max(), 2),
                "Skew": round(data.skew(), 3),
                "Kurtosis": round(data.kurtosis(), 3),
            })
    stats_df = pd.DataFrame(stats_rows)
    print(stats_df.to_string(index=False))

    # 4. Missing Values
    step("4. MISSING VALUE ANALYSIS")
    missing = df.isnull().sum()
    missing_pct = (missing / len(df) * 100).round(2)
    missing_df = pd.DataFrame({"Column": missing.index, "Missing": missing.values, "%": missing_pct.values})
    missing_df = missing_df[missing_df["Missing"] > 0].sort_values("Missing", ascending=False)
    if len(missing_df) > 0:
        print(f"  {len(missing_df)} columns with missing values:")
        print(missing_df.to_string(index=False))
    else:
        print("  No missing values found")

    # 5. Outliers
    step("5. OUTLIER DETECTION (IQR)")
    outlier_records = []
    for col in numeric_cols:
        mask = detect_outliers_iqr(df, col)
        outlier_records.append({
            "Column": col,
            "Outliers": int(mask.sum()),
            "%": round(float(mask.sum() / len(df) * 100), 2),
        })
    outlier_df = pd.DataFrame(outlier_records).sort_values("Outliers", ascending=False).head(10)
    print("  Top 10 columns by outlier count:")
    print(outlier_df.to_string(index=False))

    # 6. Correlation
    step("6. CORRELATION ANALYSIS")
    if len(numeric_cols) >= 2:
        corr = df[numeric_cols].corr()
        high_pairs = []
        for i in range(len(numeric_cols)):
            for j in range(i + 1, len(numeric_cols)):
                if abs(corr.iloc[i, j]) > 0.5:
                    high_pairs.append({
                        "Feature 1": numeric_cols[i],
                        "Feature 2": numeric_cols[j],
                        "Correlation": round(corr.iloc[i, j], 4),
                    })
        if high_pairs:
            print(f"  Found {len(high_pairs)} high correlation pairs (>0.5):")
            print(pd.DataFrame(high_pairs).head(10).to_string(index=False))
        else:
            print("  No strong correlations found (>0.5)")

    # 7. Preprocessing
    step("7. PREPROCESSING")
    df_clean = df.copy()
    for col in numeric_cols:
        df_clean[col] = df_clean[col].fillna(df_clean[col].median())
    for col in cat_cols:
        df_clean[col] = df_clean[col].fillna(
            df_clean[col].mode().iloc[0] if not df_clean[col].mode().empty else "missing"
        )
    dup_before = df_clean.duplicated().sum()
    df_clean = df_clean.drop_duplicates()
    print(f"  Filled missing: median (numeric), mode (categorical)")
    print(f"  Duplicates removed: {dup_before}")
    print(f"  Shape after preprocessing: {df_clean.shape}")

    # 8. Encoding
    step("8. ENCODING (ONE-HOT)")
    df_encoded = df_clean.copy()
    encode_cols = [c for c in cat_cols if df_clean[c].nunique() < 20][:5]
    if encode_cols:
        df_encoded = pd.get_dummies(df_encoded, columns=encode_cols, drop_first=True)
        print(f"  One-hot encoded: {encode_cols}")
        print(f"  Shape after encoding: {df_encoded.shape}")
    else:
        print("  No categorical columns to encode (all have >= 20 unique values or none)")

    # 9. PCA
    step("9. PRINCIPAL COMPONENT ANALYSIS")
    pca_cols = get_numeric_columns(df_encoded)
    pca_cols = [c for c in pca_cols if c in df_encoded.columns][:20]
    if len(pca_cols) >= 2:
        X = df_encoded[pca_cols].dropna().values
        X_scaled = StandardScaler().fit_transform(X)
        pca = PCA(n_components=min(5, X_scaled.shape[1]))
        X_pca = pca.fit_transform(X_scaled)
        evr = pca.explained_variance_ratio_
        cumsum = np.cumsum(evr)
        for i, (ev, cum) in enumerate(zip(evr, cumsum)):
            print(f"    PC{i+1}: {ev:.2%} variance (cumulative: {cum:.2%})")
        print(f"  Total explained variance (top {len(evr)} PCs): {cumsum[-1]:.2%}")
    else:
        print("  Not enough numeric columns for PCA")

    # 10. ML Training
    step("10. MACHINE LEARNING TRAINING")

    target_col = "SalePrice" if "SalePrice" in df_encoded.columns else df_encoded.columns[-1]
    if "Id" in df_encoded.columns:
        feature_cols = [c for c in df_encoded.select_dtypes(include=[np.number]).columns
                        if c not in [target_col, "Id"]]
    else:
        feature_cols = [c for c in df_encoded.select_dtypes(include=[np.number]).columns if c != target_col]

    print(f"  Target column: {target_col}")
    problem_type = infer_problem_type(df_encoded[target_col])
    print(f"  Problem type: {problem_type.upper()}")

    X = df_encoded[feature_cols].values
    y = df_encoded[target_col].values
    nan_mask = np.isnan(y)
    X, y = X[~nan_mask], y[~nan_mask]
    X = np.nan_to_num(X, nan=0.0)

    if X.shape[0] < 10 or X.shape[1] < 1:
        print("  [ERROR] Not enough data for training")
        return

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    if problem_type == "regression":
        models = {
            "Linear Regression": LinearRegression(),
            "Decision Tree": DecisionTreeRegressor(random_state=42),
            "Random Forest": RandomForestRegressor(n_estimators=100, random_state=42, n_jobs=-1),
        }
    else:
        models = {
            "Logistic Regression": LogisticRegression(max_iter=1000, random_state=42),
            "Decision Tree": DecisionTreeClassifier(random_state=42),
            "Random Forest": RandomForestClassifier(n_estimators=100, random_state=42, n_jobs=-1),
        }

    results = {}
    for name, model in models.items():
        try:
            model.fit(X_train, y_train)
            y_pred = model.predict(X_test)
            if problem_type == "regression":
                mae = mean_absolute_error(y_test, y_pred)
                mse = mean_squared_error(y_test, y_pred)
                rmse = np.sqrt(mse)
                r2 = r2_score(y_test, y_pred)
                results[name] = {"MAE": round(mae, 4), "MSE": round(mse, 4), "RMSE": round(rmse, 4), "R2": round(r2, 4)}
            else:
                acc = accuracy_score(y_test, y_pred)
                prec = precision_score(y_test, y_pred, average="weighted", zero_division=0)
                rec = recall_score(y_test, y_pred, average="weighted", zero_division=0)
                f1 = f1_score(y_test, y_pred, average="weighted", zero_division=0)
                results[name] = {"Accuracy": round(acc, 4), "Precision": round(prec, 4), "Recall": round(rec, 4), "F1": round(f1, 4)}
            print(f"  {name}: {results[name]}")
        except Exception as e:
            print(f"  {name} FAILED: {e}")

    # 11. Benchmark
    step("11. BENCHMARK RESULTS")
    results_df = pd.DataFrame(results).T
    print()
    print(results_df.to_string())
    print()

    if problem_type == "regression":
        best = max(results, key=lambda k: results[k]["R2"])
        print(f"  BEST MODEL (by R2): {best} = {results[best]['R2']}")
    else:
        best = max(results, key=lambda k: results[k]["Accuracy"])
        print(f"  BEST MODEL (by Accuracy): {best} = {results[best]['Accuracy']}")

    # 12. Export
    step("12. EXPORTING RESULTS")
    os.makedirs(config.export_dir, exist_ok=True)
    os.makedirs(config.reports_dir, exist_ok=True)

    save_dataframe(df, os.path.join(config.export_dir, "original_data.csv"))
    save_dataframe(df_encoded, os.path.join(config.export_dir, "processed_data.csv"))
    save_dataframe(results_df, os.path.join(config.export_dir, "model_results.csv"))
    save_json({"results": {k: v for k, v in results.items()}}, os.path.join(config.reports_dir, "analysis_results.json"))
    print(f"  Exported to: {config.export_dir}")
    print(f"  Reports: {config.reports_dir}")

    print()
    print("  =================================================")
    print("     ANALYSIS COMPLETE")
    print("  =================================================")
    print()


if __name__ == "__main__":
    main()

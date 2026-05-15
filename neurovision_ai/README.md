# 🧠 NeuroVision AI

## Futuristic Real Estate Intelligence & Prediction Platform

An end-to-end Machine Learning analytics platform built with Streamlit, Python, and state-of-the-art ML libraries. Upload your dataset and leverage advanced AI to analyze, visualize, and predict.

## 🚀 Features

- **📊 Advanced EDA** - Interactive histograms, boxplots, violin plots, pairplots, correlation heatmaps
- **📈 Statistical Analysis** - Mean, median, mode, variance, skewness, kurtosis, hypothesis testing
- **🧹 Preprocessing Pipeline** - Missing value handling, scaling (Standard, MinMax, Robust), outlier treatment
- **🔤 Encoding System** - One-Hot, Label, and Ordinal encoding with automated detection
- **🧪 Feature Engineering** - Custom feature creation, polynomial features, interaction terms, feature selection
- **🧬 PCA Visualization** - 2D and 3D PCA with explained variance analysis and component loadings
- **🤖 ML Training Center** - 7 models including Linear/Logistic Regression, Decision Tree, Random Forest, XGBoost, LightGBM, SVM
- **🏆 Benchmark System** - Comprehensive model comparison with accuracy, precision, recall, F1, MAE, MSE, RMSE, R²
- **🧠 AI Insights** - Automatic data insights, trend analysis, anomaly detection, model interpretation
- **📦 Export System** - CSV, JSON, model export, and report generation

## 📁 Project Structure

```
neurovision_ai/
├── app/
│   ├── __init__.py
│   ├── main.py           # Main Streamlit application
│   ├── config.py         # Application configuration
│   └── session.py        # Session management
├── components/
│   ├── upload.py         # Dataset upload system
│   ├── eda_engine.py     # EDA visualizations
│   ├── statistics_engine.py  # Statistical analysis
│   ├── preprocessing.py  # Preprocessing pipeline
│   ├── encoding.py       # Encoding system
│   ├── feature_engineering.py # Feature engineering
│   ├── pca_engine.py     # PCA visualization
│   ├── ml_trainer.py     # ML model training
│   ├── benchmark.py      # Model benchmarking
│   ├── ai_insights.py    # AI insights engine
│   └── export.py         # Export system
├── dashboards/
│   ├── overview.py       # Data overview dashboard
│   ├── eda_dashboard.py  # EDA & statistics dashboard
│   ├── model_dashboard.py # ML training dashboard
│   └── insights_dashboard.py # Insights & export
├── models/
│   └── saved/            # Saved model files
├── visualizations/
│   ├── plots.py          # Plot generation
│   └── themes.py         # Visual themes
├── utils/
│   ├── helpers.py        # Utility functions
│   ├── decorators.py     # Performance decorators
│   ├── validators.py     # Input validation
│   └── logger.py         # Logging setup
├── data/                 # Data files
├── exports/              # Export files
├── reports/              # Generated reports
├── requirements.txt
└── README.md
```

## 🛠️ Installation

### Prerequisites

- Python 3.9+
- pip

### Setup

1. Clone the repository:
```bash
git clone https://github.com/yourusername/neurovision-ai.git
cd neurovision-ai
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
streamlit run app/main.py
```

## 💻 Usage

1. **Upload Data** - Start by uploading a CSV dataset
2. **Explore EDA** - Visualize distributions, correlations, and outliers
3. **Preprocess** - Handle missing values, scale features, treat outliers
4. **Encode** - Convert categorical variables using One-Hot, Label, or Ordinal encoding
5. **Feature Engineering** - Create new features and select important ones
6. **Train Models** - Select and train multiple ML models
7. **Benchmark** - Compare model performance with detailed metrics
8. **Get Insights** - Generate automatic insights and export reports

## 📊 Supported Models

| Model | Type | Use Case |
|-------|------|----------|
| Linear Regression | Regression | Linear relationships |
| Logistic Regression | Classification | Binary classification |
| Decision Tree | Both | Interpretable models |
| Random Forest | Both | High accuracy, robust |
| XGBoost | Both | Gradient boosting |
| LightGBM | Both | Fast training |
| SVM | Both | High-dimensional data |

## 📈 Metrics

### Regression
- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- R² Score
- Adjusted R²

### Classification
- Accuracy
- Precision (weighted)
- Recall (weighted)
- F1 Score (weighted)
- ROC-AUC (binary)

## 🎨 Theme

NeuroVision AI features a futuristic dark theme with:
- Gradient backgrounds (#0A0A1A → #1A1A2E)
- Cyan accent (#00D4FF)
- Purple accents (#7B2FBE)
- Interactive Plotly charts with hover and zoom
- Animated transitions

## 📝 Requirements

- numpy
- pandas
- scikit-learn
- xgboost
- lightgbm
- scipy
- plotly
- matplotlib
- seaborn
- streamlit

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is licensed under the MIT License.

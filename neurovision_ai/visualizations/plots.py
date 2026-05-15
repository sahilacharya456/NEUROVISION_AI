import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import numpy as np
from typing import Optional, List, Tuple, Dict, Any
from neurovision_ai.visualizations.themes import DEFAULT_THEME, CHART_COLORS, PLOTLY_TEMPLATE


def configure_matplotlib():
    plt.style.use("dark_background")
    plt.rcParams.update({
        "figure.facecolor": DEFAULT_THEME["bg"],
        "axes.facecolor": DEFAULT_THEME["bg2"],
        "axes.edgecolor": DEFAULT_THEME["grid"],
        "axes.labelcolor": DEFAULT_THEME["text"],
        "text.color": DEFAULT_THEME["text"],
        "xtick.color": DEFAULT_THEME["text_muted"],
        "ytick.color": DEFAULT_THEME["text_muted"],
        "grid.color": DEFAULT_THEME["grid"],
        "legend.facecolor": DEFAULT_THEME["bg2"],
        "legend.edgecolor": DEFAULT_THEME["grid"],
    })


def apply_plotly_template(fig: go.Figure) -> go.Figure:
    fig.update_layout(**PLOTLY_TEMPLATE["layout"])
    return fig


def create_histogram(
    df: pd.DataFrame, column: str, bins: int = 30,
    color: str = None, title: str = None, kde: bool = True
) -> go.Figure:
    fig = go.Figure()
    fig.add_trace(go.Histogram(
        x=df[column],
        nbinsx=bins,
        name=column,
        marker_color=color or CHART_COLORS[0],
        opacity=0.75,
        histnorm="probability density" if kde else None,
    ))
    if kde:
        kde_x = np.linspace(df[column].min(), df[column].max(), 200)
        kde_y = _compute_kde(df[column].dropna(), kde_x)
        fig.add_trace(go.Scatter(
            x=kde_x, y=kde_y,
            mode="lines",
            name="KDE",
            line=dict(color=CHART_COLORS[1], width=2),
        ))
    fig.update_layout(
        title=title or f"Distribution of {column}",
        xaxis_title=column,
        yaxis_title="Frequency",
        bargap=0.05,
    )
    return apply_plotly_template(fig)


def _compute_kde(data: pd.Series, x_grid: np.ndarray) -> np.ndarray:
    from scipy.stats import gaussian_kde
    try:
        kde = gaussian_kde(data)
        return kde(x_grid)
    except Exception:
        return np.zeros_like(x_grid)


def create_boxplot(
    df: pd.DataFrame, column: str, by: Optional[str] = None,
    title: str = None, color: str = None
) -> go.Figure:
    if by:
        fig = px.box(df, x=by, y=column, color=by,
                     color_discrete_sequence=CHART_COLORS,
                     title=title or f"{column} by {by}")
    else:
        fig = go.Figure()
        fig.add_trace(go.Box(
            y=df[column],
            name=column,
            marker_color=color or CHART_COLORS[0],
            boxmean="sd",
        ))
        fig.update_layout(title=title or f"Boxplot of {column}")
    return apply_plotly_template(fig)


def create_violin(
    df: pd.DataFrame, column: str, by: Optional[str] = None,
    title: str = None
) -> go.Figure:
    if by:
        fig = px.violin(df, x=by, y=column, color=by,
                        box=True, points="outliers",
                        color_discrete_sequence=CHART_COLORS,
                        title=title or f"Violin Plot of {column} by {by}")
    else:
        fig = go.Figure()
        fig.add_trace(go.Violin(
            y=df[column], name=column,
            box_visible=True, meanline_visible=True,
            fillcolor=CHART_COLORS[0], line_color=CHART_COLORS[0],
            opacity=0.6,
        ))
        fig.update_layout(title=title or f"Violin Plot of {column}")
    return apply_plotly_template(fig)


def create_pairplot(df: pd.DataFrame, columns: List[str],
                    color_col: Optional[str] = None,
                    title: str = None) -> go.Figure:
    n = len(columns)
    fig = make_subplots(
        rows=n, cols=n,
        shared_xaxes=True, shared_yaxes=True,
        subplot_titles=[f"{c1} vs {c2}" for c1 in columns for c2 in columns] if n <= 4 else None,
    )
    colors = df[color_col].astype("category").cat.codes if color_col and color_col in df.columns else None
    color_map = CHART_COLORS * (n * n // len(CHART_COLORS) + 1)

    for i, col_y in enumerate(columns):
        for j, col_x in enumerate(columns):
            if i == j:
                fig.add_trace(
                    go.Histogram(x=df[col_x], marker_color=CHART_COLORS[0], opacity=0.7),
                    row=i + 1, col=j + 1,
                )
            else:
                fig.add_trace(
                    go.Scattergl(
                        x=df[col_x], y=df[col_y],
                        mode="markers",
                        marker=dict(
                            color=color_map[0] if colors is None else colors,
                            colorscale="Viridis" if color_col else None,
                            size=4, opacity=0.6,
                            showscale=bool(color_col),
                        ),
                        showlegend=False,
                    ),
                    row=i + 1, col=j + 1,
                )
    fig.update_layout(
        title=title or "Pairplot",
        height=250 * n, width=250 * n,
        showlegend=False,
    )
    return apply_plotly_template(fig)


def create_correlation_heatmap(
    df: pd.DataFrame, columns: Optional[List[str]] = None,
    title: str = None, annot: bool = True
) -> go.Figure:
    corr_cols = columns or df.select_dtypes(include=[np.number]).columns
    corr_matrix = df[corr_cols].corr()

    fig = go.Figure(data=go.Heatmap(
        z=corr_matrix.values,
        x=corr_matrix.columns,
        y=corr_matrix.columns,
        colorscale=[
            [0.0, "#FF1744"],
            [0.25, "#FF9100"],
            [0.5, "#0A0A1A"],
            [0.75, "#00E676"],
            [1.0, "#00D4FF"],
        ],
        zmin=-1, zmax=1,
        text=corr_matrix.values if annot else None,
        texttemplate="%{text:.2f}" if annot else None,
        textfont={"size": 10, "color": "#E0E0E0"},
        hoverongaps=False,
    ))
    fig.update_layout(
        title=title or "Correlation Heatmap",
        xaxis=dict(tickangle=45),
        height=600, width=700,
    )
    return apply_plotly_template(fig)


def create_pca_2d(
    pca_result: np.ndarray, labels: Optional[np.ndarray] = None,
    title: str = None, colors: Optional[List[str]] = None
) -> go.Figure:
    fig = go.Figure()
    if labels is not None:
        unique_labels = np.unique(labels)
        color_seq = colors or CHART_COLORS
        for i, label in enumerate(unique_labels):
            mask = labels == label
            fig.add_trace(go.Scatter(
                x=pca_result[mask, 0], y=pca_result[mask, 1],
                mode="markers",
                name=str(label),
                marker=dict(
                    size=8,
                    color=color_seq[i % len(color_seq)],
                    line=dict(width=1, color="white"),
                ),
                hovertemplate=f"Class: {label}<br>PC1: %{{x:.2f}}<br>PC2: %{{y:.2f}}<extra></extra>"
            ))
    else:
        fig.add_trace(go.Scatter(
            x=pca_result[:, 0], y=pca_result[:, 1],
            mode="markers",
            marker=dict(
                size=8,
                color=CHART_COLORS[0],
                colorscale="Viridis",
                line=dict(width=1, color="white"),
                showscale=False,
            ),
            hovertemplate="PC1: %{x:.2f}<br>PC2: %{y:.2f}<extra></extra>"
        ))
    fig.update_layout(
        title=title or "PCA 2D Projection",
        xaxis_title="Principal Component 1",
        yaxis_title="Principal Component 2",
        height=600,
    )
    return apply_plotly_template(fig)


def create_pca_3d(
    pca_result: np.ndarray, labels: Optional[np.ndarray] = None,
    title: str = None, colors: Optional[List[str]] = None
) -> go.Figure:
    fig = go.Figure()
    color_seq = colors or CHART_COLORS
    if labels is not None:
        unique_labels = np.unique(labels)
        for i, label in enumerate(unique_labels):
            mask = labels == label
            fig.add_trace(go.Scatter3d(
                x=pca_result[mask, 0], y=pca_result[mask, 1],
                z=pca_result[mask, 2] if pca_result.shape[1] > 2 else np.zeros(mask.sum()),
                mode="markers",
                name=str(label),
                marker=dict(
                    size=5,
                    color=color_seq[i % len(color_seq)],
                    line=dict(width=0.5, color="white"),
                ),
                hovertemplate=f"Class: {label}<br>PC1: %{{x:.2f}}<br>PC2: %{{y:.2f}}<br>PC3: %{{z:.2f}}<extra></extra>"
            ))
    else:
        fig.add_trace(go.Scatter3d(
            x=pca_result[:, 0], y=pca_result[:, 1],
            z=pca_result[:, 2] if pca_result.shape[1] > 2 else np.zeros(pca_result.shape[0]),
            mode="markers",
            marker=dict(
                size=5,
                color=pca_result[:, 0],
                colorscale="Viridis",
                showscale=True,
                colorbar=dict(title="PC1"),
            ),
            hovertemplate="PC1: %{x:.2f}<br>PC2: %{y:.2f}<br>PC3: %{z:.2f}<extra></extra>"
        ))
    fig.update_layout(
        title=title or "PCA 3D Projection",
        scene=dict(
            xaxis_title="PC1", yaxis_title="PC2", zaxis_title="PC3",
            bgcolor=DEFAULT_THEME["bg"],
        ),
        height=700,
    )
    return apply_plotly_template(fig)


def create_scatter(
    df: pd.DataFrame, x: str, y: str, color: Optional[str] = None,
    size: Optional[str] = None, title: str = None,
    trendline: bool = False
) -> go.Figure:
    fig = px.scatter(
        df, x=x, y=y, color=color, size=size,
        color_discrete_sequence=CHART_COLORS,
        title=title or f"{y} vs {x}",
        trendline="ols" if trendline else None,
        trendline_color_override=CHART_COLORS[2],
    )
    return apply_plotly_template(fig)


def create_line(
    df: pd.DataFrame, x: str, y: str, color: Optional[str] = None,
    title: str = None
) -> go.Figure:
    fig = px.line(
        df, x=x, y=y, color=color,
        color_discrete_sequence=CHART_COLORS,
        title=title or f"{y} over {x}",
        markers=True,
    )
    return apply_plotly_template(fig)


def create_bar(
    df: pd.DataFrame, x: str, y: str, color: Optional[str] = None,
    title: str = None, barmode: str = "group"
) -> go.Figure:
    fig = px.bar(
        df, x=x, y=y, color=color, barmode=barmode,
        color_discrete_sequence=CHART_COLORS,
        title=title or f"{y} by {x}",
    )
    return apply_plotly_template(fig)


def create_pie(
    df: pd.DataFrame, values: str, names: str,
    title: str = None
) -> go.Figure:
    fig = px.pie(
        df, values=values, names=names,
        color_discrete_sequence=CHART_COLORS,
        title=title or f"Distribution of {names}",
        hole=0.4,
    )
    return apply_plotly_template(fig)


def create_confusion_matrix(
    cm: np.ndarray, labels: Optional[List[str]] = None,
    title: str = None
) -> go.Figure:
    if labels is None:
        labels = [str(i) for i in range(cm.shape[0])]
    fig = go.Figure(data=go.Heatmap(
        z=cm,
        x=labels, y=labels,
        colorscale=[
            [0.0, DEFAULT_THEME["bg"]],
            [0.5, CHART_COLORS[1]],
            [1.0, CHART_COLORS[0]],
        ],
        text=cm,
        texttemplate="%{text}",
        textfont={"color": DEFAULT_THEME["text"], "size": 14},
        hoverongaps=False,
    ))
    fig.update_layout(
        title=title or "Confusion Matrix",
        xaxis_title="Predicted",
        yaxis_title="Actual",
        xaxis=dict(side="bottom"),
        height=500, width=550,
    )
    return apply_plotly_template(fig)


def create_feature_importance(
    feature_names: List[str], importances: np.ndarray,
    title: str = None
) -> go.Figure:
    sorted_idx = np.argsort(importances)[::-1]
    fig = go.Figure(go.Bar(
        x=importances[sorted_idx],
        y=[feature_names[i] for i in sorted_idx],
        orientation="h",
        marker=dict(
            color=importances[sorted_idx],
            colorscale="Viridis",
            showscale=True,
            colorbar=dict(title="Importance", x=1.02),
        ),
    ))
    fig.update_layout(
        title=title or "Feature Importance",
        xaxis_title="Importance",
        yaxis_title="Features",
        height=max(400, len(feature_names) * 25),
        yaxis=dict(autorange="reversed"),
    )
    return apply_plotly_template(fig)


def create_model_comparison(
    results_df: pd.DataFrame, metric: str = "R²",
    title: str = None
) -> go.Figure:
    sorted_df = results_df.sort_values(metric, ascending=True)
    colors = [CHART_COLORS[0] if v == sorted_df[metric].max()
              else CHART_COLORS[5] if v == sorted_df[metric].min()
              else CHART_COLORS[1]
              for v in sorted_df[metric]]
    fig = go.Figure(go.Bar(
        x=sorted_df[metric],
        y=sorted_df["Model"],
        orientation="h",
        marker_color=colors,
        text=sorted_df[metric].round(4),
        textposition="outside",
        textfont=dict(size=12),
    ))
    fig.update_layout(
        title=title or f"Model Comparison - {metric}",
        xaxis_title=metric,
        yaxis_title="Model",
        height=max(350, len(sorted_df) * 50),
        yaxis=dict(autorange="reversed"),
    )
    return apply_plotly_template(fig)


def create_residual_plot(
    y_true: np.ndarray, y_pred: np.ndarray,
    title: str = None
) -> go.Figure:
    residuals = y_true - y_pred
    fig = make_subplots(rows=1, cols=2,
                        subplot_titles=("Residuals vs Predicted", "Residual Distribution"))
    fig.add_trace(
        go.Scatter(x=y_pred, y=residuals, mode="markers",
                   marker=dict(color=CHART_COLORS[0], size=6, opacity=0.6),
                   name="Residuals"),
        row=1, col=1,
    )
    fig.add_hline(y=0, line_dash="dash", line_color=CHART_COLORS[2])
    fig.add_trace(
        go.Histogram(x=residuals, nbinsx=30,
                     marker_color=CHART_COLORS[1], opacity=0.7,
                     name="Distribution"),
        row=1, col=2,
    )
    fig.update_layout(title=title or "Residual Analysis", height=450)
    return apply_plotly_template(fig)


def create_elbow_curve(
    k_range: List[int], inertias: List[float],
    title: str = None
) -> go.Figure:
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=k_range, y=inertias,
        mode="lines+markers",
        marker=dict(color=CHART_COLORS[0], size=10),
        line=dict(color=CHART_COLORS[0], width=2),
    ))
    fig.update_layout(
        title=title or "Elbow Curve",
        xaxis_title="Number of Clusters (k)",
        yaxis_title="Inertia",
    )
    return apply_plotly_template(fig)


def create_explained_variance(
    explained_variance_ratio: np.ndarray, cumulative: bool = True,
    title: str = None, n_components: int = None
) -> go.Figure:
    n = n_components or len(explained_variance_ratio)
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=list(range(1, n + 1)),
        y=explained_variance_ratio[:n],
        name="Individual",
        marker_color=CHART_COLORS[0],
    ))
    if cumulative:
        cumsum = np.cumsum(explained_variance_ratio[:n])
        fig.add_trace(go.Scatter(
            x=list(range(1, n + 1)),
            y=cumsum,
            name="Cumulative",
            marker_color=CHART_COLORS[2],
            line=dict(width=3),
            yaxis="y2",
        ))
        fig.update_layout(
            yaxis2=dict(
                overlaying="y", side="right",
                range=[0, 1],
                title="Cumulative Variance",
                tickformat=".0%",
            )
        )
    fig.update_layout(
        title=title or "Explained Variance Ratio",
        xaxis_title="Principal Component",
        yaxis_title="Explained Variance Ratio",
        height=500,
        hovermode="x unified",
    )
    return apply_plotly_template(fig)


def create_missing_value_heatmap(df: pd.DataFrame, title: str = None) -> go.Figure:
    is_null = df.isnull().astype(int).T
    fig = go.Figure(data=go.Heatmap(
        z=is_null.values,
        x=list(range(len(df))),
        y=is_null.index,
        colorscale=[[0, DEFAULT_THEME["bg2"]], [1, CHART_COLORS[5]]],
        showscale=False,
    ))
    fig.update_layout(
        title=title or "Missing Values Heatmap",
        xaxis_title="Row Index",
        yaxis_title="Columns",
        height=max(300, len(df.columns) * 20),
    )
    return apply_plotly_template(fig)

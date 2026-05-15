"""NeuroVision AI - Dashboard Package.

Provides high-level dashboard views that compose individual
component modules.
"""

from neurovision_ai.dashboards.overview import OverviewDashboard
from neurovision_ai.dashboards.eda_dashboard import EDADashboard
from neurovision_ai.dashboards.model_dashboard import ModelDashboard
from neurovision_ai.dashboards.insights_dashboard import InsightsDashboard

__all__ = [
    "OverviewDashboard",
    "EDADashboard",
    "ModelDashboard",
    "InsightsDashboard",
]

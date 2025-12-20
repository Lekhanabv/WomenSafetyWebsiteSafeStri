from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import (
    RegisterView, MeView,
    AlertCreateView, AlertListView,
    ReportCreateView, ReportListView,
    RiskZoneListView, SafePathView
)

urlpatterns = [
    # Authentication
    path('auth/register/', RegisterView.as_view(), name='register'),
    path('auth/login/', TokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('auth/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/me/', MeView.as_view(), name='me'),

    # Alerts (SOS)
    path('alerts/', AlertListView.as_view(), name='alert-list'),
    path('alerts/create/', AlertCreateView.as_view(), name='alert-create'),

    # Reports
    path('reports/', ReportListView.as_view(), name='report-list'),
    path('reports/create/', ReportCreateView.as_view(), name='report-create'),

    # Risk Zones (Heatmap Data)
    path('risk-zones/', RiskZoneListView.as_view(), name='risk-zone-list'),

    # Safe Path
    path('safe-path/', SafePathView.as_view(), name='safe-path'),
]
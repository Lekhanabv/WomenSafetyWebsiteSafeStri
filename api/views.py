from rest_framework import generics, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from django.contrib.auth.models import User
from .models import Alert, Report, RiskZone
from .serializers import RegisterSerializer, UserSerializer, AlertSerializer, ReportSerializer, RiskZoneSerializer

# --- AUTH VIEWS ---
class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    permission_classes = [permissions.AllowAny]
    serializer_class = RegisterSerializer

class MeView(generics.RetrieveAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user

# --- ALERT VIEWS ---
class AlertCreateView(generics.CreateAPIView):
    queryset = Alert.objects.all()
    serializer_class = AlertSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class AlertListView(generics.ListAPIView):
    queryset = Alert.objects.all().order_by('-timestamp')
    serializer_class = AlertSerializer
    permission_classes = [permissions.IsAuthenticated]

# --- REPORT VIEWS ---
class ReportCreateView(generics.CreateAPIView):
    queryset = Report.objects.all()
    serializer_class = ReportSerializer
    permission_classes = [permissions.AllowAny]

    def perform_create(self, serializer):
        if self.request.user.is_authenticated:
            serializer.save(user=self.request.user)
        else:
            serializer.save()

class ReportListView(generics.ListAPIView):
    queryset = Report.objects.all().order_by('-timestamp')
    serializer_class = ReportSerializer
    permission_classes = [permissions.AllowAny]

class RiskZoneListView(generics.ListAPIView):
    queryset = RiskZone.objects.all()
    serializer_class = RiskZoneSerializer
    permission_classes = [permissions.AllowAny]

class SafePathView(APIView):
    permission_classes = [permissions.AllowAny]

    def get(self, request):
        start = request.query_params.get('start')
        end = request.query_params.get('end')
        
        # Placeholder for Dijkstra's algorithm logic
        # In a real implementation, you would calculate the path based on RiskZones
        safe_path = [start, end] if start and end else []
        risk_score = 0
        
        return Response({
            "path": safe_path,
            "total_risk_score": risk_score,
            "message": "Safe path calculation logic to be implemented"
        })

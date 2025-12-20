from rest_framework import serializers
from django.contrib.auth.models import User
from .models import UserProfile, Alert, Report, RiskZone

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name']

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'first_name', 'last_name']

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email'),
            password=validated_data['password'],
            first_name=validated_data.get('first_name', ''),
            last_name=validated_data.get('last_name', '')
        )
        UserProfile.objects.create(user=user)
        return user

class AlertSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = Alert
        fields = ['id', 'user', 'lat', 'lon', 'timestamp', 'status', 'risk_score']

class ReportSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = Report
        fields = ['id', 'user', 'location_name', 'lat', 'lon', 'description', 'timestamp', 'risk_score']

class RiskZoneSerializer(serializers.ModelSerializer):
    class Meta:
        model = RiskZone
        fields = ['id', 'name', 'center_lat', 'center_lon', 'radius_meters', 'risk_level']
from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    emergency_contact = models.CharField(max_length=20, blank=True)
    phone = models.CharField(max_length=20, blank=True)


    def __str__(self):
        return self.user.username


class Alert(models.Model):
    STATUS_CHOICES = (('active','Active'), ('resolved','Resolved'))
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='alerts')
    lat = models.FloatField()
    lon = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    risk_score = models.IntegerField(default=0)


    def __str__(self):
        return f"Alert {self.id} by {self.user.username}"


class Report(models.Model):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='reports')
    location_name = models.CharField(max_length=255)
    lat = models.FloatField(null=True, blank=True)
    lon = models.FloatField(null=True, blank=True)
    description = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)
    risk_score = models.IntegerField(default=0)


    def __str__(self):
        return f"Report {self.id} @ {self.location_name}"


class RiskZone(models.Model):
    name = models.CharField(max_length=200)
    center_lat = models.FloatField()
    center_lon = models.FloatField()
    radius_meters = models.IntegerField(default=100)
    risk_level = models.IntegerField(default=0) # 0..10


    def __str__(self):
        return f"{self.name} (risk {self.risk_level})"
# Create your models here.

from django.contrib import admin
from .models import UserProfile, Alert, Report, RiskZone

# Register your models here.
admin.site.register(UserProfile)
admin.site.register(Alert)
admin.site.register(Report)
admin.site.register(RiskZone)

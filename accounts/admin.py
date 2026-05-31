from django.contrib import admin
from accounts.models import User, StudentProfile, WardenProfile, OTP

admin.site.register(User)
admin.site.register(StudentProfile)
admin.site.register(WardenProfile)
admin.site.register(OTP)
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
from datetime import timedelta
from accounts.managers import UserManager


class User(AbstractUser):
    STUDENT = "STUDENT"
    WARDEN = "WARDEN"
    ADMIN = "ADMIN"
    ROLE_CHOICES = (
        (STUDENT, "Student"),
        (WARDEN, "Warden"),
        (ADMIN, "Admin"),
    )
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=20,choices=ROLE_CHOICES,default=STUDENT)
    phone_number = models.CharField(max_length=15,blank=True,null=True)
    profile_picture = models.ImageField(upload_to="profiles/",blank=True,null=True)
    email_verified = models.BooleanField(default=False)
    phone_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]
    objects = UserManager()
    def __str__(self):
        return self.email
    
class StudentProfile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE,related_name="account_student_profile")
    student_id = models.CharField(max_length=30,unique=True)
    course = models.CharField(max_length=100,blank=True)
    year = models.PositiveIntegerField(null=True,blank=True)
    guardian_name = models.CharField(max_length=100,blank=True)
    guardian_phone = models.CharField(max_length=15,blank=True)
    address = models.TextField(blank=True)
    def __str__(self):
        return self.student_id
    
class WardenProfile(models.Model):
    user = models.OneToOneField(User,on_delete=models.CASCADE,related_name="warden_profile")
    designation = models.CharField(max_length=100)
    assigned_block = models.CharField(max_length=50,blank=True)
    def __str__(self):
        return self.user.email
    
class OTP(models.Model):
    EMAIL = "EMAIL"
    PHONE = "PHONE"
    OTP_TYPES = (
        (EMAIL, "Email"),
        (PHONE, "Phone"),
    )
    user = models.ForeignKey(User,on_delete=models.CASCADE)
    otp = models.CharField(max_length=6)
    otp_type = models.CharField(max_length=10,choices=OTP_TYPES)
    attempts = models.PositiveIntegerField(default=0)
    is_verified = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    def save(self, *args, **kwargs):
        if not self.pk:
            self.expires_at = (timezone.now() + timedelta(minutes=10))
        super().save(*args, **kwargs)
    def is_expired(self):
        return timezone.now() > self.expires_at
    def __str__(self):
        return f"{self.user.email} - {self.otp_type}"

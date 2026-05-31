from django.urls import path
from django.contrib.auth import views as auth_views
from accounts.views import register_view,login_view,logout_view,profile_view,edit_profile_view,verify_email_view,resend_email_otp_view

urlpatterns = [
    # Authentication

    path("register/",register_view,name="register"),
    path("login/",login_view,name="login"),
    path("logout/",logout_view,name="logout"),
    
    # Profile
    path("profile/",profile_view,name="profile"),
    path("profile/edit/",edit_profile_view,name="edit_profile"),

    # Email Verification
    path("verify-email/",verify_email_view,name="verify_email"),
    path("resend-otp/",resend_email_otp_view,name="resend_otp"),

    # Password Reset
    path("password-reset/", auth_views.PasswordResetView.as_view(template_name="accounts/forgot_password.html"),name="password_reset"),
    path("password-reset/done/",auth_views.PasswordResetDoneView.as_view(template_name="accounts/password_reset_done.html"),name="password_reset_done"),
    path("reset/<uidb64>/<token>/",auth_views.PasswordResetConfirmView.as_view(template_name="accounts/reset_password.html"),name="password_reset_confirm"),
    path("reset-complete/",auth_views.PasswordResetCompleteView.as_view(template_name="accounts/password_reset_complete.html"),name="password_reset_complete"),
]
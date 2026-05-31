from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_http_methods
from accounts.models import User, OTP
from accounts.forms import RegisterForm,LoginForm,ProfileForm
from accounts.utils import generate_otp,send_email_otp


# =====================================================
# REGISTER
# =====================================================
@require_http_methods(["GET", "POST"])
def register_view(request):
    if request.user.is_authenticated:
        return redirect("home")
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            password = form.cleaned_data["password"]
            user.set_password(password)
            user.is_active = True
            user.save()
            otp_code = generate_otp()
            OTP.objects.create(user=user,otp=otp_code,otp_type=OTP.EMAIL)
            send_email_otp(user=user,otp=otp_code)
            messages.success(request,"Account created successfully. Please verify your email.")
            login(request, user)
            return redirect("verify_email")
    else:
        form = RegisterForm()
    context = {"form": form}
    return render(request,"accounts/register.html",context)


# =====================================================
# LOGIN
# =====================================================
@require_http_methods(["GET", "POST"])
def login_view(request):
    if request.user.is_authenticated:
        return redirect("home")
    form = LoginForm()
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")
        user = authenticate(request,username=email,password=password)
        if user:
            login(request, user)
            messages.success(request,"Login successful.")
            if user.role == User.ADMIN:
                return redirect("admin:index")
            return redirect("home")
        messages.error(request,"Invalid email or password.")
    return render(request,"accounts/login.html",{"form": form})


# =====================================================
# LOGOUT
# =====================================================
@login_required
def logout_view(request):
    logout(request)
    messages.success(request,"Logged out successfully.")
    return redirect("home")


# =====================================================
# EMAIL OTP VERIFICATION
# =====================================================
@login_required
@require_http_methods(["GET", "POST"])
def verify_email_view(request):
    if request.user.email_verified:
        return redirect("profile")
    if request.method == "POST":
        otp_code = request.POST.get("otp")
        otp = OTP.objects.filter(user=request.user,otp=otp_code,otp_type=OTP.EMAIL,is_verified=False).last()
        if not otp:
            messages.error(request,"Invalid OTP.")
            return redirect("verify_email")
        if otp.is_expired():
            messages.error(request,"OTP expired.")
            return redirect("verify_email")
        otp.is_verified = True
        otp.save()
        request.user.email_verified = True
        request.user.save()
        messages.success(request,"Email verified successfully.")
        return redirect("profile")
    return render(request,"accounts/verify_email.html")


# =====================================================
# RESEND EMAIL OTP
# =====================================================
@login_required
def resend_email_otp_view(request):
    if request.user.email_verified:
        messages.info(request,"Email already verified.")
        return redirect("profile")
    otp_code = generate_otp()
    OTP.objects.create(user=request.user,otp=otp_code,otp_type=OTP.EMAIL)
    send_email_otp(request.user,otp_code)
    messages.success(request,"New OTP sent successfully.")
    return redirect("verify_email")


# =====================================================
# PROFILE
# =====================================================
@login_required
def profile_view(request):
    context = {"user": request.user}
    return render(request,"accounts/profile.html",context)


# =====================================================
# EDIT PROFILE
# =====================================================
@login_required
@require_http_methods(["GET", "POST"])
def edit_profile_view(request):
    if request.method == "POST":
        form = ProfileForm(request.POST,request.FILES,instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request,"Profile updated successfully.")
            return redirect("profile")
    else:
        form = ProfileForm(instance=request.user)
    context = {"form": form}
    return render(request,"accounts/edit_profile.html",context)


# =====================================================
# DASHBOARD REDIRECT
# =====================================================
@login_required
def dashboard_redirect_view(request):
    if request.user.role == User.ADMIN:
        return redirect("admin:index")
    elif request.user.role == User.WARDEN:
        return redirect("warden_dashboard")
    elif request.user.role == User.STUDENT:
        return redirect("student_dashboard")
    return redirect("home")
from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib import messages

from django.db.models import Count

from django.utils import timezone

from .models import (
    ComplaintCategory,
    Complaint,
    ComplaintFeedback
)

from .forms import (
    ComplaintCategoryForm,
    ComplaintForm,
    ComplaintUpdateForm,
    ComplaintFeedbackForm
)

from .decorators import (
    complaint_management_required,
    complaint_create_required,
    complaint_feedback_required
)

from students.models import Student


# =====================================================
# DASHBOARD
# =====================================================

@complaint_management_required
def dashboard(request):

    total_complaints = Complaint.objects.count()

    open_complaints = Complaint.objects.filter(
        status=Complaint.OPEN
    ).count()

    in_progress = Complaint.objects.filter(
        status=Complaint.IN_PROGRESS
    ).count()

    resolved_complaints = Complaint.objects.filter(
        status=Complaint.RESOLVED
    ).count()

    recent_complaints = Complaint.objects.select_related(
        "student",
        "category"
    )[:10]

    context = {

        "total_complaints":
        total_complaints,

        "open_complaints":
        open_complaints,

        "in_progress":
        in_progress,

        "resolved_complaints":
        resolved_complaints,

        "recent_complaints":
        recent_complaints,

    }

    return render(
        request,
        "complaints/dashboard.html",
        context
    )


# =====================================================
# CATEGORY CRUD
# =====================================================

@complaint_management_required
def category_list(request):

    categories = ComplaintCategory.objects.all()

    search = request.GET.get(
        "search"
    )

    if search:

        categories = categories.filter(
            name__icontains=search
        )

    return render(
        request,
        "complaints/category_list.html",
        {
            "categories": categories
        }
    )


@complaint_management_required
def category_create(request):

    if request.method == "POST":

        form = ComplaintCategoryForm(
            request.POST
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Category created successfully."
            )

            return redirect(
                "category_list"
            )

    else:

        form = ComplaintCategoryForm()

    return render(
        request,
        "complaints/category_form.html",
        {
            "form": form
        }
    )


@complaint_management_required
def category_update(request, pk):

    category = get_object_or_404(
        ComplaintCategory,
        pk=pk
    )

    if request.method == "POST":

        form = ComplaintCategoryForm(
            request.POST,
            instance=category
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Category updated successfully."
            )

            return redirect(
                "category_list"
            )

    else:

        form = ComplaintCategoryForm(
            instance=category
        )

    return render(
        request,
        "complaints/category_form.html",
        {
            "form": form,
            "object": category
        }
    )


@complaint_management_required
def category_delete(request, pk):

    category = get_object_or_404(
        ComplaintCategory,
        pk=pk
    )

    if request.method == "POST":

        category.is_active = False

        category.save()

        messages.success(
            request,
            "Category deactivated."
        )

        return redirect(
            "category_list"
        )

    return render(
        request,
        "complaints/category_delete.html",
        {
            "object": category
        }
    )


# =====================================================
# COMPLAINTS
# =====================================================

@complaint_create_required
def complaint_list(request):

    complaints = Complaint.objects.select_related(
        "student",
        "student__user",
        "category",
        "assigned_to"
    )

    search = request.GET.get(
        "search"
    )

    status = request.GET.get(
        "status"
    )

    priority = request.GET.get(
        "priority"
    )

    if search:

        complaints = complaints.filter(
            title__icontains=search
        )

    if status:

        complaints = complaints.filter(
            status=status
        )

    if priority:

        complaints = complaints.filter(
            priority=priority
        )

    if request.user.role == "STUDENT":

        try:

            student = Student.objects.get(
                user=request.user
            )

            complaints = complaints.filter(
                student=student
            )

        except Student.DoesNotExist:

            complaints = Complaint.objects.none()

    return render(
        request,
        "complaints/complaint_list.html",
        {
            "complaints": complaints
        }
    )


@complaint_create_required
def complaint_create(request):

    if request.method == "POST":

        form = ComplaintForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            complaint = form.save(
                commit=False
            )

            student = Student.objects.get(
                user=request.user
            )

            complaint.student = student

            complaint.complaint_id = (
                f"CMP-{Complaint.objects.count()+1:05d}"
            )

            complaint.save()

            messages.success(
                request,
                "Complaint submitted successfully."
            )

            return redirect(
                "complaint_detail",
                complaint.pk
            )

    else:

        form = ComplaintForm()

    return render(
        request,
        "complaints/complaint_form.html",
        {
            "form": form
        }
    )


@complaint_create_required
def complaint_detail(request, pk):

    complaint = get_object_or_404(
        Complaint.objects.select_related(
            "student",
            "student__user",
            "category",
            "assigned_to"
        ),
        pk=pk
    )

    return render(
        request,
        "complaints/complaint_detail.html",
        {
            "complaint": complaint
        }
    )


@complaint_management_required
def complaint_update(request, pk):

    complaint = get_object_or_404(
        Complaint,
        pk=pk
    )

    if request.method == "POST":

        form = ComplaintUpdateForm(
            request.POST,
            instance=complaint
        )

        if form.is_valid():

            complaint = form.save(
                commit=False
            )

            if complaint.status == Complaint.RESOLVED:

                complaint.resolved_at = (
                    timezone.now()
                )

            complaint.save()

            messages.success(
                request,
                "Complaint updated successfully."
            )

            return redirect(
                "complaint_detail",
                complaint.pk
            )

    else:

        form = ComplaintUpdateForm(
            instance=complaint
        )

    return render(
        request,
        "complaints/complaint_update.html",
        {
            "form": form,
            "complaint": complaint
        }
    )


# =====================================================
# FEEDBACK
# =====================================================

@complaint_feedback_required
def feedback_create(request, pk):

    complaint = get_object_or_404(
        Complaint,
        pk=pk
    )

    if complaint.status not in [

        Complaint.RESOLVED,
        Complaint.CLOSED

    ]:

        messages.warning(
            request,
            "Feedback can only be submitted after resolution."
        )

        return redirect(
            "complaint_detail",
            complaint.pk
        )

    if hasattr(
        complaint,
        "feedback"
    ):

        messages.warning(
            request,
            "Feedback already submitted."
        )

        return redirect(
            "complaint_detail",
            complaint.pk
        )

    if request.method == "POST":

        form = ComplaintFeedbackForm(
            request.POST
        )

        if form.is_valid():

            feedback = form.save(
                commit=False
            )

            feedback.complaint = complaint

            feedback.save()

            messages.success(
                request,
                "Feedback submitted successfully."
            )

            return redirect(
                "complaint_detail",
                complaint.pk
            )

    else:

        form = ComplaintFeedbackForm()

    return render(
        request,
        "complaints/feedback_form.html",
        {
            "form": form,
            "complaint": complaint
        }
    )
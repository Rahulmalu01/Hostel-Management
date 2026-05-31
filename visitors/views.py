from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib import messages

from django.utils import timezone

from .models import (
    Visitor,
    VisitRequest,
    GatePass
)

from .forms import (
    VisitorForm,
    VisitRequestForm,
    GatePassForm
)

from .decorators import (
    visitor_management_required,
    visit_request_required,
    gatepass_management_required
)

from students.models import Student


# =====================================================
# DASHBOARD
# =====================================================

@visitor_management_required
def dashboard(request):

    today = timezone.now().date()

    total_visitors = Visitor.objects.count()

    pending_requests = VisitRequest.objects.filter(
        status=VisitRequest.PENDING
    ).count()

    approved_requests = VisitRequest.objects.filter(
        status=VisitRequest.APPROVED
    ).count()

    active_visits = GatePass.objects.filter(
        check_in_time__isnull=False,
        check_out_time__isnull=True
    ).count()

    context = {

        "total_visitors":
        total_visitors,

        "pending_requests":
        pending_requests,

        "approved_requests":
        approved_requests,

        "active_visits":
        active_visits,

    }

    return render(
        request,
        "visitors/dashboard.html",
        context
    )


# =====================================================
# VISITOR CRUD
# =====================================================

@visitor_management_required
def visitor_list(request):

    visitors = Visitor.objects.all()

    search = request.GET.get(
        "search"
    )

    if search:

        visitors = visitors.filter(
            full_name__icontains=search
        )

    return render(
        request,
        "visitors/visitor_list.html",
        {
            "visitors": visitors
        }
    )


@visitor_management_required
def visitor_create(request):

    if request.method == "POST":

        form = VisitorForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Visitor created successfully."
            )

            return redirect(
                "visitor_list"
            )

    else:

        form = VisitorForm()

    return render(
        request,
        "visitors/visitor_form.html",
        {
            "form": form
        }
    )


@visitor_management_required
def visitor_detail(request, pk):

    visitor = get_object_or_404(
        Visitor,
        pk=pk
    )

    return render(
        request,
        "visitors/visitor_detail.html",
        {
            "visitor": visitor
        }
    )


@visitor_management_required
def visitor_update(request, pk):

    visitor = get_object_or_404(
        Visitor,
        pk=pk
    )

    if request.method == "POST":

        form = VisitorForm(
            request.POST,
            request.FILES,
            instance=visitor
        )

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Visitor updated."
            )

            return redirect(
                "visitor_detail",
                visitor.pk
            )

    else:

        form = VisitorForm(
            instance=visitor
        )

    return render(
        request,
        "visitors/visitor_form.html",
        {
            "form": form,
            "object": visitor
        }
    )


@visitor_management_required
def visitor_delete(request, pk):

    visitor = get_object_or_404(
        Visitor,
        pk=pk
    )

    if request.method == "POST":

        visitor.is_active = False

        visitor.save()

        messages.success(
            request,
            "Visitor deactivated."
        )

        return redirect(
            "visitor_list"
        )

    return render(
        request,
        "visitors/visitor_delete.html",
        {
            "object": visitor
        }
    )


# =====================================================
# VISIT REQUESTS
# =====================================================

@visit_request_required
def visit_request_list(request):

    requests = VisitRequest.objects.select_related(
        "student",
        "visitor",
        "approved_by"
    )

    if request.user.role == "STUDENT":

        student = Student.objects.get(
            user=request.user
        )

        requests = requests.filter(
            student=student
        )

    return render(
        request,
        "visitors/visit_request_list.html",
        {
            "requests": requests
        }
    )


@visit_request_required
def visit_request_create(request):

    if request.method == "POST":

        form = VisitRequestForm(
            request.POST
        )

        if form.is_valid():

            visit_request = form.save(
                commit=False
            )

            student = Student.objects.get(
                user=request.user
            )

            visit_request.student = (
                student
            )

            visit_request.request_id = (
                f"VR-{VisitRequest.objects.count()+1:05d}"
            )

            visit_request.save()

            messages.success(
                request,
                "Visit request submitted."
            )

            return redirect(
                "visit_request_detail",
                visit_request.pk
            )

    else:

        form = VisitRequestForm()

    return render(
        request,
        "visitors/visit_request_form.html",
        {
            "form": form
        }
    )


@visit_request_required
def visit_request_detail(request, pk):

    visit_request = get_object_or_404(
        VisitRequest,
        pk=pk
    )

    return render(
        request,
        "visitors/visit_request_detail.html",
        {
            "visit_request": visit_request
        }
    )


@visitor_management_required
def visit_request_approve(
    request,
    pk
):

    visit_request = get_object_or_404(
        VisitRequest,
        pk=pk
    )

    visit_request.status = (
        VisitRequest.APPROVED
    )

    visit_request.approved_by = (
        request.user
    )

    visit_request.approved_at = (
        timezone.now()
    )

    visit_request.save()

    gatepass = GatePass.objects.create(

        gatepass_number=
        f"GP-{GatePass.objects.count()+1:05d}",

        visit_request=visit_request

    )

    messages.success(
        request,
        "Visit approved."
    )

    return redirect(
        "gatepass_detail",
        gatepass.pk
    )


@visitor_management_required
def visit_request_reject(
    request,
    pk
):

    visit_request = get_object_or_404(
        VisitRequest,
        pk=pk
    )

    visit_request.status = (
        VisitRequest.REJECTED
    )

    visit_request.approved_by = (
        request.user
    )

    visit_request.approved_at = (
        timezone.now()
    )

    visit_request.save()

    messages.success(
        request,
        "Visit rejected."
    )

    return redirect(
        "visit_request_detail",
        pk
    )


# =====================================================
# GATE PASS
# =====================================================

@gatepass_management_required
def gatepass_list(request):

    gatepasses = GatePass.objects.select_related(
        "visit_request",
        "visit_request__visitor",
        "visit_request__student"
    )
    from django.utils import timezone

    active_visitors = GatePass.objects.filter(
        check_in_time__isnull=False,
        check_out_time__isnull=True
    ).count()

    checked_out = GatePass.objects.filter(
        check_out_time__isnull=False
    ).count()

    today_visits = GatePass.objects.filter(
        created_at__date=timezone.now().date()
    ).count()

    context = {
        "gatepasses": gatepasses,
        "active_visitors": active_visitors,
        "checked_out": checked_out,
        "today_visits": today_visits,
    }
    return render(
        request,
        "visitors/gatepass_list.html",
        {
            "gatepasses": gatepasses
        }
    )


@gatepass_management_required
def gatepass_detail(request, pk):

    gatepass = get_object_or_404(
        GatePass,
        pk=pk
    )

    return render(
        request,
        "visitors/gatepass_detail.html",
        {
            "gatepass": gatepass
        }
    )


@gatepass_management_required
def gatepass_checkin(
    request,
    pk
):

    gatepass = get_object_or_404(
        GatePass,
        pk=pk
    )

    gatepass.check_in_time = (
        timezone.now()
    )

    gatepass.save()

    messages.success(
        request,
        "Visitor checked in."
    )

    return redirect(
        "gatepass_detail",
        pk
    )


@gatepass_management_required
def gatepass_checkout(
    request,
    pk
):

    gatepass = get_object_or_404(
        GatePass,
        pk=pk
    )

    gatepass.check_out_time = (
        timezone.now()
    )

    gatepass.save()

    gatepass.visit_request.status = (
        VisitRequest.COMPLETED
    )

    gatepass.visit_request.save()

    messages.success(
        request,
        "Visitor checked out."
    )

    return redirect(
        "gatepass_detail",
        pk
    )
from django.shortcuts import render,redirect,get_object_or_404
from django.contrib import messages
from django.utils import timezone
from students.models import Student,StudentAllocation
from students.forms import StudentForm,StudentAllocationForm
from students.decorators import student_management_required
from rooms.models import Bed


# =====================================================
# STUDENTS
# =====================================================
@student_management_required
def student_list(request):
    students = Student.objects.select_related("user")
    search = request.GET.get("search")
    if search:
        students = students.filter(user__first_name__icontains=search) | students.filter(user__last_name__icontains=search) | students.filter(student_id__icontains=search)
    total_students = students.count()
    active_students = students.filter(status=Student.ACTIVE).count()
    allocated_students = StudentAllocation.objects.filter(status=StudentAllocation.ACTIVE).count()
    unallocated_students = (total_students - allocated_students)
    context = {"students": students,"total_students":total_students,"active_students":active_students,"allocated_students":allocated_students,"unallocated_students":unallocated_students,}
    return render(request,"students/student_list.html",context)

@student_management_required
def student_detail(request, pk):
    student = get_object_or_404(Student.objects.select_related("user"),pk=pk)
    allocations = (student.allocations .select_related("bed","bed__room","bed__room__floor","bed__room__floor__block","bed__room__floor__block__hostel"))
    context = {"student": student, "allocations": allocations,}
    return render(request,"students/student_detail.html",context)

@student_management_required
def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST,request.FILES)
        if form.is_valid():
            student = form.save()
            messages.success(request, f"{student.student_id} created successfully.")
            return redirect("student_detail",student.pk)
    else:
        form = StudentForm()
    return render(request,"students/student_form.html",{"form": form})

@student_management_required
def student_update(request, pk):
    student = get_object_or_404(Student,pk=pk)
    if request.method == "POST":
        form = StudentForm(request.POST,request.FILES,instance=student)
        if form.is_valid():
            form.save()
            messages.success(request,"Student updated successfully.")
            return redirect("student_detail",student.pk)
    else:
        form = StudentForm(instance=student)
    return render(request,"students/student_form.html",{"form": form,"object": student})

@student_management_required
def student_delete(request, pk):
    student = get_object_or_404(Student,pk=pk)
    if request.method == "POST":
        student.is_active = False
        student.status = Student.INACTIVE
        student.save()
        messages.success(request,"Student deactivated successfully.")
        return redirect("student_list")
    return render(request,"students/student_delete.html",{"object": student})

# =====================================================
# ALLOCATIONS
# =====================================================

@student_management_required
def allocation_list(request):
    allocations = (
        StudentAllocation.objects
        .select_related(
            "student",
            "student__user",
            "bed",
            "bed__room"
        )
    )

    search = request.GET.get(
        "search"
    )

    if search:

        allocations = allocations.filter(
            student__student_id__icontains=search
        )

    active_allocations = allocations.filter(
        status=StudentAllocation.ACTIVE
    ).count()

    vacated_allocations = allocations.filter(
        status=StudentAllocation.VACATED
    ).count()

    context = {

        "allocations":
        allocations,

        "active_allocations":
        active_allocations,

        "vacated_allocations":
        vacated_allocations,
    }

    return render(
        request,
        "students/allocation_list.html",
        context
    )


@student_management_required
def allocation_detail(request, pk):

    allocation = get_object_or_404(
        StudentAllocation.objects.select_related(
            "student",
            "student__user",
            "bed",
            "bed__room",
            "bed__room__floor",
            "bed__room__floor__block",
            "bed__room__floor__block__hostel"
        ),
        pk=pk
    )

    return render(
        request,
        "students/allocation_detail.html",
        {
            "allocation": allocation
        }
    )


@student_management_required
def allocation_create(request):

    if request.method == "POST":

        form = StudentAllocationForm(
            request.POST
        )

        if form.is_valid():

            allocation = form.save(
                commit=False
            )

            allocation.allocated_by = (
                request.user
            )

            allocation.save()

            bed = allocation.bed

            bed.is_occupied = True

            bed.save()

            messages.success(
                request,
                "Student allocated successfully."
            )

            return redirect(
                "allocation_detail",
                allocation.pk
            )

    else:

        form = StudentAllocationForm()

    return render(
        request,
        "students/allocation_form.html",
        {
            "form": form
        }
    )


@student_management_required
def allocation_vacate(request, pk):

    allocation = get_object_or_404(
        StudentAllocation,
        pk=pk
    )

    if request.method == "POST":

        allocation.status = (
            StudentAllocation.VACATED
        )

        allocation.vacated_at = (
            timezone.now()
        )

        allocation.save()

        bed = allocation.bed

        bed.is_occupied = False

        bed.save()

        messages.success(
            request,
            "Student vacated successfully."
        )

        return redirect(
            "allocation_list"
        )

    return render(
        request,
        "students/allocation_vacate.html",
        {
            "allocation": allocation
        }
    )